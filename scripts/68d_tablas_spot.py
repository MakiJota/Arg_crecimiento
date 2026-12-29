# 68d · La tabla de resultados de la herramienta SPOT (paso 65, `estimar`) para todos los aglomerados y anios con
# etiquetas, en un solo md (usuario, 2026-12-27: "can i have a table like this for all aglomerados").
# Por caso: km2 construidos segun las etiquetas (estimacion por estratos, Stehman 2014) y, por capa, km2 que dice el
# mapa, km2 mal dichos construidos, km2 omitidos (todo en el marco SPOT) y puntos acertados (sin ponderar).
# Capas: GISD30, WSF Evolution crudo, H, h_v4, h_v7, mezcla (68c). Ninguna cifra escrita a mano.
# Ojo: la mezcla aprendio de estas mismas etiquetas (la logistica, con todas las ciudades), asi que aca tiene ventaja.
# Salida: explorar_wsf/TABLAS_SPOT.md. Uso: python scripts/68d_tablas_spot.py
import importlib.util, os, sqlite3, sys, time

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI)
def mod(n, f):
    sp = importlib.util.spec_from_file_location(n, os.path.join(AQUI, f)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
sys.argv = sys.argv[:1]
M65 = mod("m65", "65_validacion.py"); fr = mod("fr", "67_final_rules.py")
ORDEN = [("gisd30", "GISD30"), ("wsf", "WSF (crudo)"), ("corregido", "H"), ("hv4", "h_v4"), ("hv7", "h_v7"), ("mix", "Mezcla")]
es = lambda t: t.replace(",", "X").replace(".", ",").replace("X", ".")   # numeros en castellano: 1.234,5
k1 = lambda v: es(f"{v:,.1f}")


def main():
    t0 = time.time(); sys.stdout.reconfigure(encoding="utf-8")
    L = ["# Resultados SPOT por aglomerado y año etiquetado", "",
         f"Generado por `scripts/68d_tablas_spot.py` ({time.strftime('%Y-%m-%d %H:%M')}), con la misma estimación de la "
         "herramienta SPOT (paso 65). Exploratorio: no son cifras del proyecto.", "",
         "- **Según las etiquetas**: km² construidos en el marco SPOT, estimados por estratos a partir de las etiquetas, con su rango del 95 %.",
         "- **Dice el mapa**: km² que la capa da como construidos en el marco. **Mal dicho construido**: de esos, los km² que las "
         "etiquetas dicen que no están construidos. **Omitido**: km² construidos (según las etiquetas) que la capa no tiene. Los "
         "tres son estimaciones ponderadas por estrato; con pocos puntos un caso puede dar un omitido negativo, que es ruido, no un resultado.",
         "- **Puntos acertados**: puntos etiquetados en los que la capa coincide con la etiqueta (construido y no construido), sin ponderar.",
         "- **Error total** = mal dicho construido + omitido.",
         "- La **mezcla** aprendió de estas mismas etiquetas (su parte logística vio todas las ciudades), así que acá tiene "
         "ventaja. En 2010 y 2020 es solo el voto.", ""]
    tot = {k: [0.0, 0.0, 0, 0] for k, _ in ORDEN}; ref_tot = 0.0; filas = []
    for slug, anio in sorted(fr.casos()):
        con = M65.db(slug); con.row_factory = sqlite3.Row
        J, motivo = M65.estimar(con, slug, anio); con.close()
        if J is None:
            L += [f"## {slug} {anio}", "", f"No table: {motivo}.", ""]; continue
        lo, hi = J["ref_construido_km2_ic95"]
        L += [f"## {slug} {anio}", "",
              f"{J['n_usados']:,} labelled points. **Labels say {k1(J['ref_construido_km2'])} km² built** "
              f"(most likely between {k1(lo)} and {k1(hi)} km²), in a SPOT frame of {k1(J['km2_marco'])} km².", "",
              "| Layer | Map says | Wrongly built | Missed | Points right |", "|---|---|---|---|---|"]
        ref_tot += J["ref_construido_km2"]
        fila = {"caso": f"{slug.rsplit('_v', 1)[0].replace('_', ' ').title()} {anio}", "n": J["n_usados"], "ref": J["ref_construido_km2"]}
        for k, nm in ORDEN:
            if k not in J["capas"]:
                L.append(f"| {nm} | – | – | – | – |"); continue
            c = J["capas"][k]; n = J["conteos"][k]; ok = n["acierto_construido"] + n["acierto_no"]
            L.append(f"| {nm} | {k1(c['km2_mapa'])} km² | {k1(c['km2_falso'])} | {k1(c['km2_omitido'])} | {ok:,} / {n['n']:,} |")
            t = tot[k]; t[0] += c["km2_falso"]; t[1] += c["km2_omitido"]; t[2] += ok; t[3] += n["n"]
            fila[k] = (c["km2_mapa"], c["km2_falso"] + c["km2_omitido"], ok / n["n"], c["km2_omitido"] < 0)
        filas.append(fila); L.append("")
        print(f"{slug} {anio} ({time.time() - t0:.0f} s)", flush=True)
    resumen = ["## Todos los casos juntos", "", f"Según las etiquetas, {k1(ref_tot)} km² construidos en todos los marcos juntos.", "",
               "| Capa | Mal dicho construido km² | Omitido km² | Error total km² | Puntos acertados |", "|---|---|---|---|---|"]
    for k, nm in ORDEN:
        t = tot[k]
        resumen.append(f"| {nm} | {k1(t[0])} | {k1(t[1])} | **{k1(t[0] + t[1])}** | {es(f'{t[2]:,}')} / {es(f'{t[3]:,}')} ({es(f'{100 * t[2] / max(t[3], 1):.1f}')} %) |")
    # una fila por aglomerado y anio (usuario, 2026-12-27: "one row per aglomerado"); en negrita, el menor error del caso
    cab = " | ".join(nm for _, nm in ORDEN)
    def tabla(titulo, nota, celda, mejor):
        C = celda if celda.__code__.co_argcount == 2 else (lambda x, f: celda(x))
        T = [f"## {titulo}", "", nota, "", f"| Aglomerado · año | Puntos | Según las etiquetas km² | {cab} |", "|---|---|---|" + "---|" * len(ORDEN)]
        for f in filas:
            v = {k: f[k] for k, _ in ORDEN if k in f}; b = mejor(v, f) if v else None
            T.append(f"| {f['caso']} | {es(f'{f["n"]:,}')} | {k1(f['ref'])} | " + " | ".join(
                ("–" if k not in f else (f"**{C(f[k], f)}**" if k == b else C(f[k], f))) for k, _ in ORDEN) + " |")
        return T + [""]
    por_fila = (tabla("Una fila por aglomerado · error total km² (mal dicho construido + omitido)",
                      "Menos es mejor; en negrita, el menor de la fila. † = el omitido salió negativo (pocos puntos): ese error total "
                      "queda subestimado y no compite por el mejor.", lambda x: k1(x[1]) + (" †" if x[3] else ""),
                      lambda v, f: min((k for k in v if not v[k][3]), key=lambda k: v[k][1], default=None))
                + tabla("Una fila por aglomerado · error total en % de lo construido según las etiquetas",
                        "(mal dicho construido + omitido) / construido según las etiquetas × 100. Menos es mejor; en negrita, el menor. "
                        "† = omitido negativo (pocos puntos), queda subestimado y no compite.",
                        lambda x, f: es(f"{100 * x[1] / f['ref']:.0f}") + " %" + (" †" if x[3] else ""),
                        lambda v, f: min((k for k in v if not v[k][3]), key=lambda k: v[k][1], default=None))
                + tabla("Una fila por aglomerado · lo que dice el mapa en % de lo construido según las etiquetas",
                        "km² del mapa / construido según las etiquetas × 100: 100 % = acierta el total, menos = se queda corto. "
                        "En negrita, el más cercano a 100 %.",
                        lambda x, f: es(f"{100 * x[0] / f['ref']:.0f}") + " %",
                        lambda v, f: min(v, key=lambda k: abs(v[k][0] - f['ref'])))
                + tabla("Una fila por aglomerado · km² que dice el mapa",
                        "Comparar con *Según las etiquetas*; en negrita, el más cercano.", lambda x: k1(x[0]),
                        lambda v, f: min(v, key=lambda k: abs(v[k][0] - f['ref'])))
                + tabla("Una fila por aglomerado · puntos acertados",
                        "Parte de los puntos etiquetados en que la capa coincide, sin ponderar; en negrita, el mayor.", lambda x: es(f"{100 * x[2]:.1f}") + " %",
                        lambda v, f: max(v, key=lambda k: v[k][2])))
    i = next(j for j, l in enumerate(L) if l.startswith("## "))
    L = L[:i] + resumen + [""] + por_fila + ["## Detalle por caso (en inglés)", ""] + L[i:]
    os.makedirs(os.path.join(RAIZ, "explorar_wsf"), exist_ok=True)
    open(os.path.join(RAIZ, "explorar_wsf", "TABLAS_SPOT.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L)); print(f"listo ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
