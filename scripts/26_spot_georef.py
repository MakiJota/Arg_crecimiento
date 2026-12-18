# -*- coding: utf-8 -*-
"""Paso 26 · Georreferenciacion de escenas SPOT 1-4 nivel 1A (SWH/CNES) contra Landsat 1990 (nuevo).

Exploratorio: ningun numero es cifra del proyecto.

Las escenas 1A no tienen geotransformacion: solo 4 GCP de esquina (tag 33922, EPSG:4326) con
errores de cientos de metros y la deformacion por relieve de una toma oblicua. Este paso:

  1. Warp inicial: polinomio de orden 1 con los GCP de esquina + centro (METADATA.DIM), a UTM 20S
     (EPSG:32720), 10 m.
  2. Referencia: Landsat 5 Collection 2 Level-2 (Microsoft Planetary Computer, sin cuenta), la
     fecha limpia mas cercana que cubra la escena (path 231, rows 077/078 se mosaican si hace
     falta). Banda = media de B2 (verde) y B3 (rojo), que juntas cubren 0,52-0,69 um, cerca del
     pan de SPOT 1-3 (0,51-0,73 um). Nubes, sombra y relleno (QA_PIXEL) quedan como nodata.
     Landsat C2 L2 viene ortorrectificado con DEM: es la referencia de terreno.
  3. Corrimiento global (AROSICS COREG, ventana grande) aplicado solo al geotransform (sin
     remuestrear), y despues puntos de enlace en grilla densa (AROSICS COREG_LOCAL) con filtro de
     atipicos (fiabilidad, SSIM y RANSAC/MAD de AROSICS).
  4. Cada punto de enlace valido se lleva a pixel/linea de la imagen ORIGINAL (transformador GCP
     de GDAL) y la escena original se warpea UNA sola vez con thin plate spline (-tps) sobre esos
     puntos + nada mas. Un solo remuestreo, y el TPS absorbe la deformacion por relieve entre
     puntos de enlace.
  5. Control independiente: COREG_LOCAL otra vez sobre el resultado, en una grilla desplazada
     media celda (puntos que no se usaron para el ajuste). RMSE antes / despues en metros.

ENTRADAS  raw/spot/<slug>/tifs/NN/{IMAGERY.TIF,METADATA.DIM}   (no se modifican)
          outputs/gisd30/gisd30_decadas.vrt                       (solo para el PNG de control)
SALIDAS   raw/spot/<slug>/georef/<escena>_utm20s_coreg.tif       (10 m, LZW, nodata 0)
          raw/spot/<slug>/georef/<escena>_puntos.gpkg / .csv     (puntos de enlace y control)
          raw/spot/<slug>/georef/<escena>_control.png
          raw/spot/<slug>/georef/resumen.csv
          raw/spot/<slug>/cache/                                  (Landsat, intermedios)

Uso:  conda activate spot_georef
      python Rpipe/scripts/26_spot_georef.py --slug salta --escenas 05
      python Rpipe/scripts/26_spot_georef.py --slug salta            (todas las de tifs/)
"""
import argparse, datetime as dt, json, os, re, sys, warnings
import xml.etree.ElementTree as ET

# PostGIS fija PROJ_LIB/GDAL_DATA globales a un proj.db viejo: usar los del entorno conda.
for var, sub in [("PROJ_LIB", "proj"), ("PROJ_DATA", "proj"), ("GDAL_DATA", "gdal")]:
    os.environ[var] = os.path.join(sys.prefix, "Library", "share", sub)

import numpy as np
import pandas as pd
from osgeo import gdal, osr

gdal.UseExceptions()
warnings.filterwarnings("ignore")

RPIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPSG = 32720
RES = 10.0
REF_RES = 30.0
GRID = 60       # espaciado de la grilla de puntos de enlace, px de 10 m (600 m)
WS = 192        # ventana de correlacion, px de 10 m (1,9 km)
PASADAS = 3     # maximo de pasadas de correccion local
PARAR_M = 15    # si el residuo medido ya es menor, no se hace otra pasada


