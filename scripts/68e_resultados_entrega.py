# -*- coding: utf-8 -*-
# 68e · Junta en un solo md los resultados de la validacion SPOT para el traspaso a Pedro (usuario, 2026-12-29: "in a
# separate markdown, also send him the tables with the validation or the percentages and the different fact sheets").
# No calcula capas: cuenta las etiquetas y poligonos de Rpipe/validacion/<slug>/*.csv y pega, sin tocarlos, los md que
# generan los pasos 68d, 68b, 68 y 67k. Ninguna cifra escrita a mano. Exploratorio: no son cifras del proyecto.
# Salida: entrega_spot/RESULTADOS.md. Uso: python scripts/68e_resultados_entrega.py (despues de 68d)
import csv, datetime as dt, glob, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
FUENTES = [("explorar_wsf/TABLAS_SPOT.md", "68d_tablas_spot.py", "Tablas por aglomerado y año (error, % y km²)"),
           ("explorar_wsf/COMBINAR.md", "68b_combinar.py", "Combinaciones y modelos, dejando una ciudad afuera"),
           ("explorar_wsf/WSF_REGLAS.md", "68_wsf_reglas.py", "WSF como base de las reglas"),
           ("final_rules/HV7.md", "67k_hv7.py", "h_v7: puntaje y motivos de cada quita")]
es = lambda n: f"{n:,}".replace(",", ".")


def leer(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []


def conteos():
    filas = []
    for d in sorted(glob.glob("validacion/*/")):
        slug = os.path.basename(d.rstrip("/\\"))
        pts = leer(f"{d}puntos.csv"); et = {r["id"]: r for r in leer(f"{d}etiquetas.csv")}
        pol = [r for r in leer(f"{d}poligonos.csv") if r.get("borrado") in ("0", "")]
        for anio in sorted({r["anio"] for r in pts}):
            ids = [r["id"] for r in pts if r["anio"] == anio]
            lab = [et[i]["etiqueta"] for i in ids if i in et]
            pa = [r for r in pol if r["anio"] == anio]
            quien = sorted({et[i]["etiquetador"] for i in ids if i in et and et[i]["etiquetador"]})
            filas.append([slug, anio, len(ids), lab.count("built"), lab.count("not built"), lab.count("unsure"),
                          len(ids) - len(lab), sum(r["etiqueta"] == "built" for r in pa), sum(r["etiqueta"] == "not built" for r in pa),
                          sum(int(r["celdas"] or 0) for r in pa), ", ".join(quien) or "-"])
    return filas


def main():
    L = ["# Validación SPOT · resultados para el traspaso", "",
         f"Generado por `scripts/68e_resultados_entrega.py` ({dt.datetime.now():%Y-%m-%d %H:%M}). Junta las etiquetas de "
         "`Rpipe/validacion/` y los informes de los pasos 68d, 68b, 68 y 67k, pegados tal cual salieron. Exploratorio: no "
         "son cifras del proyecto ni entran en `CIFRAS_CANONICAS.json`. Para rehacerlo: correr esos pasos y después este.", "",
         "Cómo leerlo, en corto:", "",
         "- **Error total** = km² mal dichos construidos + km² omitidos, dentro del marco SPOT (las celdas del límite que "
         "tienen imagen SPOT ese año). Es el número a bajar. Cada punto pesa por su estrato (Olofsson 2014; Stehman 2014).",
         "- **Lo que dice el mapa en %** puede pasar de 100: el mapa llama construido más de lo que hay. Pasa en San Juan "
         "(suelo desnudo seco) y en casos con pocos puntos.",
         "- **Puntos acertados** no pondera: compara capas en los mismos puntos, no estima el mapa.",
         "- La **mezcla** aprendió de estas mismas etiquetas: en las tablas de 68d tiene ventaja. La medida justa es la de "
         "68b, que deja una ciudad afuera.",
         "- Los **polígonos** se usan solo para entrenar; nunca para exactitud ni superficie (no son muestra al azar).", "",
         "## Etiquetas y polígonos por aglomerado y año", "",
         "Desde `Rpipe/validacion/<slug>/` (puntos.csv, etiquetas.csv, poligonos.csv; polígonos borrados no cuentan).", "",
         "| Aglomerado | Año | Puntos | Construido | No construido | Dudoso | Sin etiquetar | Polígonos constr. | Polígonos no constr. | Celdas en polígonos | Quién |",
         "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    tot = [0] * 8
    for f in conteos():
        L.append("| " + " | ".join([f[0], f[1]] + [es(x) for x in f[2:10]] + [f[10]]) + " |")
        tot = [a + b for a, b in zip(tot, f[2:10])]
    L += ["| **Total** | | " + " | ".join(f"**{es(x)}**" for x in tot) + " | |", ""]
    for ruta, paso, titulo in FUENTES:
        L += ["---", "", f"## {titulo}", "", f"De `Rpipe/{ruta}` (paso `{paso}`).", ""]
        if not os.path.exists(ruta):
            L += ["*(no existe: correr el paso)*", ""]; continue
        txt = open(ruta, encoding="utf-8").read().splitlines()
        if txt and txt[0].startswith("# "):
            txt = txt[1:]
        L += [("#" + t if re.match(r"^#{1,5} ", t) else t) for t in txt] + [""]
    os.makedirs("entrega_spot", exist_ok=True)
    open("entrega_spot/RESULTADOS.md", "w", encoding="utf-8").write("\n".join(L))
    print("ok: entrega_spot/RESULTADOS.md", len(L), "lineas")


main()
