# 67n_red_neuronal.py
# ¿Una red neuronal clasifica mejor las celdas de 30 m (construido / no construido) que la logistica del paso 67q?
#
# Prueba justa, la misma del 67q: dejar una CIUDAD afuera (cada ciudad se predice con un modelo entrenado solo con las
# otras). Los poligonos de entrenamiento solo entrenan, nunca se evaluan, y se usan solo los de las otras ciudades,
# rebajados como en 67q.con_poligonos (todas las celdas de poligono juntas pesan lo mismo que los puntos).
#
# Modelos: H (reglas), h_v4 (docs/visor/datos_h/<slug>/hv4.png), logistica (67q), logistica + poligonos,
#   MLP (sklearn MLPClassifier; no hay torch en el entorno) con y sin poligonos, y MLP con un parche 9x9 de la imagen
#   Landsat del visor (composicion RGB de visualizacion, NO reflectancia; no es una CNN: el parche entra aplanado).
# Hiperparametros del MLP: se eligen DENTRO de las ciudades de entrenamiento (dejar una ciudad afuera interno), nunca con
#   la ciudad evaluada. Despues se ajusta con varias semillas para medir la dispersion.
#
# Cache: usa una COPIA de final_rules/cache (--cache; por defecto una carpeta temporal nueva), para no escribir la real.
# Salida: final_rules/RED_NEURONAL.md
# Uso: python scripts/67n_red_neuronal.py [--cache DIR] [--semillas 5] [--jobs 4] [--sin-parche]
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"                       # cada ajuste en un hilo; el paralelismo lo da joblib (<= --jobs)
import argparse, importlib.util, shutil, tempfile, time
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
OUT = os.path.join(RAIZ, "final_rules")

CONFIGS = [{"h": h, "alpha": a} for h in ((16,), (32, 16), (64, 32)) for a in (1e-3, 1e-1)]
PARCHE = 9


def cargar(nombre, archivo):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, archivo))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def pesos(ya, nP=0, yPa=None):
    """Pesos como la logistica de 67q: poligonos rebajados (en total = puntos) y clases balanceadas (sobre filas)."""
    yv = ya if not nP else np.concatenate([ya, yPa])
    sw = np.ones(len(ya)) if not nP else np.concatenate([np.ones(len(ya)), np.full(nP, len(ya) / nP)])
    n = len(yv); cw = {c: n / (2 * max((yv == c).sum(), 1)) for c in (0, 1)}
    sw = sw * np.where(yv == 1, cw[1], cw[0])
    return yv, sw / sw.mean()


def ajustar_mlp(cfg, seed, Xa, ya, XPa=None, yPa=None):
    from sklearn.neural_network import MLPClassifier
    from sklearn.preprocessing import StandardScaler
    nP = 0 if XPa is None else len(yPa)
    X = Xa if not nP else np.vstack([Xa, XPa])
    yv, sw = pesos(ya, nP, yPa)
    sc = StandardScaler().fit(X)
    m = MLPClassifier(hidden_layer_sizes=cfg["h"], alpha=cfg["alpha"], early_stopping=True, validation_fraction=0.15,
                      n_iter_no_change=15, max_iter=400, batch_size=256, learning_rate_init=1e-3, random_state=seed)
    m.fit(sc.transform(X), yv, sample_weight=sw)
    return lambda Z: m.predict_proba(sc.transform(Z))[:, 1]


def ajustar_log(mk, Xa, ya, XPa=None, yPa=None, Q=None):
    if XPa is None:
        m = mk(); m.fit(Xa, ya)
    else:
        m = Q.con_poligonos(mk, Xa, ya, XPa, yPa)
    return lambda Z: m.predict_proba(Z)[:, 1]