# ---------------------------------------------------------------- metadatos
def leer_dim(carpeta):
    raiz = ET.parse(os.path.join(carpeta, "METADATA.DIM")).getroot()
    t = lambda tag: raiz.find(f".//{tag}").text
    gcps = []
    for v in list(raiz.iter("Vertex")) + list(raiz.iter("Scene_Center")):
        gcps.append((float(v.find("FRAME_COL").text) - 0.5, float(v.find("FRAME_ROW").text) - 0.5,
                     float(v.find("FRAME_LON").text), float(v.find("FRAME_LAT").text)))
    nombre = t("DATASET_NAME")  # "SCENE 2 678-400 90/05/25 14:25:29 2 P"
    m = re.search(r"SCENE (\d) (\d{3}-\d{3})(?:/(\d))? (\d\d)/(\d\d)/(\d\d) (\S+) (\d) (\w)", nombre)
    # escenas desplazadas a lo largo de la traza: "692-414/9" -> kj "692-414s9" (sin "/" para los archivos)
    kj = m.group(2) + (f"s{m.group(3)}" if m.group(3) else "")
    fecha = dt.date(1900 + int(m.group(4)) if int(m.group(4)) > 50 else 2000 + int(m.group(4)),
                    int(m.group(5)), int(m.group(6)))
    return dict(gcps=gcps, kj=kj, fecha=fecha, satelite=f"SPOT{m.group(1)}",
                hrv=f"HRV{m.group(8)}", incidencia=float(t("INCIDENCE_ANGLE")),
                nombre=f"{kj}_{fecha.isoformat()}")


# ---------------------------------------------------------------- paso 1
def warp_inicial(carpeta, meta, salida):
    """Orden 1 sobre esquinas + centro. VRT con GCP explicitos para no depender del tag."""
    src = gdal.Open(os.path.join(carpeta, "IMAGERY.TIF"))
    g = [gdal.GCP(lon, lat, 0, px, ln) for px, ln, lon, lat in meta["gcps"]]
    wgs = osr.SpatialReference(); wgs.ImportFromEPSG(4326)
    vrt = gdal.Translate("/vsimem/gcp.vrt", src, format="VRT", GCPs=g, outputSRS="EPSG:4326")
    gdal.Warp(salida, vrt, dstSRS=f"EPSG:{EPSG}", xRes=RES, yRes=RES, targetAlignedPixels=True,
              polynomialOrder=1, resampleAlg="cubic", srcNodata=0, dstNodata=0,
              creationOptions=["COMPRESS=LZW", "TILED=YES"])
    return vrt


def huella_utm(path):
    ds = gdal.Open(path); gt = ds.GetGeoTransform()
    return gt[0], gt[3] + gt[5] * ds.RasterYSize, gt[0] + gt[1] * ds.RasterXSize, gt[3]


