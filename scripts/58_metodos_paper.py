# Paso 58: metodos, paso a paso, del limite de los aglomerados (v21) y de GISD30 corregido (corrida final H).
# Nuevo, 2026-12-15. Escribe Rpipe/paper/METODOS.md y sus figuras en Rpipe/paper/img_metodos/.
# No recalcula nada y ninguna cifra esta escrita a mano: todo sale de los archivos de las corridas.
#   Limite:  outputs/limite_final_v21/resumen.csv, <ejemplo>/METODO.md y <ejemplo>/metodo/*.png (paso 38)
#   GISD30:  outputs/gisd30_reglas/<corrida>/<slug>/raw/*.u8 y meta.json (pasos 43, 53, 51),
#            resumen_tipologia.csv (paso 44), reportes/<corrida>/datos.js y capas/ (paso 49),
#            las dos corridas intermedias (<corrida sin _adelante>, <sin _censo_adelante>) para el paso 51,
#            docs/visor/datos_v18/<slug>/landsat_<anio>.jpg (paso 47; misma grilla que la corrida),
#            docs/_reglas/metodo.md (paso 45: tabla de parametros con sus valores y su ayuda).
# Uso: python Rpipe/scripts/58_metodos_paper.py [--corrida ...] [--ejemplo-limite gran_cordoba] [--ejemplo cordoba_v21]
import argparse, csv, json, re, shutil
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

RP = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--corrida", default="reglas_v21_final_2026-12-11_censo_adelante")
ap.add_argument("--limite", default="limite_final_v21")
ap.add_argument("--ejemplo-limite", default="gran_cordoba")
ap.add_argument("--ejemplo", default="cordoba_v21")
a = ap.parse_args()

OUT = RP / "paper"
IMG = OUT / "img_metodos"
IMG.mkdir(parents=True, exist_ok=True)
GR = RP / "outputs" / "gisd30_reglas"
RUN = GR / a.corrida
RUN_CENSO = GR / a.corrida.replace("_adelante", "")
RUN_REGLAS = GR / a.corrida.replace("_censo_adelante", "")
LIM = RP / "outputs" / a.limite
VIS = RP / "docs" / "visor" / "datos_v18"
ANIOS = ["1990", "2000", "2010", "2020"]
CENSO = {"1990": "1991", "2000": "2001", "2010": "2010", "2020": "2022"}

f0 = lambda x: f"{x:,.0f}"
f1 = lambda x: f"{x:,.1f}"
pc = lambda x, t: f"{100 * x / t:.0f} %" if t else "-"

# ---------------------------------------------------------------- datos de la corrida
t = (GR / "reportes" / a.corrida / "datos.js").read_text(encoding="utf-8")
D = json.loads(t[t.index("{"):t.rindex("}") + 1])
ORDEN = D["orden"]
NOM = {s: D["aglos"][s]["nombre"] for s in ORDEN}
RT = {}
for r in csv.DictReader(open(RUN / "resumen_tipologia.csv", encoding="utf-8")):
    RT[(r["aglomerado"], r["capa"], r["codigo"])] = float(r["km2"])
kmc = lambda s, capa, cod: RT.get((s, capa, str(cod)), 0.0)
settings = json.loads((RUN / ORDEN[0] / "meta.json").read_text(encoding="utf-8")).get("settings", {})

# colores de las causas: los del visor (final_rules_cut.html, RC), mas los pasos 53 y 51
COL = {"nc": "#8c2d04", "ow": "#8c510a", "oc": "#bf812d", "on": "#e7298a", "od": "#737373", "of": "#74c476",
       "fa": "#6a3d9a", "re": "#e48fc0", "rf": "#2a9d8f", "rx": "#f08a24", "cd": "#b8860b", "ma": "#5e3c99"}
TXT = {"nc": "core: densest census tracts (before rule 0)", "ow": "rule 0: removed, water", "oc": "rule 0: removed, farmland with no building",
       "on": "rule 0: removed, no building within 30 m", "od": "rule 0: road (stays built-up)", "of": "rule 0: filled, parks and buildings today (2020 only)",
       "fa": "rule 0: airport", "re": "rule 1: removed at the edge", "rf": "rule 2: open land filled", "rx": "rule 3: trimmed (dwelling cap)",
       "cd": "step 53: dense census tract", "ma": "step 51: no demolitions"}
ETAPA = {"nc": 1, "ow": 1, "oc": 1, "on": 1, "od": 1, "of": 1, "fa": 1, "re": 2, "rr": 2, "rf": 3, "ro": 3, "rx": 4, "cd": 5, "ma": 5}
AZUL, ROJO = "#1f4e79", "#d7301f"


def hexrgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) / 255


class Aglo:
    def __init__(self, slug, run=RUN):
        self.slug = slug
        self.m = json.loads((run / slug / "meta.json").read_text(encoding="utf-8"))
        self.w, self.h = self.m["w"], self.m["h"]
        self.KN = self.m["KN"]
        self.run = run
        self.pm = self.rd("0_PM.u8") > 0
        self.px_m = (self.m["anios"]["2020"]["f_km2_px"] ** 0.5) * 1000

    def rd(self, f, run=None):
        return np.fromfile((run or self.run) / self.slug / "raw" / f, np.uint8).reshape(self.h, self.w)

    def capa(self, y):
        return self.rd(f"{y}_E0.u8"), self.rd(f"{y}_E4.u8"), self.rd(f"{y}_cls.u8")

    def landsat(self, y):
        p = VIS / self.slug / f"landsat_{y}.jpg"
        if not p.exists():
            return np.full((self.h, self.w, 3), 0.85)
        return np.asarray(Image.open(p).convert("RGB"), float) / 255

    def etapa_de(self, cls):
        lut = np.array([ETAPA.get(k, 0) for k in self.KN], np.uint8)
        return lut[cls]

    def mascara(self, cls, causas):
        ids = [self.KN.index(c) for c in causas if c in self.KN]
        return np.isin(cls, ids) & self.pm


