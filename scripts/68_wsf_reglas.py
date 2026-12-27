# 68 · WSF Evolution como base de las reglas, en lugar de GISD30 (usuario, 2026-12-27: "que pasaria si usamos las reglas de
# 1990 y 2000 sobre la capa WSF en lugar de la base GISD30"). Exploratorio: no es cifra del proyecto.
#
# Las reglas de H (pasos 43, 53, 51) corren en el navegador sobre las clases de Angel de GISD30; rehacer esa cadena con
# WSF es largo. Esto es una prueba rapida en la grilla del visor (docs/visor/datos_h, ~30 m, la misma de las etiquetas):
# reglas parecidas a las de H, escritas aca, sobre dos bases:
#   W  = WSF Evolution del anio (wsf.png R, bits 1990 = 1, 2000 = 2)
#   U  = WSF o GISD30 (e_<anio>.png R bit 1)
# Reglas, en este orden (cada una se suma a la anterior; el nombre de la columna dice hasta donde llega):
#   +hue   cierra huecos: celda abierta que un cierre morfologico de radio --hueco (2 celdas, ~60 m) tapa      (como la regla 2)
#   +bor   borde: celda abierta con >= --share (60 %) de construido en 150 m                                 (como la regla 1)
#   +cen   relleno censal: celda abierta de un radio con >= --dens (2.000) personas/km2 de ese censo, salvo donde no hay
#          ningun edificio ni calle de Overture en 3x3 celdas (el resguardo de h_v4, motivo 5)                (como el paso 53)
#   -agua  saca agua (Overture >= 25 %) y humedal ESA                                                         (como h_v4)
#   sin demoliciones: lo construido en 1990 sigue en 2000                                                     (como el paso 51)
# Todo dentro del limite final (v21). Puntaje en las etiquetas SPOT de Jonathan (construido / no construido; las dudosas
# no cuentan), por ciudad y anio, contra GISD30, H, h_v4 y h_v7 en los mismos puntos.
# Ojo: la muestra se estratifico con GISD30 y H (paso 65), no con WSF; los puntos no son una muestra al azar del mapa, asi
# que el porcentaje compara capas en los mismos puntos, no estima el acierto del mapa entero.
#
# Salida: explorar_wsf/WSF_REGLAS.md (+ resultados.csv). Nada del visor se toca.
# Uso: python scripts/68_wsf_reglas.py [--hueco 2] [--share 0.6] [--dens 2000]
import collections, csv, importlib.util, json, os, sys, time
import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
def mod(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
fr = mod("fr", "67_final_rules.py"); M66 = mod("m66", "66_validacion_modelo.py"); M65 = mod("m65", "65_validacion.py")
DH = os.path.join(RAIZ, "docs", "visor", "datos_h"); DV = os.path.join(RAIZ, "docs", "visor", "datos_v18")
DENS = os.path.join(RAIZ, "final_rules", "cache", "dens")
SAL = os.path.join(RAIZ, "explorar_wsf"); os.makedirs(SAL, exist_ok=True)
arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
HUECO, SHARE, DENS_MIN = arg("--hueco", 2), arg("--share", 0.6), arg("--dens", 2000.0)
BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8}; WSF_BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8 | 16}
AGUA_PCT, R_SHARE_M = 25, 150
png = lambda p: np.asarray(Image.open(p).convert("RGB"))


def disco(r):
    yy, xx = np.ogrid[-r:r + 1, -r:r + 1]; return xx * xx + yy * yy <= r * r


def reglas(base, lim, dens, agua, vacio, lado_m):
    """Devuelve las capas paso a paso a partir de una base (bool)."""
    out = {"": base & lim}
    b = out[""]
    b = b | (ndimage.binary_closing(b, structure=disco(HUECO)) & lim); out["+hue"] = b
    k = disco(max(1, int(round(R_SHARE_M / lado_m)))).astype(np.float32); k /= k.sum()
    b = b | ((ndimage.convolve(b.astype(np.float32), k, mode="constant") >= SHARE) & lim); out["+bor"] = b
    b = b | ((dens >= DENS_MIN) & ~vacio & lim); out["+cen"] = b
    b = b & ~agua; out["-agua"] = b
    return out