# ---------------------------------------------------------------- paso 2
def referencia_landsat(meta, bbox_utm, cache, ventana_dias=60):
    import planetary_computer, pystac_client
    from pyproj import Transformer
    tr = Transformer.from_crs(EPSG, 4326, always_xy=True)
    x0, y0, x1, y1 = bbox_utm
    lons, lats = tr.transform([x0, x1, x0, x1], [y0, y0, y1, y1])
    bbox = [min(lons), min(lats), max(lons), max(lats)]
    f = meta["fecha"]
    cat = pystac_client.Client.open("https://planetarycomputer.microsoft.com/api/stac/v1",
                                    modifier=planetary_computer.sign_inplace)
    items = []
    for vd in (ventana_dias, 180, 365, 730):   # sin escena limpia cerca de la fecha: se amplia (Neuquen 1990-08-22)
        items = list(cat.search(collections=["landsat-c2-l2"], bbox=bbox,
                                datetime=f"{f - dt.timedelta(days=vd)}/{f + dt.timedelta(days=vd)}",
                                query={"platform": {"in": ["landsat-5"]}, "eo:cloud_cover": {"lt": 20}}).items())
        if items:
            if vd != ventana_dias: print(f"  Landsat 5: ventana ampliada a +-{vd} dias")
            break
    if not items:
        sys.exit("Sin Landsat 5 a +-2 anios de la escena")
    from shapely.geometry import box, shape
    from shapely.ops import unary_union
    huella = box(*bbox)
    por_fecha = {}
    for it in items:
        por_fecha.setdefault(it.datetime.date(), []).append(it)
    candidatas = []
    for d, its in por_fecha.items():
        cub = unary_union([shape(i.geometry) for i in its]).intersection(huella).area / huella.area
        nubes = max(i.properties["eo:cloud_cover"] for i in its)
        candidatas.append((cub < 0.98, nubes > 5, abs((d - f).days), nubes, d, its, cub))
    candidatas.sort(key=lambda c: c[:4])
    _, _, ddias, nubes, d, its, cub = candidatas[0]
    salida = os.path.join(cache, f"landsat_ref_{meta['nombre']}_{d}.tif")
    info = dict(ref_fecha=str(d), ref_escenas=";".join(i.id for i in its), ref_nubes=nubes,
                ref_cobertura=round(cub, 3), ref_dias=ddias)
    if os.path.exists(salida):
        return salida, info
    opts = dict(dstSRS=f"EPSG:{EPSG}", outputBounds=bbox_utm, xRes=REF_RES, yRes=REF_RES,
                resampleAlg="bilinear", dstNodata=0)
    bandas = {}
    for b in ["green", "red", "qa_pixel"]:
        hrefs = ["/vsicurl/" + i.assets[b].href for i in its]
        alg = "near" if b == "qa_pixel" else "bilinear"
        ds = gdal.Warp(f"/vsimem/{b}.tif", hrefs, **{**opts, "resampleAlg": alg})
        bandas[b] = ds.GetRasterBand(1).ReadAsArray().astype(np.float32); gt = ds.GetGeoTransform()
        ds = None
    qa = bandas["qa_pixel"].astype(np.uint16)
    malo = (qa == 0) | ((qa & (1 << 0)) > 0) | ((qa & (1 << 1)) > 0) | ((qa & (1 << 3)) > 0) | ((qa & (1 << 4)) > 0)
    v = (bandas["green"] + bandas["red"]) / 2.0
    malo |= (bandas["green"] == 0) | (bandas["red"] == 0)
    # a 8 bits con estiramiento 1-99 %, como el pan de SPOT
    lo, hi = np.percentile(v[~malo], [1, 99])
    out = np.clip((v - lo) / (hi - lo) * 254 + 1, 1, 255).astype(np.uint8)
    out[malo] = 0
    drv = gdal.GetDriverByName("GTiff")
    ds = drv.Create(salida, out.shape[1], out.shape[0], 1, gdal.GDT_Byte, ["COMPRESS=LZW", "TILED=YES"])
    ds.SetGeoTransform(gt); srs = osr.SpatialReference(); srs.ImportFromEPSG(EPSG)
    ds.SetProjection(srs.ExportToWkt()); ds.GetRasterBand(1).WriteArray(out); ds.GetRasterBand(1).SetNoDataValue(0)
    ds = None
    return salida, info


# ---------------------------------------------------------------- paso 3
def corrimiento_global(ref, tgt):
    from arosics import COREG
    for ws, ms in [((1024, 1024), 60), ((768, 768), 80), ((512, 512), 100)]:
        try:
            c = COREG(ref, tgt, ws=ws, max_shift=ms, nodata=(0, 0), q=True, max_iter=10)
            c.calculate_spatial_shifts()
            if c.success:
                return c.x_shift_map, c.y_shift_map, c.ssim_orig, c.ssim_deshifted
        except Exception as e:  # ventana fuera de datos, etc.
            print("   global: reintento", ws, ms, "->", str(e)[:90])
    raise RuntimeError("AROSICS no encontro corrimiento global")