def ventana(mask, lado, paso=10):
    """Fila, columna y lado (px) del cuadrado de `lado` px con mas pixeles de la mascara."""
    h, w = mask.shape
    H, W = h // paso, w // paso
    b = mask[:H * paso, :W * paso].reshape(H, paso, W, paso).sum((1, 3)).astype(np.int64)
    k = max(1, min(lado // paso, H, W))
    c = np.pad(b.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    s = c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]
    i, j = np.unravel_index(s.argmax(), s.shape)
    return i * paso, j * paso, k * paso


def pintar(ax, fondo, capas, ven, titulo, A, escala=True):
    r, c, l = ven
    img = fondo[r:r + l, c:c + l].copy()
    for m, col, al in capas:
        mm = m[r:r + l, c:c + l]
        img[mm] = (1 - al) * img[mm] + al * hexrgb(col)
    ax.imshow(img, interpolation="nearest")
    ax.set_title(titulo, fontsize=9, loc="left")
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_linewidth(0.4); sp.set_color("#888")
    if escala:
        km = 1 if l * A.px_m > 2500 else 0.5
        n = km * 1000 / A.px_m
        ax.plot([l * 0.05, l * 0.05 + n], [l * 0.94, l * 0.94], color="white", lw=3)
        ax.plot([l * 0.05, l * 0.05 + n], [l * 0.94, l * 0.94], color="black", lw=1.2)
        ax.text(l * 0.05, l * 0.91, f"{km:g} km", fontsize=7, color="black",
                bbox=dict(facecolor="white", alpha=0.7, edgecolor="none", pad=1))


def guardar(fig, nombre):
    fig.savefig(IMG / nombre, dpi=130, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return f"img_metodos/{nombre}"


# ---------------------------------------------------------------- flujos por causa, los 31 sumados (paso 49)
def suma_flujos(y):
    rem, add, road, bb, gis, cor = {}, {}, 0.0, 0.0, 0.0, 0.0
    for s in ORDEN:
        F = D["aglos"][s]["flujos"][y]
        for k, v in F["rem"].items():
            rem[k] = rem.get(k, 0) + v
        for k, v in F["add"].items():
            add[k] = add.get(k, 0) + v
        road += F["road"]; bb += F["bb"]; gis += F["gisd"]; cor += F["corr"]
    return rem, add, road, bb, gis, cor


FL = {y: suma_flujos(y) for y in ANIOS}
TOT = {y: (sum(kmc(s, f"gisd30_{y}", 1) for s in ORDEN), sum(kmc(s, f"construido_{y}", 1) for s in ORDEN)) for y in ANIOS}

# ---------------------------------------------------------------- parte A: limite (copias del paso 38)
EJL = LIM / a.ejemplo_limite
met = (EJL / "METODO.md").read_text(encoding="utf-8")
ROT = {"1": "1 · EPH perimeter", "4": "4 · union", "5": "5 · 5 km buffer (polygon)", "6": "6 · tracts ≥ 90 % in the buffer",
       "7a": "7a · + urban rings", "7b": "7b · + neighbours of the rings", "8": "8 · + holes and bays = final"}
tabla_lim = []
for ln in met.splitlines():
    mm = re.match(r"\| (\w+) · [^|]+\| ([^|]+)\| ([^|]+)\| ([^|]+)\|$", ln)
    if mm and mm.group(1) in ROT:
        tabla_lim.append(f"| {ROT[mm.group(1)]} | {mm.group(2).strip()} | {mm.group(3).strip()} | {mm.group(4).strip()} |")
nombre_lim = re.search(r"paso a paso: (.+)", met).group(1).strip()
fig_lim = {}
for p in sorted((EJL / "metodo").glob("*.png")):
    im = Image.open(p).convert("RGB")
    if im.width > 1400:
        im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
    im.save(IMG / f"limite_{p.stem}.webp", quality=82)
    fig_lim[p.stem] = f"img_metodos/limite_{p.stem}.webp"
res_lim = list(csv.DictReader(open(LIM / "resumen.csv", encoding="utf-8")))
LIM_TOT = (sum(int(float(r["radios_final"])) for r in res_lim), sum(int(float(r["personas_final"])) for r in res_lim),
           sum(float(r["km2_final"]) for r in res_lim), len(res_lim))

# ---------------------------------------------------------------- parte B: figuras
print("figura 1: lo que GISD30 hace mal")
casos = []
for s, causas, y, txt in [("mendoza_v21", ["cd", "nc"], "1990", "misses the old centre (tree canopy)"),
                          ("rio_cuarto_v18", ["cd", "nc", "rf"], "1990", "misses the whole centre"),
                          ("rawson_v21", ["oc", "on"], "1990", "marks irrigated farm plots as built-up")]:
    if s not in ORDEN:
        continue
    A = Aglo(s)
    e0, e4, cls = A.capa(y)
    ven = ventana(A.mascara(cls, causas), int(4000 / A.px_m))
    casos.append((A, y, e0, e4, cls, ven, txt))
fig, ax = plt.subplots(len(casos), 3, figsize=(10.5, 3.6 * len(casos)))
for i, (A, y, e0, e4, cls, ven, txt) in enumerate(casos):
    L = A.landsat(y)
    pintar(ax[i, 0], L, [], ven, f"{NOM[A.slug]}: GISD30 {txt}\nLandsat {y}", A)
    pintar(ax[i, 1], L, [((e0 & 1) > 0, ROJO, 0.85)], ven, f"\nGISD30 {y}, as it comes", A, False)
    pintar(ax[i, 2], L, [((e4 & 1) > 0, AZUL, 0.85)], ven, f"\nCorrected {y} (final run)", A, False)
fig.legend(handles=[Patch(color=ROJO, label="GISD30 built-up, as it comes"), Patch(color=AZUL, label="corrected built-up")],
           loc="lower center", ncol=2, frameon=False, fontsize=9, bbox_to_anchor=(0.5, -0.01))
F_PROB = guardar(fig, "b1_problema.png")

print("figura 2: las reglas una tras otra, en el ejemplo")
A = Aglo(a.ejemplo)
y = "1990"
e0, e4, cls = A.capa(y)
et = A.etapa_de(cls)
cambia = A.mascara(cls, ["nc", "ow", "oc", "on", "of", "fa", "re", "rf", "rx", "cd", "ma"])
ven = ventana(cambia, int(5000 / A.px_m))
L = A.landsat(y)
TIT = ["GISD30 (start)", "core + rule 0 (Overture)", "rule 1 (edge ring)", "rule 2 (fill)", "rule 3 (trim)", "steps 53 + 51 = final"]
fig, ax = plt.subplots(2, 4, figsize=(13, 7.2))
ax = ax.ravel()
pintar(ax[0], L, [], ven, f"Landsat {y}", A)
presentes = set()
for s in range(6):
    Es = np.where((et > 0) & (et <= s), e4, e0)
    capas = [((Es & 1) > 0, AZUL, 0.7)]
    for k in ["nc", "ow", "oc", "on", "od", "of", "fa", "re", "rf", "rx", "cd", "ma"]:
        if k in A.KN and ETAPA[k] == s:
            mk = A.mascara(cls, [k])
            r_, c_, l_ = ven
            if mk[r_:r_ + l_, c_:c_ + l_].any():
                capas.append((mk, COL[k], 1.0)); presentes.add(k)
    pintar(ax[s + 1], L, capas, ven, f"{s} · {TIT[s]}", A, False)
ax[7].axis("off")
ax[7].legend(handles=[Patch(color=AZUL, label="built-up at this stage")] + [Patch(color=COL[k], label=TXT[k]) for k in COL if k in presentes],
             loc="center left", frameon=False, fontsize=8)
F_ETAPAS = guardar(fig, "b2_etapas_ejemplo.png")

print("figura 3: un primer plano por regla (el lugar de los 31 donde mas actua)")
CERCA = {}
cand = {k: None for k in ["nc", "on", "oc", "ow", "od", "of", "rf", "rx", "cd", "ma"]}
for s in ORDEN:
    B = Aglo(s)
    for y in ANIOS:
        cls_ = B.rd(f"{y}_cls.u8")
        for k in cand:
            if k not in B.KN or (k == "of" and y != "2020"):
                continue
            mk = (cls_ == B.KN.index(k)) & B.pm
            n = int(mk.sum())
            if not n:
                continue
            v = ventana(mk, int(2500 / B.px_m))
            r_, c_, l_ = v
            dentro = int(mk[r_:r_ + l_, c_:c_ + l_].sum())
            if cand[k] is None or dentro > cand[k][0]:
                cand[k] = (dentro, s, y, v)
for k, c in cand.items():
    if c is None:
        continue
    _, s, y, v = c
    B = Aglo(s)
    e0, e4, cls_ = B.capa(y)
    L = B.landsat(y)
    mk = B.mascara(cls_, [k])
    fig, ax = plt.subplots(1, 3, figsize=(10.5, 3.7))
    pintar(ax[0], L, [], v, f"{NOM[s]} · Landsat {y}", B)
    pintar(ax[1], L, [((e0 & 1) > 0, ROJO, 0.85)], v, f"GISD30 {y}", B, False)
    pintar(ax[2], L, [((e4 & 1) > 0, AZUL, 0.6), (mk, COL[k], 1.0)], v, f"Final {y}: {TXT[k]}", B, False)
    CERCA[k] = (guardar(fig, f"b3_regla_{k}.png"), s, y)

print("figura 4: construido que desaparece entre decadas")
SERIES = [("GISD30 as it comes", None), ("after rules 0-3", RUN_REGLAS), ("after step 53 (census)", RUN_CENSO), ("final (after step 51)", RUN)]
PER = [("1990", "2000"), ("2000", "2010"), ("2010", "2020")]
desap = {n: [0.0, 0.0, 0.0] for n, _ in SERIES}
for s in ORDEN:
    B = Aglo(s)
    for n, run in SERIES:
        if run is not None and not (run / s / "raw").exists():
            desap[n] = None; continue
        if desap[n] is None:
            continue
        for i, (y1, y2) in enumerate(PER):
            f = B.m["anios"][y2]["f_km2_px"]
            if run is None:
                b1, b2 = B.rd(f"{y1}_E0.u8") & 1, B.rd(f"{y2}_E0.u8") & 1
            else:
                b1, b2 = B.rd(f"{y1}_E4.u8", run) & 1, B.rd(f"{y2}_E4.u8", run) & 1
            desap[n][i] += float(((b1 > 0) & (b2 == 0) & B.pm).sum() * f)
PAL4 = ["#257de0", "#f47230", "#00b894", "#f2a600"]   # validada (dataviz, modo claro)
fig, ax = plt.subplots(figsize=(8, 3.6))
xs = np.arange(3)
ok = [(n, v) for n, v in desap.items() if v is not None]
wb = 0.8 / len(ok)
for i, (n, v) in enumerate(ok):
    b = ax.bar(xs + (i - (len(ok) - 1) / 2) * wb, v, wb * 0.92, color=PAL4[i], label=n)
    for x_, v_ in zip(xs + (i - (len(ok) - 1) / 2) * wb, v):
        ax.text(x_, v_, f1(v_), ha="center", va="bottom", fontsize=7, color="#333")
ax.set_xticks(xs, [f"{p}→{q}" for p, q in PER])
ax.set_ylabel("km², 31 agglomerations")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=8, ncol=2, loc="upper left")
ax.set_title("Built-up in one decade that is not built-up in the next", fontsize=10, loc="left")
F_DESAP = guardar(fig, "b4_desaparece.png")

print("diagnostico del paso 53: lo que agrega a 1990, visto por GISD30 en anios siguientes")
DIAG = []
for s in ORDEN:
    B = Aglo(s)
    if "cd" not in B.KN:
        continue
    cd = (B.rd("1990_cls.u8") == B.KN.index("cd")) & B.pm
    n = int(cd.sum())
    if not n:
        continue
    f = B.m["anios"]["1990"]["f_km2_px"]
    DIAG.append((s, n * f, [float((cd & ((B.rd(f"{y}_E0.u8") & 1) > 0)).sum()) / n for y in ("2000", "2010", "2020")]))
DIAG.sort(key=lambda x: -x[1])
print("figura 5: tipologia del ejemplo y de los 31")
A = Aglo(a.ejemplo)
tip = np.asarray(Image.open(GR / "reportes" / a.corrida / "capas" / a.ejemplo / "tip_1990_2020.png").convert("RGBA"), float) / 255
L = A.landsat("2020")
ys_, xs_ = np.where(A.pm)
r0, r1, c0, c1 = ys_.min(), ys_.max(), xs_.min(), xs_.max()
img = L.copy()
al = tip[..., 3:4]
img = img * (1 - al) + tip[..., :3] * al
fig, ax = plt.subplots(figsize=(8, 8 * (r1 - r0) / max(1, c1 - c0)))
ax.imshow(img[r0:r1, c0:c1], interpolation="nearest"); ax.set_xticks([]); ax.set_yticks([])
TC = {x["k"]: x["c"] for x in D["tipos"]}
ax.legend(handles=[Patch(color=TC["amb"], label="built in 1990 and 2020"), Patch(color=TC["inf"], label="infill"),
                   Patch(color=TC["ext"], label="extension"), Patch(color=TC["sal"], label="leapfrog")],
          loc="lower left", frameon=True, fontsize=8)
ax.set_title(f"{NOM[a.ejemplo]}: new built-up 1990–2020 by type, over Landsat 2020", fontsize=10, loc="left")
F_TIPO = guardar(fig, "b5_tipologia_ejemplo.png")

filas = []
for s in ORDEN:
    v = [kmc(s, "tipologia_1990_2020", k) for k in (1, 2, 3)]
    filas.append((NOM[s], v, sum(v)))
filas.sort(key=lambda x: x[1][0] / x[2] if x[2] else 0)
fig, ax = plt.subplots(figsize=(8, 0.26 * len(filas) + 1))
izq = np.zeros(len(filas))
for j, (k, n) in enumerate([("inf", "infill"), ("ext", "extension"), ("sal", "leapfrog")]):
    v = np.array([100 * f[1][j] / f[2] if f[2] else 0 for f in filas])
    ax.barh(range(len(filas)), v, left=izq, color=TC[k], label=n, height=0.75, edgecolor="white", linewidth=1)
    izq += v
ax.set_yticks(range(len(filas)), [f[0] for f in filas], fontsize=8)
ax.set_xlim(0, 100); ax.set_xlabel("% of new built-up 1990–2020")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=8, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0))
F_TIPOS = guardar(fig, "b6_tipologia_31.png")

