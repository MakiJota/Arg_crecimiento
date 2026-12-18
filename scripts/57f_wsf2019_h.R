# Paso 57f · WSF 2019 (DLR) en la grilla del visor de la corrida H, para el anio 2020 (nuevo, 2026-12-16).
#
# WSF 2019: 10 m, Sentinel-1 + Sentinel-2, 255 = asentamiento, 0 = nada (Marconcini et al. 2021, DLR;
# CC BY 4.0). https://download.geoservice.dlr.de/WSF2019/  Tiles de 2 x 2 grados en EPSG:4326, nombre
# WSF2019_v1_<lon>_<lat> (esquina SO), igual que WSF Evolution. Se bajan a raw/wsf2019/ (fuera de git).
#
# WSF Evolution (paso 57e) termina en 2015; este paso agrega 2019 como capa del anio 2020. En cada celda
# del visor (Web Mercator, ~30 m) se calcula la fraccion de pixeles de 10 m marcados (promedio) y se escribe
# en docs/visor/datos_h/<slug>/wsf.png, sin tocar lo que puso 57e:
#   R bit 16 = WSF 2019 construido (fraccion >= 0.5, la misma regla de "al menos media celda" del etiquetado)
#   G        = fraccion construida 2019 x 255
# Hay que correr 57e antes. Agrega 2019 a `wsf` en indice_h.json.
#
# Uso: Rscript Rpipe/scripts/57f_wsf2019_h.R [--ciudades a,b]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), GDAL_DATA = system.file("gdal", package = "terra"))
suppressMessages({ library(terra); library(jsonlite) })
terraOptions(progress = 0)

arg <- function(k, def = "") { a <- commandArgs(TRUE); i <- match(k, a); if (is.na(i)) def else a[i + 1] }
RP <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
VIS <- file.path(RP, "docs", "visor")
RAW <- file.path(RP, "raw", "wsf2019"); dir.create(RAW, showWarnings = FALSE, recursive = TRUE)
ih <- fromJSON(file.path(VIS, "datos_h", "indice_h.json"), simplifyVector = FALSE)
nue <- fromJSON(file.path(VIS, "datos_v18", "indice.json"), simplifyVector = FALSE)$ciudades
nue <- setNames(nue, vapply(nue, `[[`, "", "slug"))
CIUD <- strsplit(arg("--ciudades", ""), ",")[[1]]
slugs <- unlist(ih$orden); if (length(CIUD)) slugs <- intersect(slugs, CIUD)

bajar <- function(lo, la) {
  n <- sprintf("WSF2019_v1_%d_%d", lo, la)
  f <- file.path(RAW, paste0(n, ".tif"))
  if (file.exists(f) && file.size(f) > 1000) return(f)
  u <- sprintf("https://download.geoservice.dlr.de/WSF2019/files/%s.tif", n)
  ok <- tryCatch({ download.file(u, f, mode = "wb", quiet = TRUE); TRUE }, error = function(e) FALSE, warning = function(w) FALSE)
  if (!ok || !file.exists(f) || file.size(f) < 1000) { unlink(f); cat("   sin tile", n, "\n"); return(NA) }
  cat(sprintf("   bajado %s %.1f MB\n", n, file.size(f) / 1e6)); f
}

options(timeout = 3600)
for (s in slugs) {
  t0 <- Sys.time()
  L <- nue[[s]]$limites
  S <- L[[1]][[1]]; W <- L[[1]][[2]]; N <- L[[2]][[1]]; E <- L[[2]][[2]]
  lo <- seq(floor(W / 2) * 2, floor(E / 2) * 2, 2); la <- seq(floor(S / 2) * 2, floor(N / 2) * 2, 2)
  fs <- unlist(lapply(lo, function(x) lapply(la, function(y) bajar(x, y))))
  fs <- fs[!is.na(fs)]
  if (!length(fs)) { cat(s, ": sin tiles WSF 2019\n"); next }
  ll <- vect(matrix(c(W, S, E, N), ncol = 2, byrow = TRUE), crs = "EPSG:4326")
  xy <- crds(project(ll, "EPSG:3857"))
  g <- rast(nrows = nue[[s]]$alto, ncols = nue[[s]]$ancho, xmin = xy[1, 1], xmax = xy[2, 1],
            ymin = xy[1, 2], ymax = xy[2, 2], crs = "EPSG:3857")
  # tile por tile (un vrt de varios tiles perdia tiles enteros: Rawson, Neuquen, La Rioja, Ushuaia daban 0);
  # en cada uno: 255 -> 1, promedio 3 x 3 (10 m -> ~30 m), proyeccion a la grilla; se queda el maximo
  v <- numeric(ncell(g))
  for (f in fs) {
    r <- rast(f); ee <- intersect(ext(r), ext(W - 0.01, E + 0.01, S - 0.01, N + 0.01))
    if (is.null(ee)) next
    r <- classify(crop(r, ee), cbind(c(-Inf, 254.5), c(254.5, Inf), c(0, 1)))
    r <- aggregate(r, fact = 3, fun = "mean", na.rm = TRUE)
    x <- values(project(r, g, method = "bilinear"), mat = FALSE); x[is.na(x)] <- 0
    v <- pmax(v, x)
  }
  v[is.na(v)] <- 0
  con <- file(file.path(VIS, "datos_h", s, "wsf19.u8"), "wb"); writeBin(as.raw(round(pmin(pmax(v, 0), 1) * 255)), con); close(con)
  cat(sprintf("%s: %d tiles, celdas con WSF 2019 >= 50 %% : %d (%.0f s)\n", s, length(fs), sum(v >= 0.5),
              as.numeric(Sys.time() - t0, units = "secs")))
}
py <- sprintf('import json,numpy as np;from PIL import Image;from pathlib import Path
V=Path(r"%s");n={c["slug"]:c for c in json.load(open(V/"datos_v18"/"indice.json",encoding="utf-8"))["ciudades"]}
for f in (V/"datos_h").glob("*/wsf19.u8"):
    s=f.parent.name;h,w=n[s]["alto"],n[s]["ancho"];fr=np.fromfile(f,np.uint8).reshape(h,w)
    p=f.with_name("wsf.png");im=np.asarray(Image.open(p).convert("RGB")).copy() if p.exists() else np.zeros((h,w,3),np.uint8)
    im[...,0]=(im[...,0]&15)|np.where(fr>=128,16,0).astype(np.uint8);im[...,1]=fr
    Image.fromarray(im,"RGB").save(p,optimize=True);f.unlink()
I=V/"datos_h"/"indice_h.json";ih=json.load(open(I,encoding="utf-8"))
for s,a in ih["aglos"].items():
    p=V/"datos_h"/s/"wsf.png"
    if p.exists() and (np.asarray(Image.open(p).convert("RGB"))[...,1]>0).any(): a["wsf"]=sorted(set(a.get("wsf",[]))|{2019})
I.write_text(json.dumps(ih,ensure_ascii=False),encoding="utf-8");print("png ok")', VIS)
writeLines(py, tf <- tempfile(fileext = ".py")); system2("python", tf)
