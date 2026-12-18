# 67_final_rules.py
# Versiones de la regla H corregidas con las etiquetas a mano (paso 65) y comparacion de modelos.
#
# Las etiquetas mostraron que dos quitas de H (paso 43, corrida reglas_v21_final_2026-12-11_censo_adelante)
# sacan construido real fuera de Salta: "on" (sin edificio de Overture a menos de 30 m) y "rx" (recorte,
# regla 3). Versiones, sobre la capa final de H, celda por celda (no se vuelve a correr el motor de reglas,
# asi que no se recalculan bordes ni densidades: es la capa H con esas quitas deshechas):
#   h_v1      H + vuelve todo lo que GISD30 tenia y quitaron "on" o "rx"
#   h_v2      como h_v1 fuera de las ciudades secas (lista SECAS, provisoria); en las secas queda H
#   h_v3      suave: vuelve todo "rx"; de "on" vuelve lo que tiene un edificio de Overture a <= 150 m o
#             esta dentro de construido (GISD30 >= 50 % en 330 m); queda quitado solo lo aislado
#   h_v3_ml   h_v3 + un modelo aprendido decide las celdas inciertas (estratos 2, 3 y 4 del paso 65:
#             agregadas, quitadas y a menos de 1 km). El modelo de cada ciudad se entrena SOLO con las
#             etiquetas de las otras ciudades, asi la evaluacion es justa.
# Para anios despues de 1990, lo que vuelve en un anio vuelve tambien en los siguientes (sin demoliciones).
#
# Modelos comparados (mismas variables que el paso 66): logistica, bosque aleatorio, extra trees,
# HistGradientBoosting, XGBoost, LightGBM, votacion suave (logistica + bosque + XGBoost) y stacking.
# Dos pruebas: bloques espaciales de 2 km (5 particiones) y dejar una ciudad afuera.
#
# Toma todas las ciudades y anios con etiquetas en outputs/spot_validacion/*/validacion.sqlite, asi que
# se vuelve a correr a medida que se etiqueta.
#
# Salidas en Rpipe/final_rules/:
#   <version>/<slug>_<anio>.png   R bit0 = GISD30, G bit0 = la version (misma grilla que docs/visor/datos_h)
#   RESULTADOS.md, resultados.json, puntos_variables.csv
#
# Uso: python scripts/67_final_rules.py [--modelo-ml logistica]
import argparse, importlib.util, json, math, os, glob, sqlite3, time
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
OUT = os.path.join(RAIZ, "final_rules")
RUN = os.path.join(RAIZ, "outputs", "gisd30_reglas", "reglas_v21_final_2026-12-11_censo_adelante")
KN = ["", "rb", "ru", "oo", "rr", "ro", "rf", "of", "ow", "oc", "on", "od", "re", "rx", "fa", "nc", "cd", "ma"]
ON, RX = KN.index("on"), KN.index("rx")
# Ciudades secas (provisorio): grupo B de Koppen (BW/BS) segun la climatologia de Beck et al. 2018, mas el
# NOA de invierno seco (Salta, Jujuy), donde H funciono. Reemplazar por el mapa de Beck cuando este bajado
# (figshare no deja bajarlo por script).
SECAS = {"salta_v21", "jujuy_v21", "catamarca_v18", "la_rioja_v18", "san_juan_v18", "mendoza_v21", "san_luis_v18",
         "santiago_del_estero_v18", "neuquen_v21", "comodoro_rivadavia_v18", "rawson_v21", "rio_gallegos_v18",
         "viedma_v18", "bahia_blanca_v18", "santa_rosa_v18"}
VERSIONES = ["gisd30", "h", "h_v1", "h_v2", "h_v3", "h_v3_ml"]
NOMBRE = {"gisd30": "GISD30", "h": "H (published)", "h_v1": "h_v1 · without the two removals",
          "h_v2": "h_v2 · removals only in dry cities", "h_v3": "h_v3 · softer removals",
          "h_v3_ml": "h_v3_ml · h_v3 + learned model in uncertain cells"}


def cargar(nombre, archivo):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, archivo))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


M66 = cargar("m66", "66_validacion_modelo.py")
M65 = cargar("m65", "65_validacion.py")


