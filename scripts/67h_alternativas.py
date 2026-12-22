# 67h · alternativas de H sobre h_v5, celda a celda (usuario, 2026-12-18: "apagar la regla 3; suavizar 'sin edificio a 30 m'")
#
# Base: h_v5 (paso 67g; h_v4 con relleno censal >= 10.000 personas/km2). Cada alternativa DEVUELVE celdas que H saco:
#   hr3    : regla 3 apagada. Vuelve el construido de GISD30 que la regla 3 recorto (clase "rx").
#   hon60  : regla 0 suavizada. Vuelve lo sacado por "sin edificio a 30 m" (clase "on") si hay un edificio de Overture
#            a <= 60 m (etiqb R = distancia / 10 m).
#   honden : regla 0 apagada en lo denso. Vuelve lo sacado por "on" si el radio de ese anio tiene >= --dens-on (2.000)
#            personas/km2 (final_rules/cache/dens, paso 67f).
#   hv6    : h_v5 + hr3 + la variante de regla 0 de --on (60 | dens | ambas; por defecto ambas).
# Nada vuelve sobre agua (Overture >= 25 % o humedal ESA) ni sin WSF a 165 m (las remociones de h_v4 siguen).
# Sin demoliciones: lo construido en un anio queda en los siguientes.
#
# Salida: docs/visor/datos_h/<slug>/<id>.png (R: bits 1/2/4/8 = construido 1990/2000/2010/2020), y
#         final_rules/ALTERNATIVAS.md (puntaje en las etiquetas SPOT de cada capa del visor final_rules_alt.html).
# Despues: python scripts/57g_visor_alternativas.py
import collections, importlib.util, json, os, sys, time
import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
def mod(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
fr = mod("fr", "67_final_rules.py"); M66 = mod("m66", "66_validacion_modelo.py")
DH = os.path.join(RAIZ, "docs", "visor", "datos_h"); DV = os.path.join(RAIZ, "docs", "visor", "datos_v18")
DENS = os.path.join(RAIZ, "final_rules", "cache", "dens")
ih = json.load(open(os.path.join(DH, "indice_h.json"), encoding="utf-8"))
BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8}
WSF_BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 16}   # wsf.png: 2015 = 8, 2019 = 16 (Pedro, 2026-12-22)
KN = ["", "rb", "ru", "oo", "rr", "ro", "rf", "of", "ow", "oc", "on", "od", "re", "rx", "fa", "nc", "cd", "ma"]
RX, ON = KN.index("rx"), KN.index("on")
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
DENS_ON = float(arg("--dens-on", 2000)); ON_M = float(arg("--on-m", 60)); MODO_ON = arg("--on", "ambas")
AGUA_PCT, WSF_VEN = 25, 11
png = lambda p: np.asarray(Image.open(p).convert("RGB"))
IDS = ["hr3", "hon60", "honden", "hv6"]


def adelante(V):
    prev = None
    for y in sorted(BIT):
        if prev is not None: V[y] = V[y] | prev
        prev = V[y]
    return V


def capas(slug, a):
    meta = json.load(open(os.path.join(fr.RUN, slug, "meta.json"))); W, Hh = meta["w"], meta["h"]
    v5R = png(os.path.join(DH, slug, "hv5.png"))[..., 0]
    wsfR = png(os.path.join(DH, slug, "wsf.png"))[..., 0]
    ea = png(os.path.join(DV, slug, "etiqa.png")); eb = png(os.path.join(DV, slug, "etiqb.png"))
    agua = (ea[..., 2] >= AGUA_PCT) | (eb[..., 2] == 7)
    cerca = eb[..., 0].astype(np.float32) * 10 <= ON_M
    base, r3, o60, oden = {}, {}, {}, {}
    for y, b in BIT.items():
        cls = np.fromfile(os.path.join(fr.RUN, slug, "raw", f"{y}_cls.u8"), np.uint8).reshape(Hh, W)
        den = np.fromfile(os.path.join(DENS, f"{slug}_{y}.f32"), np.float32).reshape(Hh, W)
        sinw = ndimage.uniform_filter(((wsfR & WSF_BIT[y]) > 0).astype(np.float32), WSF_VEN) == 0
        ok = ~agua & ~sinw
        base[y] = (v5R & b) > 0
        r3[y] = (cls == RX) & ok
        o60[y] = (cls == ON) & ok & cerca
        oden[y] = (cls == ON) & ok & (den >= DENS_ON)
    on6 = {"60": o60, "dens": oden, "ambas": {y: o60[y] | oden[y] for y in BIT}}[MODO_ON]
    V = {"hr3": adelante({y: base[y] | r3[y] for y in BIT}),
         "hon60": adelante({y: base[y] | o60[y] for y in BIT}),
         "honden": adelante({y: base[y] | oden[y] for y in BIT}),
         "hv6": adelante({y: base[y] | r3[y] | on6[y] for y in BIT})}
    return V, (Hh, W)


