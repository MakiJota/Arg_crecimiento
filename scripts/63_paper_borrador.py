# -*- coding: utf-8 -*-
"""Paso 63 · Llena el borrador del paper con las cifras de los archivos de resultados.

Lee paper/articulo/PAPER_borrador.template.md y escribe paper/articulo/PAPER_borrador.md,
reemplazando cada {clave} por su valor. Ninguna cifra del borrador se escribe a mano.
Fuentes: paper/resultados/resumen.json (paso 62), wsf.json (paso 62b), outputs/limite_final_v21/resumen.csv,
         resumen_tipologia.csv de la corrida final, paper/METODOS.md (reglas del limite).
Uso: python scripts/62_paper_densidad.py && python scripts/62b_paper_wsf.py && python scripts/63_paper_borrador.py  (desde Rpipe/)
"""
import json, re, datetime
import pandas as pd

R = json.load(open("paper/resultados/resumen.json", encoding="utf-8"))
L = pd.read_csv("outputs/limite_final_v21/resumen.csv")
T = pd.read_csv("outputs/gisd30_reglas/reglas_v21_final_2026-12-11_censo_adelante/resumen_tipologia.csv")
t = T[(T.capa == "tipologia_1990_2020") & T.codigo.isin([1, 2, 3])].groupby("codigo").km2.sum()
met = open("paper/METODOS.md", encoding="utf-8").read()
reglas = met.split("### The rules, in the order they run", 1)[1].split("### Worked example", 1)[0].strip()

n = lambda x, d=0: f"{x:,.{d}f}"
v = dict(fecha=datetime.date.today().isoformat(), n_aglos=R["n_aglomerados"],
         radios_final=n(L.radios_final.sum()), personas_final=n(L.personas_final.sum()),
         km2_final=n(L.km2_final.sum()),
         dc_g=n(abs(R["dens_cambio_90_20_pct"]["gisd30"]), 1), dc_c=n(abs(R["dens_cambio_90_20_pct"]["corregido"]), 1),
         n_dif10=R["aglos_dif_mayor_10pp"], n_signo=R["aglos_signo_distinto"], dif_med=n(R["dif_pp_mediana"], 1),
         dif_max_pp=n(R["dif_pp_max"]["pp"], 1), dif_max_nom=R["dif_pp_max"]["nombre"],
         new_9020=n(t.sum(), 1), inf_pct=n(100 * t[1] / t.sum()), ext_pct=n(100 * t[2] / t.sum()),
         lea_pct=n(100 * t[3] / t.sum()), metodo_limite=reglas)
for y in ("1990", "2000", "2010", "2020"):
    v[f"kg_{y}"] = n(R["km2_gisd30"][y], 1); v[f"kc_{y}"] = n(R["km2_corregido"][y], 1)
    v[f"p_{y}"] = n(R["personas"][y]); v[f"dg_{y}"] = n(R["dens_gisd30"][y]); v[f"dc_{y}"] = n(R["dens_corregido"][y])
for per, k in (("1990-2000", "9000"), ("2000-2010", "0010"), ("2010-2020", "1020"), ("1990-2020", "9020")):
    v[f"lc_g_{k}"] = f"{R['lcrpgr'][per]['gisd30']:.2f}"; v[f"lc_c_{k}"] = f"{R['lcrpgr'][per]['corregido']:.2f}"

# comparacion con WSF Evolution (paso 62b)
W = json.load(open("paper/resultados/wsf.json", encoding="utf-8"))
for k, c in (("g", "gisd30"), ("c", "corregido"), ("w", "wsf")):
    v[f"w_dc_{k}"] = n(W["dens_cambio_90_10_pct"][c], 1)
    v[f"w_dc_{k}_abs"] = n(abs(W["dens_cambio_90_10_pct"][c]), 1)
