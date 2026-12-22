# 66_validacion_modelo.py
# Que variables separan construido de no construido en los puntos etiquetados a mano (paso 65),
# y si una regla aprendida de esas etiquetas acierta mas que GISD30 y que la correccion por reglas (H).
#
# Entrada (todo ya existe; no descarga nada):
#   outputs/spot_validacion/<slug>/validacion.sqlite        puntos + ultima etiqueta (built / not built)
#   docs/visor/datos_h/<slug>/e_<anio>.png                  R bit0 GISD30, G bit0 corregido (H)
#   docs/visor/datos_h/<slug>/wsf.png                       R bits 1/2/4/8/16 = WSF 1990/2000/2010/2015/2019 (2020 usa 2019)
#   docs/visor/datos_v18/<slug>/etiqa.png, etiqb.png        Overture por pixel (paso 21)
#   docs/visor/datos_v18/<slug>/clase_<anio>.png            clase de GISD30 + radio censal (paso 15)
#   docs/visor/datos_v18/<slug>/radios.json                 densidad por radio y censo
#   docs/visor/datos_v18/<slug>/landsat_<anio>.jpg          composicion Landsat (solo para ver: RGB 8 bit)
#
# Validacion: bloques espaciales de 2 km (los puntos de un bloque nunca estan a la vez en
# entrenamiento y en prueba), 5 particiones. Se reporta sin pesos (puntos) y con pesos de estrato
# (area), igual que el paso 65. Varias ciudades: --slugs a,b; con mas de una se agrega la prueba
# "dejar una ciudad afuera".
#
# Salida: outputs/spot_validacion/modelo/<etiqueta>/ (puntos_variables.csv, resultados.json, MODELO.md)
#
# Uso: python scripts/66_validacion_modelo.py --slugs salta_v21 --anio 1990

import argparse, json, sqlite3, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
VIS = os.path.join(RAIZ, "docs", "visor")
VAL = os.path.join(RAIZ, "outputs", "spot_validacion")
WSF_BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 16}   # wsf.png: 2015 = 8, 2019 = 16 (Pedro, 2026-12-22)
CENSO = {1990: "1990", 2000: "2000", 2010: "2010", 2020: "2020"}


def png(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.int32)


def capas(slug, anio):
    h = os.path.join(VIS, "datos_h", slug)
    v = os.path.join(VIS, "datos_v18", slug)
    e = png(os.path.join(h, f"e_{anio}.png"))
    g = (e[..., 0] & 1).astype(np.uint8)
    cor = (e[..., 1] & 1).astype(np.uint8)
    wsf = ((png(os.path.join(h, "wsf.png"))[..., 0] & WSF_BIT[anio]) > 0).astype(np.uint8)
    a = png(os.path.join(v, "etiqa.png")); b = png(os.path.join(v, "etiqb.png"))
    cl = png(os.path.join(v, f"clase_{anio}.png"))
    ls = png(os.path.join(v, f"landsat_{anio}.jpg")).astype(np.float32)
    rad = json.load(open(os.path.join(v, "radios.json"), encoding="utf-8"))[CENSO[anio]]
    C = {}
    C["gisd30"] = g
    C["corregido"] = cor
    C["wsf"] = wsf
    # vecindario de GISD30: share construido en 3x3 (90 m) y 11x11 (330 m), distancia al construido
    C["gisd30_vec90"] = ndimage.uniform_filter(g.astype(np.float32), 3)
    C["gisd30_vec330"] = ndimage.uniform_filter(g.astype(np.float32), 11)
    C["dist_gisd30_m"] = ndimage.distance_transform_edt(g == 0) * 30.0
    C["wsf_vec330"] = ndimage.uniform_filter(wsf.astype(np.float32), 11)
    # Overture (paso 21): edificios %, calles %, agua %, distancia a edificio (m), banderas, cobertura ESA
    C["ov_edificios"] = a[..., 0]
    C["ov_calles"] = a[..., 1]
    C["ov_agua"] = a[..., 2]
    C["ov_dist_edif_m"] = b[..., 0] * 10.0
    fl = b[..., 1]
    C["ov_protegida"] = (fl & 1) > 0
    C["ov_aeropuerto"] = (fl & 2) > 0
    C["ov_parque"] = (fl & 4) > 0
    C["ov_cultivo"] = (fl & 16) > 0
    C["esa_cobertura"] = b[..., 2]          # 1 urbano, 2 cultivo, 3 pastizal, ... (codigo, no orden)
    C["esa_urbano"] = b[..., 2] == 1
    C["ov_edif_vec330"] = ndimage.uniform_filter(a[..., 0].astype(np.float32), 11)
    # clase de GISD30 del anio (paso 15): codigo, distancia al borde, hueco, share; radio censal
    R = cl[..., 0]
    C["clase_codigo"] = R & 3
    C["clase_dist_borde"] = (R >> 2) & 3
    C["clase_hueco"] = (R >> 4) & 3
    C["clase_share"] = R >> 6
    rid = cl[..., 1] * 256 + cl[..., 2]
    dens = np.array([-1.0] + [float(x) if x is not None else -1.0 for x in rad["dens"]])
    dg = np.array([-1.0] + [float(x) if x is not None else -1.0 for x in rad.get("dg", rad["dens"])])
    nuc = np.array([0] + [1 if x else 0 for x in rad.get("nuc", [0] * len(rad["dens"]))])
    rid = np.clip(rid, 0, len(dens) - 1)
    C["censo_dens_urb"] = dens[rid]           # personas / km2 urbanizado (-1 = sin dato)
    C["censo_dens_bruta"] = dg[rid]           # personas / km2 del radio
    C["censo_nucleo"] = nuc[rid]
    # Landsat (RGB de visualizacion): brillo y un indice verde-rojo grosero
    C["landsat_brillo"] = ls.mean(axis=2)
    C["landsat_verde_rojo"] = (ls[..., 1] - ls[..., 0]) / (ls[..., 1] + ls[..., 0] + 1)
    return C


