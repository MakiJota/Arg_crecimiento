# 67e · h_v4 para los 31 aglomerados, como capa del visor H (final_rules_h.html)
#
# h_v4 = H menos tres remociones (usuario, 2026-12-18: "si no hay nada en WSF, que quede nada; si hay un rio, que sea rio";
# y los huecos grandes que el censo tapa en Corrientes):
#   sin_wsf : ninguna celda de WSF del anio (Evolution 1990-2010, WSF 2019 para 2020) en 11x11 celdas (330 m de lado, 165 m alrededor)
#   agua    : agua de Overture >= 25 % de la celda, o humedal de ESA WorldCover
#   censo   : relleno por radio censal denso (clase "cd" del motor) en manchas >= 20 ha (8-conexas)
#   censo_vacio : relleno censal ("cd") sin edificios ni calles de Overture (< 2 % en 3x3 celdas, ~90 m)
#                 (usuario, 2026-12-18: Corrientes tapa terreno abierto grande; en las etiquetas 90 de 116 puntos no construidos)
#   rural   : construido "rural" de Angel en H: < 25 % construido en el circulo de 1 km2 (r = 564 m)
#   verde   : parque o pasto/arbusto/bosque de ESA sin edificios ni calles de Overture, en manchas >= 1 ha
# Sin demoliciones: lo que se saca en un anio se saca tambien en los anteriores (lo construido en t sigue en t+1).
# Es por celda sobre la capa final de H: no se vuelve a correr el motor de reglas.
#
# Salida: docs/visor/datos_h/<slug>/hv4.png
#   R: bits 1/2/4/8 = h_v4 construido en 1990/2000/2010/2020
#   G: mismos bits = celdas de H que h_v4 saca
# y `hv4` en indice_h.json: {"km2": {anio: [H, h_v4, sin_wsf, agua, censo]}} (km2 sacados por cada motivo, sin solapar,
# en ese orden de prioridad; la propagacion hacia atras va a "arrastre").
# Ademas puntua contra las etiquetas SPOT: final_rules/HV4.md.
# Despues: python scripts/57c_visor_h_html.py
import importlib.util, json, os, sys, time
import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
def mod(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
fr = mod("fr", "67_final_rules.py"); M66 = mod("m66", "66_validacion_modelo.py")
DH = os.path.join(RAIZ, "docs", "visor", "datos_h"); DV = os.path.join(RAIZ, "docs", "visor", "datos_v18")
IHf = os.path.join(DH, "indice_h.json")
ih = json.load(open(IHf, encoding="utf-8"))
BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8}       # bits de los anios en hv4.png / e_*.png
# bits de wsf.png (pasos 57e y 57f): 1990 = 1, 2000 = 2, 2010 = 4, 2015 = 8, 2019 = 16. Para 2020 va WSF 2019.
# (Pedro, 2026-12-22: antes se usaba BIT y 2020 comparaba contra WSF 2015, y se sacaba lo construido 2015-2020.)
WSF_BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8 | 16}   # 2020: WSF 2015 o WSF 2019 (MENSAJES, Pedro, 2026-12-21)
# Resguardo de Overture en 2020 (Pedro, 2026-12-21, Rpipe/revision_pedro/2026-12-21/metodo/fix.py): las quitas por WSF
# ("sin WSF a 165 m" aca y "abierto >= 10 ha" en 67k) no sacan una celda con edificio de Overture (en la celda o a <= 10 m)
# cuando al menos la mitad de su ventana de 9x9 celdas tambien tiene edificio. Repone tejido urbano que WSF no ve.
RESG_VEN, RESG_FRAC, RESG_ANIOS = 9, 0.5, (2020,)


def resguardo(ea, eb):
    nod = (eb.sum(-1) == 0) & (ea.sum(-1) == 0)                       # sin datos de etiquetas
    edif = ((ea[..., 0] > 0) | (eb[..., 0] <= 1)) & ~nod                # edificio en la celda o a <= 10 m
    return edif & (ndimage.uniform_filter(edif.astype(np.float32), RESG_VEN) >= RESG_FRAC)
KN = ["", "rb", "ru", "oo", "rr", "ro", "rf", "of", "ow", "oc", "on", "od", "re", "rx", "fa", "nc", "cd", "ma"]
CD = KN.index("cd")
AGUA_PCT, WSF_VEN = 25, 11
VACIO_PCT, VACIO_VEN = 2, 3          # censo_vacio
RURAL_DENS, RURAL_R_M = 0.25, 564    # rural (Angel)
VERDE_HA = 1.0                       # verde
NOMBRES = {1: "no WSF within 165 m", 2: "water / wetland", 3: "census fill >= 20 ha", 5: "census fill with no Overture building or street",
           6: "Angel rural built-up (< 25 % within 1 km2)", 7: "park or green, no building or street, >= 1 ha", 4: "carried back from a later year"}
