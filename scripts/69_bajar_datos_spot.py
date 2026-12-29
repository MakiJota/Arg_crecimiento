# -*- coding: utf-8 -*-
"""Paso 69 · Baja los datos pesados de la validacion SPOT y la mezcla desde el release privado del repo y los deja en
sus carpetas de Rpipe/ (traspaso de Jonathan a Pedro, 2026-12-29: "can pedro download and fetch the files? make sure that
the downloads are in his folders locally").

Los datos no entran en git (3 GB). Viven como archivos del release `datos-spot-2026-12-29` de pedroheppc/bolsonespobreza,
que es privado: solo los baja quien tiene acceso al repo. Cada parte es un zip con rutas relativas a Rpipe/:
  spot_<ciudad>.zip     raw/spot/<ciudad>/<anio>/georef/  escenas SPOT georreferenciadas (*_coreg.tif), mosaicos y resumen
                        (Salta 1990 en raw/spot/salta/georef/)
  visor_datos_h.zip     docs/visor/datos_h/  capas en la grilla de 30 m (GISD30, H, WSF, h_v4, h_v7, mezcla) y el visor
  visor_datos_v18.zip   docs/visor/datos_v18/  Overture por celda (etiqa/etiqb), Landsat, radios
  densidad_censal.zip   final_rules/cache/dens/  densidad censal por aglomerado y anio en la grilla
manifiesto.json trae el sha256 de cada parte: si no coincide, el zip no se abre.

Pasos: baja cada parte a raw/_descargas/ (ignorada por git), controla el sha256, la descomprime en Rpipe/ y borra el zip
(--guardar-zip para quedarselo). Una parte ya instalada (todos sus archivos con el mismo tamanio) se salta, asi que se
puede volver a correr si se corta.

Bajada: con `gh` (GitHub CLI con sesion iniciada, `gh auth login`) o, si no esta, con un token en la variable de entorno
GH_TOKEN o GITHUB_TOKEN (permiso de lectura del repo).

Uso (desde Rpipe/, cualquier Python 3):
  python scripts/69_bajar_datos_spot.py                       todo
  python scripts/69_bajar_datos_spot.py --partes spot_salta,visor_datos_h
  python scripts/69_bajar_datos_spot.py --listar              que partes hay y cuales ya estan
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, urllib.request, zipfile

RPIPE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RPIPE)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
ap.add_argument("--repo", default="pedroheppc/bolsonespobreza")
ap.add_argument("--tag", default="datos-spot-2026-12-29")
ap.add_argument("--partes", help="lista separada por comas, sin .zip; por defecto todas")
ap.add_argument("--listar", action="store_true")
ap.add_argument("--guardar-zip", action="store_true")
A = ap.parse_args()
TMP = os.path.join("raw", "_descargas")
os.makedirs(TMP, exist_ok=True)
GH = shutil.which("gh")
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")


def api(url, binario=False):
    h = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/octet-stream" if binario else "application/vnd.github+json"}
    return urllib.request.urlopen(urllib.request.Request(url, headers=h))


def assets():
    if GH:
        out = subprocess.run([GH, "release", "view", A.tag, "--repo", A.repo, "--json", "assets"], capture_output=True, text=True)
        if out.returncode == 0:
            return {a["name"]: a for a in json.loads(out.stdout)["assets"]}
        if not TOKEN:
            sys.exit("gh no pudo leer el release:\n" + out.stderr + "\n¿`gh auth login` con una cuenta que vea el repo?")
    if not TOKEN:
        sys.exit("hace falta `gh` con sesion iniciada (gh auth login) o un token en GH_TOKEN")
    r = json.load(api(f"https://api.github.com/repos/{A.repo}/releases/tags/{A.tag}"))
    return {a["name"]: a for a in r["assets"]}


def bajar(nombre, a, destino):
    if GH:
        r = subprocess.run([GH, "release", "download", A.tag, "--repo", A.repo, "--pattern", nombre, "--dir", TMP, "--clobber"])
        if r.returncode == 0:
            return
    with api(a["url"], binario=True) as resp, open(destino + ".parcial", "wb") as fh:
        shutil.copyfileobj(resp, fh, 1 << 22)
    os.replace(destino + ".parcial", destino)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def instalada(z):
    return all(os.path.exists(i.filename) and os.path.getsize(i.filename) == i.file_size for i in z.infolist())


def main():
    AS = assets()
    mp = os.path.join(TMP, "manifiesto.json")
    bajar("manifiesto.json", AS["manifiesto.json"], mp)
    man = json.load(open(mp, encoding="utf-8"))
    estado = os.path.join(TMP, "instaladas.json")
    hechas = json.load(open(estado)) if os.path.exists(estado) else {}
    pedidas = [p + ".zip" for p in A.partes.split(",")] if A.partes else sorted(man)
    for n in pedidas:
        if n not in man:
            sys.exit(f"no existe la parte {n}; hay: {', '.join(sorted(man))}")
    if A.listar:
        for n in sorted(man):
            m = man[n]
            print(f"  {n:32s} {m['bytes'] / 2**20:8.0f} MiB  {m['archivos']:5d} archivos  "
                  f"{'instalada' if hechas.get(n) == m['sha256'] else 'falta'}")
        return
    for n in pedidas:
        m = man[n]
        if hechas.get(n) == m["sha256"]:
            print(f"{n}: ya instalada"); continue
        z = os.path.join(TMP, n)
        if not (os.path.exists(z) and os.path.getsize(z) == m["bytes"] and sha(z) == m["sha256"]):
            print(f"{n}: bajando {m['bytes'] / 2**20:.0f} MiB ...", flush=True)
            bajar(n, AS[n], z)
            if sha(z) != m["sha256"]:
                sys.exit(f"{n}: el sha256 no coincide; volver a correr (se baja de nuevo)")
        with zipfile.ZipFile(z) as zf:
            if instalada(zf):
                print(f"{n}: los archivos ya estaban")
            else:
                for i in zf.infolist():
                    if os.path.isabs(i.filename) or ".." in i.filename.split("/"):
                        sys.exit(f"{n}: ruta rara en el zip: {i.filename}")
                zf.extractall(".")
                print(f"{n}: {len(zf.infolist())} archivos en Rpipe/")
        hechas[n] = m["sha256"]
        json.dump(hechas, open(estado, "w"), indent=1)
        if not A.guardar_zip:
            os.remove(z)
    print("ok. Siguiente: importar las etiquetas (entrega_spot/LEEME.md, paso 3) y abrir validar.bat")


main()
