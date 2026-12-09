# -*- coding: utf-8 -*-
# Paso 35e · Redibuja <slug>/mapa.png de una corrida del limite final a partir de lo que ya esta guardado (nuevo,
# 2026-12-09, Jonathan). Exploratorio.
#
# Para que: el paso 35c (bahias extra) cambia limite.gpkg pero copia los mapas del paso 35 de la corrida de origen, que
# entonces muestran el limite viejo. Este paso los rehace con el limite nuevo y los mismos colores del 35: radios por
# conjunto, urbano MapBiomas 2024 (bordo), perimetro EPH (gris punteado), union (rojo), buffer (rojo punteado), limite
# final (negro grueso). Los radios de la vuelta extra de bahias (columna bahia_extra) van en rosa.
#
# ENTRADAS  outputs/<corrida>/resumen.csv y <slug>/limite.gpkg; raw/boundaries/aglomerados.gpkg (07);
#           outputs/od_aglomerados/<ventana>/mapbiomas_urbano_2024_<lado>km.tif (29); raw/localidades/all_arg.gpkg
# SALIDAS   outputs/<corrida>/<slug>/mapa.png
# Uso: Rscript Rpipe/scripts/35e_mapas_limite.R --corrida limite_final_v20 [--slugs gran_rosario,salta]

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(sf); library(ggplot2) })
sf_use_s2(FALSE)
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
SCRIPTS <- dirname(normalizePath(script, winslash = "/"))
RPIPE <- dirname(SCRIPTS)
source(file.path(SCRIPTS, "lib", "od.R"))   # utm()
args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) { i <- match(nombre, args); if (is.na(i) || i == length(args)) defecto else args[i + 1] }
C <- file.path(RPIPE, "outputs", arg("--corrida", "limite_final_v20"))
res <- read.csv(file.path(C, "resumen.csv"), encoding = "UTF-8")
SL <- if (is.null(arg("--slugs", NULL))) res$slug else strsplit(arg("--slugs", ""), ",")[[1]]
od <- read.csv(file.path(RPIPE, "outputs", "od_aglomerados", "resumen.csv"), check.names = FALSE, encoding = "UTF-8")
per_all <- st_read(file.path(RPIPE, "raw", "boundaries", "aglomerados.gpkg"), "perimetro", quiet = TRUE); names(per_all)[1] <- "slug"
sd_all <- st_cast(st_zm(st_read(file.path(RPIPE, "raw", "localidades", "all_arg.gpkg"), quiet = TRUE)), "POINT", warn = FALSE)
nm <- intersect(c("nombre", "nam", "fna", "name"), names(sd_all))[1]
sd_all$n <- iconv(sd_all[[nm]], to = "ASCII//TRANSLIT", sub = "")
COL <- c(union = "grey70", vecino = "#a9cce3", buffer = "#a1d99b", anillo = "#fdae61", anillo_vecino = "#fee08b",
         vecino_anillo = "#c2a5cf", hueco = "#8c8c8c", bahia_extra = "#e7298a")
ETQ <- c(union = "union (gris)", vecino = "vecinos de la union (azul)", buffer = "solo en el buffer (verde)",
         anillo = "anillo urbano", anillo_vecino = "vecinos urbanos del anillo", vecino_anillo = "vecinos de los radios del anillo",
         hueco = "huecos y bahias (90 %)", bahia_extra = "vuelta extra de bahias (40 %)")
VENTANA <- c(gran_buenos_aires = "gran_buenos_aires_100km")
# rotulo de la vuelta extra del paso 35c: bahias (--umbral) o vecinos de radios densos (--densos)
vd <- if (!is.null(res$vecinos_densos_extra)) res$vecinos_densos_extra[1] else NA
ba <- if (!is.null(res$bahias_extra)) res$bahias_extra[1] else NA
ETQ[["bahia_extra"]] <- if (!is.na(vd)) sprintf("vecinos de radios de mas de %g hab/km2 (paso 35c)", vd) else
  if (!is.na(ba)) sprintf("vuelta extra de bahias (%g %%)", 100 * ba) else "vuelta extra (paso 35c)"

