# -*- coding: utf-8 -*-
"""Paso 62 · Resultados del paper: densidad sobre construido, GISD30 original vs corregido.

Para cada aglomerado (limite final v21) y cada corte (1990/1991, 2000/2001, 2010/2010, 2020/2022):
  - poblacion: suma de pop_* de los radios 2022 del panel (paso 61; los censos anteriores
    reasignados a radios 2022 por area, paso 59);
  - construido GISD30 original dentro del limite (capa gisd30_<y> de resumen_tipologia.csv);
  - construido corregido (capa construido_<y>);
  - densidad = personas / km2 construido, con los dos construidos;
  - tasas anuales (log) de construido y de poblacion por periodo, y el cociente LCRPGR
    (indicador ODS 11.3.1: tasa de consumo de suelo / tasa de crecimiento de poblacion).
Los anios de censo no coinciden con los de GISD30 (1991, 2001, 2022 contra 1990, 2000, 2020):
las tasas usan los anios de cada fuente por separado.

Entradas: outputs/radios_aglomerados/radios_panel.csv
          outputs/gisd30_reglas/reglas_v21_final_2026-12-11_censo_adelante/resumen_tipologia.csv
          outputs/radios_aglomerados/correspondencia_construido.csv
Salidas (paper/resultados/): densidad_aglomerados.csv, tasas_periodos.csv, resumen.json,
          fig_densidad_total.png, fig_densidad_cambio.png, fig_lcrpgr.png
Uso: python scripts/62_paper_densidad.py   (desde Rpipe/)
"""
import json, math, os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RUN = "outputs/gisd30_reglas/reglas_v21_final_2026-12-11_censo_adelante"
OUT = "paper/resultados"
os.makedirs(OUT, exist_ok=True)
CORTES = [("90", 1990, 1991), ("00", 2000, 2001), ("10", 2010, 2010), ("20", 2020, 2022)]
C_G, C_C = "#f47230", "#257de0"      # GISD30 original, corregido

p = pd.read_csv("outputs/radios_aglomerados/radios_panel.csv", dtype={"cod": str, "prov": str})
corr = pd.read_csv("outputs/radios_aglomerados/correspondencia_construido.csv")
r = pd.read_csv(f"{RUN}/resumen_tipologia.csv")
# columnas de la correspondencia: aglomerado del limite y slug de la corrida
col_lim = [c for c in corr.columns if corr[c].isin(p.aglomerado).all()][0]
col_run = [c for c in corr.columns if corr[c].isin(r.aglomerado).all()][0]
m = dict(zip(corr[col_lim], corr[col_run]))

pop = p.groupby(["aglomerado", "aglomerado_nombre"])[[f"pop_{k}" for k, _, _ in CORTES]].sum().reset_index()
filas = []
for _, a in pop.iterrows():
    s = r[r.aglomerado == m[a.aglomerado]]
    for k, yb, yc in CORTES:
        g = s[(s.capa == f"gisd30_{yb}")].km2.sum()
        c = s[(s.capa == f"construido_{yb}")].km2.sum()
        filas.append(dict(aglomerado=a.aglomerado, nombre=a.aglomerado_nombre, anio_construido=yb,
                          anio_censo=yc, personas=a[f"pop_{k}"], km2_gisd30=g, km2_corregido=c,
                          dens_gisd30=a[f"pop_{k}"] / g if g else math.nan,
                          dens_corregido=a[f"pop_{k}"] / c if c else math.nan))
d = pd.DataFrame(filas)
tot = d.groupby(["anio_construido", "anio_censo"])[["personas", "km2_gisd30", "km2_corregido"]].sum().reset_index()
tot["aglomerado"], tot["nombre"] = "total_31", "31 agglomerations"
tot["dens_gisd30"] = tot.personas / tot.km2_gisd30
tot["dens_corregido"] = tot.personas / tot.km2_corregido
d = pd.concat([d, tot], ignore_index=True)
d.to_csv(f"{OUT}/densidad_aglomerados.csv", index=False)

# tasas por periodo
t = []
for ag, g in d.groupby("aglomerado"):
    g = g.sort_values("anio_construido").reset_index(drop=True)
    for i in range(len(g) - 1):
        a, b = g.iloc[i], g.iloc[i + 1]
        n_b, n_c = b.anio_construido - a.anio_construido, b.anio_censo - a.anio_censo
        pgr = math.log(b.personas / a.personas) / n_c
        row = dict(aglomerado=ag, nombre=a.nombre, periodo=f"{a.anio_construido}-{b.anio_construido}", pgr=pgr)
        for v in ("gisd30", "corregido"):
            lcr = math.log(b[f"km2_{v}"] / a[f"km2_{v}"]) / n_b
            row[f"lcr_{v}"] = lcr
            row[f"lcrpgr_{v}"] = lcr / pgr if pgr > 0 else math.nan
            row[f"dens_cambio_{v}"] = b[f"dens_{v}"] / a[f"dens_{v}"] - 1
        t.append(row)
    a, b = g.iloc[0], g.iloc[-1]
    pgr = math.log(b.personas / a.personas) / (b.anio_censo - a.anio_censo)
    row = dict(aglomerado=ag, nombre=a.nombre, periodo="1990-2020", pgr=pgr)
    for v in ("gisd30", "corregido"):
        lcr = math.log(b[f"km2_{v}"] / a[f"km2_{v}"]) / (b.anio_construido - a.anio_construido)
        row[f"lcr_{v}"], row[f"lcrpgr_{v}"] = lcr, (lcr / pgr if pgr > 0 else math.nan)
        row[f"dens_cambio_{v}"] = b[f"dens_{v}"] / a[f"dens_{v}"] - 1
    t.append(row)
