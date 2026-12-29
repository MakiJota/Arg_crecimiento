# 68c · Capa "mezcla" para el visor (usuario, 2026-12-27: "can i see this one in the visor?"). Exploratorio.
#
# Mezcla = la combinacion que menos error total dio en 68b (km2 del marco SPOT, ponderado por estrato):
#   dentro de H o GISD30: voto, construido si al menos 2 de h_v7, W_edge (WSF + huecos + borde) y H lo dicen;
#   fuera de H y GISD30:  regresion logistica sobre las capas y su vecindario (mismos rasgos que 68b), entrenada con
#                         TODOS los puntos etiquetados de 1990 y 2000, pesados por estrato; construido si p >= 0,5.
#   sin demoliciones: lo construido en 1990 sigue en 2000. Todo dentro del limite final (v21).
# 2010 y 2020 (usuario, 2026-12-27: "vote only"): solo el voto dentro de H o GISD30, SIN logistica (no hay etiquetas
# de esos anios, y la capa ML de 2010/2020 se dejo de lado); lo de 2000 sigue (sin demoliciones), incluido lo que la
# logistica sumo en 2000. Etiquetas solo hay de 1990 y 2000. En 68b la logistica se midio dejando una ciudad afuera; aca se entrena
# con todas, para el mapa. El corte dentro / fuera y el voto se eligieron despues de ver los resultados de 68b, asi
# que su mejora esta un poco inflada.
#
# Salida: docs/visor/datos_h/<slug>/mix.png (R: bits 1/2/4/8 = 1990/2000/2010/2020) y indice_h.json aglos[slug].mix.km2
# ({anio: [h_v7, mezcla]} dentro del limite). El visor (57h) la muestra como capa de la leyenda.
# Uso: python scripts/68c_mezcla_capa.py [--slugs a,b] [--umbral 0.5]   (--umbral: p desde la que la logistica dice construido)
import importlib.util, json, os, sys, time
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("c68b", os.path.join(AQUI, "68b_combinar.py")); B = importlib.util.module_from_spec(sp); sp.loader.exec_module(B)
DH = B.DH; PI = os.path.join(DH, "indice_h.json")
BITY = {1990: 1, 2000: 2, 2010: 4, 2020: 8}


def main():
    t0 = time.time(); sys.stdout.reconfigure(encoding="utf-8")
    filas, CAPAS, VEC = B.tabla(); FEAT = B.rasgos(VEC)
    X = np.array([[float(f[k]) if k != "anio" else float(f["anio"] == 2000) for k in FEAT] for f in filas])
    y = np.array([f["y"] for f in filas]); w = np.array([f["peso"] for f in filas])
    mod = B.logistica().fit(X, y, logisticregression__sample_weight=w)
    print(f"logistica entrenada con {len(y):,} puntos ({time.time() - t0:.0f} s)", flush=True)

    IH = json.load(open(PI, encoding="utf-8")); ih = IH["aglos"]
    slugs = sys.argv[sys.argv.index("--slugs") + 1].split(",") if "--slugs" in sys.argv else sorted(ih)
    for slug in slugs:
        R = None; km = {}; prev = None
        for anio, C, V, lim in B.capas(slug, ih, 2020):
            dentro = C["H"] | C["GISD30"]
            out = C["voto(h_v7,W_edge,H)"] & dentro
            fuera = lim & ~dentro if anio <= 2000 else np.zeros_like(lim); ii = np.flatnonzero(fuera.ravel())
            for k0 in range(0, len(ii), 500_000):            # por tramos, para no llenar la memoria en Buenos Aires
                j = ii[k0:k0 + 500_000]
                Xm = np.column_stack([C[k].ravel()[j].astype(np.float32) if k in C else
                                      (V[k].ravel()[j].astype(np.float32) if k in V else np.full(len(j), float(anio == 2000), np.float32))
                                      for k in FEAT])
                out.ravel()[j[mod.predict_proba(Xm)[:, 1] >= B.UMBRAL]] = True
            out &= lim
            if prev is not None: out |= prev
            prev = out
            if R is None: R = np.zeros(out.shape, np.uint8)
            R[out] |= BITY[anio]
            f = ih[slug]["km_pix"][str(anio)]["f"]
            km[str(anio)] = [round(float(C["h_v7"].sum() * f), 2), round(float(out.sum() * f), 2)]
        Image.fromarray(np.dstack([R, np.zeros_like(R), np.zeros_like(R)]), "RGB").save(os.path.join(DH, slug, "mix.png"), optimize=True)
        ih[slug]["mix"] = {"km2": km}
        print(f"{slug}: h_v7 / mezcla km2 {km} ({time.time() - t0:.0f} s)", flush=True)
    json.dump(IH, open(PI, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"listo ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
