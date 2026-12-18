# -*- coding: utf-8 -*-
"""Paso 25b · Catalogo SPOT (CNES Spot World Heritage) y eleccion de escenas por aglomerado y anio.

Para la validacion con SPOT (paso 65): busca en el catalogo publico de SWH las escenas
pancromaticas 10 m (SPOT 1-3 modo P, SPOT 4 modo M) alrededor de cada anio objetivo y elige,
con un recubrimiento voraz, las menos escenas que cubren la zona a validar.

Zona a validar = limite final v21 del aglomerado, recortado a 3 km de lo construido corregido
2020 (visor H). Se mide sobre una submuestra regular de celdas (1 de cada 10 por lado).

Eleccion (voraz): en cada vuelta toma la escena que mas celdas nuevas cubre, primero entre las
de nubes <= 10 %, despues <= 25 %; desempata por cercania al anio objetivo. Para al llegar al
98 % o cuando ninguna escena suma 1 %. Las nubes son de la escena entera: mirar el quicklook.

La descarga de escenas NO se puede automatizar: el cortafuegos de CNES rechaza el login por
script ("Request Rejected", probado otra vez el 2026-12-16). Se bajan a mano desde el portal
(https://regards.cnes.fr/user/swh/modules/58), con la lista que escribe este paso.

SALIDAS
  raw/spot/<ciudad>/<anio>/seleccion.csv     escenas elegidas (mismo formato que Salta 1990)
  raw/spot/<ciudad>/<anio>/quicklooks/*.jpg  vistas previas
  outputs/spot/<ciudad>/swh_<anio>.csv       todo lo que devolvio el catalogo, con su cobertura
  outputs/spot/DESCARGAS.md                  lista para bajar a mano, por aglomerado y anio

Uso (entorno conda spot_georef, desde Rpipe/):
  .../envs/spot_georef/python.exe scripts/25b_spot_catalogo.py --slugs salta_v21,neuquen_v21 --anios 1990,2000
"""
import argparse, csv, datetime as dt, json, math, os, re, time, urllib.parse, urllib.request
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import shapely
from shapely import wkt

ap = argparse.ArgumentParser()
ap.add_argument("--slugs", default="salta_v21,neuquen_v21,san_juan_v18,tucuman_v21,cordoba_v21,"
                                     "mar_del_plata_v18,rosario_v21,corrientes_v18,santa_rosa_v18")
ap.add_argument("--anios", default="1990,2000")
ap.add_argument("--ventana", type=float, default=1.5, help="anios a cada lado del objetivo")
ap.add_argument("--margen-km", type=float, default=3.0)
ap.add_argument("--meta", type=float, default=0.98)
ap.add_argument("--sin-quicklooks", action="store_true")
A = ap.parse_args()

H = "docs/visor/datos_h"
URL = "https://regards.cnes.fr/api/v1/rs-catalog/engines/opensearch/dataobjects/search"
IDX = json.load(open(f"{H}/indice_h.json", encoding="utf-8"))["aglos"]
R_T = 6378137.0
# Salta 1990 ya esta bajada y georreferenciada (pasos 25-26, raw/spot/salta/)
HECHO = {("salta", 1990)}


def ciudad(slug):
    return re.sub(r"_v\d+$", "", slug)