# ---------------------------------------------------------------- texto
sm = lambda d, ks: sum(d.get(k, 0) for k in ks)
nuevo = [sum(kmc(s, "tipologia_1990_2020", k) for s in ORDEN) for k in (1, 2, 3)]
NT = sum(nuevo)
regla_tab = (RP / "docs" / "_reglas" / "metodo.md").read_text(encoding="utf-8")
i0 = regla_tab.index("## The rules, with the values used")
i1 = regla_tab.index("## Typology of new built-up")
apendice = regla_tab[i0:i1].replace("## The rules, with the values used", "## Appendix · every rule parameter, with the value used").strip()
apendice = re.sub(r"\n### ", "\n### ", apendice)

L_ = []
w = L_.append
w("# Methods · agglomeration boundaries and corrected built-up (GISD30), step by step")
w("")
w(f"Generated by `Rpipe/scripts/58_metodos_paper.py` from the files of the runs `{a.limite}` (boundaries) and "
  f"`{a.corrida}` (built-up). No number is typed by hand. Exploratory results, not canonical project figures.")
w("")
w("Two products, in a chain:")
w("")
w(f"1. **[The boundary of each agglomeration](#part-a--the-agglomeration-boundary-v21)**: which 2022 census tracts make up "
  f"each of the {LIM_TOT[3]} EPH agglomerations. It is the fixed frame for everything else.")
