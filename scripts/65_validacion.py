# -*- coding: utf-8 -*-
"""Paso 65 · Validacion con SPOT: muestra, etiquetado local y exactitud, por aglomerado y anio.

Reemplaza a los pasos 64 / 64b (que eran solo Salta 1990, 280 puntos y una pagina suelta).

Unidad: la celda de 30 m de la grilla del corrector (visor H, docs/visor/datos_h/<slug>/),
dentro del limite final v21. Estratos por anio, sobre GISD30 original (G) y corregido (C):
  1 G y C construidos      2 agregado (C y no G)      3 quitado (G y no C)
  4 ninguno, a <= 1 km de C       5 ninguno, a mas de 1 km
Marco = celdas del limite cubiertas por SPOT de ese anio (una celda entra si tiene dato SPOT en
un radio de 90 m). Cada estrato pesa por sus celdas EN EL MARCO (Stehman 2014; Olofsson 2014).
Referencia: SPOT pancromatico 10 m georreferenciado (paso 26): raw/spot/<ciudad>/<anio>/georef/
mosaico_*.vrt, o para Salta 1990 raw/spot/salta/georef/mosaico_1990-*.vrt.

Base de datos, UNA POR AGLOMERADO: outputs/spot_validacion/<slug>/validacion.sqlite
  puntos    id, anio, lote, estrato, fila, col, lon, lat, gisd30, corregido, fuentes (fechas SPOT)
  estratos  anio, estrato, pixeles (limite), pixeles_marco, km2_marco
  lotes     lote, anio, semilla, n por estrato, fecha
  etiquetas historial completo: cada etiqueta o cambio es una fila nueva (punto, etiqueta, nota,
            etiquetador, fecha SPOT mirada, cuando). Vale la ultima de cada punto.
Cada vez que se guarda una etiqueta se reexporta Rpipe/validacion/<slug>/*.csv (chico, versionable:
puntos, estratos, etiquetas vigentes, historial y poligonos). Si se pierde la base, esos CSV la reconstruyen.

Agregar puntos despues: otro `muestra` con el mismo slug y anio agrega un LOTE nuevo, aleatorio
dentro de cada estrato y sin repetir celdas. Los pesos no cambian mientras no cambie el marco
(si se agregan escenas SPOT, el marco cambia y `muestra` se niega salvo --forzar).

Uso (entorno conda spot_georef, desde Rpipe/; o doble clic en Rpipe/validar.bat para `servir`):
  python scripts/65_validacion.py muestra --slug salta_v21 --anio 1990     (500 puntos por defecto)
  python scripts/65_validacion.py servir [--puerto 8765]
  python scripts/65_validacion.py exactitud [--slug salta_v21] [--anio 1990]
  python scripts/65_validacion.py importar --slug salta_v21   (reconstruye la base desde los CSV)
"""
import argparse, csv, datetime as dt, glob, io, json, math, os, re, sqlite3, sys, threading, webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

RPIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RPIPE)
H = "docs/visor/datos_h"
BASE = os.environ.get("VALIDACION_BASE", "outputs/spot_validacion")     # otra carpeta solo para pruebas
CSVS = os.environ.get("VALIDACION_CSV", "validacion")
NOMBRES = {1: "built in both", 2: "added by correction", 3: "removed by correction",
           4: "neither, within 1 km", 5: "neither, beyond 1 km"}
ETIQUETAS = ("built", "not built", "unsure")
R_T = 6378137.0


def ciudad(slug):
    return re.sub(r"_v\d+$", "", slug)


def mosaicos(slug, anio):
    """[(fecha, ruta)] de los mosaicos SPOT georreferenciados de ese aglomerado y anio."""
    c = ciudad(slug)
    rutas = sorted(glob.glob(f"raw/spot/{c}/{anio}/georef/mosaico_*.vrt"))
    rutas += sorted(glob.glob(f"raw/spot/{c}/georef/mosaico_{anio}-*.vrt"))      # Salta 1990
    out = [(re.search(r"mosaico_(.+)\.vrt$", r).group(1), r) for r in rutas]
    # la fecha mas cercana al anio objetivo primero (para 2000 hay escenas de 1999 y 2001)
    return sorted(out, key=lambda z: abs((dt.date.fromisoformat(z[0]) - dt.date(anio, 7, 1)).days))


def db(slug):
    os.makedirs(f"{BASE}/{slug}", exist_ok=True)
    con = sqlite3.connect(f"{BASE}/{slug}/validacion.sqlite", timeout=30)
    con.row_factory = sqlite3.Row
    con.executescript("""
    CREATE TABLE IF NOT EXISTS puntos (id TEXT PRIMARY KEY, anio INT, lote INT, estrato INT, fila INT, col INT,
        lon REAL, lat REAL, gisd30 INT, corregido INT, fuentes TEXT);
    CREATE TABLE IF NOT EXISTS estratos (anio INT, estrato INT, nombre TEXT, pixeles INT, pixeles_marco INT,
        km2_marco REAL, PRIMARY KEY (anio, estrato));
    CREATE TABLE IF NOT EXISTS lotes (lote INT, anio INT, semilla INT, n TEXT, creado TEXT, PRIMARY KEY (lote, anio));
    CREATE TABLE IF NOT EXISTS etiquetas (id INTEGER PRIMARY KEY AUTOINCREMENT, punto TEXT, etiqueta TEXT,
        nota TEXT, etiquetador TEXT, fecha_spot TEXT, cuando TEXT);
    -- poligonos de entrenamiento dibujados sobre el SPOT (2026-12-17): SOLO para entrenar modelos (paso 67), nunca
    -- para exactitud ni superficie: no son una muestra al azar. celdas = celdas de 30 m de la grilla del visor
    -- dentro del poligono y del limite. borrado = 1 si se deshizo.
    CREATE TABLE IF NOT EXISTS poligonos (id INTEGER PRIMARY KEY AUTOINCREMENT, anio INT, etiqueta TEXT, wkt TEXT,
        punto TEXT, fecha_spot TEXT, celdas INT, etiquetador TEXT, cuando TEXT, borrado INT DEFAULT 0);
    """)
    # puntos de la muestra que cayeron dentro del poligono y tomaron su etiqueta: [[id, etiqueta_anterior], ...]
    if "puntos" not in [c[1] for c in con.execute("PRAGMA table_info(poligonos)")]:
        con.execute("ALTER TABLE poligonos ADD COLUMN puntos TEXT")
    return con


def vigentes(con, anio=None):
    q = """SELECT p.*, e.etiqueta, e.nota, e.etiquetador, e.fecha_spot, e.cuando FROM puntos p
           LEFT JOIN (SELECT * FROM etiquetas WHERE id IN (SELECT max(id) FROM etiquetas GROUP BY punto)) e
           ON e.punto = p.id""" + (" WHERE p.anio = ?" if anio else "") + " ORDER BY p.anio, p.lote, p.id"
    return [dict(r) for r in con.execute(q, (anio,) if anio else ())]


POL_COLS = ["id", "anio", "etiqueta", "wkt", "punto", "fecha_spot", "celdas", "etiquetador", "cuando", "borrado", "puntos"]