def casos():
    out = []
    for f in sorted(glob.glob(os.path.join(RAIZ, "outputs", "spot_validacion", "*", "validacion.sqlite"))):
        slug = os.path.basename(os.path.dirname(f))
        con = sqlite3.connect(f)
        for (anio,) in con.execute("""SELECT DISTINCT p.anio FROM puntos p JOIN etiquetas e ON e.punto = p.id
                                      WHERE e.etiqueta IN ('built','not built')"""):
            out.append((slug, int(anio)))
        con.close()
    return out


def versiones(slug, anio, C, lim):
    g = C["gisd30"] > 0; h = C["corregido"] > 0
    meta = json.load(open(os.path.join(RUN, slug, "meta.json")))
    W, Hh = meta["w"], meta["h"]
    # causa por pixel en cada anio hasta este (lo que vuelve en 1990 vuelve tambien despues)
    vuelve1 = np.zeros_like(g); vuelve3 = np.zeros_like(g)
    suave = (C["ov_dist_edif_m"] <= 150) | (C["gisd30_vec330"] >= 0.5)
    for a in (1990, 2000, 2010, 2020):
        if a > anio: break
        cls = np.fromfile(os.path.join(RUN, slug, "raw", f"{a}_cls.u8"), np.uint8).reshape(Hh, W)
        e = np.asarray(Image.open(os.path.join(RAIZ, "docs", "visor", "datos_h", slug, f"e_{a}.png")).convert("RGB"))
        ga = (e[..., 0] & 1) > 0
        q1 = ga & ((cls == ON) | (cls == RX))
        q3 = ga & ((cls == RX) | ((cls == ON) & suave))
        vuelve1 |= q1; vuelve3 |= q3
    V = {"gisd30": g, "h": h, "h_v1": h | vuelve1, "h_v3": h | vuelve3}
    V["h_v2"] = h if slug in SECAS else V["h_v1"]
    return {k: v & lim for k, v in V.items()}


POL_FRAC = 0.7  # parte de las celdas de cada poligono de entrenamiento (paso 65) que se usa, al azar (usuario, 2026-12-18;
                # antes 50 celdas por poligono). Despues se igualan construidas y no construidas por ciudad y anio.


def celdas_poligonos(slug, anio, C, GR):
    """Celdas de los poligonos de entrenamiento activos de esa ciudad y anio: POL_FRAC al azar de cada poligono, y despues
    el mismo numero de construidas y no construidas (se recorta la clase mayor; si falta una clase no se usa ninguna)."""
    ruta = os.path.join(RAIZ, "outputs", "spot_validacion", slug, "validacion.sqlite")
    info = {"poligonos": {"built": 0, "not built": 0}, "celdas_tomadas": {"built": 0, "not built": 0}, "usadas": {"built": 0, "not built": 0}}
    if not os.path.exists(ruta):
        return [], info
    con = sqlite3.connect(ruta)
    if not con.execute("SELECT 1 FROM sqlite_master WHERE name='poligonos'").fetchone():
        con.close(); return [], info
    pols = con.execute("SELECT id, etiqueta, wkt FROM poligonos WHERE anio=? AND borrado=0", (anio,)).fetchall(); con.close()
    a, (x0, y0, x1, y1), (W, Hh), lim = GR
    por = {"built": [], "not built": []}
    for pid, et, wkt in pols:
        m = M65.celdas_poligono(slug, wkt, GR)
        ff, cc = np.nonzero(m)
        if not len(ff):
            continue
        rng = np.random.default_rng(1000 + pid)
        k = rng.permutation(len(ff))[:max(1, int(round(POL_FRAC * len(ff))))]
        info["poligonos"][et] += 1
        for f, c in zip(ff[k], cc[k]):
            mx, my = x0 + (c + 0.5) * (x1 - x0) / W, y1 - (f + 0.5) * (y1 - y0) / Hh
            d = {"slug": slug, "anio": anio, "poligono": pid, "lon": math.degrees(mx / M65.R_T),
                 "lat": math.degrees(2 * math.atan(math.exp(my / M65.R_T)) - math.pi / 2), "y": 1 if et == "built" else 0}
            for kk, arr in C.items(): d[kk] = float(arr[f, c])
            por[et].append(d)
    for et in por: info["celdas_tomadas"][et] = len(por[et])
    n = min(len(por["built"]), len(por["not built"]))
    rng = np.random.default_rng(7)
    out = []
    for et in por:
        sel = [por[et][j] for j in rng.permutation(len(por[et]))[:n]]
        info["usadas"][et] = len(sel); out += sel
    return out, info