w("2. **[GISD30 corrected by rules](#part-b--gisd30-corrected-by-rules)**: a more valid built-up layer for 1990, 2000, 2010 and "
  "2020 inside that frame, and the type of each new built-up pixel (infill, extension, leapfrog).")
w("")
w("### Data")
w("")
w("| source | what is used | where |")
w("|---|---|---|")
w("| INDEC censuses 1991, 2001, 2010, 2022 (tracts, via CEUR-CONICET on Source Cooperative) | persons, dwellings, tract polygons | step 09 |")
w("| INDEC EPH | agglomeration perimeters (analysis perimeter) | step 07 |")
w("| Overture Maps (today) | streets, buildings, water, land use, airports | steps 20, 21 |")
w("| GISD30 (Zhang et al. 2022, ESSD 14:1831) | 30 m impervious surface and the epoch it first appears, 1985–2020 | steps 00, 01 |")
w("| Landsat Collection 2 Level-2 (USGS, via Planetary Computer) | background for checking only | steps 02, 47 |")
w("| MapBiomas Argentina, collection 2 (class 24) | urban pixels for grey tracts (boundary), comparison only (built-up) | steps 33, 57b |")
w("")
w("---")
w("")
w("## Part A · The agglomeration boundary (v21)")
w("")
w("**Idea.** A safe envelope: everything that any method considers part of the agglomeration, turned into whole 2022 census "
  "tracts with an inclusive rule, plus the urban tracts still attached to it. The unit is the census tract, so the result "
  "joins the census directly, and the same area is used for every year, so growth is always measured in one fixed frame.")
