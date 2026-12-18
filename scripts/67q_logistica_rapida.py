# 67q_logistica_rapida.py
# Prueba rapida, solo regresion logistica: ¿mejora sobre H? ¿ayudan los poligonos de entrenamiento?
# Para iterar mientras se etiqueta. La comparacion completa de 8 modelos y las capas del visor siguen en el paso 67.
#
# Misma logistica, mismas variables y misma prueba que el paso 67 (dejar una ciudad afuera; cada ciudad se predice
# con un modelo entrenado SOLO con las otras), con y sin las celdas de poligonos (hasta 50 al azar por poligono,
# construidas y no construidas igualadas por ciudad y anio; nunca se evaluan).
#
# Cache: las variables de cada punto y de cada celda de poligono se guardan en final_rules/cache/<slug>_<anio>.pkl;
# solo se cargan las capas de una ciudad cuando aparecen puntos o poligonos nuevos. Las etiquetas se leen siempre
# de nuevo de la base.
#
# Salida: final_rules/RAPIDO.md y la tabla en pantalla.
# --mapas: ademas rehace la capa ML del visor (final_rules/h_v3_ml/<slug>_<anio>.png y, con el paso 67d,
#   docs/visor/datos_h/<slug>/hml.png): h_v3 y, en las celdas inciertas, decide esta logistica entrenada con los puntos de
#   las OTRAS ciudades mas todos los poligonos. Unos minutos.
# --umbral p: probabilidad desde la que se llama construido (0.5 por defecto). Subirla castiga mas decir "construido"
#   donde no lo es (menos falsos construidos, menos construido captado). El informe trae la tabla de compromiso 0.5-0.8.
# Uso: python scripts/67q_logistica_rapida.py [--mapas] [--umbral 0.6]
import importlib.util, json, os, pickle, sqlite3, time
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
OUT = os.path.join(RAIZ, "final_rules"); CACHE = os.path.join(OUT, "cache")


def cargar(nombre, archivo):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, archivo))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


FR = cargar("fr", "67_final_rules.py")
M66, M65 = FR.M66, FR.M65
EXCL = ("corregido", "esa_cobertura")


def poligonos_activos(slug, anio):
    ruta = os.path.join(RAIZ, "outputs", "spot_validacion", slug, "validacion.sqlite")
    con = sqlite3.connect(ruta)
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='poligonos'").fetchone():
        con.close(); return set()
    s = {r[0] for r in con.execute("SELECT id FROM poligonos WHERE anio=? AND borrado=0", (anio,))}
    con.close(); return s


def caso(slug, anio, t0):
    """Variables de los puntos etiquetados y filas de poligonos, desde la cache si estan todos."""
    os.makedirs(CACHE, exist_ok=True)
    ruta = os.path.join(CACHE, f"{slug}_{anio}.pkl")
    K = pickle.load(open(ruta, "rb")) if os.path.exists(ruta) else {"pts": {}, "pols": {}}
    if K.get("frac") != FR.POL_FRAC:          # cambio la parte de cada poligono: rehacer sus celdas
        K["pols"] = {}; K["frac"] = FR.POL_FRAC
    P, est = M66.puntos(slug, anio)
    activos = poligonos_activos(slug, anio)
    faltan_p = [p for p in P if p[0] not in K["pts"]]
    faltan_g = activos - set(K["pols"])
    if faltan_p or faltan_g:
        C = M66.capas(slug, anio)
        for pid, e, f, c, lon, lat, lab in faltan_p:
            K["pts"][pid] = {k: float(v[f, c]) for k, v in C.items()}
        if faltan_g:
            # celdas tomadas de cada poligono activo, sin igualar clases (se igualan en cada corrida)
            K["vars"] = sorted(C)
            K["pols"] = celdas_sin_igualar(slug, anio, C, K["vars"])
            for g in activos: K["pols"].setdefault(g, (0, np.zeros((0, len(K["vars"])), np.float32)))
        del C
        pickle.dump(K, open(ruta, "wb"))
        print(f"  {slug} {anio}: capas cargadas ({len(faltan_p)} puntos, {len(faltan_g)} poligonos nuevos) ({time.time() - t0:.0f} s)")
    n_h = {}
    for p in P: n_h[p[1]] = n_h.get(p[1], 0) + 1
    pts = [dict(K["pts"][pid], slug=slug, anio=anio, estrato=e, y=1 if lab == "built" else 0, peso=est.get(e, 0) / n_h[e],
                lejos_pol=lejos(slug, anio, lon, lat))
           for pid, e, f, c, lon, lat, lab in P]
    # igualar construidas y no construidas en esta ciudad y anio; devuelve (y, X con columnas K["vars"])
    yy = {1: [], 0: []}
    for g in activos:
        if g in K["pols"] and len(K["pols"][g][1]): yy[K["pols"][g][0]].append(K["pols"][g][1])
    B = np.vstack(yy[1]) if yy[1] else np.zeros((0, len(K.get("vars", []))), np.float32)
    NB = np.vstack(yy[0]) if yy[0] else np.zeros((0, len(K.get("vars", []))), np.float32)
    n = min(len(B), len(NB)); rng = np.random.default_rng(7)
    B = B[rng.permutation(len(B))[:n]]; NB = NB[rng.permutation(len(NB))[:n]]
    pols = (np.concatenate([np.ones(n, int), np.zeros(n, int)]), np.vstack([B, NB]), K.get("vars", []), slug, anio)
    return pts, pols