def modelos():
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, HistGradientBoostingClassifier
    from sklearn.ensemble import VotingClassifier, StackingClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    from xgboost import XGBClassifier
    from lightgbm import LGBMClassifier
    lg = lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.5, max_iter=3000, class_weight="balanced"))
    rf = lambda: RandomForestClassifier(n_estimators=300, min_samples_leaf=5, class_weight="balanced", random_state=0, n_jobs=-1)
    xg = lambda: XGBClassifier(n_estimators=300, max_depth=4, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8,
                               n_jobs=-1, random_state=0, eval_metric="logloss")
    return {
        "logistica": lg, "bosque": rf,
        "extra_trees": lambda: ExtraTreesClassifier(n_estimators=300, min_samples_leaf=5, class_weight="balanced", random_state=0, n_jobs=-1),
        "hist_gb": lambda: HistGradientBoostingClassifier(max_depth=4, learning_rate=0.05, max_iter=300, class_weight="balanced", random_state=0),
        "xgboost": xg,
        "lightgbm": lambda: LGBMClassifier(n_estimators=300, num_leaves=15, learning_rate=0.05, subsample=0.8, subsample_freq=1,
                                          colsample_bytree=0.8, class_weight="balanced", random_state=0, verbose=-1),
        "votacion": lambda: VotingClassifier([("lg", lg()), ("rf", rf()), ("xg", xg())], voting="soft"),
        "stacking": lambda: StackingClassifier([("lg", lg()), ("rf", rf()), ("xg", xg())],
                                               final_estimator=LogisticRegression(max_iter=2000), cv=5),
    }


NOM_MOD = {"logistica": "Logistic regression", "bosque": "Random forest", "extra_trees": "Extra trees",
           "hist_gb": "Histogram gradient boosting", "xgboost": "XGBoost", "lightgbm": "LightGBM",
           "votacion": "Soft vote (logistic + forest + XGBoost)", "stacking": "Stacking (logistic + forest + XGBoost)"}