ORDEN = (1, 2, 3, 5, 6, 7, 4)
# corte del relleno censal: apagado por defecto (2026-12-18: en las etiquetas acierta 199 de 406 puntos, una moneda);
# --censo-ha 20 lo prende
CENSO_HA = float(sys.argv[sys.argv.index("--censo-ha") + 1]) if "--censo-ha" in sys.argv else 0
png = lambda p: np.asarray(Image.open(p).convert("RGB"))
OCHO = np.ones((3, 3), bool)


def capas_v4(slug, a):
    meta = json.load(open(os.path.join(fr.RUN, slug, "meta.json")))
    W, Hh = meta["w"], meta["h"]
    wsfR = png(os.path.join(DH, slug, "wsf.png"))[..., 0]
    ea = png(os.path.join(DV, slug, "etiqa.png")); eb = png(os.path.join(DV, slug, "etiqb.png"))
    agua = (ea[..., 2] >= AGUA_PCT) | (eb[..., 2] == 7)
    ob = ea[..., 0].astype(np.float32); os_ = ea[..., 1].astype(np.float32)
    vacio = (ndimage.uniform_filter(ob, VACIO_VEN) < VACIO_PCT) & (ndimage.uniform_filter(os_, VACIO_VEN) < VACIO_PCT)
    resg = resguardo(ea, eb)
    verde0 = (((eb[..., 1] & 4) > 0) | np.isin(eb[..., 2], [3, 4, 5])) & (ea[..., 0] == 0) & (ea[..., 1] == 0)
    H, motivo = {}, {}
    for y, b in BIT.items():
        e = png(os.path.join(DH, slug, f"e_{y}.png"))
        if e.shape[:2] != (Hh, W): raise SystemExit(f"{slug} {y}: grilla {e.shape[:2]} != corrida {(Hh, W)}")
        h = (e[..., 1] & 1) > 0; H[y] = h
        sinw = ndimage.uniform_filter(((wsfR & WSF_BIT[y]) > 0).astype(np.float32), WSF_VEN) == 0
        cls = np.fromfile(os.path.join(fr.RUN, slug, "raw", f"{y}_cls.u8"), np.uint8).reshape(Hh, W)
        lab, n = ndimage.label(cls == CD, OCHO)
        grande = np.zeros(Hh * W, bool)
        if n and CENSO_HA > 0:
            celdas_min = CENSO_HA / 100.0 / a["km_pix"][str(y)]["f"]       # 20 ha en celdas de este anio
            tam = np.bincount(lab.ravel()); g = tam >= celdas_min; g[0] = False
            grande = g[lab]
        else: grande = grande.reshape(Hh, W)
        f = a["km_pix"][str(y)]["f"]; lado = (f ** 0.5) * 1000
        r = int(round(RURAL_R_M / lado)); yy, xx = np.ogrid[-r:r + 1, -r:r + 1]; k = (xx * xx + yy * yy <= r * r).astype(np.float32)
        rural = h & (ndimage.convolve(h.astype(np.float32), k / k.sum(), mode="constant") < RURAL_DENS)
        lv, nv = ndimage.label(h & verde0); tv = np.bincount(lv.ravel()); tv[0] = 0
        verde = (tv >= VERDE_HA / 100.0 / f)[lv] & (lv > 0)
        m = np.zeros((Hh, W), np.uint8)    # 0 queda, 1 sin_wsf, 2 agua, 3 censo, 4 arrastre, 5 censo_vacio, 6 rural, 7 verde
        m[verde] = 7; m[rural] = 6; m[h & (cls == CD) & vacio] = 5
        m[h & grande] = 3; m[h & agua] = 2; m[h & sinw] = 1
        if y in RESG_ANIOS: m[h & sinw & resg] = 0                     # resguardo de Overture: queda
        motivo[y] = m
    V = {}; ys = sorted(BIT); siguiente = None
    for y in reversed(ys):                                     # sin demoliciones: lo sacado en t sale tambien antes
        v = H[y] & (motivo[y] == 0)
        if siguiente is not None:
            arr = v & ~siguiente; motivo[y][arr] = 4; v &= siguiente
        V[y] = v; siguiente = v
    return H, V, motivo, (Hh, W), resg