def puntos(slug, anio):
    con = sqlite3.connect(os.path.join(VAL, slug, "validacion.sqlite"))
    q = """SELECT p.id, p.estrato, p.fila, p.col, p.lon, p.lat, e.etiqueta
           FROM puntos p JOIN (SELECT punto, etiqueta FROM etiquetas
                               WHERE id IN (SELECT max(id) FROM etiquetas GROUP BY punto)) e ON e.punto = p.id
           WHERE p.anio = ? AND e.etiqueta IN ('built','not built')"""
    filas = con.execute(q, (anio,)).fetchall()
    est = {r[0]: r[1] for r in con.execute("SELECT estrato, pixeles_marco FROM estratos WHERE anio = ?", (anio,))}
    con.close()
    return filas, est


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slugs", default="salta_v21")
    ap.add_argument("--anio", type=int, default=1990)
    ap.add_argument("--bloque-km", type=float, default=2.0)
    ap.add_argument("--salida", default=None)
    A = ap.parse_args()
    from sklearn.linear_model import LogisticRegression
    from sklearn.tree import DecisionTreeClassifier, export_text
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    from sklearn.model_selection import GroupKFold
    from sklearn.inspection import permutation_importance

    slugs = A.slugs.split(",")
    etq = A.salida or ("_".join(s.replace("_v21", "").replace("_v18", "") for s in slugs) + f"_{A.anio}")
    out = os.path.join(VAL, "modelo", etq); os.makedirs(out, exist_ok=True)

    filas = []
    for s in slugs:
        C = capas(s, A.anio)
        P, est = puntos(s, A.anio)
        n_h = {}
        for p in P: n_h[p[1]] = n_h.get(p[1], 0) + 1
        for pid, e, f, c, lon, lat, lab in P:
            d = {"slug": s, "id": pid, "estrato": e, "lon": lon, "lat": lat, "y": 1 if lab == "built" else 0,
                 "peso": est.get(e, 0) / n_h[e]}
            for k, arr in C.items():
                d[k] = float(arr[f, c])
            filas.append(d)
    import pandas as pd
    D = pd.DataFrame(filas)
    D.to_csv(os.path.join(out, "puntos_variables.csv"), index=False)
    VARS = [k for k in D.columns if k not in ("slug", "id", "estrato", "lon", "lat", "y", "peso", "corregido", "esa_cobertura")]
    X = D[VARS].values; y = D["y"].values; w = D["peso"].values
    # bloques espaciales
    lat0 = D["lat"].mean()
    bx = np.floor(D["lon"] * 111.32 * np.cos(np.radians(lat0)) / A.bloque_km).astype(int)
    by = np.floor(D["lat"] * 110.57 / A.bloque_km).astype(int)
    grupo = (D["slug"] + "_" + bx.astype(str) + "_" + by.astype(str)).values
    ng = len(set(grupo))

    modelos = {
        "regla_arbol_3": lambda: DecisionTreeClassifier(max_depth=3, min_samples_leaf=20, class_weight="balanced", random_state=0),
        "logistica": lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.5, max_iter=2000, class_weight="balanced")),
        "bosque": lambda: RandomForestClassifier(n_estimators=400, min_samples_leaf=5, class_weight="balanced", random_state=0, n_jobs=-1),
    }
    pred = {k: np.zeros(len(y), int) for k in modelos}
    gkf = GroupKFold(n_splits=5)
    for tr, te in gkf.split(X, y, grupo):
        for k, mk in modelos.items():
            m = mk(); m.fit(X[tr], y[tr]); pred[k][te] = m.predict(X[te])
    pred["gisd30"] = D["gisd30"].astype(int).values
    pred["corregido_H"] = D["corregido"].astype(int).values

    def medidas(p):
        r = {}
        for nom, ww in (("puntos", np.ones_like(w)), ("area", w)):
            ok = (p == y)
            tp = ((p == 1) & (y == 1)); fp = ((p == 1) & (y == 0)); fn = ((p == 0) & (y == 1))
            r[nom] = {"acierto": float((ok * ww).sum() / ww.sum()),
                      "precision_construido": float((tp * ww).sum() / max((tp * ww + fp * ww).sum(), 1e-9)),
                      "captura_construido": float((tp * ww).sum() / max((tp * ww + fn * ww).sum(), 1e-9))}
        r["aciertos"] = int((p == y).sum()); r["n"] = int(len(y))
        return r
    res = {k: medidas(p) for k, p in pred.items()}

    # modelos finales con todos los puntos: reglas del arbol, coeficientes, importancia
    arb = modelos["regla_arbol_3"](); arb.fit(X, y)
    reglas = export_text(arb, feature_names=VARS, decimals=1, show_weights=True)
    lg = modelos["logistica"](); lg.fit(X, y)
    coef = sorted(zip(VARS, lg[-1].coef_[0]), key=lambda t: -abs(t[1]))
    bq = modelos["bosque"](); bq.fit(X, y)
    pi = permutation_importance(bq, X, y, n_repeats=20, random_state=0, n_jobs=-1)
    imp = sorted(zip(VARS, pi.importances_mean, pi.importances_std), key=lambda t: -t[1])

    # dejar una ciudad afuera
    loco = {}
    if len(slugs) > 1:
        for s in slugs:
            te = (D["slug"] == s).values
            for k, mk in modelos.items():
                m = mk(); m.fit(X[~te], y[~te]); p = m.predict(X[te])
                loco.setdefault(s, {})[k] = float((p == y[te]).mean())
            loco[s]["corregido_H"] = float((D.loc[te, "corregido"].astype(int).values == y[te]).mean())

    J = {"slugs": slugs, "anio": A.anio, "n": int(len(y)), "n_construido": int(y.sum()), "bloques": ng,
         "bloque_km": A.bloque_km, "resultados": res, "reglas_arbol": reglas,
         "logistica_coef": [(a, float(b)) for a, b in coef], "importancia": [(a, float(b), float(c)) for a, b, c in imp],
         "dejar_ciudad_afuera": loco}
    json.dump(J, open(os.path.join(out, "resultados.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

    L = [f"# Model from the hand labels · {', '.join(slugs)} · {A.anio}", "",
         f"{len(y)} labelled points ({int(y.sum())} built, {len(y) - int(y.sum())} not built), "
         f"{ng} spatial blocks of {A.bloque_km:g} km. Models are scored on blocks they were not trained on (5 folds).", "",
         "## Accuracy on held-out points", "",
         "| Layer / model | Right (points) | Right (area-weighted) | Built precision (area) | Built captured (area) |",
         "|---|---|---|---|---|"]
    nombres = {"gisd30": "GISD30", "corregido_H": "Corrected (rules H)", "regla_arbol_3": "Learned rule (3-level tree)",
               "logistica": "Logistic regression", "bosque": "Random forest"}
    for k in ("gisd30", "corregido_H", "regla_arbol_3", "logistica", "bosque"):
        r = res[k]
        L.append(f"| {nombres[k]} | {r['aciertos']}/{r['n']} ({100*r['puntos']['acierto']:.1f} %) | {100*r['area']['acierto']:.1f} % "
                 f"| {100*r['area']['precision_construido']:.1f} % | {100*r['area']['captura_construido']:.1f} % |")
    L += ["", "## Learned rule (3-level tree, fitted on all points)", "", "```", reglas.strip(), "```", "",
          "## Which inputs matter (random forest, permutation importance)", "", "| Input | Importance | ± |", "|---|---|---|"]
    for a, b, c in imp[:15]:
        L.append(f"| {a} | {b:.3f} | {c:.3f} |")
    L += ["", "## Logistic regression coefficients (standardised; + = more likely built)", "", "| Input | Coefficient |", "|---|---|"]
    for a, b in coef[:15]:
        L.append(f"| {a} | {b:+.2f} |")
    if loco:
        L += ["", "## Leave one city out (share of points right)", "", "| City | " + " | ".join(nombres[k] for k in ("corregido_H", "regla_arbol_3", "logistica", "bosque")) + " |",
              "|---|---|---|---|---|"]
        for s, r in loco.items():
            L.append(f"| {s} | " + " | ".join(f"{100*r[k]:.1f} %" for k in ("corregido_H", "regla_arbol_3", "logistica", "bosque")) + " |")
    open(os.path.join(out, "MODELO.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
