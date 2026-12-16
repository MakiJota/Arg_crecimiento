# -*- coding: utf-8 -*-
"""Paso 62b · Comparacion independiente con WSF Evolution (DLR) para el paper.

WSF Evolution (Marconcini et al. 2021, CC BY 4.0) es un producto de construido de 30 m hecho con
otro sensor/metodo que GISD30, y termina en 2015. Sirve de comparador: no entra a la correccion.

Todo se mide en la MISMA grilla (la del visor H, Web Mercator ~30 m) y dentro del limite final v21:
  - GISD30 original y corregido: bit 0 de los canales R y G de datos_h/<slug>/e_<y>.png;
  - WSF: bits de datos_h/<slug>/wsf.png (paso 57e): 1 = 1990, 2 = 2000, 4 = 2010, 8 = 2015;
  - limite: el poligono 'geo' de indice_h.json, rasterizado en la grilla;
  - km2 por pixel: km_pix[<y>]['f'] de indice_h.json (area real de la celda Mercator).
Por anio (1990, 2000, 2010; WSF 2015 se compara con 2020 solo como referencia):
  km2 de cada fuente, cuanto de cada capa ve WSF, cuanto de lo que el corrector AGREGO y QUITO
  respecto de GISD30 ve WSF, y la densidad (personas del censo / km2) con las tres capas.
Poblacion: personas de paper/resultados/densidad_aglomerados.csv (paso 62).

Salidas (paper/resultados/): wsf_comparacion.csv (por aglomerado y anio), wsf.json (totales),
          fig_wsf_densidad.png
Uso: python scripts/62b_paper_wsf.py   (desde Rpipe/, despues del paso 62)
"""
import json, math
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw
import matplotlib
import matplotlib.ticker
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = "paper/resultados"
H = "docs/visor/datos_h"
ANIOS = [(1990, 1), (2000, 2), (2010, 4), (2020, 8)]   # 2020 <- WSF 2015
C_G, C_C, C_W = "#f47230", "#257de0", "#00b894"      # GISD30, corregido, WSF

ih = json.load(open(f"{H}/indice_h.json", encoding="utf-8"))["aglos"]
dens = pd.read_csv(f"{OUT}/densidad_aglomerados.csv")
corr = pd.read_csv("outputs/radios_aglomerados/correspondencia_construido.csv")
col_lim = [c for c in corr.columns if corr[c].isin(dens.aglomerado).all()][0]
col_run = [c for c in corr.columns if corr[c].isin(list(ih)).all()][0]
lim_de = dict(zip(corr[col_run], corr[col_lim]))

R_T = 6378137.0
merc = lambda lon, lat: (math.radians(lon) * R_T, math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * R_T)


def mascara(a):
    (s, w), (n, e) = a["limites"]
    W, Hh = int(a["w"]), int(a["h"])
    x0, y1 = merc(w, n); x1, y0 = merc(e, s)
    px = lambda lon, lat: ((merc(lon, lat)[0] - x0) / (x1 - x0) * W, (y1 - merc(lon, lat)[1]) / (y1 - y0) * Hh)
    im = Image.new("L", (W, Hh), 0); d = ImageDraw.Draw(im)
    for ft in a["geo"]["features"]:
        g = ft["geometry"]
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for pol in polys:
            d.polygon([px(*c[:2]) for c in pol[0]], fill=1)
            for hole in pol[1:]:
                d.polygon([px(*c[:2]) for c in hole], fill=0)
    return np.array(im, dtype=bool)


filas = []
for slug, a in ih.items():
    if not a.get("wsf"):
        raise SystemExit(f"{slug}: sin wsf.png (correr paso 57e)")
    m = mascara(a)
    wsf = np.array(Image.open(f"{H}/{slug}/wsf.png"))
    wsf = (wsf[..., 0] if wsf.ndim == 3 else wsf).astype(np.uint8)
    pers = dens[dens.aglomerado == lim_de[slug]].set_index("anio_construido").personas
    for y, bit in ANIOS:
        f = a["km_pix"][str(y)]["f"]
        e = np.array(Image.open(f"{H}/{slug}/e_{y}.png")).astype(np.uint8)
        g = (e[..., 0] & 1).astype(bool) & m
        c = (e[..., 1] & 1).astype(bool) & m
        w = ((wsf & bit) > 0) & m
        fuera = int((((e[..., 1] & 1) > 0) & ~m).sum())
        filas.append(dict(slug=slug, aglomerado=lim_de[slug], nombre=a["nombre"], anio=y,
                          anio_wsf=2015 if y == 2020 else y, personas=pers[y],
                          km2_gisd30=g.sum() * f, km2_corregido=c.sum() * f, km2_wsf=w.sum() * f,
                          km2_g_y_w=(g & w).sum() * f, km2_c_y_w=(c & w).sum() * f,
                          km2_agregado=(c & ~g).sum() * f, km2_agregado_w=(c & ~g & w).sum() * f,
                          km2_quitado=(g & ~c).sum() * f, km2_quitado_w=(g & ~c & w).sum() * f,
                          px_corr_fuera_limite=fuera))