for (s in SL) {
  g <- file.path(C, s, "limite.gpkg")
  f4 <- st_read(g, "final", quiet = TRUE)
  c0 <- st_coordinates(st_centroid(st_geometry(f4))); crs <- utm(c0[1], c0[2])
  fin <- st_transform(f4, crs)
  r <- st_transform(st_read(g, "radios", quiet = TRUE), crs)
  p <- suppressWarnings(st_point_on_surface(st_geometry(r)))
  r <- r[lengths(st_intersects(p, fin)) > 0 | !is.na(r$conjunto), ]
  r$capa <- ifelse(!is.null(r$bahia_extra) & r$bahia_extra %in% TRUE, "bahia_extra", r$conjunto)
  r$capa <- factor(r$capa, levels = names(COL))
  lim <- st_transform(st_read(g, "limite", quiet = TRUE), crs)
  uni <- st_transform(st_read(g, "union_sin_buffer", quiet = TRUE), crs)
  per <- st_transform(per_all[per_all$slug == s, ], crs)
  caja <- st_bbox(st_buffer(st_as_sfc(st_bbox(fin)), 2000))
  w <- if (s %in% names(VENTANA)) VENTANA[[s]] else s
  lado <- od$lado_km[od$slug == w]
  fmb <- file.path(RPIPE, "outputs", "od_aglomerados", w, sprintf("mapbiomas_urbano_2024_%gkm.tif", lado))
  urb <- NULL
  if (length(lado) && file.exists(fmb)) {
    u <- terra::rast(fmb)
    u <- terra::crop(u, terra::project(terra::vect(st_as_sfc(caja)), terra::crs(u)))
    urb <- as.data.frame(u, xy = TRUE, na.rm = TRUE)
    if (nrow(urb)) { xy <- st_coordinates(st_transform(st_as_sf(urb, coords = c("x", "y"), crs = terra::crs(u)), crs)); urb$x <- xy[, 1]; urb$y <- xy[, 2] }
    res_u <- terra::res(u)[1]
  }
  sd <- st_transform(sd_all, crs); sd <- sd[lengths(st_intersects(sd, st_as_sfc(caja))) > 0, ]
  cuenta <- table(r$capa[lengths(st_intersects(suppressWarnings(st_point_on_surface(st_geometry(r))), fin)) > 0])
  etq <- sprintf("%s: %s", ETQ, ifelse(is.na(cuenta[names(COL)]), 0, cuenta[names(COL)]))
  fila <- res[res$slug == s, ]
  fig <- ggplot() +
    geom_sf(data = r, aes(fill = capa), colour = "white", linewidth = 0.05) +
    scale_fill_manual(values = COL, labels = etq, name = NULL, drop = FALSE) +
    { if (!is.null(urb) && nrow(urb)) geom_tile(data = urb, aes(x = x, y = y), width = 30, height = 30, fill = "#7b1d3a") } +
    geom_sf(data = per, fill = NA, colour = "grey25", linetype = 2, linewidth = 0.35) +
    geom_sf(data = uni, fill = NA, colour = "#d7301f", linewidth = 0.5) +
    geom_sf(data = lim, fill = NA, colour = "#d7301f", linetype = "22", linewidth = 0.45) +
    geom_sf(data = fin, fill = NA, colour = "black", linewidth = 0.9) +
    geom_sf(data = sd, size = 0.7) + geom_sf_text(data = sd, aes(label = n), size = 2.3, nudge_y = 700, check_overlap = TRUE) +
    coord_sf(xlim = caja[c(1, 3)], ylim = caja[c(2, 4)], datum = NA) +
    labs(title = sprintf("%s · %s", iconv(fila$nombre, to = "ASCII//TRANSLIT"), basename(C)),
         subtitle = sprintf("limite final (negro): %s radios, %s personas, %s km2", format(fila$radios_final, big.mark = ","),
                            format(fila$personas_final, big.mark = ","), format(fila$km2_final, big.mark = ","))) +
    theme_void() + theme(plot.background = element_rect(fill = "white", colour = NA), legend.position = "bottom",
                         legend.text = element_text(size = 7)) +
    guides(fill = guide_legend(ncol = 2))
  ggsave(file.path(C, s, "mapa.png"), fig, width = 10, height = 10, dpi = 130)
  cat(s, "\n")
}
