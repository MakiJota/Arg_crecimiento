# Paso 57b: MapBiomas Argentina urbano en la grilla del visor de resultados H (nuevo, 2026-12-15).
# Para cada aglomerado de docs/visor/datos_h/indice_h.json (paso 57) recorta MapBiomas Argentina, coleccion 2, copia de
# Source Cooperative (la misma que usan los pasos 17 y 33), lo lleva a la grilla del visor (Web Mercator, ancho x alto
# y limites de meta.json, vecino mas cercano) y escribe docs/visor/datos_h/<slug>/mb_<anio>.png: R = 1 urbano (clase 24),
# 0 lo demas. La copia publica solo tiene 2019-2024; para 1990, 2000 y 2010 no hay capa (MapBiomas Argentina empieza
# en 1998 y el bucket oficial no deja bajar), asi que el visor muestra MapBiomas solo en 2020.
# Uso: Rscript Rpipe/scripts/57b_mapbiomas_visor.R [--anio 2020] [--ciudades a,b]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(terra); library(jsonlite) })
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
RPIPE <- normalizePath(file.path(dirname(script), ".."))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(n, d) { i <- match(n, args); if (is.na(i) || i == length(args)) d else args[i + 1] }
ANIO <- as.integer(arg("--anio", "2020"))
SAL <- file.path(RPIPE, "docs", "visor", "datos_h")
IND <- fromJSON(file.path(SAL, "indice_h.json"), simplifyVector = FALSE)
CIUD <- if (is.na(match("--ciudades", args))) unlist(IND$orden) else strsplit(arg("--ciudades", ""), ",")[[1]]
MB <- rast(sprintf("/vsicurl/https://data.source.coop/tristangruppwri/mapbiomas/mapbiomas-argentina/mapbiomas_argentina_%d/mapbiomas_argentina_%d.tif", ANIO, ANIO))
MERC <- "EPSG:3857"

for (s in CIUD) {
  a <- IND$aglos[[s]]
  lim <- matrix(unlist(a$limites), ncol = 2, byrow = TRUE)          # (lat, lon) sur-oeste y norte-este
  esq <- crds(project(vect(cbind(lim[, 2], lim[, 1]), crs = "EPSG:4326"), MERC))
  plantilla <- rast(ncols = a$w, nrows = a$h, xmin = esq[1, 1], xmax = esq[2, 1], ymin = esq[1, 2], ymax = esq[2, 2], crs = MERC)
  r <- crop(MB, ext(lim[1, 2] - 0.01, lim[2, 2] + 0.01, lim[1, 1] - 0.01, lim[2, 1] + 0.01))
  u <- project(r, plantilla, method = "near") == 24
  u <- ifel(is.na(u), 0, u)
  v <- as.integer(values(u))
  out <- rast(plantilla, nlyrs = 3); values(out) <- cbind(v, 0L, 0L)
  f <- file.path(SAL, s, sprintf("mb_%d.png", ANIO)); tmp <- tempfile(fileext = ".png")
  writeRaster(out, tmp, filetype = "PNG", datatype = "INT1U", overwrite = TRUE, NAflag = NA, gdal = "ZLEVEL=9")
  file.copy(tmp, f, overwrite = TRUE); unlink(c(tmp, paste0(tmp, ".aux.xml")))
  cat(sprintf("ok %s: %.1f km2 urban (MapBiomas %d)\n", s, sum(v) * prod(res(plantilla)) / 1e6 * cos(mean(lim[, 1]) * pi / 180)^2, ANIO))
}
