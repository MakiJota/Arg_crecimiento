# -*- coding: utf-8 -*-
"""Paso 26b · De los zips SPOT bajados a mano a los mosaicos que usa la validacion (paso 65).

Para un aglomerado y un anio (carpeta raw/spot/<ciudad>/<anio>/, la que arma el paso 25b):
  1. extrae cada zip a tifs/NN/ (IMAGERY.TIF + METADATA.DIM); tifs/NN/origen.txt guarda el zip,
     asi que correrlo otra vez no duplica escenas;
  2. corre el paso 26 (georreferenciacion contra Landsat de la fecha de cada escena) en las
     escenas que todavia no tienen su *_coreg.tif, con la zona UTM y el centro de la ciudad;
  3. arma un mosaico por fecha: georef/mosaico_<fecha>.vrt (nodata 0).
Salta 1990 ya esta hecho en raw/spot/salta/ (layout anterior) y no pasa por aca.

El paso 26 tarda ~90 min por escena (22 nucleos). Uso (entorno conda spot_georef, desde Rpipe/):
  .../envs/spot_georef/python.exe scripts/26b_spot_preparar.py --slug neuquen_v21 --anio 2000
  ... --solo-mosaicos      (no extrae ni georreferencia; rehace los VRT)
"""
import argparse, glob, json, os, re, subprocess, sys, zipfile
from osgeo import gdal

RPIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RPIPE)
ap = argparse.ArgumentParser()
ap.add_argument("--slug", required=True)
ap.add_argument("--anio", type=int, required=True)
ap.add_argument("--solo-mosaicos", action="store_true")
ap.add_argument("--cpus", type=int, default=max(1, (os.cpu_count() or 2) - 1))
A = ap.parse_args()

c = re.sub(r"_v\d+$", "", A.slug)
raiz = f"raw/spot/{c}/{A.anio}"
if not os.path.isdir(raiz):
    sys.exit(f"no existe {raiz}: correr antes el paso 25b y bajar las escenas de outputs/spot/DESCARGAS.md")
georef = f"{raiz}/georef"
os.makedirs(f"{raiz}/tifs", exist_ok=True); os.makedirs(georef, exist_ok=True)

if not A.solo_mosaicos:
    # 1. extraer
    hechos = {open(o, encoding="utf-8").read().strip(): os.path.basename(os.path.dirname(o))
              for o in glob.glob(f"{raiz}/tifs/*/origen.txt")}
    k = max([int(d) for d in os.listdir(f"{raiz}/tifs") if d.isdigit()] + [-1]) + 1
    for z in sorted(glob.glob(f"{raiz}/*.zip")):
        nombre = os.path.basename(z)
        if nombre in hechos:
            continue
        with zipfile.ZipFile(z) as zf:
            img = [m for m in zf.namelist() if m.upper().endswith("IMAGERY.TIF")]
            dim = [m for m in zf.namelist() if m.upper().endswith("METADATA.DIM")]
            if len(img) != 1 or len(dim) != 1:
                print(f"  {nombre}: no tiene un IMAGERY.TIF y un METADATA.DIM, se salta"); continue
            dest = f"{raiz}/tifs/{k:02d}"
            os.makedirs(dest, exist_ok=True)
            pref = os.path.dirname(img[0])
            for m in zf.namelist():
                if m.endswith("/") or os.path.dirname(m) != pref:
                    continue
                with zf.open(m) as fi, open(os.path.join(dest, os.path.basename(m)), "wb") as fo:
                    fo.write(fi.read())
        open(f"{dest}/origen.txt", "w", encoding="utf-8").write(nombre)
        print(f"  {nombre} -> tifs/{k:02d}"); k += 1

    # 2. georreferenciar lo que falta
    idx = json.load(open("docs/visor/datos_h/indice_h.json", encoding="utf-8"))["aglos"][A.slug]
    (s, w), (n, e) = idx["limites"]
    lon, lat = (w + e) / 2, (s + n) / 2
    epsg = 32700 + int((lon + 180) // 6) + 1
    hechas = set()
    rc = f"{georef}/resumen.csv"
    if os.path.exists(rc):
        import pandas as pd
        r = pd.read_csv(rc, dtype={"carpeta": str})
        hechas = set(r.loc[r.get("rmse_despues_m").notna(), "carpeta"].str.zfill(2)) if "rmse_despues_m" in r else set()
    faltan = [d for d in sorted(os.listdir(f"{raiz}/tifs")) if d.isdigit() and d not in hechas]
    if faltan:
        print(f"  georreferenciando {faltan} (EPSG:{epsg}); ~90 min por escena")
        r = subprocess.run([sys.executable, "scripts/26_spot_georef.py", "--slug", f"{c}/{A.anio}", "--escenas", *faltan,
                            "--epsg", str(epsg), f"--centro={lon:.4f},{lat:.4f}", "--cpus", str(A.cpus)])   # '=' porque empieza con '-' 
        if r.returncode:
            sys.exit("el paso 26 fallo")

# 3. un mosaico por fecha
por_fecha = {}
for t in sorted(glob.glob(f"{georef}/*_coreg.tif")):
    m = re.search(r"_(\d{4}-\d{2}-\d{2})_", os.path.basename(t))
    if m:
        por_fecha.setdefault(m.group(1), []).append(os.path.abspath(t))
for fe, ts in por_fecha.items():
    vrt = f"{georef}/mosaico_{fe}.vrt"
    gdal.BuildVRT(vrt, ts, srcNodata=0, VRTNodata=0).FlushCache()
    # rutas relativas a la carpeta del VRT (2026-12-29): asi el mosaico sirve copiado a otra computadora
    txt = open(vrt, encoding="utf-8").read()
    txt = re.sub(r'<SourceFilename relativeToVRT="0">[^<]*[\\/]([^\\/<]+)<', r'<SourceFilename relativeToVRT="1">\1<', txt)
    open(vrt, "w", encoding="utf-8").write(txt)
    print(f"  mosaico_{fe}.vrt: {len(ts)} escenas")
print(f"ok: {len(por_fecha)} mosaicos en {georef}/ -> siguiente: 65_validacion.py muestra --slug {A.slug} --anio {A.anio}")
