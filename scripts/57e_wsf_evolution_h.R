# Paso 57e · WSF Evolution (DLR) en la grilla del visor de la corrida H (nuevo, 2026-12-16).
#
# WSF Evolution: 30 m, anual 1985-2015, valor del pixel = anio estimado de deteccion del asentamiento,
# 0 = nada (Marconcini et al., DLR; CC BY 4.0). https://download.geoservice.dlr.de/WSF_EVO/
# Tiles de 2 x 2 grados en EPSG:4326, nombre WSFevolution_v1_<lon>_<lat> (esquina SO), como en
# scripts/ag_26_wsf.py de Pedro. Se bajan a raw/wsf_evo/ (fuera de git).
#
# Para cada aglomerado del visor H (docs/visor/datos_h/indice_h.json) se proyecta el mosaico a la grilla
# del visor (Web Mercator, mismo ancho y alto que datos_v18/indice.json; vecino mas cercano) y se escribe
#   docs/visor/datos_h/<slug>/wsf.png   R = bits: 1 construido en 1990, 2 en 2000, 4 en 2010, 8 en 2015
# WSF termina en 2015: el visor muestra 2015 en el anio 2020 y lo dice. Agrega `wsf` (anios) a indice_h.json.
#
# Uso: Rscript Rpipe/scripts/57e_wsf_evolution_h.R [--ciudades a,b]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), GDAL_DATA = system.file("gdal", package = "terra"))
suppressMessages({ library(terra); library(jsonlite) })
terraOptions(progress = 0)

arg <- function(k, def = "") { a <- commandArgs(TRUE); i <- match(k, a); if (is.na(i)) def else a[i + 1] }
RP <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
VIS <- file.path(RP, "docs", "visor")
RAW <- file.path(RP, "raw", "wsf_evo"); dir.create(RAW, showWarnings = FALSE, recursive = TRUE)
IHf <- file.path(VIS, "datos_h", "indice_h.json")
ih <- fromJSON(IHf, simplifyVector = FALSE)
nue <- fromJSON(file.path(VIS, "datos_v18", "indice.json"), simplifyVector = FALSE)$ciudades
nue <- setNames(nue, vapply(nue, `[[`, "", "slug"))
CIUD <- strsplit(arg("--ciudades", ""), ",")[[1]]
slugs <- unlist(ih$orden); if (length(CIUD)) slugs <- intersect(slugs, CIUD)
CORTES <- c(`1990` = 1, `2000` = 2, `2010` = 4, `2015` = 8)

bajar <- function(lo, la) {
  n <- sprintf("WSFevolution_v1_%d_%d", lo, la)
  f <- file.path(RAW, paste0(n, ".tif"))
  if (file.exists(f) && file.size(f) > 1000) return(f)
  u <- sprintf("https://download.geoservice.dlr.de/WSF_EVO/files/%s/%s.tif", n, n)
  ok <- tryCatch({ download.file(u, f, mode = "wb", quiet = TRUE); TRUE }, error = function(e) FALSE, warning = function(w) FALSE)
  if (!ok || !file.exists(f) || file.size(f) < 1000) { unlink(f); cat("   sin tile", n, "\n"); return(NA) }
  cat(sprintf("   bajado %s %.1f MB\n", n, file.size(f) / 1e6)); f
}

for (s in slugs) {
  t0 <- Sys.time()
  L <- nue[[s]]$limites                      # [[sur, oeste], [norte, este]] en grados
  S <- L[[1]][[1]]; W <- L[[1]][[2]]; N <- L[[2]][[1]]; E <- L[[2]][[2]]
  lo <- seq(floor(W / 2) * 2, floor(E / 2) * 2, 2); la <- seq(floor(S / 2) * 2, floor(N / 2) * 2, 2)
  fs <- unlist(lapply(lo, function(x) lapply(la, function(y) bajar(x, y))))
  fs <- fs[!is.na(fs)]
  if (!length(fs)) { cat(s, ": sin tiles WSF\n"); next }
  m <- if (length(fs) == 1) rast(fs) else vrt(fs)
  ll <- vect(matrix(c(W, S, E, N), ncol = 2, byrow = TRUE), crs = "EPSG:4326")
  xy <- crds(project(ll, "EPSG:3857"))
  g <- rast(nrows = nue[[s]]$alto, ncols = nue[[s]]$ancho, xmin = xy[1, 1], xmax = xy[2, 1],
            ymin = xy[1, 2], ymax = xy[2, 2], crs = "EPSG:3857")
  m <- crop(m, ext(W - 0.01, E + 0.01, S - 0.01, N + 0.01))
  v <- values(project(m, g, method = "near"), mat = FALSE)
  v[is.na(v)] <- 0
  b <- integer(length(v))
  for (k in names(CORTES)) b <- b + ifelse(v >= 1985 & v <= as.integer(k), CORTES[[k]], 0L)
  # matriz fila a fila (terra devuelve por filas, de norte a sur) -> archivo crudo para el PNG
  con <- file(file.path(VIS, "datos_h", s, "wsf.u8"), "wb"); writeBin(as.raw(b), con); close(con)
  cat(sprintf("%s: %d tiles, construido WSF 1990 %d px, 2015 %d px (%.0f s)\n", s, length(fs),
              sum(bitwAnd(b, 1L) > 0), sum(bitwAnd(b, 8L) > 0), as.numeric(Sys.time() - t0, units = "secs")))
}
# PNG: lo arma Python (sin paquete png en R)
py <- sprintf('import json,numpy as np;from PIL import Image;from pathlib import Path
V=Path(r"%s");n={c["slug"]:c for c in json.load(open(V/"datos_v18"/"indice.json",encoding="utf-8"))["ciudades"]}
for f in (V/"datos_h").glob("*/wsf.u8"):
    s=f.parent.name;a=np.fromfile(f,np.uint8).reshape(n[s]["alto"],n[s]["ancho"])
    Image.fromarray(np.dstack([a,np.zeros_like(a),np.zeros_like(a)]),"RGB").save(f.with_suffix(".png"),optimize=True);f.unlink()
I=V/"datos_h"/"indice_h.json";ih=json.load(open(I,encoding="utf-8"))
for s,a in ih["aglos"].items():
    a["wsf"]=[1990,2000,2010,2015] if (V/"datos_h"/s/"wsf.png").exists() else []
I.write_text(json.dumps(ih,ensure_ascii=False),encoding="utf-8");print("png ok")', VIS)
writeLines(py, tf <- tempfile(fileext = ".py")); system2("python", tf)