def interno(cfg, X, y, ciudad, XP, yP, ciudadP, entrenar, usar_pol):
    """Acierto (puntos) de cfg en dejar-una-ciudad-afuera DENTRO de las ciudades de entrenamiento."""
    ok = n = 0
    for s in entrenar:
        tr = np.isin(ciudad, [c for c in entrenar if c != s]); te = ciudad == s
        if usar_pol:
            sp = np.isin(ciudadP, [c for c in entrenar if c != s])
            f = ajustar_mlp(cfg, 0, X[tr], y[tr], XP[sp], yP[sp])
        else:
            f = ajustar_mlp(cfg, 0, X[tr], y[tr])
        ok += int(((f(X[te]) >= 0.5) == y[te]).sum()); n += int(te.sum())
    return ok / n


def parches(slug, anio, P, k=PARCHE):
    from PIL import Image
    f = os.path.join(RAIZ, "docs", "visor", "datos_v18", slug, f"landsat_{anio}.jpg")
    if not os.path.exists(f):
        return None
    im = np.asarray(Image.open(f).convert("RGB"), np.float32) / 255.0
    r = k // 2; im = np.pad(im, ((r, r), (r, r), (0, 0)), mode="edge")
    return np.stack([im[fi:fi + k, ci:ci + k].ravel() for _, _, fi, ci, _, _, _ in P])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default="", help="copia de final_rules/cache donde leer y escribir (por defecto, temporal)")
    ap.add_argument("--semillas", type=int, default=5)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--sin-parche", action="store_true")
    ap.add_argument("--celdas-mlp", type=int, default=50000, help="celdas de poligono (al azar) para el MLP")
    A = ap.parse_args()
    from joblib import Parallel, delayed
    from PIL import Image
    import pandas as pd
    t0 = time.time()
    Q = cargar("q67", "67q_logistica_rapida.py"); FR, M66 = Q.FR, Q.M66
    if not A.cache:
        A.cache = os.path.join(tempfile.mkdtemp(prefix="cache67n_"), "cache")
        shutil.copytree(os.path.join(OUT, "cache"), A.cache)
    Q.CACHE = A.cache
    print("cache:", Q.CACHE)

    # ---- datos (igual que 67q.main) + h_v4 y parches por punto
    CASOS = FR.casos()
    pts, pols, hv4, PAR = [], [], [], []
    for slug, anio in CASOS:
        a, b = Q.caso(slug, anio, t0); pts += a; pols.append(b)
        P, _ = M66.puntos(slug, anio)
        assert len(P) == len(a), (slug, anio)
        R = np.asarray(Image.open(os.path.join(RAIZ, "docs", "visor", "datos_h", slug, "hv4.png")).convert("RGB"))[..., 0]
        bit = {1990: 1, 2000: 2, 2010: 4, 2020: 8}[anio]
        hv4 += [int((R[f, c] & bit) > 0) for _, _, f, c, _, _, _ in P]
        pa = None if A.sin_parche else parches(slug, anio, P)
        PAR.append(pa if pa is not None else np.full((len(P), 3 * PARCHE * PARCHE), np.nan, np.float32))
    D = pd.DataFrame(pts)
    VARS = [k for k in D.columns if k not in ("slug", "anio", "estrato", "y", "peso", "lejos_pol") + Q.EXCL]
    X = D[VARS].values.astype(np.float32); y = D["y"].values; w = D["peso"].values
    ciudad = D["slug"].values; anio = D["anio"].values
    h = (D["corregido"].values > 0).astype(int); hv4 = np.array(hv4)
    XPs, yPs, cP = [], [], []
    for yy, M, cols, s_, a_ in pols:
        if not len(yy): continue
        ix = [cols.index(v) for v in VARS]
        XPs.append(M[:, ix]); yPs.append(yy); cP += [s_] * len(yy)
    XP = np.vstack(XPs) if XPs else np.zeros((0, len(VARS)), np.float32)
    yP = np.concatenate(yPs) if yPs else np.zeros(0, int); ciudadP = np.array(cP)
    PAR = np.vstack(PAR); hay_par = ~np.isnan(PAR).any(1)
    XPAR = np.hstack([X, np.nan_to_num(PAR)])
    ciudades = sorted(set(ciudad))
    # MLP: muestra al azar de las celdas de poligono (misma para todos los ajustes); con el rebaje pesan igual en total
    kP = np.random.default_rng(11).permutation(len(yP))[:A.celdas_mlp]
    XPm, yPm, ciudadPm = XP[kP], yP[kP], ciudadP[kP]
    print(f"{len(y)} puntos, {len(VARS)} variables, {len(yP)} celdas de poligono, {len(ciudades)} ciudades ({time.time() - t0:.0f} s)")

    # ---- logistica (67q)
    mk = FR.modelos()["logistica"]
    plog = np.zeros(len(y)); plogp = np.zeros(len(y))
    for s in ciudades:
        te = ciudad == s; sp = ciudadP != s
        plog[te] = ajustar_log(mk, X[~te], y[~te])(X[te])
        plogp[te] = ajustar_log(mk, X[~te], y[~te], XP[sp], yP[sp], Q)(X[te])
    print(f"logistica lista ({time.time() - t0:.0f} s)")

    # ---- MLP: eleccion interna por ciudad evaluada y variante, en paralelo
    variantes = {"mlp": (X, False), "mlp_pol": (X, True)}
    if not A.sin_parche and hay_par.all():
        variantes["mlp_parche"] = (XPAR, False)
    elif not A.sin_parche:
        print(f"parche: {int((~hay_par).sum())} puntos sin imagen; la variante con parche se evalua sin ellos")
        variantes["mlp_parche"] = (XPAR, False)
    tareas = [(v, s, i) for v in variantes for s in ciudades for i in range(len(CONFIGS))]

    def corre(v, s, i):
        Xv, up = variantes[v]
        ok_ = hay_par if v == "mlp_parche" else np.ones(len(y), bool)
        ent = [c for c in ciudades if c != s and (ok_ & (ciudad == c)).any()]
        m = ok_
        return interno(CONFIGS[i], Xv[m], y[m], ciudad[m], XPm, yPm, ciudadPm, ent, up)

    res = Parallel(n_jobs=A.jobs, verbose=5)(delayed(corre)(*t) for t in tareas)
    elegido = {}
    for v in variantes:
        for s in ciudades:
            sc = [res[tareas.index((v, s, i))] for i in range(len(CONFIGS))]
            elegido[(v, s)] = int(np.argmax(sc))
    print(f"eleccion interna lista ({time.time() - t0:.0f} s)")

    def final(v, s, seed):
        Xv, up = variantes[v]
        ok_ = hay_par if v == "mlp_parche" else np.ones(len(y), bool)
        te = ciudad == s; tr = ~te & ok_
        cfg = CONFIGS[elegido[(v, s)]]
        f = ajustar_mlp(cfg, seed, Xv[tr], y[tr], XPm[ciudadPm != s], yPm[ciudadPm != s]) if up else ajustar_mlp(cfg, seed, Xv[tr], y[tr])
        return v, s, seed, f(Xv[te])

    tf = [(v, s, k) for v in variantes for s in ciudades for k in range(A.semillas)]
    out = Parallel(n_jobs=A.jobs)(delayed(final)(*t) for t in tf)
    PR = {v: np.zeros((A.semillas, len(y))) for v in variantes}
    for v, s, k, p in out:
        PR[v][k, ciudad == s] = p
    print(f"ajustes finales listos ({time.time() - t0:.0f} s)")

    # ---- informe
    pc = lambda a, b: f"{100 * a / b:.1f} %" if b else "-"
    U = 0.5
    base = {"H (rules)": h, "h_v4": hv4, "Logistic": (plog >= U).astype(int), "Logistic + polygons": (plogp >= U).astype(int)}
    NOMV = {"mlp": "MLP", "mlp_pol": "MLP + polygons", "mlp_parche": f"MLP + {PARCHE}x{PARCHE} Landsat RGB patch"}
    todos = np.ones(len(y), bool)
    sel_par = hay_par

    def fila(nom, p, sel):
        m = FR.medidas(p[sel], y[sel], w[sel])
        return (f"| {nom} | {m['aciertos']} / {m['n']} ({pc(m['aciertos'], m['n'])}) | {pc(m['acierto_area'], 1)} "
                f"| {pc(m['precision_area'], 1)} | {pc(m['captura_area'], 1)} |")

    L = ["# Neural network vs logistic regression · built / not built at 30 m", "",
         f"Generated by `scripts/67n_red_neuronal.py` ({time.strftime('%Y-%m-%d %H:%M')}). {len(y)} labelled points in "
         f"{len(ciudades)} cities, {len(set(zip(ciudad, anio)))} city·years; {len(yP)} polygon cells ({int(yP.sum())} built), "
         "used only to train, only from the OTHER cities, and down-weighted so that together they weigh as much as the points "
         "(as `67q.con_poligonos`). Leave-one-city-out: each city is predicted by models trained only on the other cities. "
         "Built = probability >= 0.50. Area-weighted = each point weighted by the land its stratum stands for. "
         "Precision = of the area called built, share really built; capture = of the real built area, share called built "
         "(both area-weighted).", "",
         "MLP = scikit-learn `MLPClassifier` (PyTorch is not installed), standardized inputs, early stopping, class-balanced "
         "sample weights like the logistic. Settings chosen per tested city by an inner leave-one-city-out over the training "
         "cities only (points right), among: " + ", ".join(f"{c['h']} alpha {c['alpha']:g}" for c in CONFIGS) +
         f". Then refit with {A.semillas} random seeds; MLP rows show the seed whose overall points-right is the median, "
         "plus the spread and the seed-averaged probability.", ""]
    L += [f"The MLP + polygons fits use a fixed random sample of {len(yPm)} of the {len(yP)} polygon cells (to keep CPU low); "
          "down-weighted the same way, so together they still weigh as much as the points. The logistic uses all cells.", ""]
    if "mlp_parche" in variantes:
        L += [f"The patch variant adds the {PARCHE}x{PARCHE} cells around each point from the viewer's Landsat colour composite "
              "(`docs/visor/datos_v18/<slug>/landsat_<year>.jpg`, the RGB **display** image, not reflectance), flattened. It is "
              "an MLP on pixels, not a CNN (no deep-learning library in the environment). Points only, no polygon cells "
              f"(their positions are not cached). Points without an image: {int((~hay_par).sum())}.", ""]

    # mediana por semilla
    acc_sem = {v: [(((PR[v][k] >= U).astype(int) == y)[todos]).mean() for k in range(A.semillas)] for v in variantes}
    accw_sem = {v: [FR.medidas((PR[v][k] >= U).astype(int), y, w)["acierto_area"] for k in range(A.semillas)] for v in variantes}
    med = {v: int(np.argsort(acc_sem[v])[len(acc_sem[v]) // 2]) for v in variantes}
    pm = {v: (PR[v][med[v]] >= U).astype(int) for v in variantes}
    pavg = {v: (PR[v].mean(0) >= U).astype(int) for v in variantes}

    L += ["## Overall (all cities pooled)", "",
          "| Model | Points right | Area-weighted right | Precision (built) | Capture (built) |", "|---|---|---|---|---|"]
    for k_, p in base.items(): L.append(fila(k_, p, todos))
    for v in variantes:
        sel = sel_par if v == "mlp_parche" else todos
        L.append(fila(NOMV[v] + " (median seed)", pm[v], sel))
        L.append(fila(NOMV[v] + f" (average of {A.semillas} seeds)", pavg[v], sel))
    if "mlp_parche" in variantes and not hay_par.all():
        L += ["", f"Same table restricted to the {int(hay_par.sum())} points with an image:", "",
              "| Model | Points right | Area-weighted right | Precision (built) | Capture (built) |", "|---|---|---|---|---|"]
        for k_, p in base.items(): L.append(fila(k_, p, hay_par))
        L.append(fila(NOMV["mlp_parche"] + " (median seed)", pm["mlp_parche"], hay_par))

    L += ["", "## Seed spread (overall)", "",
          "| Model | Points right, each seed | Min-max | Area-weighted right, each seed | Min-max |", "|---|---|---|---|---|"]
    for v in variantes:
        a_, b_ = acc_sem[v], accw_sem[v]
        L.append(f"| {NOMV[v]} | {', '.join(f'{100 * x:.1f}' for x in a_)} | {100 * (max(a_) - min(a_)):.1f} pts "
                 f"| {', '.join(f'{100 * x:.1f}' for x in b_)} | {100 * (max(b_) - min(b_)):.1f} pts |")

    L += ["", "## Paired: points where only one of the two is right", "",
          "Same points, same leave-one-city-out. A sign test on these discordant points says whether the difference is "
          "more than chance (two-sided p).", "",
          "| Comparison | Only first right | Only second right | Net | p |", "|---|---|---|---|---|"]
    from scipy.stats import binomtest
    def par(n1, a1, n2, a2, sel):
        r1 = (a1 == y) & sel; r2 = (a2 == y) & sel
        u = int((r1 & ~r2).sum()); v_ = int((r2 & ~r1).sum())
        p = binomtest(u, u + v_, 0.5).pvalue if u + v_ else 1.0
        L.append(f"| {n1} vs {n2} | {u} | {v_} | {u - v_:+d} | {p:.3f} |")
    lg, lgp = base["Logistic"], base["Logistic + polygons"]
    par("MLP (median seed)", pm["mlp"], "Logistic", lg, todos)
    par("MLP + polygons (median seed)", pm["mlp_pol"], "Logistic + polygons", lgp, todos)
    par("MLP + polygons (median seed)", pm["mlp_pol"], "Logistic", lg, todos)
    par("Logistic + polygons", lgp, "Logistic", lg, todos)
    par("Logistic", lg, "H (rules)", h, todos)
    par("Logistic", lg, "h_v4", hv4, todos)
    par("MLP (median seed)", pm["mlp"], "h_v4", hv4, todos)
    if "mlp_parche" in variantes:
        par(NOMV["mlp_parche"] + " (median seed)", pm["mlp_parche"], "Logistic", lg, sel_par)

    cols = list(base) + [NOMV[v] for v in variantes]
    preds = list(base.values()) + [pm[v] for v in variantes]
    for titulo, area in (("points right", False), ("area-weighted right", True)):
        L += ["", f"## By city · year: {titulo}", "",
              "| City · year | Points | " + " | ".join(cols) + " |", "|---|---|" + "---|" * len(cols)]
        for s, a in sorted(set(zip(ciudad, anio))):
            sel = (ciudad == s) & (anio == a)
            cel = []
            for nm, p in zip(cols, preds):
                ss = sel & sel_par if "patch" in nm else sel
                if not ss.any(): cel.append("-"); continue
                if area:
                    cel.append(pc(((p[ss] == y[ss]) * w[ss]).sum(), w[ss].sum()))
                else:
                    cel.append(f"{int((p[ss] == y[ss]).sum())} ({pc((p[ss] == y[ss]).sum(), ss.sum())})")
            L.append(f"| {s} {a} | {int(sel.sum())} | " + " | ".join(cel) + " |")

    L += ["", "## MLP per-city seed spread (points right, min-max over seeds)", "",
          "| City | " + " | ".join(NOMV[v] for v in variantes) + " |", "|---|" + "---|" * len(variantes)]
    for s in ciudades:
        sel = ciudad == s; cel = []
        for v in variantes:
            ss = sel & sel_par if v == "mlp_parche" else sel
            if not ss.any(): cel.append("-"); continue
            r = [100 * (((PR[v][k][ss] >= U).astype(int)) == y[ss]).mean() for k in range(A.semillas)]
            cel.append(f"{min(r):.1f}-{max(r):.1f} %")
        L.append(f"| {s} | " + " | ".join(cel) + " |")

    L += ["", "## Settings chosen by the inner split", "", "| City left out | " + " | ".join(NOMV[v] for v in variantes) + " |",
          "|---|" + "---|" * len(variantes)]
    for s in ciudades:
        L.append(f"| {s} | " + " | ".join(f"{CONFIGS[elegido[(v, s)]]['h']} a={CONFIGS[elegido[(v, s)]]['alpha']:g}" for v in variantes) + " |")
    L += ["", f"Run time {time.time() - t0:.0f} s."]
    open(os.path.join(OUT, "RED_NEURONAL.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