def zona(slug):
    """Celdas de la zona a validar (submuestra 1:10), en lon/lat."""
    a = IDX[slug]
    (s, w), (n, e) = a["limites"]
    W, Hh = int(a["w"]), int(a["h"])
    x0, y1 = math.radians(w) * R_T, math.log(math.tan(math.pi / 4 + math.radians(n) / 2)) * R_T
    x1, y0 = math.radians(e) * R_T, math.log(math.tan(math.pi / 4 + math.radians(s) / 2)) * R_T
    dx, dy = (x1 - x0) / W, (y1 - y0) / Hh

    def a_px(lon, lat):
        mx, my = math.radians(lon) * R_T, math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * R_T
        return (mx - x0) / dx, (y1 - my) / dy

    im = Image.new("L", (W, Hh), 0); dr = ImageDraw.Draw(im)
    for ft in a["geo"]["features"]:
        g = ft["geometry"]
        for pol in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            dr.polygon([a_px(*c[:2]) for c in pol[0]], fill=1)
            for hole in pol[1:]:
                dr.polygon([a_px(*c[:2]) for c in hole], fill=0)
    lim = np.array(im, dtype=bool)
    C = (np.array(Image.open(f"{H}/{slug}/e_2020.png"))[..., 1] & 1).astype(bool)
    lado_m = math.sqrt(a["km_pix"]["2020"]["f"]) * 1000
    cerca = ndimage.distance_transform_edt(~C) * lado_m <= A.margen_km * 1000
    z = lim & cerca
    rr, cc = np.nonzero(z[::10, ::10])
    mx, my = x0 + (cc * 10 + 0.5) * dx, y1 - (rr * 10 + 0.5) * dy
    lon = np.degrees(mx / R_T)
    lat = np.degrees(2 * np.arctan(np.exp(my / R_T)) - math.pi / 2)
    return lon, lat, (float(lon.min()), float(lat.min()), float(lon.max()), float(lat.max()))


def buscar(caja, d0, d1):
    fs, pag = [], 0
    while True:
        q = urllib.parse.urlencode({"scope": "swh", "box": ",".join(f"{v:.4f}" for v in caja),
                                    "q": f"properties.DataDate:[{d0}T00:00:00Z TO {d1}T23:59:59Z]",
                                    "maxRecords": 100, "page": pag})
        for intento in range(4):
            try:
                d = json.load(urllib.request.urlopen(f"{URL}?{q}", timeout=120)); break
            except Exception:
                if intento == 3: raise
                time.sleep(5 * (intento + 1))
        fs += d["features"]
        tot = d.get("properties", {}).get("totalResults", len(fs))
        pag += 1
        if not d["features"] or len(fs) >= tot:
            return fs