_POLS = {}


def lejos(slug, anio, lon, lat, dist_m=500):
    """1 si el punto esta a mas de dist_m de todo poligono activo de su ciudad y anio (para la prueba con poligonos propios)."""
    from shapely import wkt as W
    from shapely.geometry import Point
    if (slug, anio) not in _POLS:
        ruta = os.path.join(RAIZ, "outputs", "spot_validacion", slug, "validacion.sqlite")
        con = sqlite3.connect(ruta)
        hay = con.execute("SELECT 1 FROM sqlite_master WHERE name='poligonos'").fetchone()
        _POLS[(slug, anio)] = [W.loads(r[0]) for r in con.execute("SELECT wkt FROM poligonos WHERE anio=? AND borrado=0", (anio,))] if hay else []
        con.close()
    k = 111320 * np.cos(np.radians(lat))       # grados -> m (aprox., suficiente a 500 m)
    p = Point(lon, lat)
    return int(all(g.distance(p) * k > dist_m for g in _POLS[(slug, anio)]))


def celdas_sin_igualar(slug, anio, C, cols):
    """Celdas de cada poligono activo (POL_FRAC al azar, misma semilla que el paso 67), sin igualar clases.
    Devuelve {id: (y, matriz celdas x cols)}."""
    ruta = os.path.join(RAIZ, "outputs", "spot_validacion", slug, "validacion.sqlite")
    con = sqlite3.connect(ruta)
    pols = con.execute("SELECT id, etiqueta, wkt FROM poligonos WHERE anio=? AND borrado=0", (anio,)).fetchall(); con.close()
    GR = M65.grilla(slug)
    out = {}
    for pid, et, wkt in pols:
        ff, cc = np.nonzero(M65.celdas_poligono(slug, wkt, GR))
        k = np.random.default_rng(1000 + pid).permutation(len(ff))[:max(1, int(round(FR.POL_FRAC * len(ff))))]
        ff, cc = ff[k], cc[k]
        out[pid] = (1 if et == "built" else 0, np.column_stack([np.asarray(C[c], np.float32)[ff, cc] for c in cols]))
    return out

def con_poligonos(mk, Xa, ya, XPa, yPa):
    """Logistica con puntos y celdas de poligonos; los poligonos pesan en total lo mismo que los puntos
    (usuario, 2026-12-18: con 70 % de cada poligono las celdas eran ~50 veces los puntos y los tapaban)."""
    m = mk()
    if not len(yPa):
        m.fit(Xa, ya); return m
    w = np.concatenate([np.ones(len(ya)), np.full(len(yPa), len(ya) / len(yPa))])
    m.fit(np.vstack([Xa, XPa]), np.concatenate([ya, yPa]), logisticregression__sample_weight=w)
    return m