def main():
    t0 = time.time()
    ih = json.load(open(os.path.join(DH, "indice_h.json"), encoding="utf-8"))["aglos"]
    casos = fr.casos(); por_slug = collections.defaultdict(list)
    for s, a in casos: por_slug[s].append(a)
    PASOS = ["", "+hue", "+bor", "+cen", "-agua"]
    COLS = ["GISD30", "H", "h_v4", "h_v7"] + [f"W{p}" for p in PASOS] + [f"U{p}" for p in PASOS]
    T = collections.Counter(); filas = []; km = {}
    for slug, anios in sorted(por_slug.items()):
        a = ih[slug]; _, _, (W, Hh), lim = M65.grilla(slug)
        wsfR = png(os.path.join(DH, slug, "wsf.png"))[..., 0]
        ea = png(os.path.join(DV, slug, "etiqa.png")); eb = png(os.path.join(DV, slug, "etiqb.png"))
        agua = (ea[..., 2] >= AGUA_PCT) | (eb[..., 2] == 7)
        ob = ea[..., 0].astype(np.float32); os_ = ea[..., 1].astype(np.float32)
        vacio = (ndimage.uniform_filter(ob, 3) < 2) & (ndimage.uniform_filter(os_, 3) < 2)   # sin edificio ni calle en 3x3
        hv4 = png(os.path.join(DH, slug, "hv4.png"))[..., 0]; hv7 = png(os.path.join(DH, slug, "hv7.png"))[..., 0]
        prev = {"W": None, "U": None}; capas = {}
        for y in (1990, 2000):
            if y > max(anios): break
            e = png(os.path.join(DH, slug, f"e_{y}.png"))
            g = (e[..., 0] & 1) > 0; w = (wsfR & WSF_BIT[y]) > 0
            dp = os.path.join(DENS, f"{slug}_{y}.f32")
            dens = np.fromfile(dp, np.float32).reshape(Hh, W) if os.path.exists(dp) else np.zeros((Hh, W), np.float32)
            f = a["km_pix"][str(y)]["f"]; lado = (f ** 0.5) * 1000
            C = {"GISD30": g & lim, "H": (e[..., 1] & 1) > 0, "h_v4": (hv4 & BIT[y]) > 0, "h_v7": (hv7 & BIT[y]) > 0}
            for nb, base in (("W", w), ("U", w | g)):
                R = reglas(base, lim, dens, agua, vacio, lado)
                for p, m in R.items():
                    if prev[nb] is not None: m = m | prev[nb][p]           # sin demoliciones
                    R[p] = m; C[nb + p] = m
                prev[nb] = R
            capas[y] = C
            km[(slug, y)] = {c: round(float(C[c].sum() * f), 1) for c in COLS}
        for y in anios:
            if y not in capas: continue
            P, _ = M66.puntos(slug, y)
            fi = np.array([p[2] for p in P]); co = np.array([p[3] for p in P]); yy = np.array([p[6] == "built" for p in P])
            fila = {"caso": f"{slug} {y}", "n": len(yy)}
            for c in COLS:
                v = capas[y][c][fi, co]; ok = v == yy
                fila[c] = ok.mean(); T[c] += int(ok.sum()); T[c + "#"] += len(yy)
                T[c + "fb"] += int((v & ~yy).sum()); T[c + "om"] += int((~v & yy).sum())
            T["n"] += len(yy); T["nb"] += int(yy.sum()); filas.append(fila)
        print(f"{slug}: listo ({time.time() - t0:.0f} s)", flush=True)

    pc = lambda x: f"{100 * x:.1f} %"
    NOM = {"": "base", "+hue": "+gaps", "+bor": "+edge", "+cen": "+census", "-agua": "−water"}
    L = ["# WSF Evolution as the base of the rules · scored on the SPOT labels", "",
         f"Generated by `scripts/68_wsf_reglas.py` ({time.strftime('%Y-%m-%d %H:%M')}). Exploratory, not project figures.", "",
         "**Question.** What if H-like rules start from WSF Evolution instead of GISD30? Two bases: **W** = WSF Evolution of the "
         "year; **U** = WSF or GISD30. Each column adds one rule to the previous one:", "",
         f"1. **+gaps**: an open cell that a morphological closing of radius {HUECO} cells (~{30 * HUECO} m) fills becomes built (like rule 2).",
         f"2. **+edge**: an open cell with ≥ {SHARE:.0%} built within {R_SHARE_M} m becomes built (like rule 1).",
         f"3. **+census**: open cells of tracts with ≥ {DENS_MIN:,.0f} people/km² in that census become built, except where Overture "
         "has no building and no street in 3×3 cells (h_v4's guard; like step 53).",
         "4. **−water**: water (Overture ≥ 25 %) and ESA wetland removed (like h_v4).",
         "5. No demolitions: built in 1990 stays built in 2000. All inside the final boundary (v21).", "",
         "These rules are written here, close to H's but not the same engine (no Angel city mask, no rule 0, no rule 3). GISD30, "
         "H, h_v4 and h_v7 are the published layers, on the same points.", "",
         "**Caveat.** The sample was stratified on GISD30 and H (step 65), not on WSF, so the points are not a random sample of the "
         "map: the % compares layers on the same points; it is not the map's accuracy.", "",
         "## All labelled points", "",
         f"{T['n']:,} points, {T['nb']:,} built. Right = built and not built both counted. Wrongly built = the layer says built, "
         "the label says not built. Missed = the label says built, the layer does not.", "",
         "| Layer | Right | Wrongly built | Missed |", "|---|---|---|---|"]
    for c in COLS:
        nm = c if c in ("GISD30", "H", "h_v4", "h_v7") else f"{c[0]} {NOM[c[1:]]}"
        L.append(f"| {nm} | {pc(T[c] / T[c + '#'])} ({T[c]:,}) | {T[c + 'fb']:,} | {T[c + 'om']:,} |")
    L += ["", "## By city and year (right, %)", "",
          "| City · year | Points | GISD30 | H | h_v4 | h_v7 | " + " | ".join(f"W {NOM[p]}" for p in PASOS) + " | "
          + " | ".join(f"U {NOM[p]}" for p in PASOS) + " |", "|---|---|" + "---|" * len(COLS)]
    for fi in filas:
        L.append(f"| {fi['caso']} | {fi['n']} | " + " | ".join(f"{100 * fi[c]:.1f}" for c in COLS) + " |")
    L += ["", "## Built-up km² inside the final boundary", "",
          "| City · year | GISD30 | H | h_v4 | h_v7 | W base | W −water | U base | U −water |", "|---|---|---|---|---|---|---|---|---|"]
    for (s, y), d in sorted(km.items()):
        L.append(f"| {s} {y} | {d['GISD30']} | {d['H']} | {d['h_v4']} | {d['h_v7']} | {d['W']} | {d['W-agua']} | {d['U']} | {d['U-agua']} |")
    open(os.path.join(SAL, "WSF_REGLAS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    with open(os.path.join(SAL, "resultados.csv"), "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh); wr.writerow(["caso", "n"] + COLS)
        for fi in filas: wr.writerow([fi["caso"], fi["n"]] + [round(fi[c], 4) for c in COLS])
    sys.stdout.reconfigure(encoding="utf-8"); print("\n".join(L[L.index("## All labelled points"):L.index("## By city and year (right, %)")]))
    print(f"listo ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
