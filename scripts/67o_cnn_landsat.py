# 67o_cnn_landsat.py
# ¿Una CNN sobre parches de Landsat REAL (reflectancia de superficie, 6 bandas) clasifica mejor las celdas de 30 m que la
# logistica? Entorno cnn (torch, sin sklearn). Los datos los arma 67o_cnn_landsat_prep.py (entorno spot_georef).
#
# Prueba: dejar una CIUDAD afuera. Para cada ciudad evaluada, el tamanio de parche (15 / 31) se
# eligen con una particion interna en 3 grupos de las ciudades de entrenamiento, nunca con la ciudad evaluada; despues se
# entrena con varias semillas. Normalizacion por banda con las ciudades de entrenamiento. Aumentos: giros de 90 grados y
# espejos. Parada temprana con 15 % de los puntos de entrenamiento al azar.
# Variantes: "cnn" (solo el parche) e "hibrida" (parche + las variables tabulares de 67q).
# Sin poligonos: sus celdas no tienen posicion guardada, no hay parche.
# Puntos: se evalua en el MISMO conjunto para todos los modelos = puntos cuyo pixel central tiene dato en el Landsat. Los
# pixeles sin dato del resto del parche se llenan con la media de entrenamiento (0 tras normalizar) y se cuentan.
#
# Salida: final_rules/CNN_LANDSAT.md (+ predicciones en --pred).
# Uso: python scripts/67o_cnn_landsat.py --datos F.npz [--semillas 5] [--hilos 4] [--bench]
import argparse, math, os, time
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
OUT = os.path.join(RAIZ, "final_rules")
CONFIGS = [{"lado": l, "wd": 1e-3} for l in (15, 31)]      # (con 2 weight decay eran ~5 h de CPU a 4 hilos)


def red(ntab, ch=16):
    import torch.nn as nn

    class Net(nn.Module):
        def __init__(s):
            super().__init__()
            cb = lambda i, o: [nn.Conv2d(i, o, 3, padding=1), nn.BatchNorm2d(o), nn.ReLU()]
            s.f = nn.Sequential(*cb(6, ch), *cb(ch, ch), nn.MaxPool2d(2), *cb(ch, 2 * ch), nn.MaxPool2d(2),
                                *cb(2 * ch, 2 * ch), nn.AdaptiveAvgPool2d(3), nn.Flatten())
            s.h = nn.Sequential(nn.Dropout(0.3), nn.Linear(2 * ch * 9 + ntab, 32), nn.ReLU(), nn.Dropout(0.3), nn.Linear(32, 1))

        def forward(s, x, t=None):
            z = s.f(x)
            if t is not None: z = torch.cat([z, t], 1)
            return s.h(z).squeeze(1)
    import torch
    return Net()


