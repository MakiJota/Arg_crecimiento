# 67o_cnn_landsat_prep.py
# Preparacion de la prueba CNN sobre Landsat REAL (reflectancia de superficie), entorno spot_georef (rasterio + sklearn).
# El entrenamiento va en 67o_cnn_landsat.py, entorno cnn (torch).
#
# Para cada punto etiquetado (mismo orden que 67q.caso): variables tabulares, etiqueta, peso de area, H, h_v4,
# y un parche de 31x31 celdas de outputs/landsat/<caja>/landsat_<anio>.tif (6 bandas, reflectancia x10000, Int16,
# EPSG:4326 en la grilla de GISD30). La caja es el nombre base + _v18 (cordoba_v21 -> cordoba_v18).
# Cobertura: se marca cada punto como completo, fuera del raster, parche cortado por el borde o con pixeles sin dato
# (nodata o 0 en alguna banda); nunca se descarta en silencio.
# Lineas de base, prueba dejando una ciudad afuera:
#   logistica   = 67q (todos los puntos de las otras ciudades, sin poligonos)
#   capa_mapa   = modelo por region de 67q (--region: logistica entrenada con las OTRAS ciudades de la misma region seca /
#                 humeda), solo saca de H, y ademas las remociones de h_v4: por punto, reg & H & h_v4.
#                 (Simplificacion: en el mapa, fuera de las celdas inciertas queda h_v3 y no se aplica la regla sin
#                 demoliciones entre anios.)
# Cache: una COPIA de final_rules/cache (--cache).
# Salida: --salida (npz).  Uso: python scripts/67o_cnn_landsat_prep.py --cache DIR --salida F.npz
import argparse, importlib.util, os, shutil, tempfile, time
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
OUT = os.path.join(RAIZ, "final_rules")
R = 15                                         # medio lado: parche de 31x31


def cargar(nombre, archivo):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(AQUI, archivo))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def caja(slug):
    return slug.rsplit("_v", 1)[0] + "_v18"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default="")
    ap.add_argument("--salida", required=True)
    A = ap.parse_args()
    import pandas as pd, rasterio
    from PIL import Image
    t0 = time.time()
    Q = cargar("q67", "67q_logistica_rapida.py"); FR, M66 = Q.FR, Q.M66
    if not A.cache:
        A.cache = os.path.join(tempfile.mkdtemp(prefix="cache67o_"), "cache")
        shutil.copytree(os.path.join(OUT, "cache"), A.cache)
    Q.CACHE = A.cache
    pts, hv4, PAT, EST = [], [], [], []
    for slug, anio in FR.casos():
        a, _ = Q.caso(slug, anio, t0); pts += a
        P, _ = M66.puntos(slug, anio); assert len(P) == len(a)
        Rh = np.asarray(Image.open(os.path.join(RAIZ, "docs", "visor", "datos_h", slug, "hv4.png")).convert("RGB"))[..., 0]
        bit = {1990: 1, 2000: 2, 2010: 4, 2020: 8}[anio]
        hv4 += [int((Rh[f, c] & bit) > 0) for _, _, f, c, _, _, _ in P]
        tif = os.path.join(RAIZ, "outputs", "landsat", caja(slug), f"landsat_{anio}.tif")
        pat = np.zeros((len(P), 6, 2 * R + 1, 2 * R + 1), np.int16); est = np.zeros(len(P), np.int8)
        if not os.path.exists(tif):
            est[:] = 4; print(f"  {slug} {anio}: falta {tif}")
        else:
            with rasterio.open(tif) as r:
                B = r.read(); nd = r.nodata
                for i, (_, _, _, _, lon, lat, _) in enumerate(P):
                    fi, ci = r.index(lon, lat)
                    if not (0 <= fi < r.height and 0 <= ci < r.width):
                        est[i] = 1; continue                      # fuera del raster
                    if fi - R < 0 or ci - R < 0 or fi + R >= r.height or ci + R >= r.width:
                        est[i] = 2; continue                      # parche cortado por el borde
                    p = B[:, fi - R:fi + R + 1, ci - R:ci + R + 1]
                    if ((p == nd) | (p == 0)).any():
                        est[i] = 3                                # nodata / cero dentro del parche
                    pat[i] = p
                del B
        PAT.append(pat); EST.append(est)
        print(f"  {slug} {anio}: {len(P)} puntos, completos {int((est == 0).sum())}, fuera {int((est == 1).sum())}, "
              f"borde {int((est == 2).sum())}, sin dato {int((est == 3).sum())} ({time.time() - t0:.0f} s)")
    D = pd.DataFrame(pts)
    VARS = [k for k in D.columns if k not in ("slug", "anio", "estrato", "y", "peso", "lejos_pol") + Q.EXCL]
    X = D[VARS].values.astype(np.float32); y = D["y"].values; ciudad = D["slug"].values
    h = (D["corregido"].values > 0).astype(int); hv4 = np.array(hv4)
    mk = FR.modelos()["logistica"]
    plog = np.zeros(len(y)); preg = np.full(len(y), np.nan)
    seca = np.array([c in FR.SECAS for c in ciudad])
    for s in sorted(set(ciudad)):
        te = ciudad == s
        m = mk(); m.fit(X[~te], y[~te]); plog[te] = m.predict_proba(X[te])[:, 1]
        tr = ~te & (seca == seca[te][0])
        if len(set(ciudad[tr])):
            m = mk(); m.fit(X[tr], y[tr]); preg[te] = m.predict_proba(X[te])[:, 1]
    capa = ((preg >= 0.5) & (h == 1) & (hv4 == 1)).astype(int)
    print("ciudades sin otra ciudad de su region (capa_mapa = NaN):", sorted(set(ciudad[np.isnan(preg)])))
    np.savez_compressed(A.salida, X=X, vars=np.array(VARS), y=y, w=D["peso"].values, ciudad=ciudad, anio=D["anio"].values,
                        h=h, hv4=hv4, plog=plog, preg=preg, capa=capa, seca=seca, patch=np.concatenate(PAT),
                        estado=np.concatenate(EST))
    print(f"listo: {A.salida} ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
