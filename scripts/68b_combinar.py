# 68b · Combinar capas (GISD30, H, h_v4, h_v7, WSF + reglas) para bajar el error total (usuario, 2026-12-27: "is there a
# way of systematically integrating these? and combine them to get a higher accuracy? ... reducing the overall mistakes").
# Exploratorio: no es cifra del proyecto.
#
# Dos cosas:
# 1. Puntaje PONDERADO por estrato (Olofsson 2014; Stehman 2014). Cada punto pesa km2_marco del estrato / puntos
#    etiquetados del estrato. Asi el error se lee en km2 del marco SPOT: km2 mal dichos construidos + km2 omitidos.
#    Ese total es el numero a bajar. El % sin ponderar de 68 compara capas en los mismos puntos; este estima el mapa.
# 2. Combinaciones, evaluadas dejando una ciudad afuera (se entrena con las otras, se mide en la que quedo afuera):
#    a. reglas fijas, sin entrenar: interseccion, union, votos, WSF + bordes con las quitas de h_v7;
#    b. modelos sobre las capas y su vecindario: arbol corto (se lee como reglas), logistica, boosting.
#    Los modelos entrenan con los mismos pesos, asi optimizan el error del mapa y no el de la muestra.
# Los poligonos dibujados no entran: no son muestra al azar y no tienen peso de estrato.
#
# Salida: explorar_wsf/COMBINAR.md. Usa las mismas capas que 68 (mismas reglas y parametros por defecto).
# Uso: python scripts/68b_combinar.py
import collections, importlib.util, os, sqlite3, sys, time
import numpy as np
from PIL import Image
from scipy import ndimage
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
def mod(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
W68 = mod("w68", "68_wsf_reglas.py"); fr, M65 = W68.fr, W68.M65
DH, DV, DENS, SAL = W68.DH, W68.DV, W68.DENS, W68.SAL
VAL = os.path.join(RAIZ, "outputs", "spot_validacion")
png = W68.png; BIT, WSF_BIT = W68.BIT, W68.WSF_BIT
R_VEC = 5   # radio del vecindario en celdas (~150 m)
UMBRAL = float(sys.argv[sys.argv.index("--umbral") + 1]) if "--umbral" in sys.argv else 0.5   # p desde la que la logistica dice construido
MEZCLA = "mix (vote in city + logistic outside)"


def fraccion(m, r):
    k = W68.disco(r).astype(np.float32); k /= k.sum()
    return ndimage.convolve(m.astype(np.float32), k, mode="constant")


def estratos(slug, anio):
    con = sqlite3.connect(os.path.join(VAL, slug, "validacion.sqlite"))
    e = {r[0]: r[1] for r in con.execute("SELECT estrato, km2_marco FROM estratos WHERE anio = ?", (anio,))}
    con.close(); return e


def capas(slug, ih, hasta=2000):
    """Para 1990, 2000, 2010, 2020 hasta `hasta`: (anio, C capas binarias, V vecindario, lim). Lo usan 68b (puntos) y 68c (mapa)."""
    a = ih[slug]; _, _, (W, Hh), lim = M65.grilla(slug)
    wsfR = png(os.path.join(DH, slug, "wsf.png"))[..., 0]
    ea = png(os.path.join(DV, slug, "etiqa.png")); eb = png(os.path.join(DV, slug, "etiqb.png"))
    agua = (ea[..., 2] >= W68.AGUA_PCT) | (eb[..., 2] == 7)
    ob = ea[..., 0].astype(np.float32); os_ = ea[..., 1].astype(np.float32)
    vacio = (ndimage.uniform_filter(ob, 3) < 2) & (ndimage.uniform_filter(os_, 3) < 2)
    hv4 = png(os.path.join(DH, slug, "hv4.png"))[..., 0]; hv7 = png(os.path.join(DH, slug, "hv7.png"))[..., 0]
    prev = None
    for y in (1990, 2000, 2010, 2020):
        if y > hasta: break
        e = png(os.path.join(DH, slug, f"e_{y}.png"))
        g = (e[..., 0] & 1) > 0; w = (wsfR & WSF_BIT[y]) > 0
        dp = os.path.join(DENS, f"{slug}_{y}.f32")
        dens = np.fromfile(dp, np.float32).reshape(Hh, W) if os.path.exists(dp) else np.zeros((Hh, W), np.float32)
        lado = (a["km_pix"][str(y)]["f"] ** 0.5) * 1000
        R = W68.reglas(w, lim, dens, agua, vacio, lado)
        if prev is not None: R = {p: m | prev[p] for p, m in R.items()}
        prev = R
        h = (e[..., 1] & 1) > 0; v4 = (hv4 & BIT[y]) > 0; v7 = (hv7 & BIT[y]) > 0
        C = {"GISD30": g & lim, "H": h, "h_v4": v4, "h_v7": v7, "W": R[""], "W_gaps": R["+hue"], "W_edge": R["+bor"],
             "W_census": R["+cen"], "W_water": R["-agua"]}
        quita7 = h & ~v7                                        # lo que h_v4 y h_v7 le sacan a H
        C["W_edge-quitas7"] = C["W_edge"] & ~quita7
        C["W_edge&h_v7"] = C["W_edge"] & v7
        C["W_edge|h_v7"] = C["W_edge"] | v7
        C["voto(h_v7,W_edge,H)"] = (v7.astype(int) + C["W_edge"] + h) >= 2
        C["voto(h_v7,W_edge,W_gaps)"] = (v7.astype(int) + C["W_edge"] + C["W_gaps"]) >= 2
        V = {"f_wsf": fraccion(w, R_VEC), "f_h_v7": fraccion(v7, R_VEC), "f_gisd": fraccion(g, R_VEC),
             "f_W_edge": fraccion(C["W_edge"], R_VEC), "edif": ob, "calle": os_, "dist_edif": eb[..., 0].astype(np.float32) * 10,
             "agua": agua, "log_dens": np.log1p(dens), "vacio": vacio, "wsf_otro": (wsfR & np.uint8(31 ^ WSF_BIT[y])) > 0}
        yield y, C, V, lim


def tabla():
    """Una fila por punto etiquetado: capas binarias, vecindario, estrato, peso."""
    import json
    ih = json.load(open(os.path.join(DH, "indice_h.json"), encoding="utf-8"))["aglos"]
    por_slug = collections.defaultdict(list)
    for s, a in fr.casos(): por_slug[s].append(a)
    filas = []
    for slug, anios in sorted(por_slug.items()):
        for y, C, V, lim in capas(slug, ih, max(anios)):
            if y not in anios: continue
            P, _ = W68.M66.puntos(slug, y); km = estratos(slug, y)
            n_est = collections.Counter(p[1] for p in P)
            for p in P:
                fi, co = p[2], p[3]
                d = {"slug": slug, "anio": y, "estrato": p[1], "y": p[6] == "built",
                     "peso": km.get(p[1], 0) / n_est[p[1]], "km_caso": sum(km.values())}
                for k, m in C.items(): d[k] = bool(m[fi, co])
                for k, m in V.items(): d[k] = float(m[fi, co])
                filas.append(d)
        print(f"{slug}: {sum(1 for f in filas if f['slug'] == slug)} puntos", flush=True)
    return filas, list(C), list(V)


def rasgos(VEC):
    return ["GISD30", "H", "h_v4", "h_v7", "W", "W_gaps", "W_edge", "W_census"] + VEC + ["anio"]


def logistica():
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, C=1.0))