def exportar(slug):
    con = db(slug)
    os.makedirs(f"{CSVS}/{slug}", exist_ok=True)

    def volcar(nombre, filas, cols):
        tmp = f"{CSVS}/{slug}/{nombre}.tmp"
        with open(tmp, "w", newline="", encoding="utf-8") as fh:
            wr = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); wr.writeheader(); wr.writerows(filas)
        os.replace(tmp, f"{CSVS}/{slug}/{nombre}")
    pc = ["id", "anio", "lote", "estrato", "fila", "col", "lon", "lat", "gisd30", "corregido", "fuentes"]
    volcar("puntos.csv", [dict(r) for r in con.execute("SELECT * FROM puntos ORDER BY anio, lote, id")], pc)
    volcar("estratos.csv", [dict(r) for r in con.execute("SELECT * FROM estratos ORDER BY anio, estrato")],
           ["anio", "estrato", "nombre", "pixeles", "pixeles_marco", "km2_marco"])
    volcar("lotes.csv", [dict(r) for r in con.execute("SELECT * FROM lotes ORDER BY anio, lote")],
           ["lote", "anio", "semilla", "n", "creado"])
    volcar("etiquetas.csv", [r for r in vigentes(con) if r["etiqueta"]],
           ["id", "anio", "etiqueta", "nota", "etiquetador", "fecha_spot", "cuando"])
    volcar("historial.csv", [dict(r) for r in con.execute("SELECT * FROM etiquetas ORDER BY id")],
           ["id", "punto", "etiqueta", "nota", "etiquetador", "fecha_spot", "cuando"])
    volcar("poligonos.csv", [dict(r) for r in con.execute("SELECT * FROM poligonos ORDER BY id")], POL_COLS)
    con.close()


# ---------------------------------------------------------------------------------------------- grilla
def grilla(slug):
    import numpy as np
    from PIL import Image, ImageDraw
    a = json.load(open(f"{H}/indice_h.json", encoding="utf-8"))["aglos"][slug]
    (s, w), (n, e) = a["limites"]
    W, Hh = int(a["w"]), int(a["h"])
    x0, y1 = math.radians(w) * R_T, math.log(math.tan(math.pi / 4 + math.radians(n) / 2)) * R_T
    x1, y0 = math.radians(e) * R_T, math.log(math.tan(math.pi / 4 + math.radians(s) / 2)) * R_T
    dx, dy = (x1 - x0) / W, (y1 - y0) / Hh

    def a_px(lon, lat):
        mx, my = math.radians(lon) * R_T, math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * R_T
        return (mx - x0) / dx, (y1 - my) / dy
    im = Image.new("L", (W, Hh), 0); dr = ImageDraw.Draw(im)
    for ft in a["geo"]["features"]:
        g = ft["geometry"]
        for pol in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            dr.polygon([a_px(*c[:2]) for c in pol[0]], fill=1)
            for hole in pol[1:]:
                dr.polygon([a_px(*c[:2]) for c in hole], fill=0)
    return a, (x0, y0, x1, y1), (W, Hh), np.array(im, dtype=bool)