w("")
w("### The rules, in the order they run")
w("")
for x in [
    "**Street city** (step 30). Street intersections from Overture (nodes of degree 3 or more) are joined when they are less than *d* metres apart (percolation, Arcaute et al. 2015). *d* is the smallest distance at which the street city covers **90 %** of the EPH perimeter (the smallest saved layer with that *d* or more; 2,000 m if never reached).",
    "**Union** (red line): EPH perimeter ∪ street city grown by **2 km**, so the union has no teeth. MapBiomas is not part of the union; it only helps to classify tracts (rule 5).",
    "**Hard cuts**, valid for everything below: only the provinces of the EPH perimeter (those with at least 1 % of its people; provinces are dissolved census tracts, so they match the tracts); each tract belongs to the agglomeration whose EPH perimeter is nearest its interior point; agglomerations are processed from the smallest EPH perimeter to the largest, each one subtracting the tracts already taken; a tract with half or more of its area in another agglomeration's EPH perimeter never enters.",
    "**5 km buffer** (dashed red) around the union. Tracts with at least **90 %** of their area in the buffer enter.",
    "**Grey tracts** (in the union: at least 10 % of their area, or any MapBiomas 2024 urban pixel, inside it) always enter.",
    "**Blue tracts** (first-degree neighbours of the grey ones) enter if more than **5 %** of their area is in the buffer.",
    "**Urban rings** (orange, yellow). In the next 5 km beyond the buffer, tracts with at least 10 % of their area there and more than **100 persons/km²** enter, with their neighbours of more than 100 persons/km². Around every tract added, another 5 km ring opens; repeat until nothing new enters (at most 20 rounds), always with the hard cuts.",
    "**Neighbours of the ring tracts** (violet): each tract added by a ring brings its first-degree neighbours, of any density, once.",
    "**Holes**: the result is closed by 50 m and tracts with at least 90 % of their area in the filled polygon enter. Islands stay as they are.",
    "**Bays**: a tract with at least **90 %** of its border against the result (30 m tolerance) enters; repeat until none enters.",
    "**Result** (thick black line): the dissolve of every tract that entered.",
    "**Neighbours of dense tracts** (v21, step 35c, after all agglomerations): every tract of the result with more than **1,000 persons/km²** brings its first-degree neighbours once, without the nearest-agglomeration cut (never a tract already in another agglomeration, in another province, or half inside another EPH perimeter).",
]:
    w(f"1. {x}")
w("")
w(f"### Worked example: {nombre_lim}")
w("")
w(f"Numbers and maps from step 38 (`{a.limite}/{a.ejemplo_limite}/METODO.md`). In steps 1, 4 and 5 the boundary is a polygon "
  "and persons are those of tracts whose interior point falls inside; from step 6 on it is the dissolve of whole census tracts.")
w("")
w("| step | tracts | persons | km² |")
w("|---|---:|---:|---:|")
for r in tabla_lim:
    w(r)
w("")
w(f"![How the boundary grows, step by step]({fig_lim.get('evolucion', '')})")
w("")
PASOS_L = [("paso1_eph", "Step 1 · the EPH perimeter, the starting point; it enters whole. Background: MapBiomas 2024 urban."),
           ("paso2_calles", "Step 2 · the street city at the chosen *d*, grown 2 km."),
           ("paso4_union", "Step 4 · union and hard cuts (red line)."),
           ("paso5_buffer", "Step 5 · the 5 km buffer (dashed red): a search zone, not the boundary."),
           ("paso6_radios_buffer", "Step 6 · census tracts: grey (in the union), blue (their neighbours), green (≥ 90 % in the buffer)."),
           ("paso7_anillos", "Step 7 · iterative urban rings (orange) and the neighbours of the ring tracts (violet)."),
           ("paso8_huecos", "Step 8 · holes and bays filled."),
           ("paso9_final", "Step 9 · final boundary.")]
