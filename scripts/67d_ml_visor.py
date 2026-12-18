# 67d_ml_visor.py
# Capa del modelo aprendido (h_v3_ml del paso 67) para el visor de la corrida H (final_rules_h.html).
#
# Lee final_rules/h_v3_ml/<slug>_<anio>.png (G bit0 = h_v3_ml; solo existen las ciudades y anios con etiquetas)
# y la capa H de docs/visor/datos_h/<slug>/e_<anio>.png (G bit0). Escribe
#   docs/visor/datos_h/<slug>/hml.png   R = construido por el modelo, G = construido por el modelo y no por H,
#                                       B = construido por H y no por el modelo; bits 1 1990, 2 2000, 4 2010, 8 2020
#   indice_h.json aglos[slug]["ml"] = {"anios": [...], "km2": {anio: [H, modelo, agrega, quita]}}
# Correr despues del paso 67 (cada vez que se vuelve a correr).
#
# Uso: python scripts/67d_ml_visor.py
import glob, json, os, time
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
DH = os.path.join(RAIZ, "docs", "visor", "datos_h")
BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8}


def main():
    ih_p = os.path.join(DH, "indice_h.json")
    IH = json.load(open(ih_p, encoding="utf-8"))
    por_slug = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, "final_rules", "h_v3_ml", "*.png"))):
        b = os.path.basename(f)[:-4]; slug, anio = b.rsplit("_", 1)
        por_slug.setdefault(slug, []).append(int(anio))
    for a in IH["aglos"].values(): a.pop("ml", None)
    for slug, anios in por_slug.items():
        if slug not in IH["aglos"]: print("sin visor:", slug); continue
        R = G = B = None; km = {}
        for anio in sorted(anios):
            m = (np.asarray(Image.open(os.path.join(RAIZ, "final_rules", "h_v3_ml", f"{slug}_{anio}.png")).convert("RGB"))[..., 1] & 1) > 0
            h = (np.asarray(Image.open(os.path.join(DH, slug, f"e_{anio}.png")).convert("RGB"))[..., 1] & 1) > 0
            if m.shape != h.shape: raise SystemExit(f"{slug} {anio}: grilla distinta {m.shape} vs {h.shape}")
            if R is None: R = np.zeros(m.shape, np.uint8); G = R.copy(); B = R.copy()
            b = BIT[anio]; R[m] |= b; G[m & ~h] |= b; B[h & ~m] |= b
            f_km2 = IH["aglos"][slug]["km_pix"][str(anio)]["f"]
            km[str(anio)] = [round(float(h.sum() * f_km2), 2), round(float(m.sum() * f_km2), 2),
                             round(float((m & ~h).sum() * f_km2), 2), round(float((h & ~m).sum() * f_km2), 2)]
        Image.fromarray(np.dstack([R, G, B]), "RGB").save(os.path.join(DH, slug, "hml.png"), optimize=True)
        IH["aglos"][slug]["ml"] = {"anios": sorted(anios), "km2": km}
        print(slug, km)
    IH["ml_v"] = int(time.time())
    json.dump(IH, open(ih_p, "w", encoding="utf-8"), ensure_ascii=False)


if __name__ == "__main__":
    main()