def puntaje(y, v, w):
    fb = float(w[v & ~y].sum()); om = float(w[~v & y].sum()); return fb, om


def main():
    t0 = time.time(); sys.stdout.reconfigure(encoding="utf-8")
    filas, CAPAS, VEC = tabla()
    y = np.array([f["y"] for f in filas]); w = np.array([f["peso"] for f in filas]); slug = np.array([f["slug"] for f in filas])
    caso = np.array([f"{f['slug']} {f['anio']}" for f in filas])
    km_total = sum({c: f["km_caso"] for c, f in zip(caso, filas)}.values())
    pred = {c: np.array([f[c] for f in filas]) for c in CAPAS}

    # modelos, dejando una ciudad afuera
    FEAT = rasgos(VEC)
    X = np.array([[float(f[k]) if k != "anio" else float(f["anio"] == 2000) for k in FEAT] for f in filas])
    MOD = {"tree depth 3": lambda: DecisionTreeClassifier(max_depth=3, min_samples_leaf=40, random_state=0),
           "tree depth 5": lambda: DecisionTreeClassifier(max_depth=5, min_samples_leaf=40, random_state=0),
           "logistic": logistica,
           "boosting": lambda: HistGradientBoostingClassifier(max_depth=3, max_iter=200, learning_rate=0.05, random_state=0)}
    for nm, mk in MOD.items():
        out = np.zeros(len(y), bool)
        for s in np.unique(slug):
            te = slug == s; m = mk()
            kw = {"logisticregression__sample_weight": w[~te]} if nm == "logistic" else {"sample_weight": w[~te]}
            m.fit(X[~te], y[~te], **kw)
            out[te] = (m.predict_proba(X[te])[:, 1] >= UMBRAL) if nm == "logistic" else m.predict(X[te]).astype(bool)
        pred["model: " + nm] = out
        print(f"{nm}: listo ({time.time() - t0:.0f} s)", flush=True)
    # puntos con todas las predicciones, para el analisis de abajo y para revisar a mano
    import csv
    with open(os.path.join(SAL, "combinar_puntos.csv"), "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh); wr.writerow(["caso", "estrato", "y", "peso"] + list(pred))
        for i in range(len(y)): wr.writerow([caso[i], filas[i]["estrato"], int(y[i]), round(w[i], 5)] + [int(pred[c][i]) for c in pred])
    # la mezcla del visor (paso 68c): voto dentro de H o GISD30, logistica (dejando la ciudad afuera) fuera
    dentro = pred["H"] | pred["GISD30"]
    pred[MEZCLA] = np.where(dentro, pred["voto(h_v7,W_edge,H)"], pred["model: logistic"])
    arbol = DecisionTreeClassifier(max_depth=3, min_samples_leaf=40, random_state=0).fit(X, y, sample_weight=w)

    # tablas
    L = ["# Combining layers to cut total error · weighted by stratum", "",
         f"Generated by `scripts/68b_combinar.py` ({time.strftime('%Y-%m-%d %H:%M')}). Exploratory, not project figures.", "",
         f"{len(y):,} labelled SPOT points ({int(y.sum()):,} built), {len(np.unique(caso))} city·year cases, "
         f"{km_total:,.0f} km² of SPOT frame in all. Each point weighs its stratum's km² in the frame divided by the labelled "
         "points in that stratum, so errors read as km² of the frame (Olofsson et al. 2014). **Total error** = km² wrongly built "
         "+ km² missed; that is the number to bring down. Models are scored leaving one city out: trained on the other cities, "
         "measured on the one left out. Drawn polygons are not used (not a random sample, no stratum weight). "
         f"The logistic model calls a cell built from p ≥ {UMBRAL:.2f}. The **mix** is the viewer's test layer (step 68c): "
         "the vote inside H or GISD30, the logistic model outside; its inside/outside split was chosen after seeing these "
         "results, so its gain is a little optimistic.", "",
         "## All cases, weighted", "",
         "| Layer | Wrongly built km² | Missed km² | Total error km² | Weighted accuracy | Unweighted right |",
         "|---|---|---|---|---|---|"]
    res = []
    for c, v in pred.items():
        fb, om = puntaje(y, v, w); res.append((fb + om, c, fb, om, (v == y).mean()))
    for tot, c, fb, om, uw in sorted(res):
        L.append(f"| {c} | {fb:,.1f} | {om:,.1f} | **{tot:,.1f}** | {100 * (1 - tot / km_total):.2f} % | {100 * uw:.1f} % |")
    mejores = [c for _, c, *_ in sorted(res)[:6]] + [c for c in (MEZCLA, "h_v7", "W_edge", "H") if c not in [r[1] for r in sorted(res)[:6]]]
    L += ["", "## Total error km² by case (best layers)", "", "| Case | Frame km² | " + " | ".join(mejores) + " |",
          "|---|---|" + "---|" * len(mejores)]
    for cs in sorted(np.unique(caso)):
        k = caso == cs; kmc = filas[int(np.argmax(k))]["km_caso"]
        L.append(f"| {cs} | {kmc:,.0f} | " + " | ".join(f"{sum(puntaje(y[k], pred[c][k], w[k])):,.1f}" for c in mejores) + " |")
    L += ["", "## The depth-3 tree, fitted on all cases (readable as rules)", "", "```",
          export_text(arbol, feature_names=FEAT, decimals=2).rstrip(), "```", "",
          "Features: binary layers (GISD30, H, h_v4, h_v7, W = WSF of the year, W_gaps, W_edge, W_census); `f_*` = share of "
          "that layer within ~150 m; `edif`, `calle` = Overture building and street cover (%); `dist_edif` = metres to the "
          "nearest Overture building; `agua` = water or wetland; `log_dens` = log(1 + census people/km²); `vacio` = no "
          "building and no street in 3×3; `wsf_otro` = WSF built in another epoch; `anio` = 2000."]
    open(os.path.join(SAL, "COMBINAR.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L[L.index("## All cases, weighted"):]))
    print(f"listo ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