cw = pd.read_csv("paper/resultados/wsf_cambio_densidad_90_10.csv")
sube = cw[(cw.wsf > 0) & (cw.gisd30 < 0)].sort_values("nombre")
v["w_n_sube"] = len(sube); v["w_sube"] = ", ".join(sube.nombre)
v["w_n_dc"] = W["aglos_corregido_mas_cerca_wsf"]; v["w_n_km90"] = W["aglos_corregido_mas_cerca_wsf_km2_1990"]
for y, a in W["anios"].items():
    v[f"w_kg_{y}"] = n(a["km2_gisd30"], 1); v[f"w_kc_{y}"] = n(a["km2_corregido"], 1); v[f"w_kw_{y}"] = n(a["km2_wsf"], 1)
    v[f"w_gw_{y}"] = n(a["gisd30_ve_wsf_pct"], 1); v[f"w_cw_{y}"] = n(a["corregido_ve_wsf_pct"], 1)
    v[f"w_ag_{y}"] = n(a["km2_agregado"], 1); v[f"w_agw_{y}"] = n(a["agregado_ve_wsf_pct"], 1)
    v[f"w_qu_{y}"] = n(a["km2_quitado"], 1); v[f"w_quw_{y}"] = n(a["quitado_ve_wsf_pct"], 1)

# validacion SPOT 1990 (pasos 64 y 64b): con etiquetas, resultados; sin etiquetas, el disenio y "pendiente"
import os
E = pd.read_csv("outputs/spot_validacion/salta/estratos.csv")
NP = len(pd.read_csv("outputs/spot_validacion/salta/puntos.csv"))
disenio = (f"We drew a stratified random sample of {NP} cells of 30 m inside the Salta envelope "
           f"({n(E.km2.sum(), 1)} km²), with five strata defined on the 1990 layers: "
           + "; ".join(f"{r.nombre} ({n(r.km2, 1)} km²)" for r in E.itertuples())
           + ". Each cell was labelled built or not built on SPOT-2 HRV panchromatic scenes of May and July 1990 "
           "(10 m), co-registered to Landsat 5 with a residual error of 10–14 m, without knowing its stratum or what "
           "either layer said. Estimates weight each stratum by its area [@stehman2014estimating; @olofsson2014good].")
if os.path.exists("paper/resultados/spot.json"):
    S = json.load(open("paper/resultados/spot.json", encoding="utf-8"))
    pc = lambda x: n(100 * x, 1)
    cg, cc = S["capas"]["gisd30"], S["capas"]["corregido"]
    est = {r["estrato"]: r for r in S["estratos"]}
    quien = ", ".join(S["etiquetador"]) or "not recorded"
    v["spot_texto"] = (disenio + f" Labeller: {quien}. {S['n_excluidos']} of {S['n_muestra']} cells were left out as "
        "undecidable.\n\n"
        "| Salta, 1990 | GISD30 as published | Corrected |\n|---|---:|---:|\n"
        f"| Overall accuracy (%) | {pc(cg['exactitud_global'])} ± {pc(cg['exactitud_global_se'])} | {pc(cc['exactitud_global'])} ± {pc(cc['exactitud_global_se'])} |\n"
        f"| User's accuracy, built (%) | {pc(cg['usuario_construido'])} ± {pc(cg['usuario_construido_se'])} | {pc(cc['usuario_construido'])} ± {pc(cc['usuario_construido_se'])} |\n"
        f"| Producer's accuracy, built (%) | {pc(cg['productor_construido'])} ± {pc(cg['productor_construido_se'])} | {pc(cc['productor_construido'])} ± {pc(cc['productor_construido_se'])} |\n"
        f"| Built-up area in the map, km² | {n(cg['km2_mapa'], 1)} | {n(cc['km2_mapa'], 1)} |\n\n"
        f"The reference built-up area estimated from the sample is {n(S['ref_construido_km2'], 1)} ± "
        f"{n(S['ref_construido_km2_se'], 1)} km² (± one standard error). Of the cells the correction added, "
        f"{n(est[2]['pct_construido'], 0)} % were built on SPOT ({est[2]['n_construido']} of {est[2]['n']}); of the cells it "
        f"removed, {n(est[3]['pct_construido'], 0)} % were ({est[3]['n_construido']} of {est[3]['n']}).")
else:
    v["spot_texto"] = (disenio + " *Labelling in progress: results will be filled in from the labelled sample "
                       "(steps 64 and 64b).*")

s = open("paper/articulo/PAPER_borrador.template.md", encoding="utf-8").read()
falta = sorted(set(re.findall(r"\{(\w+)\}", s)) - set(v))
if falta:
    raise SystemExit(f"claves sin valor: {falta}")
s = re.sub(r"\{(\w+)\}", lambda m: str(v[m.group(1)]), s)
open("paper/articulo/PAPER_borrador.md", "w", encoding="utf-8").write(s)
print("ok: paper/articulo/PAPER_borrador.md")