def medidas(p, y, w):
    tp = (p == 1) & (y == 1); fp = (p == 1) & (y == 0); fn = (p == 0) & (y == 1)
    return {"aciertos": int((p == y).sum()), "n": int(len(y)),
            "acierto_area": float(((p == y) * w).sum() / w.sum()),
            "precision_area": float((tp * w).sum() / max(((tp | fp) * w).sum(), 1e-12)),
            "captura_area": float((tp * w).sum() / max(((tp | fn) * w).sum(), 1e-12))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo-ml", default="logistica", help="modelo para h_v3_ml (clave de modelos())")
    A = ap.parse_args()
    import pandas as pd
    from sklearn.model_selection import GroupKFold
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    CASOS = casos()
    print("casos con etiquetas:", CASOS)

    # 1. puntos con variables y valor de cada version
    filas, info, filas_pol, pol_info = [], {}, [], {}
    for slug, anio in CASOS:
        C = M66.capas(slug, anio)
        GR = M65.grilla(slug)
        a, _, (W, Hh), lim = GR
        V = versiones(slug, anio, C, lim)
        P, est = M66.puntos(slug, anio)
        n_h = {}
        for p in P: n_h[p[1]] = n_h.get(p[1], 0) + 1
        for pid, e, f, c, lon, lat, lab in P:
            d = {"slug": slug, "anio": anio, "id": pid, "estrato": e, "lon": lon, "lat": lat,
                 "y": 1 if lab == "built" else 0, "peso": est.get(e, 0) / n_h[e]}
            for k, arr in C.items(): d[k] = float(arr[f, c])
            for k, v in V.items(): d["v_" + k] = int(v[f, c])
            filas.append(d)
        f_km2 = a["km_pix"][str(anio)]["f"]
        info[(slug, anio)] = {"km2": {k: float(v.sum() * f_km2) for k, v in V.items()}, "f_km2": f_km2}
        for k in ("h_v1", "h_v2", "h_v3"):
            os.makedirs(os.path.join(OUT, k), exist_ok=True)
            r = V["gisd30"].astype(np.uint8); g = V[k].astype(np.uint8)
            Image.fromarray(np.dstack([r, g, np.zeros_like(r)]), "RGB").save(os.path.join(OUT, k, f"{slug}_{anio}.png"), optimize=True)
        nuevas, pol_info[(slug, anio)] = celdas_poligonos(slug, anio, C, GR)
        filas_pol += nuevas
        del C, V
        print(f"  {slug} {anio}: {len(P)} puntos, {len(nuevas)} celdas de poligonos ({time.time() - t0:.0f} s)")
    D = pd.DataFrame(filas)
    D.to_csv(os.path.join(OUT, "puntos_variables.csv"), index=False)
    VARS = [k for k in M66_VARS(D)]
    X = D[VARS].values.astype(np.float32); y = D["y"].values; w = D["peso"].values
    lat0 = D["lat"].mean()
    bx = np.floor(D["lon"] * 111.32 * np.cos(np.radians(lat0)) / 2.0).astype(int)
    by = np.floor(D["lat"] * 110.57 / 2.0).astype(int)
    grupo = (D["slug"] + "_" + bx.astype(str) + "_" + by.astype(str)).values
    ciudad = D["slug"].values
    MOD = modelos()
    # celdas de poligonos de entrenamiento: SOLO entrenan, nunca se evaluan; fuera de los bloques / ciudad de prueba
    DP = pd.DataFrame(filas_pol, columns=["slug", "anio", "poligono", "lon", "lat", "y"] + VARS)
    XP = DP[VARS].values.astype(np.float32); yP = DP["y"].values; ciudadP = DP["slug"].values
    grupoP = (DP["slug"] + "_" + np.floor(DP["lon"] * 111.32 * np.cos(np.radians(lat0)) / 2.0).astype(int).astype(str) + "_"
              + np.floor(DP["lat"] * 110.57 / 2.0).astype(int).astype(str)).values
    print(f"  celdas de poligonos para entrenar: {len(DP)} ({int(yP.sum())} construidas)")

    def ajustar(mk, sel, selP):
        m = mk()
        if selP.any():
            m.fit(np.vstack([X[sel], XP[selP]]), np.concatenate([y[sel], yP[selP]]))
        else:
            m.fit(X[sel], y[sel])
        return m

    # 2. modelos: bloques espaciales y ciudad afuera
    pred_b = {k: np.zeros(len(y), int) for k in MOD}
    for tr, te in GroupKFold(n_splits=5).split(X, y, grupo):
        selP = ~np.isin(grupoP, np.unique(grupo[te]))
        sel = np.zeros(len(y), bool); sel[tr] = True
        for k, mk in MOD.items():
            m = ajustar(mk, sel, selP); pred_b[k][te] = m.predict(X[te])
        print(f"  particion lista ({time.time() - t0:.0f} s)")
    pred_c = {k: np.zeros(len(y), int) for k in MOD}
    pred_c_sinpol = np.zeros(len(y), int)        # logistica sin poligonos, para ver si los poligonos ayudan
    ciudades = sorted(set(ciudad))
    if len(ciudades) > 1:
        for s in ciudades:
            te = ciudad == s
            for k, mk in MOD.items():
                m = ajustar(mk, ~te, ciudadP != s); pred_c[k][te] = m.predict(X[te])
            m = MOD["logistica"](); m.fit(X[~te], y[~te]); pred_c_sinpol[te] = m.predict(X[te])
            print(f"  ciudad afuera {s} lista ({time.time() - t0:.0f} s)")

    # 3. h_v3_ml: en estratos inciertos (2, 3, 4) decide el modelo entrenado sin esa ciudad
    incierto = D["estrato"].isin([2, 3, 4]).values
    D["v_h_v3_ml"] = np.where(incierto, pred_c[A.modelo_ml], D["v_h_v3"].values)
    # capa h_v3_ml completa (para mirar): modelo sin la ciudad, aplicado a sus celdas inciertas
    for slug, anio in CASOS:
        te = ciudad == slug
        m = ajustar(MOD[A.modelo_ml], ~te, ciudadP != slug)
        C = M66.capas(slug, anio)
        a, _, (W, Hh), lim = M65.grilla(slug)
        V = versiones(slug, anio, C, lim)
        G, H = V["gisd30"], V["h"]
        from scipy import ndimage
        f_km2 = info[(slug, anio)]["f_km2"]
        cerca = ndimage.distance_transform_edt(~H) * np.sqrt(f_km2) * 1000 <= 1000
        inc = lim & ((G != H) | (~G & ~H & cerca))
        idx = np.flatnonzero(inc.ravel())
        out = V["h_v3"].ravel().copy()
        for i0 in range(0, len(idx), 500_000):
            ii = idx[i0:i0 + 500_000]
            Xc = np.column_stack([np.asarray(C[k], np.float32).ravel()[ii] for k in VARS])
            out[ii] = m.predict(Xc).astype(bool)
        out = out.reshape(Hh, W) & lim
        info[(slug, anio)]["km2"]["h_v3_ml"] = float(out.sum() * f_km2)
        os.makedirs(os.path.join(OUT, "h_v3_ml"), exist_ok=True)
        r = G.astype(np.uint8)
        Image.fromarray(np.dstack([r, out.astype(np.uint8), np.zeros_like(r)]), "RGB").save(
            os.path.join(OUT, "h_v3_ml", f"{slug}_{anio}.png"), optimize=True)
        del C, V
        print(f"  h_v3_ml {slug} {anio} ({time.time() - t0:.0f} s)")

    # 4. tablas
    R = {"casos": [f"{s} {a}" for s, a in CASOS], "modelo_ml": A.modelo_ml, "versiones": {}, "modelos_bloques": {},
         "modelos_ciudad_afuera": {}, "km2": {f"{s} {a}": v["km2"] for (s, a), v in info.items()}, "referencia": {},
         "poligonos": {f"{s} {a}": v for (s, a), v in pol_info.items()}, "logistica_sin_poligonos": {}}
    for s, a in CASOS:
        j = os.path.join(RAIZ, "paper", "resultados", "spot", f"{s}_{a}.json")
        if os.path.exists(j):
            jj = json.load(open(j, encoding="utf-8"))
            R["referencia"][f"{s} {a}"] = {"km2": jj.get("ref_construido_km2"), "ic95": jj.get("ref_construido_km2_ic95")}
    for (s, a) in CASOS + [("todas", None)]:
        sel = np.ones(len(y), bool) if s == "todas" else ((ciudad == s) & (D["anio"].values == a))
        clave = "todas" if s == "todas" else f"{s} {a}"
        R["versiones"][clave] = {k: medidas(D["v_" + k].values[sel], y[sel], w[sel]) for k in VERSIONES}
        R["modelos_bloques"][clave] = {k: medidas(pred_b[k][sel], y[sel], w[sel]) for k in MOD}
        if len(ciudades) > 1:
            R["modelos_ciudad_afuera"][clave] = {k: medidas(pred_c[k][sel], y[sel], w[sel]) for k in MOD}
            R["logistica_sin_poligonos"][clave] = medidas(pred_c_sinpol[sel], y[sel], w[sel])
    json.dump(R, open(os.path.join(OUT, "resultados.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    escribir_md(R, CASOS, list(MOD), len(y), int(y.sum()))
    print(f"listo ({time.time() - t0:.0f} s) -> {OUT}")


def M66_VARS(D):
    excl = {"slug", "anio", "id", "estrato", "lon", "lat", "y", "peso", "corregido", "esa_cobertura"}
    return [k for k in D.columns if k not in excl and not k.startswith("v_")]


def escribir_md(R, CASOS, mods, n, nb):
    pc = lambda x: f"{100 * x:.1f} %"
    L = ["# Final rules · results from the hand labels", "",
         f"Generated by `scripts/67_final_rules.py` from {n} labelled points ({nb} built) in: "
         + ", ".join(R["casos"]) + ". Rerun it after labelling more; every number below comes from the labels.", "",
         "Points right = share of your labelled points the layer gets right (points concentrate where GISD30 and H "
         "disagree). Area-weighted = the same, with each point weighted by the land it stands for (the fair whole-city "
         "figure). Captured = share of the real built-up (by your labels) the layer finds.", "",
         "## 1 · H versions", ""]
    casos = list(R["versiones"].keys())
    for clave in casos:
        V = R["versiones"][clave]
        tit = "All labelled cities" if clave == "todas" else clave
        L += [f"### {tit}", "", "| Version | Points right | Area-weighted right | Of what it calls built, really built | Built-up captured | km² |",
              "|---|---|---|---|---|---|"]
        for k in VERSIONES:
            r = V[k]
            km = "" if clave == "todas" else f"{R['km2'][clave].get(k, float('nan')):,.1f}"
            L.append(f"| {NOMBRE[k]} | {r['aciertos']}/{r['n']} ({pc(r['aciertos'] / r['n'])}) | {pc(r['acierto_area'])} "
                     f"| {pc(r['precision_area'])} | {pc(r['captura_area'])} | {km} |")
        if clave in R["referencia"] and R["referencia"][clave]["km2"] is not None:
            rf = R["referencia"][clave]
            L.append(f"\nBuilt-up according to your labels: {rf['km2']:,.1f} km² (95 % range {rf['ic95'][0]:,.1f}–{rf['ic95'][1]:,.1f}).")
        L.append("")
    L += ["## 2 · Models", "", "Scored on 2 km blocks each model did not train on (all labelled cities pooled). Points right:", "",
          "| City | " + " | ".join(NOM_MOD[k] for k in mods) + " |", "|---|" + "---|" * len(mods)]
    for clave, M in R["modelos_bloques"].items():
        L.append(f"| {'All' if clave == 'todas' else clave} | " + " | ".join(pc(M[k]['aciertos'] / M[k]['n']) for k in mods) + " |")
    if R["modelos_ciudad_afuera"]:
        L += ["", "Leave one city out (trained only on the other cities) · points right:", "",
              "| City | H (published) | " + " | ".join(NOM_MOD[k] for k in mods) + " |", "|---|---|" + "---|" * len(mods)]
        for clave, M in R["modelos_ciudad_afuera"].items():
            hv = R["versiones"][clave]["h"]
            L.append(f"| {'All' if clave == 'todas' else clave} | {pc(hv['aciertos'] / hv['n'])} | "
                     + " | ".join(pc(M[k]['aciertos'] / M[k]['n']) for k in mods) + " |")
        L += ["", "Leave one city out · area-weighted right:", "",
              "| City | H (published) | " + " | ".join(NOM_MOD[k] for k in mods) + " |", "|---|---|" + "---|" * len(mods)]
        for clave, M in R["modelos_ciudad_afuera"].items():
            hv = R["versiones"][clave]["h"]
            L.append(f"| {'All' if clave == 'todas' else clave} | {pc(hv['acierto_area'])} | "
                     + " | ".join(pc(M[k]['acierto_area']) for k in mods) + " |")
    if R.get("poligonos") and any(sum(v["poligonos"].values()) for v in R["poligonos"].values()):
        L += ["", "## 3 · Training polygons", "",
              f"Polygons drawn in the labelling tool (step 65). {round(100 * POL_FRAC)} % of each polygon's cells at random, then the same number of built and "
              "not-built cells per city and year (the larger class is cut; a city with only one class contributes none). They only train: "
              "never scored, and left out of training when their city or 2 km block is the one being tested.", "",
              "| City · year | Built polygons | Not-built polygons | Cells used (built / not built) |", "|---|---|---|---|"]
        for clave, v in R["poligonos"].items():
            if sum(v["poligonos"].values()):
                L.append(f"| {clave} | {v['poligonos']['built']} | {v['poligonos']['not built']} | {v['usadas']['built']} / {v['usadas']['not built']} |")
        if R["logistica_sin_poligonos"]:
            L += ["", "Do they help? Leave one city out, logistic regression, points right:", "",
                  "| City | Without polygons | With polygons |", "|---|---|---|"]
            for clave, sp in R["logistica_sin_poligonos"].items():
                cp = R["modelos_ciudad_afuera"][clave]["logistica"]
                L.append(f"| {'All' if clave == 'todas' else clave} | {pc(sp['aciertos'] / sp['n'])} | {pc(cp['aciertos'] / cp['n'])} |")
    L += ["", "## Definitions", "",
          "- **h_v1**: H, plus every GISD30 cell H removed with \"no building nearby\" (no Overture building within 30 m) or \"trimmed\" (rule 3).",
          "- **h_v2**: h_v1 outside dry cities; H unchanged in dry cities. Dry list (provisional, Köppen group B per Beck et al. 2018, plus Salta and Jujuy): "
          + ", ".join(sorted(SECAS)) + ".",
          "- **h_v3**: H, plus every \"trimmed\" cell, plus \"no building nearby\" cells that have an Overture building within 150 m or sit inside built-up (GISD30 ≥ 50 % within 330 m).",
          f"- **h_v3_ml**: h_v3, but in uncertain cells (added, removed, or within 1 km of H) a model decides ({NOM_MOD[R['modelo_ml']]}), trained only on the OTHER cities' labels.",
          "- Versions are built cell by cell on H's final layer; the rules engine is not rerun, so edges and densities are not recomputed.",
          "- Maps: `final_rules/<version>/<slug>_<year>.png`, same grid as `docs/visor/datos_h` (R bit 0 = GISD30, G bit 0 = the version)."]
    open(os.path.join(OUT, "RESULTADOS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