def vrt_desplazado(tgt, dx, dy, salida):
    ds = gdal.Translate(salida, tgt, format="VRT")
    gt = list(ds.GetGeoTransform()); gt[0] += dx; gt[3] += dy
    ds.SetGeoTransform(gt); ds = None
    return salida


def puntos_locales(ref, tgt, grid_res, ws, max_shift, cpus, cache, desplazar=0):
    """Puntos de enlace AROSICS sobre tgt. desplazar (px) corre la grilla recortando el borde, para
    medir en lugares distintos de los de otra pasada (puntos de control independientes)."""
    from arosics import COREG_LOCAL
    kw = dict(grid_res=grid_res, window_size=(ws, ws), max_shift=max_shift, nodata=(0, 0),
              CPUs=cpus, q=True, tieP_filter_level=3, min_reliability=60)
    if desplazar:
        ds = gdal.Open(tgt)
        tmp = os.path.join(cache, os.path.splitext(os.path.basename(tgt))[0] + f"_off{desplazar}.vrt")
        o = gdal.Translate(tmp, ds, format="VRT", srcWin=[desplazar, desplazar,
                           ds.RasterXSize - desplazar, ds.RasterYSize - desplazar]); o = None
        tgt = tmp
    c = COREG_LOCAL(ref, tgt, **kw)
    t = c.CoRegPoints_table.copy()
    t = t[t["X_SHIFT_M"] != -9999]
    if "OUTLIER" in t:
        t = t[~t["OUTLIER"].astype(bool)]
    return t


# ---------------------------------------------------------------- paso 4
class Geometria:
    """Mapeos entre pixel/linea de la imagen ORIGINAL y el mapa (UTM 20S)."""

    def __init__(self, vrt_gcp):
        from pyproj import Transformer
        self.ini = gdal.Transformer(vrt_gcp, None, ["METHOD=GCP_POLYNOMIAL", "MAX_GCP_ORDER=1"])
        self.to_ll = Transformer.from_crs(EPSG, 4326, always_xy=True)
        self.to_utm = Transformer.from_crs(4326, EPSG, always_xy=True)

    def raw_desde_ini(self, x, y):
        lon, lat = self.to_ll.transform(np.asarray(x), np.asarray(y))
        r, ok = self.ini.TransformPoints(1, list(zip(lon, lat)))
        r = np.array(r); return r[:, 0], r[:, 1], np.array(ok, bool)

    def ini_desde_raw(self, px, ln):
        r, _ = self.ini.TransformPoints(0, list(zip(px, ln)))
        r = np.array(r); return self.to_utm.transform(r[:, 0], r[:, 1])

    @staticmethod
    def raw_desde_tps(vrt_tps, x, y):
        tr = gdal.Transformer(vrt_tps, None, ["METHOD=GCP_TPS"])
        r, ok = tr.TransformPoints(1, list(zip(np.asarray(x, float), np.asarray(y, float))))
        r = np.array(r); return r[:, 0], r[:, 1], np.array(ok, bool)


def gcps(geo, tabla, px, ln, ok):
    """Punto medido en X_MAP de la imagen de la pasada, cuyo pixel original es (px, ln): su lugar
    verdadero es X_MAP + X_SHIFT_M. dx_total = correccion respecto del warp inicial."""
    t = tabla.reset_index(drop=True)[ok]
    px, ln = px[ok], ln[ok]
    x = t["X_MAP"].values + t["X_SHIFT_M"].values; y = t["Y_MAP"].values + t["Y_SHIFT_M"].values
    xi, yi = geo.ini_desde_raw(px, ln)
    return pd.DataFrame(dict(px=px, ln=ln, x=x, y=y, dx_total=x - xi, dy_total=y - yi,
                             fiabilidad=t.get("RELIABILITY", pd.Series(np.nan, index=t.index)).values))


