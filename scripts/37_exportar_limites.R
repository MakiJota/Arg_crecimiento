# -*- coding: utf-8 -*-
# Paso 37 · Un solo GeoPackage con el limite final de cada aglomerado como capa (nuevo).
# Exploratorio: ningun numero es cifra del proyecto.
#
# Del resultado del paso 35 (--buffer 15000 --capas --parte-buffer 0.9) arma limites_finales.gpkg con
# una capa por aglomerado (nombre de la capa = slug): el poligono final (la linea negra gruesa de los
# mapas), es decir la disolucion de los radios 2022 con al menos 90% de su area dentro de la union
# (EPH U calles U pixeles) mas 15 km. Atributos: slug, nombre, radios, personas, km2, buffer_km y los d
# de las dos percolaciones. EPSG:4326, como el resto de las salidas.
#
# ENTRADAS  outputs/limite_final_v2/ (35, reglas v2): resumen.csv y <slug>/limite.gpkg (capa final)
# SALIDAS   outputs/limite_final_v2/limites_finales.gpkg
#
# Uso: Rscript Rpipe/scripts/37_exportar_limites.R [--origen limite_final_v2]
#        [--variantes limite_final_v2_cordoba_d500,limite_final_v2_cordoba_d600]

suppressPackageStartupMessages(library(sf))
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
RPIPE <- dirname(dirname(normalizePath(script, winslash = "/")))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) {
  i <- match(nombre, args)
  if (is.na(i) || i == length(args)) defecto else args[i + 1]
}
ORIGEN <- file.path(RPIPE, "outputs", arg("--origen", "limite_final_v2"))
SAL <- file.path(ORIGEN, "limites_finales.gpkg")

# --variantes carpeta1,carpeta2: corridas extra (p. ej. limite_final_v2_cordoba_d500); cada aglomerado de
# ellas entra como capa <slug>_<sufijo>, con el sufijo final de la carpeta (d500)
VARIANTES <- strsplit(arg("--variantes", ""), ",")[[1]]
res <- read.csv(file.path(ORIGEN, "resumen.csv"), check.names = FALSE, encoding = "UTF-8")
res$capa <- res$slug; res$dir <- ORIGEN
for (v in VARIANTES[nzchar(VARIANTES)]) {
  dv <- file.path(RPIPE, "outputs", v)
  x <- read.csv(file.path(dv, "resumen.csv"), check.names = FALSE, encoding = "UTF-8")
  x <- x[, intersect(names(res), names(x))]
  x$capa <- paste0(x$slug, "_", sub(".*_", "", v)); x$dir <- dv
  res <- rbind(res[, names(x)], x)
}
if (file.exists(SAL)) invisible(file.remove(SAL))
n <- 0
for (i in seq_len(nrow(res))) {
  s <- res$slug[i]
  src <- file.path(res$dir[i], s, "limite.gpkg")
  if (!"final" %in% st_layers(src)$name) { cat(s, ": falta la capa final (correr el paso 35)\n"); next }
  fin <- st_read(src, "final", quiet = TRUE)
  lim <- st_sf(slug = s, nombre = res$nombre[i], radios = fin$radios, personas = fin$personas, km2 = fin$km2,
               buffer_km = res$buffer_m[i] / 1000, d_calles_m = res$d_calles[i], d_pixeles_m = res$d_pixeles[i],
               geometry = st_geometry(fin))
  st_write(lim, SAL, res$capa[i], quiet = TRUE, append = FALSE, delete_layer = TRUE)
  n <- n + 1
  cat(sprintf("%-36s %6d radios %11s personas %9.1f km2\n", res$capa[i], lim$radios, format(lim$personas, big.mark = ","), lim$km2))
}
cat(sprintf("%d capas en %s\n", n, SAL))