def main():
    t0 = time.time(); res = {}
    for slug, a in ih["aglos"].items():
        if not os.path.exists(os.path.join(DH, slug, "hv5.png")): print(slug, "sin hv5.png: correr 67g"); continue
        V, (Hh, W) = capas(slug, a)
        for k in IDS:
            R = np.zeros((Hh, W), np.uint8)
            for y, b in BIT.items(): R[V[k][y]] |= b
            Image.fromarray(np.dstack([R, np.zeros_like(R), np.zeros_like(R)]), "RGB").save(os.path.join(DH, slug, f"{k}.png"), optimize=True)
        res[slug] = V
        f = a["km_pix"]["1990"]["f"]
        print(f"{slug:26s} 1990 km2:", " ".join(f"{k} {V[k][1990].sum() * f:.1f}" for k in IDS), f"({time.time() - t0:.0f} s)", flush=True)

    # puntaje: las capas del visor, en los mismos puntos
    def bits(slug, nombre, canal, anio):
        p = os.path.join(DH, slug, nombre)
        if not os.path.exists(p): return None
        return (png(p)[..., canal] & BIT[anio]) > 0
    COLS = [("GISD30", None), ("H", None), ("h_v4", "hv4.png"), ("h_v5", "hv5.png"), ("h_r3", "hr3.png"), ("h_on60", "hon60.png"),
            ("h_ondens", "honden.png"), ("h_v6", "hv6.png"), ("Region model*", "hml.png")]
    T = collections.Counter(); pc = lambda x: f"{100 * x:.1f} %"
    L = ["# Alternatives of H · scored on the SPOT labels", "",
         f"Generated by `scripts/67h_alternativas.py` ({time.strftime('%Y-%m-%d %H:%M')}). Points right = built and not built both "
         f"counted (unsure left out). h_v5 = h_v4 with the census fill only in tracts >= 10,000 people/km2. h_r3 = h_v5 with rule 3 "
         f"(trim) off. h_on60 = h_v5 with rule 0's 'no building within 30 m' relaxed to {ON_M:g} m. h_ondens = h_v5 with that removal "
         f"off in tracts >= {DENS_ON:,.0f} people/km2. h_v6 = h_v5 + h_r3 + rule 0 '{MODO_ON}'. No cell comes back on water or with no "
         f"WSF within 165 m; no demolitions. *Region model: its map saw this city's labels, so its score here is flattering.", "",
         "| City · year | Points | " + " | ".join(c for c, _ in COLS) + " |", "|---|---|" + "---|" * len(COLS)]
    for slug, anio in fr.casos():
        if slug not in res: continue
        P, _ = M66.puntos(slug, anio)
        fi = np.array([p[2] for p in P]); co = np.array([p[3] for p in P]); y = np.array([p[6] == "built" for p in P])
        e = png(os.path.join(DH, slug, f"e_{anio}.png"))
        capa = {"GISD30": (e[..., 0] & 1) > 0, "H": (e[..., 1] & 1) > 0}
        for c, f in COLS[2:]: capa[c] = bits(slug, f, 0, anio)
        fila = []
        T["n"] += len(y)
        for c, _ in COLS:
            if capa[c] is None: fila.append("—"); continue
            ok = capa[c][fi, co] == y; T[c] += int(ok.sum()); T[c + "#"] += len(y); fila.append(pc(ok.mean()))
        L.append(f"| {slug} {anio} | {len(y)} | " + " | ".join(fila) + " |")
    L.append(f"| **All** | {T['n']} | " + " | ".join(f"**{pc(T[c] / T[c + '#'])}**" if T[c + '#'] else "—" for c, _ in COLS) + " |")
    open(os.path.join(RAIZ, "final_rules", "ALTERNATIVAS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L[4:]))


if __name__ == "__main__":
    main()