def warp_tps(carpeta, g, salida, nombre_vrt):
    """Un solo remuestreo de la imagen original con thin plate spline por los GCP."""
    src = gdal.Open(os.path.join(carpeta, "IMAGERY.TIF"))
    lst = [gdal.GCP(float(r.x), float(r.y), 0, float(r.px), float(r.ln)) for r in g.itertuples()]
    vrt = gdal.Translate(f"/vsimem/{nombre_vrt}.vrt", src, format="VRT", GCPs=lst, outputSRS=f"EPSG:{EPSG}")
    gdal.Warp(salida, vrt, dstSRS=f"EPSG:{EPSG}", xRes=RES, yRes=RES, targetAlignedPixels=True,
              tps=True, resampleAlg="cubic", srcNodata=0, dstNodata=0, multithread=True,
              warpOptions=["NUM_THREADS=ALL_CPUS"], creationOptions=["COMPRESS=LZW", "TILED=YES", "BIGTIFF=IF_SAFER"])
    return vrt


# ---------------------------------------------------------------- control
def rmse(dx, dy):
    d = np.hypot(np.asarray(dx), np.asarray(dy))
    return float(np.sqrt(np.mean(d ** 2))) if len(d) else np.nan


def png_control(final, ref, gisd, puntos, control, salida, centro=None, titulo=""):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap

    def leer(path, bounds, res, alg="bilinear"):
        ds = gdal.Warp("", path, format="MEM", dstSRS=f"EPSG:{EPSG}", outputBounds=bounds,
                       xRes=res, yRes=res, resampleAlg=alg)
        return ds.GetRasterBand(1).ReadAsArray().astype(float)

    x0, y0, x1, y1 = huella_utm(final)
    cx, cy = ((x0 + x1) / 2, (y0 + y1) / 2)
    if centro:  # Salta, si cae con datos dentro de la escena
        ds = gdal.Open(final); gt = ds.GetGeoTransform()
        c, f = int((centro[0] - gt[0]) / gt[1]), int((centro[1] - gt[3]) / gt[5])
        if 300 <= c < ds.RasterXSize - 300 and 300 <= f < ds.RasterYSize - 300 and \
                ds.GetRasterBand(1).ReadAsArray(c - 300, f - 300, 600, 600).min() > 0:
            cx, cy = centro
    z = (cx - 3000, cy - 3000, cx + 3000, cy + 3000)          # 6 x 6 km
    s = leer(final, z, 10); r = leer(ref, z, 10, "near")
    fig, ax = plt.subplots(2, 2, figsize=(14, 14))
    # a) vectores de correccion (escena completa)
    a = ax[0, 0]
    a.quiver(puntos.x, puntos.y, puntos.dx_total, puntos.dy_total, np.hypot(puntos.dx_total, puntos.dy_total),
             cmap="viridis", angles="xy", scale_units="xy", scale=0.02, width=0.002)
    a.plot([z[0], z[2], z[2], z[0], z[0]], [z[1], z[1], z[3], z[3], z[1]], "r-")
    a.set_title(f"Correccion aplicada (x50), {len(puntos)} puntos de enlace"); a.set_aspect("equal")
    a.ticklabel_format(style="plain"); a.tick_params(labelsize=7)
    # b) damero SPOT corregido / Landsat
    b = ax[0, 1]
    k = 60  # celdas de 600 m
    yy, xx = np.indices(s.shape); dam = ((yy // k + xx // k) % 2) == 0
    sn = (s - np.nanpercentile(s[s > 0], 2)) / (np.nanpercentile(s[s > 0], 98) - np.nanpercentile(s[s > 0], 2))
    rn = (r - np.nanpercentile(r[r > 0], 2)) / (np.nanpercentile(r[r > 0], 98) - np.nanpercentile(r[r > 0], 2))
    b.imshow(np.clip(np.where(dam, sn, rn), 0, 1), cmap="gray", extent=(z[0], z[2], z[1], z[3]))
    b.set_title("Damero 600 m: SPOT corregido (10 m) / Landsat 5 (30 m)")
    # c) SPOT corregido con bordes de Landsat
    c = ax[1, 0]
    c.imshow(np.clip(sn, 0, 1), cmap="gray", extent=(z[0], z[2], z[1], z[3]))
    from scipy import ndimage
    gr = np.hypot(ndimage.sobel(ndimage.gaussian_filter(rn, 2), 0), ndimage.sobel(ndimage.gaussian_filter(rn, 2), 1))
    c.contour(np.flipud(gr) if False else gr, levels=[np.nanpercentile(gr, 92)], colors="red", linewidths=0.6,
              extent=(z[0], z[2], z[3], z[1]), origin="upper")
    c.set_title("SPOT corregido + bordes de Landsat (rojo)")
    # d) SPOT corregido con GISD30 construido a 1990
    d = ax[1, 1]
    d.imshow(np.clip(sn, 0, 1), cmap="gray", extent=(z[0], z[2], z[1], z[3]))
    if gisd and os.path.exists(gisd):
        gi = leer(gisd, z, 30, "near")
        m = np.ma.masked_where(gi != 1, gi)
        d.imshow(m, cmap=ListedColormap(["#ff3b30"]), alpha=0.35, extent=(z[0], z[2], z[1], z[3]),
                 interpolation="nearest")
    d.set_title("SPOT corregido + GISD30 construido a 1990 (rojo, 30 m)")
    for a in [b, c, d]:
        a.set_xticks([]); a.set_yticks([])
    fig.suptitle(titulo, fontsize=12)
    fig.tight_layout(); fig.savefig(salida, dpi=110); plt.close(fig)


# ---------------------------------------------------------------- escena
def procesar(carpeta, georef, cache, gisd, cpus, centro):
    meta = leer_dim(carpeta)
    base = meta["nombre"]
    print(f"\n== {base}  ({meta['satelite']} {meta['hrv']}, incidencia {meta['incidencia']:.1f})")
    ini = os.path.join(cache, f"{base}_ini.tif")
    vrt_gcp = warp_inicial(carpeta, meta, ini)
    bbox = huella_utm(ini)
    ref, info = referencia_landsat(meta, bbox, cache)
    print(f"   referencia Landsat {info['ref_fecha']} ({info['ref_dias']} dias, nubes {info['ref_nubes']}%, "
          f"cobertura {info['ref_cobertura']}): {info['ref_escenas']}")
    dx, dy, s0, s1 = corrimiento_global(ref, ini)
    print(f"   corrimiento global: dx {dx:+.0f} m, dy {dy:+.0f} m (SSIM {s0:.2f} -> {s1:.2f})")
    desp = vrt_desplazado(ini, dx, dy, os.path.join(cache, f"{base}_global.vrt"))
    geo = Geometria(vrt_gcp)

    def medir(tgt, k, desplazar, max_shift):
        """Tabla de AROSICS de la pasada k (cacheada: rehacer una pasada cuesta ~15 min)."""
        f = os.path.join(cache, f"{base}_p{k}_medidas.csv")
        if os.path.exists(f):
            return pd.read_csv(f)
        t = puntos_locales(ref, tgt, grid_res=GRID, ws=WS, max_shift=max_shift, cpus=cpus, cache=cache,
                           desplazar=desplazar)
        t[["X_MAP", "Y_MAP", "X_SHIFT_M", "Y_SHIFT_M", "RELIABILITY"]].to_csv(f, index=False)
        return t

    # Pasada 1: sobre el warp inicial corrido por el global. Pixel original via el polinomio inicial.
    t = medir(desp, 1, 0, 15)
    px, ln, ok = geo.raw_desde_ini(t["X_MAP"].values - dx, t["Y_MAP"].values - dy)
    g = gcps(geo, t, px, ln, ok)
    antes = rmse(g.dx_total, g.dy_total)
    print(f"   pasada 1: {len(g)} puntos de enlace validos, correccion RMS {antes:.0f} m")
    if len(g) < 30:
        raise RuntimeError("muy pocos puntos de enlace validos")
    img = os.path.join(cache, f"{base}_p1.tif")
    if not os.path.exists(img) or not os.path.exists(os.path.join(cache, f"{base}_p1_gcps.csv")):
        vrt = warp_tps(carpeta, g, img, f"{base}_p1"); g.to_csv(os.path.join(cache, f"{base}_p1_gcps.csv"), index=False)
    else:
        g = pd.read_csv(os.path.join(cache, f"{base}_p1_gcps.csv")); vrt = None
    # Pasadas 2..N: las mediciones con corrimientos grandes quedan algo cortas (sesgo suave de
    # decenas de m); se mide de nuevo sobre la imagen corregida, en una grilla corrida media celda,
    # y se rehace el warp desde la ORIGINAL con los puntos nuevos (sigue habiendo un solo remuestreo).
    for k in range(2, PASADAS + 1):
        t = medir(img, k, GRID // 2 * (k % 2 == 0), 10)
        r = rmse(t.X_SHIFT_M, t.Y_SHIFT_M)
        print(f"   pasada {k}: residuo medido sobre la pasada {k - 1}: RMSE {r:.1f} m ({len(t)} puntos)")
        if r < PARAR_M:
            break
        if vrt is None:  # pasada anterior leida de la cache: rearmar su VRT de GCP
            src = gdal.Open(os.path.join(carpeta, "IMAGERY.TIF"))
            vrt = gdal.Translate(f"/vsimem/{base}_p{k - 1}.vrt", src, format="VRT", outputSRS=f"EPSG:{EPSG}",
                                 GCPs=[gdal.GCP(float(q.x), float(q.y), 0, float(q.px), float(q.ln)) for q in g.itertuples()])
        px, ln, ok = Geometria.raw_desde_tps(vrt, t["X_MAP"].values, t["Y_MAP"].values)
        g = gcps(geo, t, px, ln, ok)
        img = os.path.join(cache, f"{base}_p{k}.tif")
        vrt = warp_tps(carpeta, g, img, f"{base}_p{k}"); g.to_csv(os.path.join(cache, f"{base}_p{k}_gcps.csv"), index=False)
    final = os.path.join(georef, f"{base}_utm{EPSG - 32700}s_coreg.tif")   # 32720 -> utm20s (Salta)
    gdal.Translate(final, img, creationOptions=["COMPRESS=LZW", "TILED=YES", "BIGTIFF=IF_SAFER"])
    ds = gdal.Open(final, gdal.GA_Update); ds.BuildOverviews("AVERAGE", [2, 4, 8, 16]); ds = None
    # Control independiente: grilla corrida un cuarto de celda, puntos que no entraron a ningun ajuste
    v = puntos_locales(ref, final, grid_res=GRID, ws=WS, max_shift=10, cpus=cpus, cache=cache, desplazar=GRID // 4)
    despues = rmse(v.X_SHIFT_M, v.Y_SHIFT_M)
    p50 = float(np.median(np.hypot(v.X_SHIFT_M, v.Y_SHIFT_M))) if len(v) else np.nan
    p90 = float(np.percentile(np.hypot(v.X_SHIFT_M, v.Y_SHIFT_M), 90)) if len(v) else np.nan
    print(f"   RMSE antes {antes:.0f} m -> despues {despues:.1f} m (control: {len(v)} puntos, "
          f"mediana {p50:.1f} m, p90 {p90:.1f} m)")
    # puntos a disco
    import geopandas as gpd
    from shapely.geometry import Point
    g2 = g.assign(uso="enlace")
    v2 = pd.DataFrame(dict(x=v.X_MAP, y=v.Y_MAP, dx_total=v.X_SHIFT_M, dy_total=v.Y_SHIFT_M,
                           fiabilidad=v.get("RELIABILITY", np.nan), uso="control"))
    todos = pd.concat([g2, v2], ignore_index=True)
    todos["error_m"] = np.hypot(todos.dx_total, todos.dy_total)
    todos.to_csv(os.path.join(georef, f"{base}_puntos.csv"), index=False)
    gpd.GeoDataFrame(todos, geometry=[Point(a, b) for a, b in zip(todos.x, todos.y)], crs=EPSG).to_file(
        os.path.join(georef, f"{base}_puntos.gpkg"), driver="GPKG")
    avisos = []
    if despues > 20: avisos.append("RMSE > 20 m: revisar zonas altas, considerar DEM")
    if info["ref_dias"] > 45: avisos.append(f"referencia a {info['ref_dias']} dias")
    if info["ref_cobertura"] < 0.98: avisos.append(f"referencia cubre {info['ref_cobertura']:.0%}")
    png_control(final, ref, gisd, g, v, os.path.join(georef, f"{base}_control.png"), centro=centro,
                titulo=f"SPOT {meta['kj']} {meta['fecha']} | {len(g)} puntos | RMSE {antes:.0f} m -> {despues:.1f} m")
    return dict(escena=base, carpeta=os.path.basename(carpeta), fecha=str(meta["fecha"]), satelite=meta["satelite"],
                incidencia=round(meta["incidencia"], 1), dx_global_m=round(dx, 1), dy_global_m=round(dy, 1),
                n_enlace=len(g), n_control=len(v), rmse_antes_m=round(antes, 1), rmse_despues_m=round(despues, 1),
                mediana_despues_m=round(p50, 1), p90_despues_m=round(p90, 1), **info, avisos="; ".join(avisos))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slug", default="salta")
    ap.add_argument("--escenas", nargs="*", help="carpetas de tifs/ (ej. 05 00); por defecto todas")
    ap.add_argument("--cpus", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--centro", default="-65.411,-24.789", help="lon,lat del recorte del PNG (centro de Salta)")
    ap.add_argument("--epsg", type=int, default=32720, help="UTM sur de la ciudad: 32719 (oeste de -66), 32720, 32721 (este de -60)")
    a = ap.parse_args()
    global EPSG
    EPSG = a.epsg
    raiz = os.path.join(RPIPE, "raw", "spot", a.slug)
    georef, cache = os.path.join(raiz, "georef"), os.path.join(raiz, "cache")
    os.makedirs(georef, exist_ok=True); os.makedirs(cache, exist_ok=True)
    gisd = os.path.join(RPIPE, "outputs", "gisd30", "gisd30_decadas.vrt")
    escenas = a.escenas or sorted(d for d in os.listdir(os.path.join(raiz, "tifs")) if d.isdigit())
    from pyproj import Transformer
    lon, lat = map(float, a.centro.split(","))
    centro = Transformer.from_crs(4326, EPSG, always_xy=True).transform(lon, lat)
    res_csv = os.path.join(georef, "resumen.csv")
    previo = pd.read_csv(res_csv, dtype={"carpeta": str}) if os.path.exists(res_csv) else pd.DataFrame()
    filas = []
    for e in escenas:
        carpeta = os.path.join(raiz, "tifs", e)
        try:
            fila = procesar(carpeta, georef, cache, gisd, a.cpus, centro)
        except Exception as ex:
            print("   FALLO:", ex)
            fila = dict(carpeta=e, avisos=f"fallo: {ex}")
        filas.append(fila)
    nuevo = pd.DataFrame(filas)
    nuevo["carpeta"] = nuevo["carpeta"].astype(str).str.zfill(2)
    if len(previo) and "carpeta" in previo:
        previo["carpeta"] = previo["carpeta"].astype(str).str.zfill(2)   # el CSV la lee como numero
        previo = previo[~previo["carpeta"].isin(nuevo["carpeta"])]
    tabla = pd.concat([previo, nuevo], ignore_index=True).sort_values("carpeta")
    tabla.to_csv(res_csv, index=False)
    print("\n" + tabla[[c for c in ["carpeta", "escena", "n_enlace", "n_control", "rmse_antes_m", "rmse_despues_m",
                                     "p90_despues_m", "ref_fecha", "avisos"] if c in tabla]].to_string(index=False))


if __name__ == "__main__":
    main()