def ajustar(Ptr, Ttr, ytr, cfg, seed, max_ep=30, pac=4):
    """Entrena y devuelve f(P, T) -> probabilidad. P: parches ya normalizados (N,6,31,31); T: tabulares normalizadas o None."""
    import torch, torch.nn as nn
    torch.manual_seed(seed); rng = np.random.default_rng(seed)
    l = cfg["lado"]; o = (31 - l) // 2
    P = torch.from_numpy(np.ascontiguousarray(Ptr[:, :, o:o + l, o:o + l]))
    T = None if Ttr is None else torch.from_numpy(Ttr)
    Y = torch.from_numpy(ytr.astype(np.float32))
    n = len(ytr); k = rng.permutation(n); nv = int(0.15 * n); iv, it = k[:nv], k[nv:]
    pos = ytr[it].mean(); wpos, wneg = 0.5 / pos, 0.5 / (1 - pos)
    W = torch.from_numpy(np.where(ytr == 1, wpos, wneg).astype(np.float32))
    m = red(0 if T is None else T.shape[1])
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=cfg["wd"])
    bce = nn.BCEWithLogitsLoss(reduction="none")
    tt = lambda ii: None if T is None else T[ii]
    mejor, est, sin = 1e9, None, 0
    for ep in range(max_ep):
        m.train()
        for b in np.array_split(rng.permutation(it), max(1, len(it) // 128)):
            b = torch.from_numpy(b)
            x = P[b]
            r = int(rng.integers(4)); x = torch.rot90(x, r, (2, 3))
            if rng.random() < 0.5: x = torch.flip(x, (3,))
            loss = (bce(m(x, tt(b)), Y[b]) * W[b]).mean()
            opt.zero_grad(); loss.backward(); opt.step()
        m.eval()
        with torch.no_grad():
            bv = torch.from_numpy(iv)
            lv = float((bce(m(P[bv], tt(bv)), Y[bv]) * W[bv]).mean())
        if lv < mejor - 1e-4:
            mejor, sin = lv, 0; est = {kk: v.clone() for kk, v in m.state_dict().items()}
        else:
            sin += 1
            if sin >= pac: break
    m.load_state_dict(est); m.eval()

    def f(Pte, Tte):
        with torch.no_grad():
            x = torch.from_numpy(np.ascontiguousarray(Pte[:, :, o:o + l, o:o + l]))
            t = None if Tte is None else torch.from_numpy(Tte)
            # promedio de los 8 giros / espejos
            s = 0
            for r in range(4):
                for fl in (False, True):
                    xx = torch.rot90(x, r, (2, 3)); xx = torch.flip(xx, (3,)) if fl else xx
                    s = s + torch.sigmoid(m(xx, t))
            return (s / 8).numpy()
    return f, ep + 1


def normalizar(Praw, ok, tr, X):
    """Bandas: media / desvio de los pixeles con dato de los puntos de entrenamiento; sin dato -> 0. Tabulares igual."""
    Pf = Praw.astype(np.float32) / 10000.0
    out = np.zeros_like(Pf)
    for b in range(6):
        v = Pf[tr, b][ok[tr]]
        mu, sd = v.mean(), v.std() + 1e-6
        out[:, b] = np.where(ok, (Pf[:, b] - mu) / sd, 0.0)
    mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-6
    return out, ((X - mu) / sd).astype(np.float32)


def medidas(p, y, w):                          # igual que 67_final_rules.medidas
    tp = (p == 1) & (y == 1); fp = (p == 1) & (y == 0); fn = (p == 0) & (y == 1)
    return {"aciertos": int((p == y).sum()), "n": int(len(y)), "acierto_area": float(((p == y) * w).sum() / w.sum()),
            "precision_area": float((tp * w).sum() / max(((tp | fp) * w).sum(), 1e-12)),
            "captura_area": float((tp * w).sum() / max(((tp | fn) * w).sum(), 1e-12))}


def signo(u, v):
    """Prueba de signo exacta a dos colas."""
    n = u + v
    if not n: return 1.0
    k = min(u, v)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos", required=True)
    ap.add_argument("--pred", default="")
    ap.add_argument("--semillas", type=int, default=3)
    ap.add_argument("--hilos", type=int, default=4)
    ap.add_argument("--bench", action="store_true")
    A = ap.parse_args()
    import torch
    torch.set_num_threads(A.hilos)
    t0 = time.time()
    d = np.load(A.datos, allow_pickle=True)
    X = d["X"]; y = d["y"]; w = d["w"]; ciudad = d["ciudad"]; anio = d["anio"]; h = d["h"]; hv4 = d["hv4"]
    plog = d["plog"]; capa = d["capa"]; Praw = d["patch"]; estado = d["estado"]
    ok = ~((Praw == -32768) | (Praw == 0)).any(1)                  # pixel con dato en las 6 bandas
    usa = ((estado == 0) | (estado == 3)) & ok[:, 15, 15]          # pixel central con dato
    ciudades = sorted(set(ciudad))
    print(f"{len(y)} puntos; se evaluan {int(usa.sum())}; {len(ciudades)} ciudades")

    if A.bench:
        tr = usa & (ciudad != ciudades[0])
        Pn, Tn = normalizar(Praw, ok, tr, X)
        for cfg in CONFIGS[::2]:
            for hib in (False, True):
                t1 = time.time(); f, ep = ajustar(Pn[tr], Tn[tr] if hib else None, y[tr], cfg, 0)
                print(cfg, hib, f"{time.time() - t1:.0f} s, {ep} epocas")
        return

    def eleccion(s, hib):
        ent = [c for c in ciudades if c != s]
        rng = np.random.default_rng(0); ent = list(rng.permutation(ent)); grupos = [ent[i::3] for i in range(3)]
        sc = []
        for cfg in CONFIGS:
            okc = 0; nn_ = 0
            for g in grupos:
                tr = usa & np.isin(ciudad, [c for c in ent if c not in g]); te = usa & np.isin(ciudad, g)
                Pn, Tn = normalizar(Praw, ok, tr, X)
                f, _ = ajustar(Pn[tr], Tn[tr] if hib else None, y[tr], cfg, 0)
                okc += int(((f(Pn[te], Tn[te] if hib else None) >= 0.5) == y[te]).sum()); nn_ += int(te.sum())
            sc.append(okc / nn_)
        return int(np.argmax(sc)), sc

    VAR = {"cnn": False, "hibrida": True}
    PR = {v: np.full((A.semillas, len(y)), np.nan) for v in VAR}
    elegido = {}
    for s in ciudades:
        te = usa & (ciudad == s); tr = usa & (ciudad != s)
        Pn, Tn = normalizar(Praw, ok, tr, X)
        for v, hib in VAR.items():
            i, sc = eleccion(s, hib); elegido[(v, s)] = (i, sc)
            for k in range(A.semillas):
                f, ep = ajustar(Pn[tr], Tn[tr] if hib else None, y[tr], CONFIGS[i], 100 + k)
                PR[v][k, te] = f(Pn[te], Tn[te] if hib else None)
            print(f"  {s} {v}: {CONFIGS[i]} (interno {', '.join(f'{100 * x:.1f}' for x in sc)}) ({time.time() - t0:.0f} s)")
    if A.pred:
        np.savez_compressed(A.pred, **{v: PR[v] for v in VAR}, usa=usa)

    # ---- informe
    U = 0.5
    pc = lambda a, b: f"{100 * a / b:.1f} %" if b else "-"
    NOM = {"cnn": "CNN (Landsat patch only)", "hibrida": "Hybrid (CNN patch + tabular variables)"}
    acc = {v: [((PR[v][k][usa] >= U).astype(int) == y[usa]).mean() for k in range(A.semillas)] for v in VAR}
    accw = {v: [medidas((PR[v][k][usa] >= U).astype(int), y[usa], w[usa])["acierto_area"] for k in range(A.semillas)] for v in VAR}
    med = {v: int(np.argsort(acc[v])[len(acc[v]) // 2]) for v in VAR}
    pm = {v: (np.nan_to_num(PR[v][med[v]]) >= U).astype(int) for v in VAR}
    pav = {v: (np.nan_to_num(np.nanmean(PR[v], 0)) >= U).astype(int) for v in VAR}
    base = {"H (rules)": h, "h_v4": hv4, "Logistic (points)": (plog >= U).astype(int), "Map layer (region model, removal-only, & h_v4)": capa}
    todos = dict(base); todos.update({NOM[v] + " (median seed)": pm[v] for v in VAR})
    todos.update({NOM[v] + f" (average of {A.semillas} seeds)": pav[v] for v in VAR})
    completo = usa & (estado == 0)

    def tabla(sel):
        L_ = ["| Model | Points right | Area-weighted right | Precision (built) | Capture (built) |", "|---|---|---|---|---|"]
        for nm, p in todos.items():
            m = medidas(p[sel], y[sel], w[sel])
            L_.append(f"| {nm} | {m['aciertos']} / {m['n']} ({pc(m['aciertos'], m['n'])}) | {pc(m['acierto_area'], 1)} "
                      f"| {pc(m['precision_area'], 1)} | {pc(m['captura_area'], 1)} |")
        return L_

    L = ["# CNN on real Landsat reflectance vs logistic · built / not built at 30 m", "",
         f"Generated by `scripts/67o_cnn_landsat.py` ({time.strftime('%Y-%m-%d %H:%M')}) from the points prepared by "
         f"`scripts/67o_cnn_landsat_prep.py`. {len(y)} labelled points in {len(ciudades)} cities, "
         f"{len(set(zip(ciudad, anio)))} city·years. Leave-one-city-out: every model predicts each city having been trained "
         "only on the other cities. Built = probability >= 0.50. Area-weighted = each point weighted by the land its "
         "stratum stands for; precision and capture of built-up are area-weighted.", "",
         "**Imagery**: `outputs/landsat/<box>_v18/landsat_<year>.tif`, 6 bands (blue, green, red, NIR, SWIR1, SWIR2), "
         "surface reflectance, per-pixel median of the clean scenes of the year, on the GISD30 grid. Not the viewer JPEG.", "",
         "**CNN**: 4 conv layers (16-32 channels, batch norm, 2 max-pools), 3x3 adaptive pooling (keeps where the centre is), "
         "dropout, 1 output. Per-band normalisation from the training cities only; augmentation with 90° rotations and "
         "mirror; early stopping on a random 15 % of the training points; class-balanced loss like the logistic; the "
         "prediction averages the 8 rotations / mirrors. The hybrid joins the CNN features with the ~25 tabular variables "
         "of 67q (standardised on the training cities). Settings chosen for each tested city by a 3-group split of the "
         "other cities only (points right), among: " + ", ".join(f"{c['lado']}x{c['lado']} cells, weight decay {c['wd']:g}" for c in CONFIGS) +
         f". Then {A.semillas} seeds; rows show the seed with the median overall points right, and the seed-averaged probability.", "",
         "**No polygons** in the CNN: polygon cells have no stored position, so there is no patch for them. The baselines "
         "here are also points-only (logistic) or as stated.", "",
         "**Logistic** = 67q's logistic trained on ALL labelled points of the other cities (including the few without imagery). "
         "**Map layer** = 67q `--region`: logistic trained on the other labelled cities of the same region (dry / humid), "
         "used only to remove cells from H, and the h_v4 removals on top; scored per point as region model AND H AND h_v4. "
         "(In the real map the model decides only in uncertain cells, h_v3 elsewhere, plus a no-demolition rule across "
         "years; not reproduced here.)", "",
         "## Coverage: points lost", "",
         "| City · year | Points | Scored | Centre outside the raster | Centre pixel without data | Scored with some no-data pixels in the 31x31 patch (filled) |",
         "|---|---|---|---|---|---|"]
    for s, a in sorted(set(zip(ciudad, anio))) + [("All", None)]:
        sel = np.ones(len(y), bool) if s == "All" else (ciudad == s) & (anio == a)
        fuera = int((sel & (estado == 1)).sum()); sincentro = int((sel & ~usa & (estado != 1)).sum())
        rell = int((sel & usa & (estado == 3)).sum())
        L.append(f"| {s if s == 'All' else f'{s} {a}'} | {int(sel.sum())} | {int((sel & usa).sum())} | {fuera} | {sincentro} | {rell} |")
    L += ["", f"No-data = -32768 or 0 in any band. Every model below is scored on the same {int(usa.sum())} points.", "",
          "## Overall", ""] + tabla(usa)
    L += ["", f"Same, only the {int(completo.sum())} points whose whole 31x31 patch has data:", ""] + tabla(completo)
    L += ["", "## Seed spread (overall)", "", "| Model | Points right, each seed | Min-max | Area-weighted right, each seed | Min-max |",
          "|---|---|---|---|---|"]
    for v in VAR:
        L.append(f"| {NOM[v]} | {', '.join(f'{100 * x:.1f}' for x in acc[v])} | {100 * (max(acc[v]) - min(acc[v])):.1f} pts "
                 f"| {', '.join(f'{100 * x:.1f}' for x in accw[v])} | {100 * (max(accw[v]) - min(accw[v])):.1f} pts |")
    L += ["", "## Paired sign tests (points where only one of the two is right)", "",
          "| Comparison | Only first right | Only second right | Net | p (two-sided) |", "|---|---|---|---|---|"]
    lg = base["Logistic (points)"]
    pares = []
    for v in VAR:
        for nm2, p2 in (("Logistic (points)", lg), ("Map layer", capa), ("h_v4", hv4)):
            pares.append((NOM[v] + " (median seed)", pm[v], nm2, p2))
            pares.append((NOM[v] + " (seed average)", pav[v], nm2, p2))
    pares += [("Logistic (points)", lg, "Map layer", capa), ("Map layer", capa, "h_v4", hv4)]
    for n1, p1, n2, p2 in pares:
        r1 = (p1 == y) & usa; r2 = (p2 == y) & usa
        u = int((r1 & ~r2).sum()); v_ = int((r2 & ~r1).sum())
        L.append(f"| {n1} vs {n2} | {u} | {v_} | {u - v_:+d} | {signo(u, v_):.3f} |")
    L += ["", "Seed-by-seed net vs the logistic (points right), to show the test is not one lucky seed:", "",
          "| Model | Net per seed vs logistic |", "|---|---|"]
    for v in VAR:
        nets = []
        for k in range(A.semillas):
            p = (np.nan_to_num(PR[v][k]) >= U).astype(int)
            nets.append(int((((p == y) & usa) & ~((lg == y) & usa)).sum() - (((lg == y) & usa) & ~((p == y) & usa)).sum()))
        L.append(f"| {NOM[v]} | {', '.join(f'{x:+d}' for x in nets)} |")
    cols = list(base) + [NOM[v] for v in VAR]
    preds = list(base.values()) + [pm[v] for v in VAR]
    for titulo, area in (("points right", False), ("area-weighted right", True)):
        L += ["", f"## By city · year: {titulo}", "", "| City · year | Scored | " + " | ".join(cols) + " |",
              "|---|---|" + "---|" * len(cols)]
        for s, a in sorted(set(zip(ciudad, anio))):
            sel = usa & (ciudad == s) & (anio == a)
            if not sel.any(): continue
            cel = [pc(((p[sel] == y[sel]) * w[sel]).sum(), w[sel].sum()) if area else
                   f"{int((p[sel] == y[sel]).sum())} ({pc((p[sel] == y[sel]).sum(), sel.sum())})" for p in preds]
            L.append(f"| {s} {a} | {int(sel.sum())} | " + " | ".join(cel) + " |")
    L += ["", "## Per-city seed spread (points right, min-max over seeds)", "", "| City | " + " | ".join(NOM[v] for v in VAR) + " |",
          "|---|" + "---|" * len(VAR)]
    for s in ciudades:
        sel = usa & (ciudad == s)
        L.append(f"| {s} | " + " | ".join(
            f"{min(r):.1f}-{max(r):.1f} %" for r in [[100 * (((PR[v][k][sel] >= U).astype(int)) == y[sel]).mean()
                                                      for k in range(A.semillas)] for v in VAR]) + " |")
    L += ["", "## Settings chosen by the inner split (inner points right of each setting, in the order listed above)", "",
          "| City left out | " + " | ".join(NOM[v] for v in VAR) + " |", "|---|" + "---|" * len(VAR)]
    for s in ciudades:
        L.append(f"| {s} | " + " | ".join(
            f"{CONFIGS[elegido[(v, s)][0]]['lado']}x{CONFIGS[elegido[(v, s)][0]]['lado']}, wd {CONFIGS[elegido[(v, s)][0]]['wd']:g} "
            f"({', '.join(f'{100 * x:.1f}' for x in elegido[(v, s)][1])})" for v in VAR) + " |")
    L += ["", f"Run time {time.time() - t0:.0f} s, torch {torch.__version__}, {A.hilos} CPU threads."]
    open(os.path.join(OUT, "CNN_LANDSAT.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
