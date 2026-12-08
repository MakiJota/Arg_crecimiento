"""Paso 43: aplica las reglas guardadas desde el visor a cada aglomerado y deja las capas crudas.

El motor de reglas vive en docs/visor/final_rules_cut.html (JavaScript). Para que el resultado sea
exactamente el que se ajusto a ojo, no se reescribe: se sirve la pagina en local, se le inyecta
43_reglas_exportar.js y se la corre en Chrome sin ventana, una vez por aglomerado. Lo que devuelve
(capas por anio en bytes crudos + meta.json) lo convierte a GeoPackage el paso 44.

Uso:
  python scripts/43_reglas_exportar.py --config reglas/reglas_cordoba_v18_2026-12-08.json
  python scripts/43_reglas_exportar.py --config ... --ciudades cordoba_v18,salta_v18

Salida: outputs/gisd30_reglas/<nombre de la config>/<slug>/raw/*.u8 y meta.json
"""
import argparse
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
from pathlib import Path

RPIPE = Path(__file__).resolve().parent.parent
VISOR = RPIPE / "docs" / "visor"
PAGINA = VISOR / "final_rules_cut.html"
INYECTA = Path(__file__).resolve().parent / "43_reglas_exportar.js"

ap = argparse.ArgumentParser()
ap.add_argument("--config", required=True)
ap.add_argument("--ciudades", default="")
ap.add_argument("--datos", default="datos_v18", help="carpeta de docs/visor con los datos del visor")
ap.add_argument("--salida", default="")
ap.add_argument("--puerto", type=int, default=8777)
ap.add_argument("--chrome", default=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
ap.add_argument("--espera", type=int, default=3 * 3600, help="segundos maximos por aglomerado")
a = ap.parse_args()

cfg_path = Path(a.config).resolve()
cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
nombre = cfg_path.stem
SAL = Path(a.salida).resolve() if a.salida else RPIPE / "outputs" / "gisd30_reglas" / nombre
SAL.mkdir(parents=True, exist_ok=True)
shutil.copy(cfg_path, SAL / cfg_path.name)

indice = json.loads((VISOR / a.datos / "indice.json").read_text(encoding="utf-8"))
todas = [c["slug"] for c in indice["ciudades"]]
ciudades = [s for s in a.ciudades.split(",") if s] or todas
for s in ciudades:
    if s not in todas:
        sys.exit(f"{s} no esta en {a.datos}/indice.json ({', '.join(todas)})")

pagina = PAGINA.read_text(encoding="utf-8")
assert pagina.count("</body>") == 1
assert pagina.count('const DATOS = "datos_v18/";') == 1, "la pagina ya no lee datos_v18: revisar --datos"
pagina = pagina.replace('const DATOS = "datos_v18/";', f'const DATOS = "{a.datos}/";')
pagina = pagina.replace("</body>", '<script src="/_exportar.js"></script></body>').encode("utf-8")
estado = {"ciudad": None, "fin": threading.Event(), "error": None}


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *x, **k):
        super().__init__(*x, directory=str(VISOR), **k)

    def log_message(self, *x):
        pass

    def _ok(self, cuerpo=b"ok", tipo="text/plain"):
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == "/_exportar.html":
            return self._ok(pagina, "text/html; charset=utf-8")
        if u.path == "/_exportar.js":
            return self._ok(INYECTA.read_bytes(), "text/javascript; charset=utf-8")
        if u.path == "/_config.json":
            c = {"ciudad": estado["ciudad"], "settings": cfg["settings"]}
            return self._ok(json.dumps(c).encode(), "application/json")
        return super().do_GET()

    def do_POST(self):
        u = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        cuerpo = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if u.path == "/capa":
            d = SAL / q["slug"] / "raw"
            d.mkdir(parents=True, exist_ok=True)
            (d / f"{q['anio']}_{q['tipo']}.u8").write_bytes(cuerpo)
        elif u.path == "/meta":
            (SAL / q["slug"] / "meta.json").write_bytes(cuerpo)
        elif u.path == "/log":
            print("   ", cuerpo.decode("utf-8", "replace"), flush=True)
        elif u.path == "/error":
            estado["error"] = cuerpo.decode("utf-8", "replace")
            estado["fin"].set()
        elif u.path == "/fin":
            estado["fin"].set()
        self._ok()


srv = http.server.ThreadingHTTPServer(("127.0.0.1", a.puerto), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
fallas = []
for s in ciudades:
    print(f"{s} ...", flush=True)
    estado.update(ciudad=s, error=None)
    estado["fin"].clear()
    perfil = tempfile.mkdtemp(prefix="chrome_paso43_")
    t0 = time.time()
    p = subprocess.Popen([a.chrome, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={perfil}",
                          "--js-flags=--max-old-space-size=8192", f"http://127.0.0.1:{a.puerto}/_exportar.html"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    listo = estado["fin"].wait(a.espera)
    # se cierra solo el Chrome que se abrio aca (con su arbol de procesos)
    subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(perfil, ignore_errors=True)
    if not listo or estado["error"]:
        fallas.append(s)
        print(f"  FALLO {s}: {estado['error'] or 'sin respuesta en ' + str(a.espera) + ' s'}", flush=True)
    else:
        print(f"  listo en {time.time() - t0:.0f} s", flush=True)
srv.shutdown()
print("TERMINADO" + (f" con fallas: {', '.join(fallas)}" if fallas else ""), flush=True)
sys.exit(1 if fallas else 0)
