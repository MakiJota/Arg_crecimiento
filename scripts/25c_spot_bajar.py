# -*- coding: utf-8 -*-
"""Paso 25c · Baja las escenas SPOT elegidas por el paso 25b usando la sesion del navegador.

El login por script lo rechaza el cortafuegos de CNES (paso 25). Esta via usa la llave de acceso
(token "Bearer") de una sesion abierta en el navegador: el usuario la copia de las herramientas de
desarrollo (pestania Red, cabecera Authorization de un pedido a regards.cnes.fr/api/v1) y la deja en
el .env de la raiz como SWH_TOKEN=... (el .env no se sube a git). El token vence en horas; el script
nunca lo imprime. Puede fallar si el cortafuegos tambien rechaza las descargas por script: en ese
caso lo dice y no reintenta.

ENTRADA  raw/spot/<ciudad>/<anio>/seleccion.csv   (escena, descarga)
SALIDA   raw/spot/<ciudad>/<anio>/<escena>.zip     (se saltan las que ya estan y son zip validos)
Uso (desde Rpipe/):
  python scripts/25c_spot_bajar.py --ciudades corrientes --anios 1990      (prueba con una)
  python scripts/25c_spot_bajar.py                                         (todas las de raw/spot/*/*/seleccion.csv)
"""
import argparse, csv, glob, os, sys, time, urllib.error, urllib.request, zipfile

RPIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RPIPE)
ap = argparse.ArgumentParser()
ap.add_argument("--ciudades", help="coma; por defecto todas las carpetas con seleccion.csv")
ap.add_argument("--anios", default="1990,2000")
ap.add_argument("--max", type=int, default=0, help="bajar como mucho N escenas (0 = todas)")
A = ap.parse_args()

env = {}
for linea in open(os.path.join(os.path.dirname(RPIPE), ".env"), encoding="utf-8"):
    if "=" in linea and not linea.lstrip().startswith("#"):
        k, v = linea.split("=", 1); env[k.strip()] = v.strip().strip('"').strip("'")
token = (os.environ.get("SWH_TOKEN") or env.get("SWH_TOKEN", "")).removeprefix("Bearer ").strip()
if not token:
    sys.exit("falta SWH_TOKEN en el .env de la raiz (ver la cabecera de este script)")

anios = A.anios.split(",")
sels = sorted(f for f in glob.glob("raw/spot/*/*/seleccion.csv")
              if f.replace("\\", "/").split("/")[3] in anios
              and (not A.ciudades or f.replace("\\", "/").split("/")[2] in A.ciudades.split(",")))
if not sels:
    sys.exit("no hay seleccion.csv para esas ciudades y anios (correr el paso 25b)")

bajadas = fallidas = 0
for sel in sels:
    carpeta = os.path.dirname(sel)
    for fila in csv.DictReader(open(sel, encoding="utf-8")):
        destino = os.path.join(carpeta, fila["escena"] + ".zip")
        if os.path.exists(destino) and zipfile.is_zipfile(destino):
            print("ya esta", destino); continue
        if A.max and bajadas >= A.max:
            break
        url = fila["descarga"] + ("&" if "?" in fila["descarga"] else "?") + "token=" + token   # como lo hace el portal
        req = urllib.request.Request(url, headers={
            "Authorization": f"Bearer {token}", "Accept": "*/*",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:128.0) Gecko/20100101 Firefox/128.0"})
        parte = destino + ".part"
        try:
            with urllib.request.urlopen(req, timeout=300) as r, open(parte, "wb") as fh:
                tipo = r.headers.get("Content-Type", "")
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    fh.write(b)
        except urllib.error.HTTPError as e:
            cuerpo = e.read()[:400].decode("utf-8", "replace")
            if os.path.exists(parte):
                os.remove(parte)
            if e.code in (401, 403) and "Rejected" not in cuerpo:
                sys.exit(f"HTTP {e.code}: el token no sirve o vencio. Copiar uno nuevo del navegador al .env.")
            print(f"FALLO {fila['escena']}: HTTP {e.code} {cuerpo[:150]!r}")
            fallidas += 1; continue
        if not zipfile.is_zipfile(parte):
            muestra = open(parte, "rb").read(400).decode("utf-8", "replace")
            os.remove(parte)
            if "Request Rejected" in muestra:
                sys.exit("El cortafuegos de CNES rechaza tambien las descargas por script ('Request Rejected'): "
                         "hay que bajarlas desde el navegador.")
            print(f"FALLO {fila['escena']}: no llego un zip ({tipo}): {muestra[:150]!r}")
            fallidas += 1; continue
        os.replace(parte, destino)
        bajadas += 1
        print(f"ok {destino} ({os.path.getsize(destino) / 2**20:.1f} MB)")
        time.sleep(2)
print(f"listo: {bajadas} bajadas, {fallidas} fallidas")
