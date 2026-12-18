# 67f · densidad del radio censal (personas / km2 del radio entero) en la grilla de cada aglomerado, por anio
# Igual que el paso 53 (censo 1991 -> 1990, 2001 -> 2000, 2010 -> 2010, 2022 -> 2020; rasterize fun = "max").
# Salida: final_rules/cache/dens/<slug>_<anio>.f32 (float32, filas x columnas de meta.json). Lo usa 67g (h_v5).
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(jsonlite); library(sf); library(terra) })
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
RUN <- file.path(RPIPE, "outputs", "gisd30_reglas", "reglas_v21_final_2026-12-11_censo_adelante")
OUT <- file.path(RPIPE, "final_rules", "cache", "dens"); dir.create(OUT, showWarnings = FALSE, recursive = TRUE)
GPKG <- file.path(RPIPE, "outputs", "censos", "radios_censos.gpkg")
CENSO <- c("1990" = 1991, "2000" = 2001, "2010" = 2010, "2020" = 2022)
R0 <- 6378137; X <- function(lo) R0 * lo * pi / 180; Y <- function(la) R0 * log(tan(pi / 4 + la * pi / 360))
for (slug in basename(dirname(Sys.glob(file.path(RUN, "*", "meta.json"))))) {
  m <- fromJSON(file.path(RUN, slug, "meta.json"), simplifyVector = FALSE); L <- m$limites
  plant <- rast(nrows = m$h, ncols = m$w, xmin = X(L[[1]][[2]]), xmax = X(L[[2]][[2]]), ymin = Y(L[[1]][[1]]), ymax = Y(L[[2]][[1]]), crs = "EPSG:3857")
  bb <- st_as_text(st_as_sfc(st_bbox(c(xmin = L[[1]][[2]], ymin = L[[1]][[1]], xmax = L[[2]][[2]], ymax = L[[2]][[1]]), crs = 4326)))
  for (y in names(CENSO)) {
    r <- st_read(GPKG, sprintf("radios_%d", CENSO[[y]]), quiet = TRUE, wkt_filter = bb)
    r$dens <- ifelse(r$km2 > 0, r$personas / r$km2, 0)
    den <- values(rasterize(vect(st_transform(r, 3857)), plant, field = "dens", fun = "max", background = 0))[, 1]
    writeBin(as.numeric(den), file.path(OUT, sprintf("%s_%s.f32", slug, y)), size = 4)
  }
  cat(slug, "ok\n")
}
