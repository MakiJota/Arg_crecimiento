# Paso 57d: MapBiomas 1991, 2001 y 2010 para el visor de la corrida H (nuevo, 2026-12-15).
# El MapBiomas pixel a pixel solo se puede bajar para 2019-2024 (copia de Source Cooperative; el bucket oficial
# devuelve 403). Los anios 1991, 2001 y 2010 existen como capas ya procesadas de la plataforma de Pedro
# (ag_43_manchas_contraste.py, MapBiomas Argentina coleccion 2, clase 24): docs/visor/datos/<aglo>/pedro_mb_<anio>.png,
# en la grilla vieja del perimetro de analisis. Son la HUELLA de Angel sobre MapBiomas (urbano + suburbano + franja +
# abierto capturado), no los pixeles urbanos, y cubren solo la caja de ese perimetro.
# Este paso las pasa (vecino mas cercano, las dos grillas son Web Mercator) a la grilla del visor H:
#   docs/visor/datos_h/<slug>/mbp_<anio>.png   R = valor de pedro_mb (bits 0-1 clase, 2-3 bordes), G = 1 dentro de la caja vieja
# y agrega a datos_h/indice_h.json, por aglomerado, mbp (anios) y mbp_lim (caja vieja, para dibujarla).
# Uso: python Rpipe/scripts/57d_mapbiomas_pedro_h.py   (despues de 57)
import json, math, re
from pathlib import Path
import numpy as np
from PIL import Image

VIS = Path(__file__).resolve().parents[1] / "docs" / "visor"
IH = VIS / "datos_h" / "indice_h.json"
ih = json.loads(IH.read_text(encoding="utf-8"))
vie = {c["slug"]: c for c in json.loads((VIS / "datos" / "indice.json").read_text(encoding="utf-8"))["ciudades"]}
nue = {c["slug"]: c for c in json.loads((VIS / "datos_v18" / "indice.json").read_text(encoding="utf-8"))["ciudades"]}

R = 6378137.0
mx = lambda lon: R * math.radians(lon)
my = lambda lat: R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))

for slug in ih["orden"]:
    base = re.sub(r"_v[0-9]+$", "", slug)
    o, n = vie.get(base), nue[slug]
    a = ih["aglos"][slug]
    a["mbp"], a["mbp_lim"] = [], None
    if not o:
        print(f"{slug}: sin capa vieja ({base})"); continue
    (s0, w0), (n0, e0) = o["limites"]
    (s1, w1), (n1, e1) = n["limites"]
    W0, H0, W1, H1 = o["ancho"], o["alto"], n["ancho"], n["alto"]
    # centros de pixel de la grilla nueva, en columnas / filas de la vieja
    x = mx(w1) + (np.arange(W1) + 0.5) * (mx(e1) - mx(w1)) / W1
    y = my(n1) - (np.arange(H1) + 0.5) * (my(n1) - my(s1)) / H1
    c = np.floor((x - mx(w0)) / ((mx(e0) - mx(w0)) / W0)).astype(int)
    r = np.floor((my(n0) - y) / ((my(n0) - my(s0)) / H0)).astype(int)
    cok, rok = (c >= 0) & (c < W0), (r >= 0) & (r < H0)
    dentro = rok[:, None] & cok[None, :]
    cc, rr = np.clip(c, 0, W0 - 1), np.clip(r, 0, H0 - 1)
    for y4 in (1990, 2000, 2010):
        if y4 not in o["pedro_mb"]:
            continue
        v = np.array(Image.open(VIS / "datos" / base / f"pedro_mb_{y4}.png"))
        v = v[..., 0] if v.ndim == 3 else v
        if v.shape != (H0, W0):
            raise SystemExit(f"{base} {y4}: {v.shape} no es {H0} x {W0}")
        out = np.where(dentro, v[rr[:, None], cc[None, :]], 0).astype(np.uint8)
        rgb = np.dstack([out, dentro.astype(np.uint8), np.zeros_like(out)])
        Image.fromarray(rgb, "RGB").save(VIS / "datos_h" / slug / f"mbp_{y4}.png", optimize=True)
        a["mbp"].append(y4)
    a["mbp_lim"] = o["limites"]
    print(slug, a["mbp"], f"caja vieja {W0} x {H0}")

IH.write_text(json.dumps(ih, ensure_ascii=False), encoding="utf-8")
