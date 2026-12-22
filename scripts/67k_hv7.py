# 67k · h_v7 = h_v4 + abrir el terreno abierto grande sin WSF (usuario, 2026-12-21)
#
# Pedido: "si el terreno abierto capturado es de 10 ha o mas, hay que dejarlo abierto: lo que el borde convirtio en construido
# vuelve a no construido, tomando como guia lo que WSF no tiene construido". (El usuario lo llamo "version 5"; h_v5 y h_v6
# ya son las pruebas de densidad y de regla 3 / 60 m del paso 67g/67h, por eso este es h_v7.)
#
# Regla nueva, encima de h_v4 (paso 67e), por anio:
#   abierto : celdas que GISD30 original NO tiene construidas ese anio, en manchas 4-conexas >= ABIERTO_HA (10 ha)
#   sin WSF : ninguna celda de WSF (Evolution 1990-2010; 2015 o 2019 para 2020) en 3x3 celdas (~45 m alrededor)
#   en 2020 no saca las celdas del resguardo de Overture (67e, Pedro 2026-12-21)
#   saca    : celdas que h_v4 tiene construidas, dentro de "abierto" y "sin WSF"
# Las celdas que GISD30 ya tenia construidas no se tocan (la regla solo deshace lo que agregaron las reglas).
# Sin demoliciones: lo que se saca en t se saca tambien antes (motivo 4, arrastre).
# Prueba en las etiquetas SPOT (2026-12-21, 7,343 puntos, sin arrastre): 10 ha, toda mancha abierta, WSF 3x3 -> saca 231
# puntos, 154 no construidos (67 %), +77 neto (80.9 -> 82.0 %); solo manchas encerradas: +17; WSF en la celda sola: -23.
#
# Salida:
#   docs/visor/datos_h/<slug>/hv7.png  R: bits 1/2/4/8 = h_v7 construido; G: mismos bits = celdas de H que h_v7 saca
#   docs/visor/datos_h/<slug>/e7_<anio>.png  como e4_ (paso 67j) con la clase 25 "xo" para la regla nueva
#   indice_h.json: hv7 = {"km2": {anio: [H, h_v7, sin_wsf, agua, censo_ha, censo_vacio, rural, verde, abierto, arrastre]}}
#   final_rules/HV7.md: puntaje contra las etiquetas (GISD30, H, h_v4, h_v7) y por motivo
# Despues: python scripts/57h_visor_hv4.py --version v7
import collections, importlib.util, json, os, time
import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
def mod(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
E = mod("e67", "67e_hv4_visor.py"); fr = E.fr; M66 = E.M66
BIT, png, DH = E.BIT, E.png, E.DH
ABIERTO_HA, WSF_VEN7 = 10.0, 3
CUATRO = ndimage.generate_binary_structure(2, 1)
ORDEN7 = (1, 2, 3, 5, 6, 7, 8, 4)
NOMBRES = dict(E.NOMBRES); NOMBRES[8] = f"open land >= {ABIERTO_HA:g} ha in GISD30, no WSF within ~45 m"
CLASE = {1: 18, 2: 19, 5: 20, 6: 21, 7: 22, 4: 23, 3: 24, 8: 25}     # motivo -> clase del visor (25 = xo)


def capas_v7(slug, a):
    H, V4, motivo, (Hh, W), resg = E.capas_v4(slug, a)
    wsfR = png(os.path.join(DH, slug, "wsf.png"))[..., 0]
    V = {}; ys = sorted(BIT)
    for y in ys:
        g = (png(os.path.join(DH, slug, f"e_{y}.png"))[..., 0] & 1) > 0
        lab, _ = ndimage.label(~g, CUATRO); tam = np.bincount(lab.ravel()); tam[0] = 0
        abierto = (tam >= ABIERTO_HA / 100.0 / a["km_pix"][str(y)]["f"])[lab] & (lab > 0)
        cerca = ndimage.maximum_filter((wsfR & E.WSF_BIT[y]) > 0, WSF_VEN7)
        X = V4[y] & abierto & ~cerca
        if y in E.RESG_ANIOS: X &= ~resg                 # resguardo de Overture en 2020 (ver 67e)
        motivo[y][X] = 8; V[y] = V4[y] & ~X
    sig = None
    for y in reversed(ys):                       # sin demoliciones
        v = V[y]
        if sig is not None:
            arr = v & ~sig; motivo[y][arr] = 4; v = v & sig
        V[y] = v; sig = v
    return H, V4, V, motivo, (Hh, W)


def main():
    t0 = time.time(); res = {}
    for slug, a in E.ih["aglos"].items():
        H, V4, V, motivo, (Hh, W) = capas_v7(slug, a)
        R = np.zeros((Hh, W), np.uint8); G = np.zeros((Hh, W), np.uint8); km = {}
        for y, b in BIT.items():
            R[V[y]] |= b; G[H[y] & ~V[y]] |= b
            f = a["km_pix"][str(y)]["f"]; m = motivo[y]
            km[y] = [round(float(H[y].sum()) * f, 2), round(float(V[y].sum()) * f, 2)] + \
                    [round(float(((m == k) & H[y] & ~V[y]).sum()) * f, 2) for k in ORDEN7]
            e = np.array(Image.open(os.path.join(DH, slug, f"e_{y}.png")).convert("RGB"))
            if (~((e[..., 1] & 1) > 0) & H[y]).any(): raise SystemExit(f"{slug} {y}: H no coincide con G de e_")
            sale = H[y] & ~V[y]
            if (sale & (m == 0)).any(): raise SystemExit(f"{slug} {y}: celdas sacadas sin motivo")
            e[..., 1][sale] &= 0xFE
            for k, c in CLASE.items(): e[..., 2][sale & (m == k)] = c
            Image.fromarray(e, "RGB").save(os.path.join(DH, slug, f"e7_{y}.png"), optimize=True)
        Image.fromarray(np.dstack([R, G, np.zeros_like(R)]), "RGB").save(os.path.join(DH, slug, "hv7.png"), optimize=True)
        a["hv7"] = {"km2": km}; res[slug] = (km, V4, V, motivo)
        print(f"{slug:26s}", " ".join(f"{y}: H {v[0]:7.1f} v7 {v[1]:7.1f}" for y, v in km.items()), f"({time.time() - t0:.0f} s)", flush=True)
    json.dump(E.ih, open(E.IHf, "w", encoding="utf-8"), ensure_ascii=False)

    pc = lambda x: f"{100 * x:.1f} %"
    L = ["# h_v7 · h_v4 plus: big open land with no WSF goes back to open", "",
         f"Generated by `scripts/67k_hv7.py` ({time.strftime('%Y-%m-%d %H:%M')}). h_v7 = h_v4 (step 67e) minus the cells it calls built "
         f"that GISD30 has as open land in a patch of {ABIERTO_HA:g} ha or more (4-connected) and that have no WSF cell within 3x3 cells (~45 m). "
         "Cells GISD30 already had as built are never removed. What is removed in a year is also removed in every earlier year (no demolitions). "
         "Scored on the SPOT labels (unsure left out); “right” counts built and not built.", "",
         "| City · year | Points | GISD30 | H | h_v4 | h_v7 | Points h_v7 changes vs h_v4 | of those really not built |", "|---|---|---|---|---|---|---|---|"]
    T = collections.Counter(); por = {k: [0, 0] for k in ORDEN7}
    for slug, anio in fr.casos():
        if slug not in res: continue
        km, V4, V, motivo = res[slug]
        P, est = M66.puntos(slug, anio)
        y = np.array([1 if p[6] == "built" else 0 for p in P]); f_ = np.array([p[2] for p in P]); c_ = np.array([p[3] for p in P])
        e = png(os.path.join(DH, slug, f"e_{anio}.png"))
        g = ((e[..., 0] & 1) > 0)[f_, c_].astype(int); h = ((e[..., 1] & 1) > 0)[f_, c_].astype(int)
        v4 = V4[anio][f_, c_].astype(int); v7 = V[anio][f_, c_].astype(int); mo = motivo[anio][f_, c_]
        ch = v4 != v7
        for k in ORDEN7:
            s = (h == 1) & (v7 == 0) & (mo == k); por[k][0] += int(s.sum()); por[k][1] += int((y[s] == 0).sum())
        for k, v in (("n", len(y)), ("g", (g == y).sum()), ("h", (h == y).sum()), ("v4", (v4 == y).sum()), ("v7", (v7 == y).sum()),
                     ("c", ch.sum()), ("cn", (y[ch] == 0).sum())): T[k] += int(v)
        L.append(f"| {slug} {anio} | {len(y)} | {pc((g == y).mean())} | {pc((h == y).mean())} | {pc((v4 == y).mean())} | {pc((v7 == y).mean())} "
                 f"| {int(ch.sum())} | {int((y[ch] == 0).sum())} |")
    n = T["n"]
    L.append(f"| **All** | {n} | {pc(T['g'] / n)} | {pc(T['h'] / n)} | {pc(T['v4'] / n)} | {pc(T['v7'] / n)} | {T['c']} | {T['cn']} |")
    L += ["", "## By reason (labelled points H calls built and h_v7 removes)", "", "| Reason | Points removed | of those really not built |", "|---|---|---|"]
    for k in ORDEN7:
        if k == 3 and not E.CENSO_HA: continue
        a_, b_ = por[k]; L.append(f"| {NOMBRES[k]} | {a_} | {b_}{f' ({100 * b_ / a_:.0f} %)' if a_ else ''} |")
    L += ["", "## km² by agglomeration", "", "| Agglomeration | H 1990 | h_v4 1990 | h_v7 1990 | H 2020 | h_v4 2020 | h_v7 2020 | 2020 removed: open land |", "|---|---|---|---|---|---|---|---|"]
    for slug, (km, V4, V, motivo) in res.items():
        a4 = E.ih["aglos"][slug]["hv4"]["km2"]
        L.append(f"| {slug} | {km[1990][0]:.1f} | {a4[1990][1] if 1990 in a4 else a4['1990'][1]:.1f} | {km[1990][1]:.1f} | {km[2020][0]:.1f} "
                 f"| {a4[2020][1] if 2020 in a4 else a4['2020'][1]:.1f} | {km[2020][1]:.1f} | {km[2020][8]:.1f} |")
    open(os.path.join(RAIZ, "final_rules", "HV7.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L[:22]))


if __name__ == "__main__":
    main()
