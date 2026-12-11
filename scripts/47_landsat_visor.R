# -*- coding: utf-8 -*-
# Paso 47 · Fondo Landsat del visor "Final rules cut" (docs/visor/final_rules_cut.html) sin rehacer el paso 15 (nuevo).
#
# El paso 15 escribe landsat_<anio>.jpg en docs/visor/<datos>/<slug>/ solo si el compuesto del paso 02 ya existia
# cuando corrio; para el limite v18 eso paso en 6 de 31 aglomerados. Este paso hace solo esa parte, con la misma
# receta del 15 (rojo-verde-azul del compuesto, reproyectado al marco del visor en Web Mercator, estirado 2-98 %,
# gamma 0,85, sin dato en gris claro, JPEG calidad 82), y anota los anios en el campo `landsat` de indice.json
# (y de indice_paso42.json, si esta). Solo cambia ese campo: el resto del indice queda como estaba.
#
# ENTRADAS  docs/visor/<datos>/indice.json (15); outputs/landsat/<slug>/landsat_<anio>.tif (02)
#           Sin compuesto propio usa el de <aglomerado>_v18 (limites v21 que cambiaron: el marco nuevo fuera del
#           compuesto queda gris hasta bajar su compuesto con el 02).
# SALIDAS   docs/visor/<datos>/<slug>/landsat_<anio>.jpg; campo landsat de los indices
#
# Uso: Rscript Rpipe/scripts/47_landsat_visor.R [--datos datos_v18] [--ciudades salta_v18,jujuy_v18] [--rehacer]
#      Rscript Rpipe/scripts/47_landsat_visor.R --cajas      # imprime "slug lat0,lon0,lat1,lon1" del marco, para el 02

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"),
           PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages(library(terra))
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
RPIPE <- dirname(normalizePath(dirname(script), winslash = "/"))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) {
  i <- match(nombre, args)
  if (is.na(i) || i == length(args)) defecto else args[i + 1]
}
DATOS <- file.path(RPIPE, "docs", "visor", arg("--datos", "datos_v18"))
LANDSAT <- file.path(RPIPE, "outputs", "landsat")
ANIOS <- c(1990, 2000, 2010, 2020)
IDX <- file.path(DATOS, c("indice.json", "indice_paso42.json"))
IDX <- IDX[file.exists(IDX)]
indice <- jsonlite::read_json(IDX[1])

if ("--cajas" %in% args) {
  for (c in indice$ciudades) {
    l <- unlist(c$limites)   # [[lat0, lon0], [lat1, lon1]]
    cat(sprintf("%s %.6f,%.6f,%.6f,%.6f\n", c$slug, l[1], l[2], l[3], l[4]))
  }
  quit(status = 0)
}

pedidas <- if (is.null(arg("--ciudades", NULL))) NULL else strsplit(arg("--ciudades", ""), ",")[[1]]
hechos <- list()
for (c in indice$ciudades) {
  s <- c$slug
  if (!is.null(pedidas) && !s %in% pedidas) next
  l <- unlist(c$limites)
  esq <- project(vect(cbind(c(l[2], l[4]), c(l[1], l[3])), crs = "EPSG:4326"), "EPSG:3857")
  xy <- geom(esq)[, c("x", "y")]
  plantilla <- rast(xmin = xy[1, 1], xmax = xy[2, 1], ymin = xy[1, 2], ymax = xy[2, 2],
                    ncols = c$ancho, nrows = c$alto, crs = "EPSG:3857")
  dir <- file.path(DATOS, s)
  anios <- integer(0)
  for (a in ANIOS) {
    # primero el compuesto armado para el marco del visor (02 --carpeta outputs/landsat_visor --por-tesela), que cubre
    # todo el marco; si no esta, el del 02 de siempre (recuadro de cajas.md, mas chico que el marco)
    f <- file.path(dirname(LANDSAT), "landsat_visor", s, sprintf("landsat_%d.tif", a))
    if (!file.exists(f)) f <- file.path(LANDSAT, s, sprintf("landsat_%d.tif", a))
    # sin compuesto propio (p. ej. un limite v21 nuevo), el de v18 del mismo aglomerado; lo que el marco nuevo tenga
    # fuera de ese compuesto queda gris. Cuando el 02 baje el compuesto propio, este pasa a mandar (--rehacer).
    if (!file.exists(f)) f <- file.path(LANDSAT, sub("_v[0-9]+$", "_v18", s), sprintf("landsat_%d.tif", a))
    jpg <- file.path(dir, sprintf("landsat_%d.jpg", a))
    if (!file.exists(f)) next
    if (!file.exists(jpg) || "--rehacer" %in% args || file.mtime(jpg) < file.mtime(f)) {
      x <- project(rast(f)[[c("red", "green", "blue")]], plantilla, method = "bilinear")
      q <- global(x, quantile, probs = c(0.02, 0.98), na.rm = TRUE)
      x <- rast(lapply(1:3, function(b) round(255 * clamp((x[[b]] - q[b, 1]) / (q[b, 2] - q[b, 1]), 0, 1)^0.85)))
      x <- ifel(is.na(x), 250, x)
      names(x) <- c("r", "g", "b")
      tmp <- tempfile(fileext = ".jpg")
      writeRaster(x, tmp, filetype = "JPEG", datatype = "INT1U", overwrite = TRUE, NAflag = NA, gdal = "QUALITY=82")
      file.copy(tmp, jpg, overwrite = TRUE); unlink(c(tmp, paste0(tmp, ".aux.xml")))
      cat(sprintf("  %-26s %d  %.1f MB\n", s, a, file.size(jpg) / 1e6))
    }
    anios <- c(anios, a)
  }
  hechos[[s]] <- anios
}

# el campo landsat de cada indice = los anios con jpg (se vuelve a leer el archivo: otro proceso pudo escribirlo)
for (f in IDX) {
  ix <- jsonlite::read_json(f)
  for (i in seq_along(ix$ciudades)) {
    s <- ix$ciudades[[i]]$slug
    if (!is.null(hechos[[s]])) ix$ciudades[[i]]$landsat <- I(hechos[[s]])
  }
  jsonlite::write_json(ix, f, auto_unbox = TRUE, digits = NA)
}
cat(sprintf("%d aglomerados con Landsat en %s\n",
            sum(vapply(jsonlite::read_json(IDX[1])$ciudades, function(c) length(c$landsat) > 0, TRUE)), basename(DATOS)))