for k, cap in PASOS_L:
    if k in fig_lim:
        w(f"**{cap}**")
        w("")
        w(f"![{cap}]({fig_lim[k]})")
        w("")
w(f"**All {LIM_TOT[3]} agglomerations** (`{a.limite}/resumen.csv`): {f0(LIM_TOT[0])} census tracts, {f0(LIM_TOT[1])} persons (2022), "
  f"{f0(LIM_TOT[2])} km². No tract is in two agglomerations.")
w("")
w("---")
w("")
w("## Part B · GISD30 corrected by rules")
w("")
w("### Why")
w("")
w("GISD30 marks every 30 m pixel that became impervious and the epoch it first did. Read as a city it errs in two "
  "opposite directions, and both distort growth:")
w("")
w("- **It misses built-up that is there**: low-rise fabric under tree canopy (Mendoza's grid appears only from 2000), whole old "
  "centres (Río Cuarto), squares and parks.")
w("- **It sees built-up that is not**: bare soil, quarries, dry riverbeds, greenhouses, irrigated farm plots (the lower Chubut "
  "valley around Rawson–Trelew), roads in open country, water.")
w("")
w("Each row below is the place where the final run changes the most for that problem, in 1990: Landsat, GISD30 as it comes (red), "
  "and the corrected layer (blue).")
w("")
w(f"![What GISD30 gets wrong]({F_PROB})")
w("")
w("### Frame, inputs and grid")
w("")
w("| step | what | script |")
w("|---|---|---|")
w("| 1 | The final boundary (v21) plus 2 km, as the frame. | `24_extension_revisada.R` |")
w("| 2 | GISD30 by decade (built by 1990 = epochs 1–2, 2000 = 1–4, 2010 = 1–6, 2020 = 1–8), on a 30 m Web Mercator grid. | `00`, `01`, `04b`, `11` |")
w("| 3 | Census tracts of each census (1991, 2001, 2010, 2022) with persons, dwellings and density; the **core** of each census (see below). | `09`, `11`, `16`, `55` |")
w("| 4 | Overture today (buildings, roads, water, land use, airports) on the same grid. | `20`, `21` |")
w("| 5 | **Clip**: everything outside the final boundary is dropped before any rule; nothing outside counts. | `43` |")
w("| 6 | Rules 0 → 3 on each year, each on the layer the previous one hands on. | `final_rules_cut.html`, run by `43` |")
w("| 7 | Step 53 (census) and step 51 (no demolitions), across years. | `53`, `51` |")
w("| 8 | Corrected built-up, urban extent and typology per period, one GeoPackage per agglomeration. | `44` |")
w("")
w("**The city between rules.** After every rule the city is rebuilt from the built-up it hands on, with Angel's rule (*Atlas of "
  "Urban Expansion*): built pixels with at least 25 % built-up in the surrounding 1 km² are urban or suburban; open land within "
  "100 m of them is fringe; enclosed open patches under 200 ha are captured open space; the city is every connected piece that "
  "touches the boundary. So a removal can shrink the city and a fill can grow it, and each rule sees the city the previous rule left.")
w("")
w("**Tract density.** Persons per km² of urbanized land (built-up + fringe + captured) of the tract in that year. Rules that act "
  "\"in tracts from percentile *p*\" take *p* among the city's own tracts of that year and layer. Own urban tracts (under 1 km²) "
  "where GISD30 sees no built-up at all get the density of the whole tract (step 55), so they are not left out.")
w("")
w("### The rules one by one")
w("")
w(f"The figure follows one place of {NOM[a.ejemplo]} in 1990 through every stage. Blue is built-up at that stage; coloured "
  "pixels are the ones that stage changed, coloured by cause (a removed pixel is coloured where it used to be built). The run "
  "keeps the final cause of each pixel, so the intermediate layers are rebuilt from it: a pixel changed twice shows only its last change.")
w("")
w(f"![The rules, stage by stage]({F_ETAPAS})")
w("")
rem90, add90, road90, *_ = FL["1990"]
rem20, add20, road20, *_ = FL["2020"]
def cerca(k, txt):
    if k in CERCA:
        p, s, y = CERCA[k]
        w(f"*Where this acts most in the 31: {NOM[s]}, {y}.*")
        w("")
        w(f"![{txt}]({p})")
        w("")
yy = lambda d, k: f1(d.get(k, 0))
w("#### Core: the densest census tracts")
w("")
w("Before rule 0, every pixel of the **core** becomes built-up and locked, so no later rule removes it. The core of each census "
  "is the agglomeration's 5 densest own tracts (persons per km² of the whole tract) plus its own tracts under 1 km² that touch them. "
  "It covers old centres GISD30 misses entirely.")
w("")
w(f"All 31: +{yy(add90, 'nc')} km² in 1990, +{yy(add20, 'nc')} km² in 2020.")
w("")
cerca("nc", "core")
w("#### Rule 0 · Overture (today)")
w("")
w("Removes built-up that cannot be built, using today's map: pixels on water; pixels with no building within 30 m (bare soil, "
  "quarries, riverbeds); pixels on farmland with no building. The last two act only outside the city or in its sparsest tracts "
  "(below the 10th percentile), because in dense fabric a 30 m pixel mixes streets and houses. Built-up that is mostly road is "
  "**marked** as road: it stays built-up and is locked. In 2020 only, open land of the city that is a park, square, pitch or "
  "cemetery, or that today's buildings cover, becomes built-up (today's map says nothing about whether it was there in 1990). "
  "Airports are **not** filled as a whole, and protected areas do not remove built-up. Every pixel rule 0 touches is locked.")
