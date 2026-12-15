# Paso 57: datos del visor de resultados de la corrida final H (nuevo, 2026-12-15).
# No recalcula nada: empaqueta lo que ya escribieron los pasos 43, 44, 51, 53 y 49 para que docs/visor/final_rules_h.html
# (generado desde final_rules_cut.html por 57c_visor_h_html.py) lo muestre. Por aglomerado escribe
# docs/visor/datos_h/<slug>/e_<anio>.png, en la grilla del visor (la misma de datos_v18, se comprueba):
#   R = estado del motor al empezar (E0: bits 1 construido, 2 ciudad, 4 franja, 8 bloqueado)
#   G = estado final (E4, despues de la regla 3, el censo del paso 53 y sin demoliciones del paso 51)
#   B = clase del pixel (indice en KN de meta.json: la regla o el paso que lo dejo como esta)
# y docs/visor/datos_h/indice_h.json: corrida, cambios, ajustes de las reglas, KN, colores y nombres, y por aglomerado
# las cifras del reporte del paso 49 (datos.js: GISD30 y corregido por anio, flujos por causa, tipologia, pasos).
# El MapBiomas 2020 en la misma grilla lo escribe 57b_mapbiomas_visor.R (mb_2020.png).
# Uso: python Rpipe/scripts/57_visor_h.py [--corrida reglas_v21_final_2026-12-11_censo_adelante]
import argparse, json, shutil
from pathlib import Path
import numpy as np
from PIL import Image

RPIPE = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--corrida", default="reglas_v21_final_2026-12-11_censo_adelante")
ap.add_argument("--salida", default="datos_h")
a = ap.parse_args()

RUN = RPIPE / "outputs" / "gisd30_reglas" / a.corrida
REP = RPIPE / "outputs" / "gisd30_reglas" / "reportes" / a.corrida
SAL = RPIPE / "docs" / "visor" / a.salida
VIS = RPIPE / "docs" / "visor" / "datos_v18" / "indice.json"
ANIOS = ["1990", "2000", "2010", "2020"]

txt = (REP / "datos.js").read_text(encoding="utf-8")
D = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
vis = {c["slug"]: c for c in json.loads(VIS.read_text(encoding="utf-8"))["ciudades"]}
SAL.mkdir(parents=True, exist_ok=True)

aglos, KN, ajustes = {}, None, None
for slug in D["orden"]:
    m = json.loads((RUN / slug / "meta.json").read_text(encoding="utf-8"))
    w, h = m["w"], m["h"]
    KN = KN or m["KN"]
    if m["KN"] != KN:
        raise SystemExit(f"{slug}: KN distinto del resto")
    ajustes = ajustes or m.get("settings")
    rd = lambda f: np.fromfile(RUN / slug / "raw" / f, np.uint8)
    pm = rd("0_PM.u8") > 0
    d = SAL / slug
    d.mkdir(exist_ok=True)
    km = {}
    for y in ANIOS:
        cls, e4, e0 = rd(f"{y}_cls.u8"), rd(f"{y}_E4.u8"), rd(f"{y}_E0.u8")
        if not (cls.size == e4.size == e0.size == pm.size == w * h):
            raise SystemExit(f"{slug} {y}: tamanos distintos")
        v = vis.get(slug)
        if v and (v["ancho"], v["alto"]) != (w, h):
            raise SystemExit(f"{slug}: la grilla del visor ({v['ancho']} x {v['alto']}) no es la de la corrida")
        rgb = np.dstack([e0.reshape(h, w), e4.reshape(h, w), cls.reshape(h, w)])
        Image.fromarray(rgb, "RGB").save(d / f"e_{y}.png", optimize=True)
        (d / f"h_{y}.png").unlink(missing_ok=True)
        f = m["anios"][y]["f_km2_px"]
        km[y] = {"final": float(((e4 & 1) > 0)[pm].sum() * f), "gisd": float(((e0 & 1) > 0)[pm].sum() * f), "f": f}
    r = D["aglos"][slug]
    v = vis.get(slug, {})
    aglos[slug] = {k: r[k] for k in ("slug", "nombre", "limite", "gisd", "corr", "flujos", "construido", "mancha", "tip", "pasos", "geo")}
    aglos[slug].update(w=w, h=h, limites=m["limites"], mpx=m["mpx"], km_pix=km,
                       landsat=v.get("landsat", []), mb=(d / "mb_2020.png").exists())
    print("ok", slug, w, h)

indice = {k: D[k] for k in ("corrida", "base", "cambios", "generado", "anios", "periodos", "colores", "nombres", "tipos", "orden_rem", "orden_add")}
indice.update(KN=KN, ajustes=ajustes, orden=D["orden"], aglos=aglos)
(SAL / "indice_h.json").write_text(json.dumps(indice, ensure_ascii=False), encoding="utf-8")
print("indice_h.json:", len(aglos), "aglomerados")
