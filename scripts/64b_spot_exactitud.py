# -*- coding: utf-8 -*-
"""Paso 64b · Exactitud de GISD30 y del corregido en 1990 contra la muestra SPOT etiquetada.

Entradas (outputs/spot_validacion/salta/): puntos.csv y estratos.csv (paso 64) y etiquetas.csv
(id, etiqueta = built / not built / unsure, etiquetador), exportado desde etiquetar.html.
Los puntos 'unsure' o sin etiqueta se excluyen y se informan.

Estimadores para muestreo estratificado con estratos que no son las clases del mapa
(Stehman 2014, IJRS 35:4923; Olofsson et al. 2014, RSE 148:42): cada estrato pesa por su
cantidad de pixeles N_h. Proporciones y cocientes con su error estandar:
  - exactitud global, exactitud del usuario y del productor de 'construido', para cada capa;
  - area construida de referencia (km2) dentro del limite, contra el area de cada capa;
  - por estrato: share etiquetado construido (p. ej. cuanto de lo AGREGADO era construido).
Salidas (paper/resultados/): spot.json, spot_estratos.csv
Uso: python scripts/64b_spot_exactitud.py   (desde Rpipe/)
"""
import json, math, sys
import pandas as pd

D = "outputs/spot_validacion/salta"
OUT = "paper/resultados"
p = pd.read_csv(f"{D}/puntos.csv")
e = pd.read_csv(f"{D}/estratos.csv").set_index("estrato")
try:
    et = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else f"{D}/etiquetas.csv")
except FileNotFoundError:
    sys.exit(f"falta {D}/etiquetas.csv (etiquetar con {D}/etiquetar.html)")
p = p.merge(et, on="id", how="left")
n_total = len(p)
excl = p[~p.etiqueta.isin(["built", "not built"])]
p = p[p.etiqueta.isin(["built", "not built"])].copy()
p["ref"] = (p.etiqueta == "built").astype(int)
km2_px = (e.km2 / e.pixeles).mean()
Nh = e.pixeles


def total(y, x=None):
    """Estimador del cociente sum(N_h * mean_h(y)) / sum(N_h * mean_h(x)) y su error estandar (Stehman 2014, eq. 27-28)."""
    x = pd.Series(1.0, index=y.index) if x is None else x
    g = pd.DataFrame(dict(y=y, x=x, h=p.estrato))
    Y = sum(Nh[h] * d.y.mean() for h, d in g.groupby("h"))
    X = sum(Nh[h] * d.x.mean() for h, d in g.groupby("h"))
    R = Y / X
    v = 0.0
    for h, d in g.groupby("h"):
        n = len(d)
        if n > 1:
            z = d.y - R * d.x
            v += Nh[h] ** 2 * (1 - n / Nh[h]) * z.var(ddof=1) / n
    return R, math.sqrt(v) / X


J = dict(n_muestra=n_total, n_usados=len(p), n_excluidos=len(excl),
         excluidos_por_estrato={int(k): int(v) for k, v in excl.estrato.value_counts().items()},
         etiquetador=sorted(set(et.etiquetador.dropna().astype(str))) if "etiquetador" in et else [],
         km2_marco=float(e.km2.sum()), capas={})
ref_km2, ref_se = total(p.ref)
J["ref_construido_km2"] = ref_km2 * e.km2.sum(); J["ref_construido_km2_se"] = ref_se * e.km2.sum()
for capa in ("gisd30", "corregido"):
    m = p[capa]
    oa = total((m == p.ref).astype(int))
    ua = total(((m == 1) & (p.ref == 1)).astype(int), (m == 1).astype(int))
    pa = total(((m == 1) & (p.ref == 1)).astype(int), (p.ref == 1).astype(int))
    km2_capa = float(sum(e.km2[h] for h in e.index if (capa == "gisd30" and h in (1, 3)) or (capa == "corregido" and h in (1, 2))))
    J["capas"][capa] = dict(exactitud_global=oa[0], exactitud_global_se=oa[1],
                            usuario_construido=ua[0], usuario_construido_se=ua[1],
                            productor_construido=pa[0], productor_construido_se=pa[1],
                            km2_mapa=km2_capa)
rows = []
for h, d in p.groupby("estrato"):
    k = d.ref.mean(); n = len(d)
    rows.append(dict(estrato=h, nombre=e.nombre[h], km2=e.km2[h], n=n, n_construido=int(d.ref.sum()),
                     pct_construido=100 * k, se_pct=100 * math.sqrt(k * (1 - k) / n) if n > 1 else math.nan))
pd.DataFrame(rows).to_csv(f"{OUT}/spot_estratos.csv", index=False)
J["estratos"] = rows
json.dump(J, open(f"{OUT}/spot.json", "w", encoding="utf-8"), indent=1, default=float)
print(json.dumps({k: v for k, v in J.items() if k != "estratos"}, indent=1, default=float))
print(pd.DataFrame(rows).round(1).to_string(index=False))
