# 67j · datos del visor final de h_v4 (final_h_v4.html, paso 57h) (usuario, 2026-12-18)
#
# Escribe docs/visor/datos_h/<slug>/e4_<anio>.png con el mismo formato que e_<anio>.png del paso 57 (R = estado al empezar,
# G = estado final, B = clase del pixel), pero el estado final es h_v4 (paso 67e): en las celdas de H que h_v4 saca se
# apaga el bit de construido (EB = 1) de G y B pasa a una clase nueva con el motivo:
#   18 xw  sin WSF a 165 m        19 xa  agua o humedal         20 xc  relleno censal sin edificios ni calles de Overture
#   21 xr  construido rural (Angel) 22 xg  parque o verde sin edificios ni calles >= 1 ha
#   23 xm  arrastrado desde un anio posterior (sin demoliciones)   24 xh  relleno censal en manchas grandes (apagado)
# Asi el grafico de flujos, el panel derecho y la leyenda del visor describen h_v4 sin otro motor.
import importlib.util, os
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
def mod(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
E = mod("e67", "67e_hv4_visor.py")
CLASE = {1: 18, 2: 19, 5: 20, 6: 21, 7: 22, 4: 23, 3: 24}   # motivo de 67e -> clase del visor

for slug, a in E.ih["aglos"].items():
    H, V, motivo, (Hh, W), _ = E.capas_v4(slug, a)
    for y in E.BIT:
        e = np.array(Image.open(os.path.join(E.DH, slug, f"e_{y}.png")).convert("RGB"))
        sale = H[y] & ~V[y]
        if (~((e[..., 1] & 1) > 0) & H[y]).any(): raise SystemExit(f"{slug} {y}: H de 67e no coincide con G de e_")
        e[..., 1][sale] &= 0xFE
        b = e[..., 2]
        for m_, c in CLASE.items(): b[sale & (motivo[y] == m_)] = c
        if (sale & (motivo[y] == 0)).any(): raise SystemExit(f"{slug} {y}: celdas sacadas sin motivo")
        Image.fromarray(e, "RGB").save(os.path.join(E.DH, slug, f"e4_{y}.png"), optimize=True)
    print(slug, "ok", flush=True)