w("")
w("| 31 agglomerations, km² | 1990 | 2020 |")
w("|---|---:|---:|")
for k, n in [("ow", "removed: water"), ("oc", "removed: farmland, no building"), ("on", "removed: no building within 30 m")]:
    w(f"| {n} | −{yy(rem90, k)} | −{yy(rem20, k)} |")
w(f"| marked as road (still built-up) | {f1(road90)} | {f1(road20)} |")
w(f"| filled: parks, buildings today | +{yy(add90, 'of')} | +{yy(add20, 'of')} |")
w("")
cerca("on", "no building within 30 m")
cerca("oc", "farmland")
cerca("ow", "water")
cerca("od", "road")
cerca("of", "parks and buildings today")
w("#### Rule 1 · Edge ring")
w("")
w("Open land of the city within 100 m of its edge is marked as fringe and rule 2 never fills it. Inside that ring, a built "
  "pixel with less than 10 % built-up in the 150 m square around it is removed (scattered edge pixels).")
w("")
w(f"All 31: −{yy(rem90, 're')} km² in 1990, −{yy(rem20, 're')} km² in 2020.")
w("")
w("#### Rule 2 · Fill open land inside the city")
w("")
w("Open land inside the city (outside the edge ring, not water) is grouped in patches. In tracts at or above the 10th density "
  "percentile, enclosed open land becomes built-up: small patches and narrow gaps first, and with the values used (the \"all open "
  "land\" cut is also the 10th percentile) every enclosed open patch, whatever its size. Water and the edge ring are never filled, so "
  "large parks on the edge stay open. It is fabric the satellite missed (trees, shade, mixed pixels). Filled pixels are locked.")
w("")
w(f"All 31: +{yy(add90, 'rf')} km² in 1990, +{yy(add20, 'rf')} km² in 2020.")
w("")
cerca("rf", "fill")
w("#### Rule 3 · Trim what a tract cannot hold")
w("")
w("In the sparsest tracts (below the 10th percentile) and outside the city, a tract keeps at most one 30 m pixel of GISD30 "
  "built-up per 2022 dwelling. The excess goes, most scattered pixels first. Never trimmed: pixels with a building today "
  "(factories, warehouses, universities), compact fabric (≥ 80 % built-up in the 150 m around), and anything locked by the core, "
  "rule 0 or rule 2.")
w("")
w(f"All 31: −{yy(rem90, 'rx')} km² in 1990, −{yy(rem20, 'rx')} km² in 2020.")
w("")
cerca("rx", "trim")
w("#### Step 53 · Dense census tracts")
w("")
w("GISD30 dates old dense centres late. In 2020, a pixel that is not built becomes built if its 2022 census tract has at least "
  "**2,000 persons per km²** (whole tract). Then, going back from 2010, a pixel that is not built becomes built if it is built "
  "in the next decade **and** its census tract of that year (1991 for 1990, 2001 for 2000, 2010 for 2010) had at least 2,000 "
  "persons per km². So the census only dates built-up that later years confirm.")
w("")
w("| 31 agglomerations, km² | " + " | ".join(ANIOS) + " |")
w("|---|" + "---:|" * 4)
w("| added by step 53 | " + " | ".join("+" + yy(FL[y][1], "cd") for y in ANIOS) + " |")
w("")
cerca("cd", "census")
dn = sum(d[1] for d in DIAG)
dw = [sum(d[1] * d[2][i] for d in DIAG) / dn if dn else 0 for i in range(3)]
w("**A caveat measured on the result.** The step chains backwards: the 2020 layer (rules plus dense 2022 tracts) dates 2010, "
  "the corrected 2010 dates 2000, and the corrected 2000 dates 1990. So it can carry whole tracts back to 1990 even where GISD30 "
  "itself sees nothing until much later. Of the built-up step 53 adds to 1990 in the 31 agglomerations "
  f"({f1(dn)} km²), GISD30 marks only {dw[0] * 100:.0f} % as built by 2000, {dw[1] * 100:.0f} % by 2010 and {dw[2] * 100:.0f} % by 2020. "
  "Part of that gap is the point of the step: where GISD30 misses a centre in every year (Río Cuarto) a low share is expected. But where Landsat 1990 shows farmland (the tract-shaped blocks in the stage-by-stage figure), the step is backdating built-up. It needs a "
  "stricter condition, for example that GISD30 (not the corrected layer) sees the pixel by the next decade.")
w("")
w("| agglomeration | added to 1990 by step 53, km² | GISD30 built by 2000 | by 2010 | by 2020 |")
w("|---|---:|---:|---:|---:|")
for s_, km_, sh in DIAG[:10]:
    w(f"| {NOM[s_]} | {f1(km_)} | {sh[0] * 100:.0f} % | {sh[1] * 100:.0f} % | {sh[2] * 100:.0f} % |")
w("")
w("The ten agglomerations where step 53 adds most to 1990.")
w("")
w("#### Step 51 · No demolitions")
w("")
w("Each year is corrected on its own, so a pixel can be built in 1990 and not in 2000. Going forward from 1990, a pixel built "
  "in a year stays built in every later year, 2020 included. Nothing is removed: built-up never disappears between decades, "
  "and growth is only ever new built-up.")