filas_md = []
for slug in A.slugs.split(","):
    cd = ciudad(slug)
    lon, lat, caja = zona(slug)
    for anio in [int(x) for x in A.anios.split(",")]:
        if (cd, anio) in HECHO:
            print(f"{slug} {anio}: ya bajado y georreferenciado, se salta")
            filas_md.append((slug, anio, None, None)); continue
        obj = dt.date(anio, 7, 1)
        d0 = (obj - dt.timedelta(days=int(365.25 * A.ventana))).isoformat()
        d1 = (obj + dt.timedelta(days=int(365.25 * A.ventana))).isoformat()
        fs = buscar(caja, d0, d1)
        esc = {}
        for f in fs:
            p = f["properties"]
            t = p.get("SceneName") or p["title"]          # "title" es la pasada entera; SceneName, la escena que se baja
            if not re.search(r"_(P|M)_", p["title"]) or p.get("ProcessingLevel") != "1A":
                continue                                   # solo pancromatico 10 m, nivel 1A
            if t in esc and esc[t]["nubes"] <= p["CloudCover"]:
                continue
            g = wkt.loads(p["PolygonWKT"])
            fecha = dt.date.fromisoformat(p["DataDate"][:10])
            esc[t] = dict(escena=t, pasada=p["title"], fecha=fecha.isoformat(), satelite=p["PlatformName"],
                          instrumento=p["InstrumentName"], nubes=p["CloudCover"],
                          incidencia=round(p["IncidenceAngle"], 1), mb=round(p.get("DataFileSize", 0) / 2**20, 1),
                          dias=abs((fecha - obj).days), geom=g,
                          descarga=p.get("rawdata", ""), quicklook=p.get("quicklook", ""))
        lista = list(esc.values())
        for e_ in lista:
            e_["cubre"] = shapely.contains_xy(e_["geom"], lon, lat)
            e_["cubre_pct"] = round(100 * e_["cubre"].mean(), 1)
        os.makedirs(f"outputs/spot/{cd}", exist_ok=True)
        cols = ["fecha", "satelite", "instrumento", "nubes", "incidencia", "cubre_pct", "mb", "escena", "pasada", "quicklook", "descarga"]
        with open(f"outputs/spot/{cd}/swh_{anio}.csv", "w", newline="", encoding="utf-8") as fh:
            wr = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); wr.writeheader()
            wr.writerows(sorted(lista, key=lambda z: z["fecha"]))
        cubierto = np.zeros(lon.size, bool)
        elegidas = []
        for tope in (10, 25):
            while cubierto.mean() < A.meta:
                cand = [e_ for e_ in lista if e_["nubes"] <= tope and e_ not in elegidas]
                if not cand: break
                mejor = max(cand, key=lambda z: ((z["cubre"] & ~cubierto).sum(), -z["dias"], -z["nubes"]))
                gan = (mejor["cubre"] & ~cubierto).mean()
                if gan < 0.01: break
                mejor["suma_pct"] = round(100 * gan, 1)
                elegidas.append(mejor); cubierto |= mejor["cubre"]
        dest = f"raw/spot/{cd}/{anio}"
        os.makedirs(dest, exist_ok=True)
        with open(f"{dest}/seleccion.csv", "w", newline="", encoding="utf-8") as fh:
            wr = csv.DictWriter(fh, fieldnames=["fecha", "satelite", "instrumento", "nubes", "suma_pct", "mb", "escena", "pasada", "descarga", "quicklook"],
                                extrasaction="ignore")
            wr.writeheader(); wr.writerows(elegidas)
        if not A.sin_quicklooks:
            os.makedirs(f"{dest}/quicklooks", exist_ok=True)
            for e_ in elegidas:
                ql = f"{dest}/quicklooks/{e_['escena']}.jpg"
                if e_["quicklook"] and not os.path.exists(ql):
                    try:
                        urllib.request.urlretrieve(e_["quicklook"], ql)
                    except Exception as ex:
                        print("  quicklook fallo", e_["escena"], ex)
        print(f"{slug} {anio}: {len(lista)} escenas pan en el catalogo ({d0} a {d1}); elegidas {len(elegidas)}, "
              f"cubren {100 * cubierto.mean():.1f} % de la zona")
        filas_md.append((slug, anio, elegidas, round(100 * cubierto.mean(), 1)))

# lista para bajar a mano
L = ["# Escenas SPOT para bajar a mano (paso 25b)", "",
     "Portal: https://regards.cnes.fr/user/swh/modules/58 (con la cuenta de `.env`). Buscar cada escena por su",
     "nombre, bajar el zip y dejarlo en la carpeta indicada. Despues: paso 26 (georreferenciacion) y paso 65 (muestra).",
     "La cobertura es la de la zona a validar (limite v21 a 3 km de lo construido 2020). Las nubes son de la escena",
     "entera: mirar el quicklook antes de bajar.", ""]
for slug, anio, el, cub in filas_md:
    cd = ciudad(slug)
    L.append(f"## {IDX[slug]['nombre']} · {anio}")
    if el is None:
        L += ["", "Ya bajada y georreferenciada (`raw/spot/salta/`).", ""]; continue
    L += ["", f"Carpeta: `raw/spot/{cd}/{anio}/` · cobertura de la zona: **{cub} %** con {len(el)} escenas", ""]
    if el:
        L += ["| Fecha | Satelite | Nubes % | Suma % | MB | Escena |", "|---|---|---|---|---|---|"]
        L += [f"| {e_['fecha']} | {e_['satelite']} | {e_['nubes']} | {e_['suma_pct']} | {e_['mb']} | `{e_['escena']}` |" for e_ in el]
    L.append("")
open("outputs/spot/DESCARGAS.md", "w", encoding="utf-8").write("\n".join(L))
print("ok -> outputs/spot/DESCARGAS.md")
