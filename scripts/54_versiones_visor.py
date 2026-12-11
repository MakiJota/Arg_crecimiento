# Paso 54: las versiones de GISD30 corregido, para verlas en el visor de reglas (nuevo, 2026-12-10).
# Copia la capa final de cada corrida (paso 49: reportes/<corrida>/capas/<slug>/corr_<anio>.png; GISD30 tal como viene:
# gisd_<anio>.png) a docs/visor/datos_v18/<slug del visor>/ver_<id>_<anio>.png y escribe docs/visor/datos_v18/versiones.json
# con la lista de versiones, su descripcion y, por aglomerado, el marco (bounds) de cada capa. El visor
# (final_rules_cut.html, selector "Version") lo lee; no calcula nada. Ninguna cifra se escribe a mano.
# El slug del visor es el de mayor version del aglomerado (salta_v21 antes que salta_v18): la corrida Ref uso el limite
# v18, asi que donde el limite cambio su capa trae su propio marco.
#
# Uso: python scripts/54_versiones_visor.py --versiones "gisd30=<corrida>,Ref=<corrida>,A=<corrida>,..."
#      (la primera, gisd30, toma gisd_<anio>.png de esa corrida; las demas, corr_<anio>.png)
import argparse, json, re, shutil
from pathlib import Path

RPIPE = Path(__file__).resolve().parent.parent
REP = RPIPE / "outputs" / "gisd30_reglas" / "reportes"
DATOS = RPIPE / "docs" / "visor" / "datos_v18"
ap = argparse.ArgumentParser()
ap.add_argument("--versiones", required=True)
a = ap.parse_args()

def leer(corrida):
    t = (REP / corrida / "datos.js").read_text(encoding="utf-8")
    return json.loads(re.sub(r";\s*$", "", t[t.index("window.REP = ") + 13:].strip()))

base = lambda s: re.sub(r"_v[0-9]+$", "", s)
indice = json.loads((DATOS / "indice.json").read_text(encoding="utf-8"))["ciudades"]
visor = {}
for c in indice:  # slug del visor por aglomerado: el de mayor version
    b, v = base(c["slug"]), int(re.search(r"_v([0-9]+)$", c["slug"]).group(1))
    if b not in visor or v > visor[b][1]: visor[b] = (c["slug"], v)

# que es cada corrida, en una linea (el visor lo muestra debajo del selector)
DESC = {
    "reglas_cordoba_v18_2026-12-08": "Your rules of 2026-12-08, on the v18 boundaries (protected areas remove built-up).",
    "reglas_v21_2026-12-10": "v21 boundaries · protected areas off · rule 1 off · rule 2 'all open land' only from percentile 70 · density cuts fixed on 2022 · no Overture fill before 2020.",
    "reglas_v21_prot30m_2026-12-10": "A + rule 2 caps from percentile 50 + protected areas on, except within 30 m of a building.",
    "reglas_v21_a_prot30m_mono_2026-12-10": "A + protected areas with the 30 m exception + built-up cannot disappear (going back from 2020). Stopped part-way: 16 of 31 agglomerations.",
    "reglas_v21_final_2026-12-11_censo_adelante": "FINAL (2026-12-11): your rules with protected areas off + core (the 5 densest census tracts and their neighbours under 1 km2, built from the start) · airports not filled · census from 2020 (2022, 2010, 2001, 1991 tracts >= 2,000 persons/km2) · no demolitions: built in a year stays built in every later year.",
    "reglas_v21_mias_sinprot_censo_adelante_2026-12-10": "Previous final (2026-12-10, without the core): your rules with protected areas off · census: in 1990-2010 a pixel built the next decade becomes built if its census tract had >= 2,000 persons/km2 · no demolitions: built in a year stays built in every later year.",
}
VERS, CAPAS = [], {}
for par in a.versiones.split(","):
    vid, corrida = par.split("=")
    R = leer(corrida)
    gis = vid == "gisd30"
    ca = R.get("cambios") or []
    cambios = [] if gis else (ca if isinstance(ca, list) else [ca])
    VERS.append({"id": vid, "corrida": corrida, "gisd": gis,
                 "nombre": "GISD30 as it comes (before any rule)" if gis else f"Run {vid}",
                 "cambios": cambios, "base": R.get("base"),
                 "desc": "GISD30 (Zhang et al. 2022) cut to each decade, before any rule." if gis else DESC.get(corrida, "")})
    n = 0
    for s in R["orden"]:
        b = base(s)
        if b not in visor: continue
        vs = visor[b][0]; d = R["aglos"][s]
        for y in R["anios"]:
            f = REP / corrida / "capas" / s / (f"gisd_{y}.png" if gis else f"corr_{y}.png")
            if f.exists():
                shutil.copyfile(f, DATOS / vs / f"ver_{vid}_{y}.png"); n += 1
        CAPAS.setdefault(vs, {})[vid] = {"bounds": d["bounds"], "slug_corrida": s, "limite": d.get("limite"),
                                         "construido": d.get("corr") if not gis else d.get("gisd")}
    print(f"{vid:7s} {corrida}: {len(R['orden'])} aglomerados, {n} capas")
(DATOS / "versiones.json").write_text(json.dumps({"versiones": VERS, "capas": CAPAS}, ensure_ascii=False), encoding="utf-8")
print(f"-> {DATOS / 'versiones.json'}")