def cmd_muestra(A):
    import numpy as np
    from PIL import Image
    from scipy import ndimage
    import rasterio
    from rasterio.warp import reproject, Resampling
    from rasterio.transform import from_bounds
    from rasterio.windows import Window
    from pyproj import Transformer

    if not A.n:
        A.n = "75,150,150,75,50"    # 500 puntos como minimo (usuario, 2026-12-17), refuerza agregado y quitado
    N = [int(x) for x in A.n.split(",")]
    mos = mosaicos(A.slug, A.anio)
    if not mos:
        sys.exit(f"no hay SPOT georreferenciado para {A.slug} {A.anio} (raw/spot/{ciudad(A.slug)}/{A.anio}/georef/)")
    a, (x0, y0, x1, y1), (W, Hh), lim = grilla(A.slug)
    f_km2 = a["km_pix"][str(A.anio)]["f"]
    lado_m = math.sqrt(f_km2) * 1000
    e_ = np.array(Image.open(f"{H}/{A.slug}/e_{A.anio}.png")).astype(np.uint8)
    G = (e_[..., 0] & 1).astype(bool) & lim
    C = (e_[..., 1] & 1).astype(bool) & lim
    d_m = ndimage.distance_transform_edt(~C) * lado_m
    est = np.zeros(G.shape, np.uint8)
    est[G & C] = 1; est[C & ~G] = 2; est[G & ~C] = 3
    est[~G & ~C & lim & (d_m <= A.dist_km * 1000)] = 4
    est[~G & ~C & lim & (d_m > A.dist_km * 1000)] = 5

    # marco: celdas con dato SPOT (en algun mosaico), erosionado 3 celdas (90 m)
    tr = from_bounds(x0, y0, x1, y1, W, Hh)
    marco = np.zeros((Hh, W), bool)
    srcs = []
    for fe, ruta in mos:
        src = rasterio.open(ruta)
        f = 3
        v = src.read(1, out_shape=(src.height // f, src.width // f), resampling=Resampling.nearest)
        t2 = src.transform * src.transform.scale(src.width / v.shape[1], src.height / v.shape[0])
        dst = np.zeros((Hh, W), np.uint8)
        reproject((v > 0).astype(np.uint8), dst, src_transform=t2, src_crs=src.crs, dst_transform=tr,
                  dst_crs="EPSG:3857", resampling=Resampling.nearest)
        marco |= dst.astype(bool)
        srcs.append((fe, src, Transformer.from_crs("EPSG:4326", src.crs, always_xy=True)))
    marco = ndimage.binary_erosion(marco, iterations=3)

    con = db(A.slug)
    previos = {(r["estrato"]): r["pixeles_marco"] for r in con.execute("SELECT * FROM estratos WHERE anio=?", (A.anio,))}
    nuevos = {k: int(((est == k) & marco).sum()) for k in range(1, 6)}
    if previos and previos != nuevos and not A.forzar:
        sys.exit(f"el marco cambio desde la muestra anterior ({previos} -> {nuevos}): los lotes viejos quedarian "
                 "con otros pesos. Usar --forzar solo si se entiende la consecuencia.")
    for k in range(1, 6):
        con.execute("INSERT OR REPLACE INTO estratos VALUES (?,?,?,?,?,?)",
                    (A.anio, k, NOMBRES[k], int((est == k).sum()), nuevos[k], nuevos[k] * f_km2))
    lote = (con.execute("SELECT max(lote) FROM lotes WHERE anio=?", (A.anio,)).fetchone()[0] or 0) + 1
    semilla = A.semilla if A.semilla is not None else A.anio * 100 + lote
    usadas = {(r["fila"], r["col"]) for r in con.execute("SELECT fila, col FROM puntos WHERE anio=?", (A.anio,))}

    def cubre(lon, lat):
        """fechas SPOT con la ventana de detalle (300 m) completa alrededor del punto."""
        out = []
        for fe, src, tf in srcs:
            xu, yu = tf.transform(lon, lat)
            r, c = src.index(xu, yu)
            v = src.read(1, window=Window(c - 15, r - 15, 31, 31), boundless=True, fill_value=0)
            if (v > 0).mean() > 0.98:
                out.append(fe)
        return out

    rng = np.random.default_rng(semilla)
    filas = []
    for k in range(1, 6):
        rr, cc = np.nonzero((est == k) & marco)
        tom = 0
        for i in rng.permutation(len(rr)):
            if tom >= N[k - 1]:
                break
            if (int(rr[i]), int(cc[i])) in usadas:
                continue
            mx, my = x0 + (cc[i] + 0.5) * (x1 - x0) / W, y1 - (rr[i] + 0.5) * (y1 - y0) / Hh
            lon = math.degrees(mx / R_T); lat = math.degrees(2 * math.atan(math.exp(my / R_T)) - math.pi / 2)
            fu = cubre(lon, lat)
            if not fu:
                continue
            tom += 1
            filas.append(dict(estrato=k, fila=int(rr[i]), col=int(cc[i]), lon=lon, lat=lat,
                              gisd30=int(G[rr[i], cc[i]]), corregido=int(C[rr[i], cc[i]]), fuentes=json.dumps(fu)))
        print(f"  estrato {k} ({NOMBRES[k]}): {int((est == k).sum()):,} celdas en el limite, "
              f"{nuevos[k]:,} con SPOT ({nuevos[k] * f_km2:.1f} km2), muestra {tom}")
    for j, i in enumerate(rng.permutation(len(filas))):           # orden al azar: no deja adivinar el estrato
        filas[i]["id"] = f"{A.anio}_L{lote}_{j + 1:03d}"
    con.executemany("INSERT INTO puntos VALUES (:id, %d, %d, :estrato, :fila, :col, :lon, :lat, :gisd30, :corregido, :fuentes)"
                    % (A.anio, lote), filas)
    con.execute("INSERT INTO lotes VALUES (?,?,?,?,?)", (lote, A.anio, semilla, A.n, dt.datetime.now().isoformat(timespec="seconds")))
    con.commit(); con.close()
    exportar(A.slug)
    cob = sum(nuevos.values()) / max(1, int(lim.sum()))
    print(f"ok: {A.slug} {A.anio} lote {lote}: {len(filas)} puntos; el SPOT cubre {100 * cob:.1f} % del limite "
          f"-> {BASE}/{A.slug}/validacion.sqlite")


def cmd_importar(A):
    """Reconstruye la base desde Rpipe/validacion/<slug>/*.csv (si se perdio el sqlite)."""
    ruta = f"{BASE}/{A.slug}/validacion.sqlite"
    if os.path.exists(ruta) and not A.forzar:
        sys.exit(f"{ruta} ya existe; --forzar para reemplazarla")
    if os.path.exists(ruta):
        os.replace(ruta, ruta + ".bak")
    con = db(A.slug)
    leer = lambda n: list(csv.DictReader(open(f"{CSVS}/{A.slug}/{n}", encoding="utf-8")))
    for r in leer("puntos.csv"):
        con.execute("INSERT INTO puntos VALUES (?,?,?,?,?,?,?,?,?,?,?)", [r[k] for k in
                    ("id", "anio", "lote", "estrato", "fila", "col", "lon", "lat", "gisd30", "corregido", "fuentes")])
    for r in leer("estratos.csv"):
        con.execute("INSERT INTO estratos VALUES (?,?,?,?,?,?)", [r[k] for k in ("anio", "estrato", "nombre", "pixeles", "pixeles_marco", "km2_marco")])
    for r in leer("lotes.csv"):
        con.execute("INSERT INTO lotes VALUES (?,?,?,?,?)", [r[k] for k in ("lote", "anio", "semilla", "n", "creado")])
    for r in leer("historial.csv"):
        con.execute("INSERT INTO etiquetas VALUES (?,?,?,?,?,?,?)", [r[k] for k in ("id", "punto", "etiqueta", "nota", "etiquetador", "fecha_spot", "cuando")])
    if os.path.exists(f"{CSVS}/{A.slug}/poligonos.csv"):                # poligonos de entrenamiento (desde 2026-12-29)
        for r in leer("poligonos.csv"):
            con.execute(f"INSERT INTO poligonos ({', '.join(POL_COLS)}) VALUES ({', '.join('?' * len(POL_COLS))})",
                        [r[k] if r[k] != "" else None for k in POL_COLS])
    con.commit(); con.close()
    print("ok: reconstruida", ruta)


# ---------------------------------------------------------------------------------------------- exactitud
EXTRA_BIT = {1990: 1, 2000: 2, 2010: 4, 2020: 8}
extra_frac = {}


def capas_extra(slug, anio):
    """h_v4 (datos_h/<slug>/hv4.png, R) y modelo por region (hml.png, R) del anio, si existen; y la parte de H que
    cada una conserva en los estratos 1 y 2 (en todo el limite), para pasar sus km2 al marco SPOT."""
    global extra_frac
    import numpy as np
    from PIL import Image
    out, extra_frac = {}, {}
    b = EXTRA_BIT.get(int(anio))
    if not b:
        return out
    a, _, (W, Hh), lim = grilla(slug)
    e_ = np.array(Image.open(f"{H}/{slug}/e_{anio}.png")).astype(np.uint8)
    G = (e_[..., 0] & 1).astype(bool) & lim; C = (e_[..., 1] & 1).astype(bool) & lim
    # estratos en todo el limite, como en `muestra` (dist_km 1.0), para pasar los km2 de cada capa al marco SPOT
    from scipy import ndimage
    lado_m = math.sqrt(a["km_pix"][str(anio)]["f"]) * 1000
    d_m = ndimage.distance_transform_edt(~C) * lado_m
    est = np.zeros(G.shape, np.uint8)
    est[G & C] = 1; est[C & ~G] = 2; est[G & ~C] = 3
    est[~G & ~C & lim & (d_m <= 1000)] = 4; est[~G & ~C & lim & (d_m > 1000)] = 5
    # h_v4 y el modelo por region solo sacan celdas de H; la mezcla (paso 68c) tambien suma fuera de H
    # WSF Evolution crudo del anio (wsf.png R: 1/2/4 = 1990/2000/2010; 8 = 2015, 16 = 2019; en 2020 vale 2015 o 2019)
    WSF_B = {1990: 1, 2000: 2, 2010: 4, 2020: 8 | 16}
    for k, f, sub_h in (("wsf", "wsf.png", False), ("hv4", "hv4.png", True), ("hv7", "hv7.png", True), ("region", "hml.png", True),
                        ("mix", "mix.png", False)):
        ruta = f"{H}/{slug}/{f}"
        if not os.path.exists(ruta):
            continue
        M = (np.array(Image.open(ruta).convert("RGB"))[..., 0] & (WSF_B[int(anio)] if k == "wsf" else b)) > 0
        M = M & C if sub_h else M & lim
        if not M.any() and C.any():
            continue                      # la capa no tiene ese anio
        out[k] = M
        extra_frac[k] = {h: (M & (est == h)).sum() / max((est == h).sum(), 1) for h in range(1, 6)}
    return out


def estimar(con, slug, anio):
    """Exactitudes de GISD30 y del corregido para un aglomerado y anio. Devuelve (J, fila) o (None, motivo)."""
    import pandas as pd
    p = pd.DataFrame(vigentes(con, anio))
    e = pd.DataFrame([dict(r) for r in con.execute("SELECT * FROM estratos WHERE anio=?", (anio,))]).set_index("estrato")
    if p.empty:
        return None, "sin puntos"
    n_total = len(p)
    todos = p.copy()
    sin = p[~p.etiqueta.isin(["built", "not built"])]
    p = p[p.etiqueta.isin(["built", "not built"])].copy()
    if p.empty:
        return None, f"0 de {n_total} puntos etiquetados"
    p["ref"] = (p.etiqueta == "built").astype(int)
    Nh = e.pixeles_marco
    # capas extra: h_v4 (paso 67e) y modelo por region solo-quitar (67q --region), subconjuntos de H; mezcla (68c), no
    extra = capas_extra(slug, anio)
    for k_, M_ in extra.items():
        p[k_] = M_[p.fila.astype(int).values, p.col.astype(int).values].astype(int)

    def total(y, x=None):
        """cociente sum N_h ybar_h / sum N_h xbar_h y su error estandar (Stehman 2014, ec. 27-28)."""
        x = pd.Series(1.0, index=y.index) if x is None else x
        g = pd.DataFrame(dict(y=y, x=x, h=p.estrato))
        Y = sum(Nh[h] * d.y.mean() for h, d in g.groupby("h"))
        X = sum(Nh[h] * d.x.mean() for h, d in g.groupby("h"))
        if X == 0:
            return math.nan, math.nan
        R = Y / X; v = 0.0
        for h, d in g.groupby("h"):
            n = len(d)
            if n > 1:
                z = d.y - R * d.x
                v += Nh[h] ** 2 * (1 - n / Nh[h]) * z.var(ddof=1) / n
        return R, math.sqrt(v) / X
    faltan = [int(h) for h in e.index if h not in set(p.estrato)]
    km2 = float(e.km2_marco.sum())
    J = dict(slug=slug, anio=int(anio), n_muestra=n_total, n_usados=len(p), n_sin_etiqueta_o_unsure=len(sin),
             n_unsure=int((todos.etiqueta == "unsure").sum()), estratos_sin_puntos=faltan, km2_marco=km2,
             pct_limite_en_marco=100 * float(e.pixeles_marco.sum() / e.pixeles.sum()),
             etiquetadores=sorted(set(p.etiquetador.dropna().astype(str))), capas={})
    r_, se = total(p.ref)
    J["ref_construido_km2"], J["ref_construido_km2_se"] = r_ * km2, se * km2
    fila = dict(slug=slug, anio=int(anio), n=len(p), ref_km2=r_ * km2, ref_km2_se=se * km2)
    CAPAS = ["gisd30", "corregido"] + list(extra)
    for capa in CAPAS:
        m = p[capa]
        oa = total((m == p.ref).astype(int))
        ua = total(((m == 1) & (p.ref == 1)).astype(int), (m == 1).astype(int))
        pa = total(((m == 1) & (p.ref == 1)).astype(int), (p.ref == 1).astype(int))
        k_mapa = (1, 3) if capa == "gisd30" else (1, 2)
        km2_mapa = float(sum(e.km2_marco[h] for h in k_mapa))
        if capa in extra:   # parte de H que la capa conserva en cada estrato, medida en todo el limite, llevada al marco SPOT
            km2_mapa = float(sum(e.km2_marco[h] * extra_frac[capa][h] for h in e.index if h in extra_frac[capa]))
        J["capas"][capa] = dict(exactitud_global=oa[0], exactitud_global_se=oa[1], usuario_construido=ua[0],
                                usuario_construido_se=ua[1], productor_construido=pa[0],
                                productor_construido_se=pa[1], km2_mapa=km2_mapa)
        fila.update({f"{capa}_oa": oa[0], f"{capa}_oa_se": oa[1], f"{capa}_ua": ua[0], f"{capa}_pa": pa[0],
                     f"{capa}_km2": km2_mapa})
    # lectura simple: conteos de puntos (sin ponderar) y km2 de cada mapa separados en acierto / falso / omitido
    J["conteos"] = {}
    J["capas_orden"] = CAPAS
    for capa in CAPAS:
        m = p[capa]
        J["conteos"][capa] = dict(acierto_construido=int(((m == 1) & (p.ref == 1)).sum()), falsa_alarma=int(((m == 1) & (p.ref == 0)).sum()),
                                  omision=int(((m == 0) & (p.ref == 1)).sum()), acierto_no=int(((m == 0) & (p.ref == 0)).sum()), n=len(p))
        c_ = J["capas"][capa]
        c_["km2_real"] = c_["usuario_construido"] * c_["km2_mapa"]
        c_["km2_falso"] = c_["km2_mapa"] - c_["km2_real"]
        c_["km2_omitido"] = J["ref_construido_km2"] - c_["km2_real"]
        c_["km2_diferencia"] = c_["km2_mapa"] - J["ref_construido_km2"]
    ag, qu = p[p.estrato == 2], p[p.estrato == 3]
    J["cambios"] = dict(agregados=len(ag), agregados_construidos=int(ag.ref.sum()),
                        quitados=len(qu), quitados_no_construidos=int((qu.ref == 0).sum()))
    J["ref_construido_km2_ic95"] = [J["ref_construido_km2"] - 1.96 * J["ref_construido_km2_se"],
                                    J["ref_construido_km2"] + 1.96 * J["ref_construido_km2_se"]]
    J["estratos"] = []
    for h in e.index:
        d = p[p.estrato == h]; n = len(d)
        k = d.ref.mean() if n else math.nan
        J["estratos"].append(dict(estrato=int(h), nombre=e.nombre[h], km2_marco=float(e.km2_marco[h]),
                                  n_puntos=int((todos.estrato == h).sum()), n=n, n_construido=int(d.ref.sum()),
                                  pct_construido=100 * k if n else math.nan,
                                  se_pct=100 * math.sqrt(k * (1 - k) / n) if n > 1 else math.nan))
    # un estrato grande con 0 construidos da error estandar 0: no es certeza, es falta de muestra
    J["aviso_cero"] = [s_["estrato"] for s_ in J["estratos"] if s_["n"] and s_["n_construido"] in (0, s_["n"]) and s_["km2_marco"] > 100]
    os.makedirs("paper/resultados/spot", exist_ok=True)
    json.dump(J, open(f"paper/resultados/spot/{slug}_{anio}.json", "w", encoding="utf-8"), indent=1, default=float)
    return J, fila


def cmd_exactitud(A):
    import pandas as pd
    slugs = [A.slug] if A.slug else sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(f"{BASE}/*/validacion.sqlite"))
    resumen = []
    for slug in slugs:
        con = db(slug)
        anios = [A.anio] if A.anio else [r[0] for r in con.execute("SELECT DISTINCT anio FROM puntos ORDER BY anio")]
        for anio in anios:
            J, fila = estimar(con, slug, anio)
            if J is None:
                print(f"{slug} {anio}: {fila}"); continue
            resumen.append(fila)
            print(f"{slug} {anio}: {J['n_usados']} de {J['n_muestra']} usados; OA GISD30 {100 * fila['gisd30_oa']:.1f} %, "
                  f"corregido {100 * fila['corregido_oa']:.1f} %; construido de referencia {fila['ref_km2']:.1f} "
                  f"+- {fila['ref_km2_se']:.1f} km2")
        con.close()
    if resumen and not A.slug:
        pd.DataFrame(resumen).to_csv("paper/resultados/spot/resumen.csv", index=False)



# ---------------------------------------------------------------------------------------------- servidor
_FUENTES, _LOCK, _MUESTRA = {}, threading.Lock(), threading.Lock()
_MODELO = threading.Lock()     # una sola prueba del modelo (paso 67q) a la vez
AMPLIAR = "12,30,30,16,12"    # boton "+100 puntos": por estrato 1..5, refuerza agregado (2) y quitado (3)
AMPLIAR_LEJOS = "0,0,0,60,40"  # boton "+100 cerca y lejos": solo estratos 4 y 5, que pesan casi toda la incertidumbre
                               # de la superficie construida (2026-12-17). Los pesos N_h/n_h siguen siendo validos.


def chip(slug, pid, lado_m, fecha, salida_px=480):
    import numpy as np
    from PIL import Image
    import rasterio
    from rasterio.windows import Window
    from pyproj import Transformer
    con = db(slug)
    r = con.execute("SELECT * FROM puntos WHERE id=?", (pid,)).fetchone(); con.close()
    if r is None:
        return None
    with _LOCK:
        if (slug, r["anio"]) not in _FUENTES:
            _FUENTES[(slug, r["anio"])] = {fe: (rasterio.open(ru), None) for fe, ru in mosaicos(slug, r["anio"])}
        fu = _FUENTES[(slug, r["anio"])]
        if fecha not in fu:
            fecha = (json.loads(r["fuentes"]) or list(fu))[0]
        src, tf = fu[fecha]
        if tf is None:
            tf = Transformer.from_crs("EPSG:4326", src.crs, always_xy=True); fu[fecha] = (src, tf)
        xu, yu = tf.transform(r["lon"], r["lat"])
        res = abs(src.transform.a)
        n = int(round(lado_m / res)) | 1
        fi, co = src.index(xu, yu)
        cx, cy = src.xy(fi, co)                  # centro del pixel SPOT central; la celda puede estar corrida hasta ~7 m
        desv = (xu - cx, yu - cy)
        v = src.read(1, window=Window(co - n // 2, fi - n // 2, n, n), boundless=True, fill_value=0).astype(float)
    ok = v > 0
    if ok.sum() > 10:
        lo, hi = np.percentile(v[ok], [1, 99])
    else:
        lo, hi = 0, 1
    g = np.clip((v - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)
    g[~ok] = 0
    im = Image.fromarray(g).resize((salida_px, salida_px), Image.NEAREST if n <= 61 else Image.BILINEAR if n <= salida_px else Image.BOX)
    b = io.BytesIO(); im.save(b, "PNG")
    return b.getvalue(), fecha, n * res, desv


def chip_geo(slug, pid, lado_m, fecha):
    """Esquina superior izquierda (x, y), lado real (m), crs, fecha y anio del chip de un punto: misma geometria que chip()."""
    from pyproj import Transformer
    con = db(slug)
    r = con.execute("SELECT * FROM puntos WHERE id=?", (pid,)).fetchone(); con.close()
    if r is None:
        raise SystemExit("no existe el punto")
    with _LOCK:
        if (slug, r["anio"]) not in _FUENTES:
            _FUENTES[(slug, r["anio"])] = {fe: (rasterio_abrir(ru), None) for fe, ru in mosaicos(slug, r["anio"])}
        fu = _FUENTES[(slug, r["anio"])]
        if fecha not in fu:
            fecha = (json.loads(r["fuentes"]) or list(fu))[0]
        src, tf = fu[fecha]
        if tf is None:
            tf = Transformer.from_crs("EPSG:4326", src.crs, always_xy=True); fu[fecha] = (src, tf)
        xu, yu = tf.transform(r["lon"], r["lat"])
        res = abs(src.transform.a)
        n = int(round(float(lado_m) / res)) | 1
        cx, cy = src.xy(*src.index(xu, yu))
        crs = src.crs
    lado = n * res
    return (cx - lado / 2, cy + lado / 2), lado, crs, fecha, r


def poligonos_en_chip(slug, pid, lado_m, fecha):
    """Poligonos guardados de ese anio, en px 0..480 del chip (para volver a dibujarlos)."""
    from pyproj import Transformer
    (xa, ya), lado, crs, fecha, r = chip_geo(slug, pid, lado_m, fecha)
    tf = Transformer.from_crs("EPSG:4326", crs, always_xy=True)
    con = db(slug)
    filas = con.execute("SELECT id, etiqueta, wkt FROM poligonos WHERE anio=? AND borrado=0", (r["anio"],)).fetchall(); con.close()
    out = []
    for f in filas:
        xy = [tuple(map(float, t.split())) for t in f["wkt"][9:-2].split(", ")]
        xs, ys = tf.transform([a for a, b in xy], [b for a, b in xy])
        px = [[round((x - xa) / lado * 480, 1), round((ya - y) / lado * 480, 1)] for x, y in zip(xs, ys)]
        if max(p[0] for p in px) < 0 or min(p[0] for p in px) > 480 or max(p[1] for p in px) < 0 or min(p[1] for p in px) > 480:
            continue
        out.append({"id": f["id"], "etiqueta": f["etiqueta"], "px": px})
    return out


def poligono_guardar(d):
    """Poligono dibujado sobre el chip de un punto (vertices en px 0..480 de la imagen de lado `lado` m) -> lon/lat.
    Repite la geometria de chip(): ventana de n x n pixeles SPOT centrada en el pixel que contiene el punto."""
    import numpy as np
    from PIL import Image, ImageDraw
    from pyproj import Transformer
    slug, etiqueta = d["slug"], d["etiqueta"]
    if etiqueta not in ("built", "not built"):
        raise SystemExit("etiqueta invalida")
    if len(d["vertices"]) < 3:
        raise SystemExit("hacen falta al menos 3 vertices")
    (xa, ya), lado, crs, fecha, r = chip_geo(slug, d["id"], d["lado"], d.get("fecha", ""))
    con = db(slug)
    xs = [xa + u / 480 * lado for u, v in d["vertices"]]
    ys = [ya - v / 480 * lado for u, v in d["vertices"]]
    inv = Transformer.from_crs(crs, "EPSG:4326", always_xy=True)
    lon, lat = inv.transform(xs, ys)
    anillo = list(zip(lon, lat)) + [(lon[0], lat[0])]
    wkt = "POLYGON((" + ", ".join(f"{a:.7f} {b:.7f}" for a, b in anillo) + "))"
    celdas = int(celdas_poligono(slug, wkt).sum())
    cuando = dt.datetime.now().isoformat(timespec="seconds")
    cur_ = con.execute("INSERT INTO poligonos (anio, etiqueta, wkt, punto, fecha_spot, celdas, etiquetador, cuando) "
                       "VALUES (?,?,?,?,?,?,?,?)", (r["anio"], etiqueta, wkt, r["id"], fecha, celdas, d.get("etiquetador", "JC"), cuando))
    pid = cur_.lastrowid
    # los puntos de la muestra dentro del poligono toman su etiqueta (usuario, 2026-12-17); queda en el historial
    from shapely.geometry import Polygon, Point
    poli = Polygon(anillo)
    cambiados = []
    for v in vigentes(con, r["anio"]):
        if poli.contains(Point(v["lon"], v["lat"])):
            cambiados.append([v["id"], v["etiqueta"]])
            con.execute("INSERT INTO etiquetas (punto, etiqueta, nota, etiquetador, fecha_spot, cuando) VALUES (?,?,?,?,?,?)",
                        (v["id"], etiqueta, f"from polygon #{pid}", d.get("etiquetador", "JC"), fecha, cuando))
    con.execute("UPDATE poligonos SET puntos=? WHERE id=?", (json.dumps(cambiados), pid))
    con.commit()
    tot = poligonos_resumen(con, r["anio"]); lista = poligonos_lista(con, r["anio"]); con.close()
    if cambiados:
        exportar(slug)
    return {"ok": True, "id": pid, "celdas": celdas, "cuando": cuando, "resumen": tot, "etiqueta": etiqueta, "lista": lista,
            "puntos": [{"id": a, "antes": b} for a, b in cambiados]}


def celdas_poligono(slug, wkt, G=None):
    """Mascara (grilla del visor) de las celdas de 30 m dentro del poligono (WKT lon/lat) y del limite."""
    import numpy as np
    from PIL import Image, ImageDraw
    a, (x0, y0, x1, y1), (W, Hh), lim = G or grilla(slug)
    dx, dy = (x1 - x0) / W, (y1 - y0) / Hh
    xy = [tuple(map(float, t.split())) for t in wkt[9:-2].split(", ")]
    px = [((math.radians(o) * R_T - x0) / dx, (y1 - math.log(math.tan(math.pi / 4 + math.radians(t) / 2)) * R_T) / dy) for o, t in xy]
    im = Image.new("L", (W, Hh), 0); ImageDraw.Draw(im).polygon(px, fill=1)
    return np.array(im, bool) & lim


def poligonos_stats(con, slug, anio):
    """Para el panel de resultados: poligonos activos y cuanto de sus celdas acierta cada capa. No es una exactitud
    insesgada (los poligonos los elige quien etiqueta), es un control complementario."""
    import numpy as np
    from PIL import Image
    filas = con.execute("SELECT id, etiqueta, wkt, puntos FROM poligonos WHERE anio=? AND borrado=0", (anio,)).fetchall()
    if not filas:
        return None
    G = grilla(slug)
    e_ = np.array(Image.open(f"{H}/{slug}/e_{anio}.png")).astype(np.uint8)
    capas = {"gisd30": (e_[..., 0] & 1).astype(bool), "corregido": (e_[..., 1] & 1).astype(bool)}
    out = {e: {"poligonos": 0, "celdas": 0, "gisd30_acierta": 0, "corregido_acierta": 0, "puntos": 0} for e in ETIQUETAS[:2]}
    for f in filas:
        m = celdas_poligono(slug, f["wkt"], G)
        o = out[f["etiqueta"]]; quiere = f["etiqueta"] == "built"
        o["poligonos"] += 1; o["celdas"] += int(m.sum()); o["puntos"] += len(json.loads(f["puntos"] or "[]"))
        for k, c in capas.items():
            o[k + "_acierta"] += int((m & (c == quiere)).sum())
    km = G[0]["km_pix"][str(anio)]["f"]
    for o in out.values():
        o["km2"] = o["celdas"] * km
    return out


def poligonos_lista(con, anio):
    return [dict(id=r["id"], etiqueta=r["etiqueta"], celdas=r["celdas"], punto=r["punto"], cuando=r["cuando"],
                 puntos=len(json.loads(r["puntos"] or "[]")))
            for r in con.execute("SELECT * FROM poligonos WHERE anio=? AND borrado=0 ORDER BY id", (anio,))]


def poligono_quitar(con, fila, etiquetador):
    """Marca el poligono como borrado y devuelve su etiqueta anterior a los puntos que todavia tienen la del poligono."""
    con.execute("UPDATE poligonos SET borrado=1 WHERE id=?", (fila["id"],))
    actual = {v["id"]: v for v in vigentes(con, fila["anio"])}
    cuando = dt.datetime.now().isoformat(timespec="seconds")
    vueltos = []
    for pid_, antes in json.loads(fila["puntos"] or "[]"):
        v = actual.get(pid_)
        if v is not None and (v["nota"] or "") == f"from polygon #{fila['id']}":
            con.execute("INSERT INTO etiquetas (punto, etiqueta, nota, etiquetador, fecha_spot, cuando) VALUES (?,?,?,?,?,?)",
                        (pid_, antes, f"undo polygon #{fila['id']}", etiquetador, "", cuando))
            vueltos.append({"id": pid_, "etiqueta": antes})
    con.commit()
    return vueltos


def poligonos_resumen(con, anio):
    out = {"built": [0, 0], "not built": [0, 0]}
    for e, k, c in con.execute("SELECT etiqueta, count(*), sum(celdas) FROM poligonos WHERE anio=? AND borrado=0 GROUP BY 1", (anio,)):
        out[e] = [k, c or 0]
    return out


def rasterio_abrir(ru):
    import rasterio
    return rasterio.open(ru)


def fondo(slug, anio):
    """SPOT del aglomerado entero en la grilla del visor (Web Mercator, mitad de la celda de 30 m), JPEG en cache."""
    ruta = f"{BASE}/{slug}/fondo_{anio}.jpg"
    if os.path.exists(ruta):
        return ruta
    import numpy as np
    from PIL import Image
    import rasterio
    from rasterio.warp import reproject, Resampling
    from rasterio.transform import from_bounds
    a, (x0, y0, x1, y1), (W, Hh), lim = grilla(slug)
    f = 2 if max(W, Hh) * 2 <= 7000 else 1
    w2, h2 = W * f, Hh * f
    tr = from_bounds(x0, y0, x1, y1, w2, h2)
    out = np.zeros((h2, w2), np.float32)
    for fe, ru in mosaicos(slug, anio):                       # la fecha mas cercana primero; las otras rellenan
        with rasterio.open(ru) as src:
            k = 3                                              # leer a 30 m (de 10 m); la grilla del fondo es 15 m o 30 m
            v = src.read(1, out_shape=(src.height // k, src.width // k), resampling=Resampling.average)
            t2 = src.transform * src.transform.scale(src.width / v.shape[1], src.height / v.shape[0])
            d = np.zeros((h2, w2), np.float32)
            reproject(v.astype(np.float32), d, src_transform=t2, src_crs=src.crs, src_nodata=0, dst_transform=tr,
                      dst_crs="EPSG:3857", dst_nodata=0, resampling=Resampling.bilinear)
            m = (out == 0) & (d > 0)
            out[m] = d[m]
    ok = out > 0
    lo, hi = np.percentile(out[ok], [1, 99]) if ok.any() else (0, 1)
    g = np.clip((out - lo) / max(hi - lo, 1) * 255, 0, 255).astype(np.uint8)
    g[~ok] = 0
    Image.fromarray(g).save(ruta, quality=85)
    return ruta


def capa(slug, anio, cual):
    """PNG transparente: corregido (violeta) o GISD30 original (naranja) construido en ese anio."""
    ruta = f"{BASE}/{slug}/capa_{cual}_{anio}.png"
    if os.path.exists(ruta):
        return ruta
    import numpy as np
    from PIL import Image
    a, _, _, lim = grilla(slug)
    e_ = np.array(Image.open(f"{H}/{slug}/e_{anio}.png")).astype(np.uint8)
    b = (e_[..., 1 if cual == "corregido" else 0] & 1).astype(bool) & lim
    rgba = np.zeros(b.shape + (4,), np.uint8)
    rgba[b] = (128, 40, 200, 255) if cual == "corregido" else (244, 114, 48, 255)
    Image.fromarray(rgba).save(ruta)
    return ruta


class Manejador(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def enviar(self, cuerpo, tipo="application/json", codigo=200):
        if isinstance(cuerpo, (dict, list)):
            cuerpo = json.dumps(cuerpo, default=float).encode()
        elif isinstance(cuerpo, str):
            cuerpo = cuerpo.encode()
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        u = urlparse(self.path); q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path == "/":
                return self.enviar(open("scripts/lib/validacion.html", encoding="utf-8").read(), "text/html; charset=utf-8")
            if u.path == "/api/aglos":
                idx = json.load(open(f"{H}/indice_h.json", encoding="utf-8"))["aglos"]
                out = []
                for ruta in sorted(glob.glob(f"{BASE}/*/validacion.sqlite")):
                    slug = os.path.basename(os.path.dirname(ruta))
                    con = db(slug)
                    for anio, n, et in con.execute("""SELECT p.anio, count(*), sum(e.etiqueta IS NOT NULL) FROM puntos p
                            LEFT JOIN (SELECT punto, etiqueta FROM etiquetas WHERE id IN (SELECT max(id) FROM etiquetas GROUP BY punto)) e
                            ON e.punto = p.id GROUP BY p.anio ORDER BY p.anio"""):
                        out.append(dict(slug=slug, nombre=idx.get(slug, {}).get("nombre", slug), anio=anio, n=n, etiquetados=et or 0))
                    con.close()
                return self.enviar(out)
            if u.path == "/api/puntos":
                con = db(q["slug"])
                filas = vigentes(con, int(q["anio"]))
                hist = {}
                for r in con.execute("SELECT punto, etiqueta, etiquetador, cuando FROM etiquetas ORDER BY id"):
                    hist.setdefault(r["punto"], []).append(dict(r))
                con.close()
                # a ciegas: ni estrato ni lo que dicen las capas
                return self.enviar([dict(id=r["id"], lote=r["lote"], fuentes=json.loads(r["fuentes"] or "[]"),
                                         lon=round(r["lon"], 6), lat=round(r["lat"], 6), etiqueta=r["etiqueta"],
                                         nota=r["nota"] or "", etiquetador=r["etiquetador"], cuando=r["cuando"],
                                         historial=hist.get(r["id"], [])) for r in filas])
            if u.path.startswith("/lib/"):
                ruta = os.path.normpath(os.path.join("scripts/lib/leaflet", u.path[5:]))
                if not ruta.startswith(os.path.normpath("scripts/lib/leaflet")) or not os.path.isfile(ruta):
                    return self.enviar({"error": "no existe"}, codigo=404)
                tipo = {".js": "application/javascript", ".css": "text/css", ".png": "image/png"}.get(os.path.splitext(ruta)[1], "application/octet-stream")
                return self.enviar(open(ruta, "rb").read(), tipo)
            if u.path in ("/api/fondo", "/api/capa"):
                ruta = fondo(q["slug"], int(q["anio"])) if u.path == "/api/fondo" else capa(q["slug"], int(q["anio"]), q.get("cual", "corregido"))
                return self.enviar(open(ruta, "rb").read(), "image/jpeg" if ruta.endswith(".jpg") else "image/png")
            if u.path == "/api/mapa":
                # solo puntos YA etiquetados: el mapa muestra lo que dicen las capas y no debe sesgar el etiquetado
                con = db(q["slug"])
                filas = [r for r in vigentes(con, int(q["anio"])) if r["etiqueta"]]
                polis = [dict(id=r["id"], etiqueta=r["etiqueta"], celdas=r["celdas"],
                              anillo=[[float(t.split()[1]), float(t.split()[0])] for t in r["wkt"][9:-2].split(", ")])
                         for r in con.execute("SELECT * FROM poligonos WHERE anio=? AND borrado=0", (int(q["anio"]),))]
                con.close()
                a = json.load(open(f"{H}/indice_h.json", encoding="utf-8"))["aglos"][q["slug"]]
                return self.enviar(dict(limites=a["limites"], geo=a["geo"], puntos=[dict(
                    id=r["id"], lon=r["lon"], lat=r["lat"], etiqueta=r["etiqueta"], gisd30=r["gisd30"],
                    corregido=r["corregido"], nota=r["nota"] or "") for r in filas], poligonos=polis))
            if u.path == "/api/poligonos":
                con = db(q["slug"]); tot = poligonos_resumen(con, int(q["anio"])); lista = poligonos_lista(con, int(q["anio"])); con.close()
                return self.enviar({"resumen": tot, "lista": lista})
            if u.path == "/api/poligonos_chip":
                return self.enviar({"poligonos": poligonos_en_chip(q["slug"], q["id"], float(q["lado"]), q.get("fecha", ""))})
            if u.path == "/api/chip":
                res = chip(q["slug"], q["id"], float(q.get("lado", 1200)), q.get("fecha", ""))
                if res is None:
                    return self.enviar({"error": "no existe"}, codigo=404)
                png, fecha, lado, desv = res
                self.send_response(200)
                self.send_header("Content-Type", "image/png"); self.send_header("X-Fecha", fecha)
                self.send_header("X-Desvio", f"{desv[0]:.2f},{desv[1]:.2f}")
                self.send_header("Cache-Control", "max-age=3600"); self.send_header("Content-Length", str(len(png)))
                self.end_headers(); self.wfile.write(png); return
            return self.enviar({"error": "no existe"}, codigo=404)
        except Exception as ex:
            return self.enviar({"error": f"{type(ex).__name__}: {ex}"}, codigo=500)

    def do_POST(self):
        u = urlparse(self.path)
        try:
            d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            if u.path == "/api/poligono":
                try:
                    return self.enviar(poligono_guardar(d))
                except SystemExit as ex:
                    return self.enviar({"error": str(ex)}, codigo=400)
            if u.path in ("/api/poligono_deshacer", "/api/poligono_borrar"):
                con = db(d["slug"])
                if u.path == "/api/poligono_borrar":
                    r = con.execute("SELECT * FROM poligonos WHERE borrado=0 AND id=?", (int(d["id"]),)).fetchone()
                else:
                    r = con.execute("SELECT * FROM poligonos WHERE borrado=0 AND anio=? ORDER BY id DESC LIMIT 1", (int(d["anio"]),)).fetchone()
                vueltos = poligono_quitar(con, r, d.get("etiquetador", "JC")) if r else []
                tot = poligonos_resumen(con, int(d["anio"])); lista = poligonos_lista(con, int(d["anio"])); con.close()
                if vueltos:
                    exportar(d["slug"])
                return self.enviar({"ok": True, "deshecho": r["id"] if r else None, "resumen": tot, "puntos": vueltos, "lista": lista})
            if u.path == "/api/modelo_rapido":
                # usuario, 2026-12-27: el modelo de la herramienta es la mezcla (pasos 68b y 68c), no la prueba 67q.
                # Prueba: 68b con todas las etiquetas (error ponderado por estrato, dejando una ciudad afuera).
                # Mapa: ademas 68c, que rehace la capa mix.png del visor para los 31 aglomerados (unos 20 min).
                if not _MODELO.acquire(blocking=False):
                    return self.enviar({"error": "the model test is already running"}, codigo=409)
                try:
                    import subprocess
                    um = ["--umbral", str(min(max(float(d.get("umbral", 0.5)), 0.05), 0.95))]
                    pasos = ["68b_combinar.py"] + (["68c_mezcla_capa.py"] if d.get("mapas") else [])
                    for paso in pasos:
                        r = subprocess.run([sys.executable, os.path.join("scripts", paso)] + um, capture_output=True,
                                           text=True, encoding="utf-8", errors="replace", timeout=3600,
                                           env=dict(os.environ, PYTHONIOENCODING="utf-8"))
                        if r.returncode != 0:
                            return self.enviar({"error": f"{paso}: " + (r.stderr or r.stdout)[-1500:]}, codigo=500)
                    md = open(os.path.join("explorar_wsf", "COMBINAR.md"), encoding="utf-8").read()
                    return self.enviar({"ok": True, "md": md})
                finally:
                    _MODELO.release()
            if u.path == "/api/borrar_sin_etiqueta":
                # puntos de la muestra sin etiqueta de ese anio: se pasan a puntos_borrados (no se pierden) y salen de la
                # muestra. Las estimaciones ya dejaban afuera los sin etiqueta, asi que no cambian.
                con = db(d["slug"]); anio = int(d["anio"])
                sin = [v["id"] for v in vigentes(con, anio) if not v["etiqueta"]]
                con.execute("CREATE TABLE IF NOT EXISTS puntos_borrados AS SELECT *, '' AS borrado_cuando FROM puntos WHERE 0")
                cuando = dt.datetime.now().isoformat(timespec="seconds")
                for pid_ in sin:
                    con.execute("INSERT INTO puntos_borrados SELECT *, ? FROM puntos WHERE id=?", (cuando, pid_))
                    con.execute("DELETE FROM puntos WHERE id=?", (pid_,))
                con.commit(); con.close()
                exportar(d["slug"])
                return self.enviar({"ok": True, "borrados": len(sin)})
            if u.path == "/api/guardar":
                exportar(d["slug"])
                con = db(d["slug"])
                J = estimar(con, d["slug"], int(d["anio"]))[0] if d.get("anio") else None
                if J is not None:
                    J["poligonos"] = poligonos_stats(con, d["slug"], int(d["anio"]))
                n, et = con.execute("""SELECT count(*), sum(e.etiqueta IS NOT NULL) FROM puntos p LEFT JOIN (SELECT punto, etiqueta
                    FROM etiquetas WHERE id IN (SELECT max(id) FROM etiquetas GROUP BY punto)) e ON e.punto = p.id""").fetchone()
                con.close()
                return self.enviar({"ok": True, "puntos": n, "etiquetados": et or 0, "carpeta": f"Rpipe/{CSVS}/{d['slug']}/", "stats": J,
                                    "cuando": dt.datetime.now().isoformat(timespec="seconds")})
            if u.path == "/api/ampliar":
                if not _MUESTRA.acquire(blocking=False):
                    return self.enviar({"error": "ya se estan agregando puntos"}, codigo=409)
                try:
                    import contextlib
                    ns = argparse.Namespace(slug=d["slug"], anio=int(d["anio"]), n=AMPLIAR_LEJOS if d.get("tipo") == "lejos" else AMPLIAR, semilla=None,
                                            dist_km=1.0, forzar=False)
                    buf = io.StringIO()
                    with contextlib.redirect_stdout(buf):
                        cmd_muestra(ns)
                    return self.enviar({"ok": True, "salida": buf.getvalue()})
                except SystemExit as ex:
                    return self.enviar({"error": str(ex)}, codigo=400)
                finally:
                    _MUESTRA.release()
            if u.path == "/api/etiqueta":
                if d.get("etiqueta") not in ETIQUETAS + ("",):
                    return self.enviar({"error": "etiqueta invalida"}, codigo=400)
                con = db(d["slug"])
                if con.execute("SELECT 1 FROM puntos WHERE id=?", (d["id"],)).fetchone() is None:
                    con.close(); return self.enviar({"error": "punto inexistente"}, codigo=404)
                cuando = dt.datetime.now().isoformat(timespec="seconds")
                con.execute("INSERT INTO etiquetas (punto, etiqueta, nota, etiquetador, fecha_spot, cuando) VALUES (?,?,?,?,?,?)",
                            (d["id"], d["etiqueta"] or None, d.get("nota", ""), d.get("etiquetador", ""), d.get("fecha_spot", ""), cuando))
                con.commit(); con.close()
                exportar(d["slug"])
                return self.enviar({"ok": True, "cuando": cuando})
            return self.enviar({"error": "no existe"}, codigo=404)
        except Exception as ex:
            return self.enviar({"error": f"{type(ex).__name__}: {ex}"}, codigo=500)


def cmd_servir(A):
    srv = ThreadingHTTPServer(("127.0.0.1", A.puerto), Manejador)
    url = f"http://127.0.0.1:{A.puerto}/"
    print(f"Validacion SPOT en {url}  (Ctrl+C para cerrar; cada etiqueta ya queda guardada)")
    if not A.sin_navegador:
        threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("muestra")
    m.add_argument("--slug", required=True); m.add_argument("--anio", type=int, required=True)
    m.add_argument("--n", help="puntos por estrato 1..5; por defecto se refuerzan los desacuerdos (2 agregado, 3 quitado): "
                                 "500 puntos (75,150,150,75,50)")
    m.add_argument("--semilla", type=int); m.add_argument("--dist-km", type=float, default=1.0)
    m.add_argument("--forzar", action="store_true")
    s = sub.add_parser("servir"); s.add_argument("--puerto", type=int, default=8765); s.add_argument("--sin-navegador", action="store_true")
    x = sub.add_parser("exactitud"); x.add_argument("--slug"); x.add_argument("--anio", type=int)
    i = sub.add_parser("importar"); i.add_argument("--slug", required=True); i.add_argument("--forzar", action="store_true")
    A = ap.parse_args()
    dict(muestra=cmd_muestra, servir=cmd_servir, exactitud=cmd_exactitud, importar=cmd_importar)[A.cmd](A)
