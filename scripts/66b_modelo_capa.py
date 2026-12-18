# 66b_modelo_capa.py
# Capa modelada: un modelo entrenado con las etiquetas a mano de UNA ciudad y un anio (paso 65), aplicado a
# todas las celdas del limite. Es para mirar y comparar, no un producto final.
#
# Modelo: bosque aleatorio (200 arboles, hoja minima 5) con las mismas variables del paso 66. Cada punto pesa
# lo que representa en el marco (N_h / n_h, como en el paso 65), asi la probabilidad queda calibrada a la
# ciudad y no al sobremuestreo de los estratos 2 y 3. Construido = probabilidad >= 0.5.
#
# Salidas
#   docs/visor/datos_h/<slug>/ml_<anio>.png         R = probabilidad x 255 (0 fuera del limite)
#   outputs/spot_validacion/modelo/capas/<slug>_<anio>.png   mapa: Landsat + GISD30 / corregido H / modelo
#   outputs/spot_validacion/modelo/capas/resumen.csv         km2 de cada capa y la estimacion de las etiquetas
#
# Uso: python scripts/66b_modelo_capa.py --slugs salta_v21,corrientes_v18 --anio 1990
import argparse, importlib.util, json, os, sys
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)


def cargar(nombre, archivo):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, archivo))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


M66 = cargar("m66", "66_validacion_modelo.py")
M65 = cargar("m65", "65_validacion.py")
OUT = os.path.join(RAIZ, "outputs", "spot_validacion", "modelo", "capas")
NO_VARS = ("corregido", "esa_cobertura")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slugs", default="salta_v21,corrientes_v18")
    ap.add_argument("--anio", type=int, default=1990)
    A = ap.parse_args()
    from sklearn.ensemble import RandomForestClassifier
    import pandas as pd
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    os.makedirs(OUT, exist_ok=True)
    filas_res = []
    for slug in A.slugs.split(","):
        C = M66.capas(slug, A.anio)
        P, est = M66.puntos(slug, A.anio)
        n_h = {}
        for p in P: n_h[p[1]] = n_h.get(p[1], 0) + 1
        VARS = [k for k in C if k not in NO_VARS]
        X = np.array([[float(C[k][f, c]) for k in VARS] for (_, e, f, c, _, _, _) in P], np.float32)
        y = np.array([1 if p[6] == "built" else 0 for p in P])
        w = np.array([est[p[1]] / n_h[p[1]] for p in P])
        rf = RandomForestClassifier(n_estimators=200, min_samples_leaf=5, random_state=0, n_jobs=-1)
        rf.fit(X, y, sample_weight=w)
        a, _, (W, Hh), lim = M65.grilla(slug)
        idx = np.flatnonzero(lim.ravel())
        prob = np.zeros(W * Hh, np.float32)
        for i0 in range(0, len(idx), 500_000):
            ii = idx[i0:i0 + 500_000]
            Xc = np.column_stack([np.asarray(C[k], np.float32).ravel()[ii] for k in VARS])
            prob[ii] = rf.predict_proba(Xc)[:, 1]
        prob = prob.reshape(Hh, W)
        r = (np.clip(prob, 0, 1) * 255).round().astype(np.uint8)
        Image.fromarray(np.dstack([r, np.zeros_like(r), np.zeros_like(r)]), "RGB").save(
            os.path.join(RAIZ, "docs", "visor", "datos_h", slug, f"ml_{A.anio}.png"), optimize=True)

        f_km2 = a["km_pix"][str(A.anio)]["f"]
        g = (C["gisd30"] > 0) & lim; h = (C["corregido"] > 0) & lim; m = (prob >= 0.5) & lim
        ref = json.load(open(os.path.join(RAIZ, "paper", "resultados", "spot", f"{slug}_{A.anio}.json"), encoding="utf-8")) \
            if os.path.exists(os.path.join(RAIZ, "paper", "resultados", "spot", f"{slug}_{A.anio}.json")) else {}
        fila = dict(slug=slug, anio=A.anio, puntos=len(y), puntos_construidos=int(y.sum()),
                    gisd30_km2=g.sum() * f_km2, corregido_H_km2=h.sum() * f_km2, modelo_km2=m.sum() * f_km2,
                    modelo_suma_prob_km2=float(prob[lim].sum()) * f_km2,
                    etiquetas_km2=ref.get("ref_construido_km2"), etiquetas_ic95=ref.get("ref_construido_km2_ic95"))
        filas_res.append(fila)
        print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in fila.items()})

        # mapa: recorte a las celdas construidas por alguna capa + 2 km
        cual = g | h | m
        rr, cc = np.nonzero(cual)
        pad = int(2000 / (np.sqrt(f_km2) * 1000))
        r0, r1 = max(0, rr.min() - pad), min(Hh, rr.max() + pad); c0, c1 = max(0, cc.min() - pad), min(W, cc.max() + pad)
        fondo = np.asarray(Image.open(os.path.join(RAIZ, "docs", "visor", "datos_v18", slug, f"landsat_{A.anio}.jpg")).convert("RGB"))[r0:r1, c0:c1]
        fig, ax = plt.subplots(1, 3, figsize=(18, 7.5))
        for k, (nom, capa, col) in enumerate((("GISD30", g, (220, 50, 32)), ("Corrected (rules H)", h, (120, 60, 200)),
                                              ("Model from your labels", m, (255, 200, 0)))):
            im = fondo.astype(np.float32) * 0.75
            sel = capa[r0:r1, c0:c1]
            im[sel] = 0.35 * im[sel] + 0.65 * np.array(col, np.float32)
            ax[k].imshow(im.astype(np.uint8)); ax[k].set_axis_off()
            ax[k].set_title(f"{nom}: {capa.sum() * f_km2:,.1f} km²", fontsize=13)
        et = fila["etiquetas_km2"]
        fig.suptitle(f"{a.get('nombre', slug)} · {A.anio} · built-up from your {len(y)} labels: "
                     + (f"{et:,.1f} km²" if et is not None else "n/a"), fontsize=14)
        plt.tight_layout(rect=(0, 0, 1, 0.95))
        plt.savefig(os.path.join(OUT, f"{slug}_{A.anio}.png"), dpi=80); plt.close(fig)
    pd.DataFrame(filas_res).to_csv(os.path.join(OUT, "resumen.csv"), index=False)


if __name__ == "__main__":
    main()