def mapas(CASOS, X, y, ciudad, XP, yP, VARS, mk, t0, umbral=0.5, modelo_de=None):
    """Capa h_v3_ml por ciudad y anio etiquetados (misma definicion que el paso 67)."""
    from PIL import Image
    from scipy import ndimage
    os.makedirs(os.path.join(OUT, "h_v3_ml"), exist_ok=True)
    modelos = {}; ULT = {}
    for slug, anio in CASOS:
        if modelo_de is not None:
            modelos[slug] = modelo_de(slug)
        elif slug not in modelos:
            te = ciudad == slug
            modelos[slug] = con_poligonos(mk, X[~te], y[~te], XP, yP)
        m = modelos[slug]
        try:
            C = M66.capas(slug, anio)
        except FileNotFoundError as e:          # p. ej. Ushuaia 1990 no tiene Landsat
            print(f"  mapa {slug} {anio}: SALTEADO, falta {os.path.basename(e.filename)}"); continue
        a, _, (W, Hh), lim = M65.grilla(slug)
        V = FR.versiones(slug, anio, C, lim)
        G, H = V["gisd30"], V["h"]
        f_km2 = a["km_pix"][str(anio)]["f"]
        cerca = ndimage.distance_transform_edt(~H) * np.sqrt(f_km2) * 1000 <= 1000
        inc = lim & ((G != H) | (~G & ~H & cerca))
        idx = np.flatnonzero(inc.ravel())
        out = V["h_v3"].ravel().copy()
        for i0 in range(0, len(idx), 500_000):
            ii = idx[i0:i0 + 500_000]
            out[ii] = m.predict_proba(np.column_stack([np.asarray(C[k], np.float32).ravel()[ii] for k in VARS]))[:, 1] >= umbral
        out = out.reshape(Hh, W) & lim
        # mismas remociones que h_v4 (67e): sin WSF a 165 m, agua de Overture >= 25 % o humedal ESA
        if modelo_de is not None:
            out &= H                              # modelo por region: solo saca celdas de H, nunca agrega (usuario, 2026-12-18)
            prev = ULT.get(slug)
            if prev is not None and prev[0] < anio:   # sin demoliciones: lo sacado en este anio sale tambien en el anterior
                p_anio, p_out = prev
                if p_out.shape == out.shape and (p_out & ~out).any():
                    p_out = p_out & out
                    fp = os.path.join(OUT, "h_v3_ml", f"{slug}_{p_anio}.png")
                    q = np.asarray(Image.open(fp).convert("RGB")).copy(); q[..., 1] = p_out.astype(np.uint8)
                    Image.fromarray(q, "RGB").save(fp, optimize=True)
        out &= ~((np.asarray(C["wsf_vec330"]) == 0) | (np.asarray(C["ov_agua"]) >= 25) | (np.asarray(C["esa_cobertura"]) == 7))
        ULT[slug] = (anio, out)
        r = G.astype(np.uint8)
        Image.fromarray(np.dstack([r, out.astype(np.uint8), np.zeros_like(r)]), "RGB").save(
            os.path.join(OUT, "h_v3_ml", f"{slug}_{anio}.png"), optimize=True)
        print(f"  mapa {slug} {anio}: H {H.sum() * f_km2:.1f} km2 -> ML {out.sum() * f_km2:.1f} km2 ({time.time() - t0:.0f} s)")
        del C, V
    import subprocess, sys
    subprocess.run([sys.executable, os.path.join(AQUI, "67d_ml_visor.py")], check=True)


