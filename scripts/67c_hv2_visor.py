# 67c · h_v2 para los 31 aglomerados, como capa del visor H (final_rules_h.html)
#
# h_v2 (paso 67): en las ciudades secas (SECAS de 67_final_rules.py) queda H; en el resto, H mas las celdas de GISD30
# que H saco por las dos remociones ("on": sin edificio de Overture a 30 m; "rx": recorte de la regla 3).
# Acumulado: lo que vuelve en un anio vuelve tambien en los siguientes (no demoliciones).
# Es por celda sobre la capa final de H: no se vuelve a correr el motor de reglas.
#
# Salida: docs/visor/datos_h/<slug>/hv2.png
#   R: bits 1/2/4/8 = h_v2 construido en 1990/2000/2010/2020
#   G: mismos bits = celdas que h_v2 agrega sobre H
# y `hv2` en indice_h.json: {"seca": bool, "km2": {anio: [H, h_v2]}}.
# Despues: python scripts/57c_visor_h_html.py
import importlib.util, json, os
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
sp = importlib.util.spec_from_file_location("fr", os.path.join(AQUI, "67_final_rules.py"))
fr = importlib.util.module_from_spec(sp); sp.loader.exec_module(fr)
DH = os.path.join(RAIZ, "docs", "visor", "datos_h")
IHf = os.path.join(DH, "indice_h.json")
ih = json.load(open(IHf, encoding="utf-8"))
BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8}

for slug, a in ih["aglos"].items():
    meta = json.load(open(os.path.join(fr.RUN, slug, "meta.json")))
    W, Hh = meta["w"], meta["h"]
    seca = slug in fr.SECAS
    R = np.zeros((Hh, W), np.uint8); G = np.zeros((Hh, W), np.uint8)
    vuelve = np.zeros((Hh, W), bool); km = {}
    for y, b in BIT.items():
        e = np.asarray(Image.open(os.path.join(DH, slug, f"e_{y}.png")).convert("RGB"))
        if e.shape[:2] != (Hh, W):
            raise SystemExit(f"{slug} {y}: grilla {e.shape[:2]} != corrida {(Hh, W)}")
        g = (e[..., 0] & 1) > 0; h = (e[..., 1] & 1) > 0
        if not seca:
            cls = np.fromfile(os.path.join(fr.RUN, slug, "raw", f"{y}_cls.u8"), np.uint8).reshape(Hh, W)
            vuelve |= g & ((cls == fr.ON) | (cls == fr.RX))
        v2 = h | vuelve
        R[v2] |= b; G[v2 & ~h] |= b
        f = a["km_pix"][str(y)]["f"]
        km[y] = [round(float(h.sum()) * f, 2), round(float(v2.sum()) * f, 2)]
    Image.fromarray(np.dstack([R, G, np.zeros_like(R)]), "RGB").save(os.path.join(DH, slug, "hv2.png"), optimize=True)
    a["hv2"] = {"seca": seca, "km2": km}
    print(f"{slug:26s} {'dry ' if seca else 'humid'}", " ".join(f"{y}: H {v[0]:8.1f} v2 {v[1]:8.1f}" for y, v in km.items()))

json.dump(ih, open(IHf, "w", encoding="utf-8"), ensure_ascii=False)
print("indice_h.json: hv2 en", len(ih["aglos"]), "aglomerados")