def main():
    t0 = time.time()
    resumen = {}
    for slug, a in ih["aglos"].items():
        H, V, motivo, (Hh, W), _ = capas_v4(slug, a)
        R = np.zeros((Hh, W), np.uint8); G = np.zeros((Hh, W), np.uint8); km = {}
        for y, b in BIT.items():
            R[V[y]] |= b; G[H[y] & ~V[y]] |= b
            f = a["km_pix"][str(y)]["f"]; m = motivo[y]
            km[y] = [round(float(H[y].sum()) * f, 2), round(float(V[y].sum()) * f, 2)] + \
                    [round(float(((m == k) & H[y]).sum()) * f, 2) for k in ORDEN]
        Image.fromarray(np.dstack([R, G, np.zeros_like(R)]), "RGB").save(os.path.join(DH, slug, "hv4.png"), optimize=True)
        a["hv4"] = {"km2": km}; resumen[slug] = (km, V, motivo)
        print(f"{slug:26s}", " ".join(f"{y}: H {v[0]:7.1f} v4 {v[1]:7.1f}" for y, v in km.items()), f"({time.time() - t0:.0f} s)", flush=True)
    json.dump(ih, open(IHf, "w", encoding="utf-8"), ensure_ascii=False)
    print("indice_h.json: hv4 en", len(ih["aglos"]), "aglomerados")

    # puntaje contra las etiquetas SPOT
    L = ["# h_v4 · H minus no-WSF, water and big census fills", "",
         f"Generated by `scripts/67e_hv4_visor.py` ({time.strftime('%Y-%m-%d %H:%M')}). h_v4 removes from H the cells with "
         f"(1) no WSF Evolution cell of that year within {WSF_VEN}x{WSF_VEN} cells (330 m square), (2) Overture water >= {AGUA_PCT} % "
         f"of the cell or ESA WorldCover wetland, (4) census-density fill with < {VACIO_PCT} % Overture buildings and streets in {VACIO_VEN}x{VACIO_VEN} cells, "
         f"(5) Angel's rural built-up (< {RURAL_DENS:.0%} built within 1 km2), (6) Overture park or ESA grass/shrub/forest with no Overture building or street, in patches >= {VERDE_HA:g} ha" + (f", (3) census-density fill in patches >= {CENSO_HA:g} ha" if CENSO_HA else " (census-fill cut off)") + ". What is removed in a year is "
         "also removed in every earlier year (no demolitions). Scored on your SPOT labels (unsure left out).", "",
         "| City · year | Points | H right | h_v4 right | Points h_v4 changes | of those really not built | H area-w. | h_v4 area-w. |",
         "|---|---|---|---|---|---|---|---|"]
    tot = {"n": 0, "h": 0, "v": 0, "c": 0, "cn": 0, "por": {k: [0, 0] for k in ORDEN}}
    import collections
    for slug, anio in fr.casos():
        if slug not in resumen: continue
        km, V, motivo = resumen[slug]
        P, est = M66.puntos(slug, anio)
        n_h = collections.Counter(p[1] for p in P)
        y = np.array([1 if p[6] == "built" else 0 for p in P]); w = np.array([est.get(p[1], 0) / n_h[p[1]] for p in P])
        f_ = np.array([p[2] for p in P]); c_ = np.array([p[3] for p in P])
        e = png(os.path.join(DH, slug, f"e_{anio}.png"))
        h = ((e[..., 1] & 1) > 0)[f_, c_].astype(int); v = V[anio][f_, c_].astype(int); mo = motivo[anio][f_, c_]
        ch = h != v
        for k in ORDEN:
            s = ch & (mo == k); tot["por"][k][0] += int(s.sum()); tot["por"][k][1] += int((y[s] == 0).sum())
        tot["n"] += len(y); tot["h"] += int((h == y).sum()); tot["v"] += int((v == y).sum()); tot["c"] += int(ch.sum()); tot["cn"] += int((y[ch] == 0).sum())
        pc = lambda x: f"{100 * x:.1f} %"
        L.append(f"| {slug} {anio} | {len(y)} | {pc((h == y).mean())} | {pc((v == y).mean())} | {int(ch.sum())} | {int((y[ch] == 0).sum())} "
                 f"| {pc((w * (h == y)).sum() / w.sum())} | {pc((w * (v == y)).sum() / w.sum())} |")
    L.append(f"| **All** | {tot['n']} | {100 * tot['h'] / tot['n']:.1f} % | {100 * tot['v'] / tot['n']:.1f} % | {tot['c']} | {tot['cn']} | | |")
    nom = NOMBRES
    L += ["", "## By reason (labelled points H calls built and h_v4 removes)", "", "| Reason | Points removed | of those really not built |", "|---|---|---|"]
    for k in ORDEN:
        if k == 3 and not CENSO_HA: continue
        n_, nb = tot["por"][k]; L.append(f"| {nom[k]} | {n_} | {nb}{f' ({100 * nb / n_:.0f} %)' if n_ else ''} |")
    L += ["", "## km² by agglomeration (2020 and 1990)", "", "| Agglomeration | H 1990 | h_v4 1990 | H 2020 | h_v4 2020 | 2020 removed: no WSF | water | census, no Overture | rural | green |", "|---|---|---|---|---|---|---|---|---|"]
    for slug, (km, V, motivo) in resumen.items():
        a, b = km[1990], km[2020]
        L.append(f"| {slug} | {a[0]:.1f} | {a[1]:.1f} | {b[0]:.1f} | {b[1]:.1f} | {b[2]:.1f} | {b[3]:.1f} | {b[5]:.1f} | {b[6]:.1f} | {b[7]:.1f} |")
    open(os.path.join(RAIZ, "final_rules", "HV4.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L[:30]))


if __name__ == "__main__":
    main()