def main():
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--mapas", action="store_true"); ap.add_argument("--umbral", type=float, default=0.5)
    ap.add_argument("--solo", default="", help="con --region: solo estos aglomerados (coma)")
    ap.add_argument("--region", action="store_true", help="modelo por region (seca / humeda), test y mapas de los 31 aglomerados en 1990 y 2000")
    A = ap.parse_args()
    t0 = time.time()
    import pandas as pd
    CASOS = FR.casos()
    pts, pols = [], []
    for slug, anio in CASOS:
        a, b = caso(slug, anio, t0); pts += a; pols.append(b)
    D = pd.DataFrame(pts)
    VARS = [k for k in D.columns if k not in ("slug", "anio", "estrato", "y", "peso", "lejos_pol") + EXCL]
    X = D[VARS].values.astype(np.float32); y = D["y"].values; w = D["peso"].values; ciudad = D["slug"].values
    h = (D["corregido"].values > 0).astype(int)
    # h_v4 (paso 67e) en cada punto, mismo orden que caso(): H sin WSF a 165 m y sin agua / humedal
    from PIL import Image
    hv4 = []
    for slug, anio in CASOS:
        P_, _ = M66.puntos(slug, anio)
        ruta = os.path.join(RAIZ, "docs", "visor", "datos_h", slug, "hv4.png")
        if os.path.exists(ruta):
            Rr = np.asarray(Image.open(ruta).convert("RGB"))[..., 0] & {1990: 1, 2000: 2, 2010: 4, 2020: 8}[anio]
            hv4 += [int(Rr[f_, c_] > 0) for _, _, f_, c_, _, _, _ in P_]
        else:
            hv4 += [int(x) for x in h[len(hv4):len(hv4) + len(P_)]]
    hv4 = np.array(hv4)
    XPs, yPs, cP, aP = [], [], [], []
    for yy, M, cols, s_, a_ in pols:
        if not len(yy): continue
        ix = [cols.index(v) for v in VARS]
        XPs.append(M[:, ix]); yPs.append(yy); cP += [s_] * len(yy); aP += [a_] * len(yy)
    XP = np.vstack(XPs) if XPs else np.zeros((0, len(VARS)), np.float32)
    yP = np.concatenate(yPs) if yPs else np.zeros(0, int); ciudadP = np.array(cP); anioP = np.array(aP)
    mk = FR.modelos()["logistica"]
    psin = np.zeros(len(y)); pcon = np.zeros(len(y)); pprop = np.zeros(len(y))
    for s in sorted(set(ciudad)):
        te = ciudad == s
        m = mk(); m.fit(X[~te], y[~te]); psin[te] = m.predict_proba(X[te])[:, 1]
        sp = ciudadP != s
        m = con_poligonos(mk, X[~te], y[~te], XP[sp], yP[sp]); pcon[te] = m.predict_proba(X[te])[:, 1]
        # con los poligonos de TODAS las ciudades, incluida esta (se evalua solo lejos de sus poligonos)
        m = con_poligonos(mk, X[~te], y[~te], XP, yP); pprop[te] = m.predict_proba(X[te])[:, 1]
    U = A.umbral
    sin, con, propio = (psin >= U).astype(int), (pcon >= U).astype(int), (pprop >= U).astype(int)
    lej = D["lejos_pol"].values.astype(bool)
    pc = lambda v: f"{100 * v:.1f} %"
    L = ["# Quick test · logistic regression", "",
         f"Generated by `scripts/67q_logistica_rapida.py` ({time.strftime('%Y-%m-%d %H:%M')}): {len(y)} labelled points, "
         f"{len(yP)} polygon cells ({int(yP.sum())} built, {round(100 * FR.POL_FRAC)} % of each polygon). Each city is predicted by a model trained only on the OTHER cities. "
         f"Points right = share of your labelled points; area-weighted = each point weighted by the land it stands for. "
         f"Built = model probability >= {U:.2f}.", "",
         "## Trade-off: how sure the model must be to call a cell built", "",
         "All cities pooled, logistic + other cities' polygons. A higher bar means fewer cells wrongly called built, "
         "but more real built-up missed. Run with `--umbral` (or the bar menu in the labelling tool) to use another bar.", "",
         "| Bar | Points right | Area-weighted right | Of what it calls built, really built | Real built-up it captures |",
         "|---|---|---|---|---|"]
    mh = FR.medidas(h, y, w)
    L.append(f"| H (rules) | {pc(mh['aciertos'] / mh['n'])} | {pc(mh['acierto_area'])} | {pc(mh['precision_area'])} | {pc(mh['captura_area'])} |")
    for b_ in (0.5, 0.6, 0.7, 0.8):
        mm = FR.medidas((pcon >= b_).astype(int), y, w)
        L.append(f"| {b_:.1f}{' (used)' if abs(b_ - U) < 1e-9 else ''} | {pc(mm['aciertos'] / mm['n'])} | {pc(mm['acierto_area'])} "
                 f"| {pc(mm['precision_area'])} | {pc(mm['captura_area'])} |")
    L += ["", "## By city", "",
         "| City · year | Points | Polygon cells (this city) | H | Logistic | Logistic + polygons | H area-w. | Logistic area-w. | + polygons area-w. |",
         "|---|---|---|---|---|---|---|---|---|"]
    claves = sorted(set(zip(D["slug"], D["anio"]))) + [("All", None)]
    for s, a in claves:
        sel = np.ones(len(y), bool) if s == "All" else ((ciudad == s) & (D["anio"].values == a))
        ok = lambda p: (p[sel] == y[sel]).mean(); okw = lambda p: ((p[sel] == y[sel]) * w[sel]).sum() / w[sel].sum()
        npol = len(yP) if s == "All" else int(((ciudadP == s) & (anioP == a)).sum())
        L.append(f"| {s if s == 'All' else f'{s} {a}'} | {int(sel.sum())} | {npol} | {pc(ok(h))} | {pc(ok(sin))} | {pc(ok(con))} "
                 f"| {pc(okw(h))} | {pc(okw(sin))} | {pc(okw(con))} |")
    L += ["", "## Do a city's OWN polygons help it?", "",
          "Model trained on the other cities plus ALL polygons, including the tested city's own. Scored only on the tested "
          "city's points more than 500 m from any of its polygons (points inside or next to a polygon would be judged by "
          "examples from the same spot). Only cities with polygons.", "",
          "| City · year | Points > 500 m from its polygons | H | Logistic | + other cities' polygons | + own polygons too |",
          "|---|---|---|---|---|---|"]
    for s, a in claves[:-1]:
        if not ((ciudadP == s) & (anioP == a)).any():
            continue
        sel = (ciudad == s) & (D["anio"].values == a) & lej
        ok = lambda p: (p[sel] == y[sel]).mean()
        L.append(f"| {s} {a} | {int(sel.sum())} | {pc(ok(h))} | {pc(ok(sin))} | {pc(ok(con))} | {pc(ok(propio))} |")
    L += ["", "Polygon cells only train, never score; a city's own polygons are left out when that city is tested, so they "
          "can only help the OTHER cities here. Full 8-model comparison and viewer layers: step 67."]
    if True:   # el test por region es barato; los mapas de los 31 solo con --region
        # modelo por region: entrenado solo con los puntos de las OTRAS ciudades etiquetadas de la misma region (seca / humeda)
        seca = np.array([c in FR.SECAS for c in ciudad]); preg = np.full(len(y), np.nan)
        for s in sorted(set(ciudad)):
            te = ciudad == s; tr = ~te & (seca == seca[te][0])
            if len(set(ciudad[tr])) == 0: continue
            m = mk(); m.fit(X[tr], y[tr]); preg[te] = m.predict_proba(X[te])[:, 1]
        reg = (preg >= U).astype(int); okr = ~np.isnan(preg)
        L += ["", "## Region model (dry / humid)", "",
              "Each city predicted by a logistic trained only on the labelled points of the OTHER cities in its region "
              f"(dry = {', '.join(sorted(c for c in FR.SECAS if c in set(ciudad)))}; the rest humid). No polygons.", "",
              "**The map layer** = region model, only removes from H, plus h_v4's removals (no WSF within 165 m, water, wetland).", "",
              "| City · year | Region | Points | H | h_v4 | One model for all | Region model | Region model, only removes | **Map layer** |",
              "|---|---|---|---|---|---|---|---|---|"]
        regq = reg & h; capa = regq & hv4
        for s, a in claves:
            sel = (np.ones(len(y), bool) if s == "All" else ((ciudad == s) & (D["anio"].values == a))) & okr
            if not sel.any(): continue
            ok = lambda p: (p[sel] == y[sel]).mean()
            rg = "" if s == "All" else ("dry" if s in FR.SECAS else "humid")
            L.append(f"| {s if s == 'All' else f'{s} {a}'} | {rg} | {int(sel.sum())} | {pc(ok(h))} | {pc(ok(hv4))} | {pc(ok(sin))} | {pc(ok(reg))} | {pc(ok(regq))} | **{pc(ok(capa))}** |")
    open(os.path.join(OUT, "RAPIDO.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L[4:]))
    if A.region:
        ih = json.load(open(os.path.join(RAIZ, "docs", "visor", "datos_h", "indice_h.json"), encoding="utf-8"))
        seca = np.array([c in FR.SECAS for c in ciudad]); M = {}
        for r in (True, False):
            M[r] = mk(); M[r].fit(X[seca == r], y[seca == r])
        todos = [(s, a) for s in ih["aglos"] for a in (1990, 2000) if not A.solo or s in A.solo.split(",")]
        mapas(todos, X, y, ciudad, XP, yP, VARS, mk, t0, U, modelo_de=lambda s: M[s in FR.SECAS])
    elif A.mapas:
        mapas(CASOS, X, y, ciudad, XP, yP, VARS, mk, t0, U)
    print(f"listo ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
