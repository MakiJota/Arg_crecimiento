# -*- coding: utf-8 -*-
"""Paso 64 · Muestra estratificada para validar 1990 con SPOT (Salta) y pagina para etiquetarla.

Referencia independiente: SPOT-2 HRV pancromatico 10 m, mayo y julio de 1990, corregistrado a
Landsat (pasos 25-27, RMSE 10-14 m). Unidad de evaluacion: la celda de 30 m de la grilla del
corrector (visor H, salta_v21), dentro del limite final v21.

Estratos (1990), sobre GISD30 original (G) y corregido (C):
  1 G y C construidos          2 agregado (C y no G)        3 quitado (G y no C)
  4 ninguno, a <= 1 km de C    5 ninguno, a mas de 1 km
Muestra aleatoria simple dentro de cada estrato (semilla fija), solo celdas con dato SPOT.
Disenio y estimadores: Olofsson et al. 2014 (RSE 148:42-57); el paso 64b estima exactitudes
ponderando por el area de cada estrato.

Salidas (outputs/spot_validacion/salta/):
  puntos.csv       id, estrato, lon, lat, x/y UTM 20S, fecha SPOT, G, C (para el paso 64b)
  estratos.csv     pixeles y km2 por estrato (pesos)
  chips/<id>.png   SPOT: contexto 1,2 km y detalle 300 m, la celda de 30 m marcada
  etiquetar.html   pagina para etiquetar a ciegas (no muestra el estrato); exporta etiquetas.csv
Uso (entorno conda spot_georef, desde Rpipe/):
  .../envs/spot_georef/python.exe scripts/64_spot_muestra.py [--n 60,60,60,60,40] [--semilla 1990]
"""
import argparse, json, math, os
import numpy as np
from PIL import Image, ImageDraw
import rasterio
from rasterio.windows import Window
from pyproj import Transformer
from scipy import ndimage

ap = argparse.ArgumentParser()
ap.add_argument("--slug", default="salta_v21")
ap.add_argument("--n", default="60,60,60,60,40")
ap.add_argument("--semilla", type=int, default=1990)
ap.add_argument("--dist-km", type=float, default=1.0)
A = ap.parse_args()
N = [int(x) for x in A.n.split(",")]
H = "docs/visor/datos_h"
OUT = "outputs/spot_validacion/salta"
os.makedirs(f"{OUT}/chips", exist_ok=True)
MOS = [("1990-05-25", "raw/spot/salta/georef/mosaico_1990-05-25.vrt"),
       ("1990-07-11", "raw/spot/salta/georef/mosaico_1990-07-11.vrt")]
NOMBRES = {1: "built in both", 2: "added by correction", 3: "removed by correction",
           4: "neither, within 1 km", 5: "neither, beyond 1 km"}

a = json.load(open(f"{H}/indice_h.json", encoding="utf-8"))["aglos"][A.slug]
R_T = 6378137.0
(s, w), (n, e) = a["limites"]
W, Hh = int(a["w"]), int(a["h"])
x0, y1 = math.radians(w) * R_T, math.log(math.tan(math.pi / 4 + math.radians(n) / 2)) * R_T
x1, y0 = math.radians(e) * R_T, math.log(math.tan(math.pi / 4 + math.radians(s) / 2)) * R_T
dx, dy = (x1 - x0) / W, (y1 - y0) / Hh


def lonlat_a_px(lon, lat):
    mx, my = math.radians(lon) * R_T, math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * R_T
    return (mx - x0) / dx, (y1 - my) / dy


def px_a_lonlat(c, r):
    mx, my = x0 + (c + 0.5) * dx, y1 - (r + 0.5) * dy
    return math.degrees(mx / R_T), math.degrees(2 * math.atan(math.exp(my / R_T)) - math.pi / 2)


# limite rasterizado (mismo criterio que el paso 62b)
im = Image.new("L", (W, Hh), 0); dr = ImageDraw.Draw(im)
for ft in a["geo"]["features"]:
    g = ft["geometry"]
    for pol in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
        dr.polygon([lonlat_a_px(*c[:2]) for c in pol[0]], fill=1)
        for hole in pol[1:]:
            dr.polygon([lonlat_a_px(*c[:2]) for c in hole], fill=0)
lim = np.array(im, dtype=bool)
f_km2 = a["km_pix"]["1990"]["f"]