w("")
w("| 31 agglomerations, km² | " + " | ".join(ANIOS) + " |")
w("|---|" + "---:|" * 4)
w("| kept by step 51 | " + " | ".join("+" + yy(FL[y][1], "ma") for y in ANIOS) + " |")
w("")
w(f"![Built-up that disappears between decades]({F_DESAP})")
w("")
w("The chart counts, inside the boundaries, built-up of one decade that is not built-up in the next. GISD30 alone loses a little "
  "(its epochs are not strictly cumulative after the decade cut); the rules, judging each year on its own, lose more; step 51 "
  "brings it to zero.")
w("")
cerca("ma", "no demolitions")
w("### Result: built-up by year")
w("")
w("| 31 agglomerations, km² | " + " | ".join(ANIOS) + " |")
w("|---|" + "---:|" * 4)
w("| GISD30 as it comes | " + " | ".join(f1(TOT[y][0]) for y in ANIOS) + " |")
w("| corrected (final run) | " + " | ".join(f1(TOT[y][1]) for y in ANIOS) + " |")
w("")
w("Totals from `resumen_tipologia.csv` (real ground area of each cell). The per-cause figures above come from the engine's own "
  "accounting (step 49's flows), measured on the same grid; the two can differ by a few tenths of a percent.")
w("")
w("### Typology of new built-up (Angel)")
w("")
w("For each period a pixel is **new** if it is built-up in the corrected layer of the second year and not in the first "
  "(after step 51 nothing goes the other way). Following the *Atlas of Urban Expansion*:")
w("")
w("- **Infill**: new built-up inside the urban extent of the first year (its fringe and captured open space).")
w("- **Extension**: new built-up outside that extent, in a patch of new pixels (8 neighbours) that touches it.")
w("- **Leapfrog**: new built-up outside that extent, in a patch that does not touch it.")
w("")
w(f"All 31, 1990–2020: {f1(NT)} km² of new built-up; infill {f1(nuevo[0])} km² ({pc(nuevo[0], NT)}), extension {f1(nuevo[1])} km² "
  f"({pc(nuevo[1], NT)}), leapfrog {f1(nuevo[2])} km² ({pc(nuevo[2], NT)}).")
w("")
w(f"![Typology in the example]({F_TIPO})")
w("")
w(f"![Typology in the 31 agglomerations]({F_TIPOS})")
w("")
w("| agglomeration | GISD30 1990 | corrected 1990 | GISD30 2020 | corrected 2020 | new 1990–2020 | infill | extension | leapfrog |")
w("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
for s in sorted(ORDEN, key=lambda x: NOM[x]):
    v = [kmc(s, "tipologia_1990_2020", k) for k in (1, 2, 3)]
    n = sum(v)
    w(f"| {NOM[s]} | {f1(kmc(s, 'gisd30_1990', 1))} | {f1(kmc(s, 'construido_1990', 1))} | {f1(kmc(s, 'gisd30_2020', 1))} | "
      f"{f1(kmc(s, 'construido_2020', 1))} | {f1(n)} | {f1(v[0])} ({pc(v[0], n)}) | {f1(v[1])} ({pc(v[1], n)}) | {f1(v[2])} ({pc(v[2], n)}) |")
w("")
w("### What to keep in mind")
w("")
w("- **Overture shows today.** It is used to correct every year, but before 2020 it only removes (and marks roads); it never adds "
  "built-up from today's buildings or parks to earlier years.")
w("- **Tuned by eye.** The rule values were tuned visually (Gran Córdoba 1990, then checked in Salta, Mendoza, Neuquén, Jujuy, "
  "Río Cuarto and Rawson–Trelew) and applied unchanged to all 31. They have not yet been validated against an independent "
  "reference; SPOT 1990 at 10 m (Salta, steps 25–27) is the planned check.")
w("- **Step 53 backdates too much** (see its section): most of what it adds to 1990 is not seen by GISD30 until 2010 or later.")
w("- **Leapfrog counts all new built-up in the boundary**, including scattered rural built-up, which is why it is high. Whether "
  "to keep only patches of at least 1 ha, or to treat rural scatter as its own class, is still open.")
w("- **Census tracts change between censuses.** Each year uses its own census and its own tract polygons; densities are not "
  "interpolated.")
w("- **Grid**: EPSG:3857 at about 30 m; areas are the real ground area of each cell.")
w("")
w("### How to reproduce")
w("")
w("```")
w(f"bash Rpipe/scripts/56_cadena_final.sh            # rules 0-3 on the 31 (steps 43, 44), census (53), no demolitions (51), reports (49, 45)")
w("python Rpipe/scripts/58_metodos_paper.py         # this document")
w("```")
w("")
w(f"Settings file: `Rpipe/reglas/reglas_v21_final_2026-12-11.json`. Output per agglomeration: `outputs/gisd30_reglas/{a.corrida}/"
  "<agglomeration>.gpkg` (layers `construido_<year>`, `mancha_<year>`, `tipologia_<a>_<b>`, `limite`) and `resumen_tipologia.csv`. "
  "Viewer of the final run, with every layer: `docs/visor/final_rules_h.html`.")
w("")
w("---")
w("")
w(apendice)
w("")
(OUT / "METODOS.md").write_text("\n".join(L_) + "\n", encoding="utf-8")
print("paper/METODOS.md:", len(L_), "lineas;", len(list(IMG.iterdir())), "imagenes")