t = pd.DataFrame(t)
t.to_csv(f"{OUT}/tasas_periodos.csv", index=False)

# resumen para el texto
T = d[d.aglomerado == "total_31"].set_index("anio_construido")
Tt = t[t.aglomerado == "total_31"].set_index("periodo")
ag = t[(t.periodo == "1990-2020") & (t.aglomerado != "total_31")]
dif = (ag.dens_cambio_corregido - ag.dens_cambio_gisd30) * 100
res = dict(
    n_aglomerados=int(ag.shape[0]),
    personas={int(y): int(T.loc[y, "personas"]) for y in T.index},
    km2_gisd30={int(y): round(T.loc[y, "km2_gisd30"], 1) for y in T.index},
    km2_corregido={int(y): round(T.loc[y, "km2_corregido"], 1) for y in T.index},
    dens_gisd30={int(y): round(T.loc[y, "dens_gisd30"]) for y in T.index},
    dens_corregido={int(y): round(T.loc[y, "dens_corregido"]) for y in T.index},
    dens_cambio_90_20_pct=dict(gisd30=round(100 * Tt.loc["1990-2020", "dens_cambio_gisd30"], 1),
                               corregido=round(100 * Tt.loc["1990-2020", "dens_cambio_corregido"], 1)),
    lcrpgr={per: dict(gisd30=round(Tt.loc[per, "lcrpgr_gisd30"], 2), corregido=round(Tt.loc[per, "lcrpgr_corregido"], 2))
            for per in Tt.index},
    aglos_dif_mayor_10pp=int((dif.abs() > 10).sum()),
    aglos_signo_distinto=int(((ag.dens_cambio_corregido > 0) != (ag.dens_cambio_gisd30 > 0)).sum()),
    dif_pp_mediana=round(float(dif.median()), 1),
    dif_pp_max=dict(nombre=ag.loc[dif.abs().idxmax(), "nombre"], pp=round(float(dif.loc[dif.abs().idxmax()]), 1)),
)
json.dump(res, open(f"{OUT}/resumen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- figuras ----
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": "#888", "axes.labelcolor": "#333", "xtick.color": "#555", "ytick.color": "#555"})
f, ax = plt.subplots(figsize=(6, 3.8))
yrs = list(T.index)
for v, col, lab in (("gisd30", C_G, "GISD30 as published"), ("corregido", C_C, "Corrected")):
    ax.plot(yrs, T[f"dens_{v}"], color=col, lw=2, marker="o", ms=6)
    ax.annotate(lab, (yrs[-1], T.loc[yrs[-1], f"dens_{v}"]), xytext=(6, 0), textcoords="offset points",
                va="center", color="#333")
ax.set_xticks(yrs); ax.set_xlim(1987, 2030)
ax.set_ylabel("Persons per km² of built-up")
ax.grid(axis="y", color="#e5e5e5"); ax.set_axisbelow(True)
ax.set_title("31 Argentine agglomerations, v21 boundaries", loc="left", fontsize=10, color="#333")
f.tight_layout(); f.savefig(f"{OUT}/fig_densidad_total.png", dpi=200); plt.close(f)

o = ag.sort_values("dens_cambio_corregido")
f, ax = plt.subplots(figsize=(6.5, 8))
yy = range(len(o))
for i, (_, x) in enumerate(o.iterrows()):
    ax.plot([100 * x.dens_cambio_gisd30, 100 * x.dens_cambio_corregido], [i, i], color="#bbb", lw=1, zorder=1)
ax.scatter(100 * o.dens_cambio_gisd30, yy, s=40, color=C_G, label="GISD30 as published", zorder=2, edgecolor="white", lw=1.5)
ax.scatter(100 * o.dens_cambio_corregido, yy, s=40, color=C_C, label="Corrected", zorder=3, edgecolor="white", lw=1.5)
ax.axvline(0, color="#888", lw=1)
ax.set_yticks(list(yy)); ax.set_yticklabels(o.nombre, fontsize=8)
ax.set_xlabel("Change in persons per km² of built-up, 1990–2020 (%)")
ax.legend(loc="lower right", frameon=False)
ax.grid(axis="x", color="#e5e5e5"); ax.set_axisbelow(True)
f.tight_layout(); f.savefig(f"{OUT}/fig_densidad_cambio.png", dpi=200); plt.close(f)

per = [x for x in Tt.index if x != "1990-2020"]
f, ax = plt.subplots(figsize=(6, 3.6))
w = 0.36
for j, (v, col, lab) in enumerate((("gisd30", C_G, "GISD30 as published"), ("corregido", C_C, "Corrected"))):
    xs = [i + (j - 0.5) * w for i in range(len(per))]
    ax.bar(xs, [Tt.loc[q, f"lcrpgr_{v}"] for q in per], width=w - 0.03, color=col, label=lab)
ax.axhline(1, color="#888", lw=1, ls="--")
ax.set_xticks(range(len(per))); ax.set_xticklabels(per)
ax.set_ylabel("LCRPGR (SDG 11.3.1)")
ax.legend(frameon=False); ax.grid(axis="y", color="#e5e5e5"); ax.set_axisbelow(True)
f.tight_layout(); f.savefig(f"{OUT}/fig_lcrpgr.png", dpi=200); plt.close(f)
print(json.dumps(res, ensure_ascii=False, indent=1))