d = pd.DataFrame(filas)
for k in ("gisd30", "corregido", "wsf"):
    d[f"dens_{k}"] = d.personas / d[f"km2_{k}"]
d.to_csv(f"{OUT}/wsf_comparacion.csv", index=False)

# --- totales de los 31 -------------------------------------------------------------------
t = d.groupby("anio").sum(numeric_only=True)
J = dict(n_aglomerados=int(d.slug.nunique()), px_corr_fuera_limite=int(d.px_corr_fuera_limite.sum()), anios={})
for y, _ in ANIOS:
    r = t.loc[y]
    J["anios"][str(y)] = dict(
        anio_wsf=2015 if y == 2020 else y, personas=float(r.personas),
        km2_gisd30=r.km2_gisd30, km2_corregido=r.km2_corregido, km2_wsf=r.km2_wsf,
        wsf_ve_gisd30_pct=100 * r.km2_g_y_w / r.km2_gisd30, wsf_ve_corregido_pct=100 * r.km2_c_y_w / r.km2_corregido,
        gisd30_ve_wsf_pct=100 * r.km2_g_y_w / r.km2_wsf, corregido_ve_wsf_pct=100 * r.km2_c_y_w / r.km2_wsf,
        km2_agregado=r.km2_agregado, km2_agregado_w=r.km2_agregado_w,
        agregado_ve_wsf_pct=100 * r.km2_agregado_w / r.km2_agregado,
        km2_quitado=r.km2_quitado, km2_quitado_w=r.km2_quitado_w,
        quitado_ve_wsf_pct=100 * r.km2_quitado_w / r.km2_quitado,
        dens_gisd30=r.personas / r.km2_gisd30, dens_corregido=r.personas / r.km2_corregido,
        dens_wsf=r.personas / r.km2_wsf)
A = J["anios"]
J["dens_cambio_90_10_pct"] = {k: 100 * (A["2010"][f"dens_{k}"] / A["1990"][f"dens_{k}"] - 1)
                              for k in ("gisd30", "corregido", "wsf")}
# por aglomerado: cambio de densidad 1990-2010 y cual de las dos capas queda mas cerca de WSF
p = d[d.anio.isin([1990, 2010])].pivot_table(index=["slug", "nombre"], columns="anio",
                                             values=["dens_gisd30", "dens_corregido", "dens_wsf"])
cam = pd.DataFrame({k: 100 * (p[(f"dens_{k}", 2010)] / p[(f"dens_{k}", 1990)] - 1)
                    for k in ("gisd30", "corregido", "wsf")})
cam["corr_mas_cerca"] = (cam.corregido - cam.wsf).abs() < (cam.gisd30 - cam.wsf).abs()
cam.reset_index().to_csv(f"{OUT}/wsf_cambio_densidad_90_10.csv", index=False)
J["aglos_corregido_mas_cerca_wsf"] = int(cam.corr_mas_cerca.sum())
km90 = d[d.anio == 1990].set_index("nombre")
J["aglos_corregido_mas_cerca_wsf_km2_1990"] = int(((km90.km2_corregido - km90.km2_wsf).abs()
                                                  < (km90.km2_gisd30 - km90.km2_wsf).abs()).sum())
json.dump(J, open(f"{OUT}/wsf.json", "w", encoding="utf-8"), indent=1, default=float)

# --- figura: densidad de los 31 con las tres capas, 1990-2010 (+ WSF 2015 contra 2020) -----
fig, ax = plt.subplots(figsize=(6.4, 4))
xs = [1990, 2000, 2010]
for k, col, lab in (("gisd30", C_G, "GISD30 as published"), ("corregido", C_C, "Corrected"), ("wsf", C_W, "WSF Evolution")):
    ys = [A[str(y)][f"dens_{k}"] for y in xs]
    ax.plot(xs, ys, color=col, lw=2, marker="o", ms=8, mec="white", mew=2, label=lab)
ax.set_xticks(xs); ax.set_xlim(1987, 2013)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.set_ylabel("Persons per km² of built-up land")
ax.set_title("31 agglomerations: density with three built-up layers", fontsize=11, loc="left")
for s_ in ("top", "right"):
    ax.spines[s_].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", lw=0.8); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=9)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_wsf_densidad.png", dpi=200)
print(json.dumps({k: v for k, v in J.items() if k != "anios"}, indent=1, default=float))
for y in ("1990", "2000", "2010", "2020"):
    print(y, {k: round(v, 1) for k, v in A[y].items()})