e90 = np.array(Image.open(f"{H}/{A.slug}/e_1990.png")).astype(np.uint8)
G = (e90[..., 0] & 1).astype(bool) & lim
C = (e90[..., 1] & 1).astype(bool) & lim
d_px = ndimage.distance_transform_edt(~C) * math.sqrt(f_km2) * 1000      # metros a lo construido corregido
est = np.zeros(G.shape, np.uint8)
est[G & C] = 1; est[C & ~G] = 2; est[G & ~C] = 3
est[~G & ~C & lim & (d_px <= A.dist_km * 1000)] = 4
est[~G & ~C & lim & (d_px > A.dist_km * 1000)] = 5

a_utm = Transformer.from_crs("EPSG:4326", "EPSG:32720", always_xy=True)
srcs = [(fe, rasterio.open(p)) for fe, p in MOS]


def leer(xu, yu, lado_px):
    """Ventana lado_px x lado_px (10 m) centrada en (xu, yu), del primer mosaico con dato completo."""
    for fe, src in srcs:
        r, c = src.index(xu, yu)
        h = lado_px // 2
        win = Window(c - h, r - h, lado_px, lado_px)
        v = src.read(1, window=win, boundless=True, fill_value=0).astype(float)
        if (v > 0).mean() > 0.98:
            return fe, v
    return None, None


rng = np.random.default_rng(A.semilla)
filas, pesos = [], []
for k in range(1, 6):
    rr, cc = np.nonzero(est == k)
    pesos.append(dict(estrato=k, nombre=NOMBRES[k], pixeles=len(rr), km2=len(rr) * f_km2))
    orden = rng.permutation(len(rr))
    tom = 0
    for i in orden:
        if tom >= N[k - 1]:
            break
        lon, lat = px_a_lonlat(cc[i], rr[i])
        xu, yu = a_utm.transform(lon, lat)
        fe, v = leer(xu, yu, 121)
        if fe is None:
            continue
        tom += 1
        filas.append(dict(estrato=k, lon=lon, lat=lat, x_utm=xu, y_utm=yu, fecha_spot=fe,
                          gisd30=int(G[rr[i], cc[i]]), corregido=int(C[rr[i], cc[i]]), _v=v))
    print(f"estrato {k} ({NOMBRES[k]}): {len(rr):,} px, {len(rr) * f_km2:.1f} km2, muestra {tom}")

# ids al azar (la pagina no debe dejar adivinar el estrato por el orden)
perm = rng.permutation(len(filas))
for nuevo, i in enumerate(perm):
    filas[i]["id"] = f"p{nuevo + 1:03d}"


def estirar(v):
    lo, hi = np.percentile(v[v > 0], [2, 98])
    return np.clip((v - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)


for fl in filas:
    v = fl.pop("_v")
    ctx = Image.fromarray(estirar(v)).resize((363, 363), Image.NEAREST).convert("RGB")
    c3 = 363 / 121
    d = ImageDraw.Draw(ctx)
    d.rectangle([181.5 - 1.5 * c3 - 2, 181.5 - 1.5 * c3 - 2, 181.5 + 1.5 * c3 + 2, 181.5 + 1.5 * c3 + 2], outline=(255, 40, 40), width=2)
    det_v = v[60 - 15:60 + 16, 60 - 15:60 + 16]
    det = Image.fromarray(estirar(det_v)).resize((363, 363), Image.NEAREST).convert("RGB")
    c2 = 363 / 31
    d2 = ImageDraw.Draw(det)
    d2.rectangle([181.5 - 1.5 * c2, 181.5 - 1.5 * c2, 181.5 + 1.5 * c2, 181.5 + 1.5 * c2], outline=(255, 40, 40), width=3)
    lam = Image.new("RGB", (363 * 2 + 12, 363), (255, 255, 255))
    lam.paste(ctx, (0, 0)); lam.paste(det, (375, 0))
    lam.save(f"{OUT}/chips/{fl['id']}.png")

import csv
cols = ["id", "estrato", "lon", "lat", "x_utm", "y_utm", "fecha_spot", "gisd30", "corregido"]
with open(f"{OUT}/puntos.csv", "w", newline="", encoding="utf-8") as fh:
    wr = csv.DictWriter(fh, fieldnames=cols); wr.writeheader()
    for fl in sorted(filas, key=lambda z: z["id"]):
        wr.writerow({k: fl[k] for k in cols})
with open(f"{OUT}/estratos.csv", "w", newline="", encoding="utf-8") as fh:
    wr = csv.DictWriter(fh, fieldnames=["estrato", "nombre", "pixeles", "km2"]); wr.writeheader(); wr.writerows(pesos)

ids = sorted(fl["id"] for fl in filas)
html = open("scripts/lib/spot_etiquetar.html", encoding="utf-8").read().replace("__IDS__", json.dumps(ids))
open(f"{OUT}/etiquetar.html", "w", encoding="utf-8").write(html)
print(f"ok: {len(filas)} puntos -> {OUT}/")
