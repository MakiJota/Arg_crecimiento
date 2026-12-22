# 67i · las capas del visor de alternativas (final_rules_alt.html) para QGIS, ordenadas por anio (usuario, 2026-12-18)
#
# Salida: outputs/final_rules/capas_por_anio/<anio>/<capa>.gpkg, UNA capa vectorial por regla con los 31 aglomerados juntos:
#   capas gisd30, h, hv4, hv5, hr3, hon60, honden, hv6, region (region solo 1990 y 2000)
#   poligonos = pixeles construidos ese anio unidos por contiguidad (4-conexos); campos aglomerado, km2
# y outputs/final_rules/capas_por_anio/estilos/<capa>.qml (relleno del color de la capa en el visor).
# Grilla: la del visor, EPSG:3857 (columnas parejas en longitud, filas parejas en Mercator), limites de meta.json.
# Entorno: conda spot_georef (rasterio).
import json, math, os, sys
import geopandas as gpd
from rasterio.features import shapes
from shapely.geometry import shape
import numpy as np
import rasterio
from rasterio.transform import from_bounds
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
RUN = os.path.join(RAIZ, "outputs", "gisd30_reglas", "reglas_v21_final_2026-12-11_censo_adelante")
DH = os.path.join(RAIZ, "docs", "visor", "datos_h")
OUT = os.path.join(RAIZ, "outputs", "final_rules"); os.makedirs(OUT, exist_ok=True)
BASE = os.path.join(OUT, "capas_por_anio")
ANIOS = [1990, 2000, 2010, 2020]; BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8}
CAPAS = [("gisd30", "e", 0), ("h", "e", 1), ("hv4", "hv4.png", 0), ("hv7", "hv7.png", 0), ("hv5", "hv5.png", 0), ("hr3", "hr3.png", 0),
         ("hon60", "hon60.png", 0), ("honden", "honden.png", 0), ("hv6", "hv6.png", 0), ("region", "hml.png", 0)]
R0 = 6378137.0
X = lambda lo: R0 * math.radians(lo)
Y = lambda la: R0 * math.log(math.tan(math.pi / 4 + math.radians(la) / 2))
png = lambda p: np.asarray(Image.open(p).convert("RGB"))

COL = {"gisd30": "#d6271e", "h": "#1f4e79", "hv4": "#2864d2", "hv7": "#ff7f00", "hv5": "#0096a0", "hr3": "#e68c14", "hon60": "#9650c8",
       "honden": "#c83c78", "hv6": "#14783c", "region": "#786e00"}
NOMBRE = {"gisd30": "GISD30 original", "h": "H final run", "hv4": "h_v4", "hv7": "h_v7 (h_v4 + open land >= 10 ha with no WSF)", "hv5": "h_v5 (census >= 10,000)", "hr3": "h_r3 (h_v5, rule 3 off)",
          "hon60": "h_on60 (h_v5, rule 0 at 60 m)", "honden": "h_ondens (h_v5, rule 0 off in dense tracts)", "hv6": "h_v6 (all combined)",
          "region": "Region model"}
import shutil
if os.path.exists(BASE): shutil.rmtree(BASE)
os.makedirs(os.path.join(BASE, "estilos"))
for nom, c in COL.items():
    open(os.path.join(BASE, "estilos", f"{nom}.qml"), "w", encoding="utf-8").write(f"""<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis version="3.34" styleCategories="Symbology">
  <renderer-v2 type="singleSymbol"><symbols><symbol type="fill" name="0" alpha="0.8"><layer class="SimpleFill">
    <Option type="Map"><Option name="color" type="QString" value="{int(c[1:3], 16)},{int(c[3:5], 16)},{int(c[5:7], 16)},255"/>
    <Option name="outline_style" type="QString" value="no"/><Option name="style" type="QString" value="solid"/></Option>
  </layer></symbol></symbols></renderer-v2>
</qgis>
""")
ih = json.load(open(os.path.join(DH, "indice_h.json"), encoding="utf-8"))
META = {}
for slug in ih["aglos"]:
    m = json.load(open(os.path.join(RUN, slug, "meta.json"))); L = m["limites"]
    META[slug] = (m["w"], m["h"], from_bounds(X(L[0][1]), Y(L[0][0]), X(L[1][1]), Y(L[1][0]), m["w"], m["h"]))
n = 0
for y in ANIOS:
    os.makedirs(os.path.join(BASE, str(y)), exist_ok=True)
    for nom, f, canal in CAPAS:
        filas = []
        for slug, (W, H, tr) in META.items():
            if f == "e": b = (png(os.path.join(DH, slug, f"e_{y}.png"))[..., canal] & 1) > 0
            else:
                p = os.path.join(DH, slug, f)
                if not os.path.exists(p): continue
                b = (png(p)[..., canal] & BIT[y]) > 0
            if b.shape != (H, W): raise SystemExit(f"{slug} {nom} {y}: {b.shape} != {(H, W)}")
            if not b.any(): continue
            filas += [(slug, shape(g)) for g, _ in shapes(b.astype(np.uint8), mask=b, transform=tr, connectivity=4)]
        if not filas: continue
        gdf = gpd.GeoDataFrame({"aglomerado": [a for a, _ in filas]}, geometry=[g for _, g in filas], crs="EPSG:3857")
        # km2 en el terreno: el area en Web Mercator se corrige por cos(lat)^2
        lat = np.degrees(2 * np.arctan(np.exp(gdf.geometry.centroid.y / R0)) - np.pi / 2)
        gdf["km2"] = (gdf.geometry.area * np.cos(np.radians(lat)) ** 2 / 1e6).round(4)
        gdf.to_file(os.path.join(BASE, str(y), f"{nom}.gpkg"), layer=f"{nom}_{y}", driver="GPKG")
        n += 1
        print(y, nom, len(gdf), "poligonos", round(float(gdf.km2.sum()), 1), "km2", flush=True)
tam = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(BASE) for f in fs)
print("archivos:", n, "->", BASE, f"{tam / 1e6:.0f} MB")
