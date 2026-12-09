# -*- coding: utf-8 -*-
# Paso 35d · Mapas de lo que cambia entre dos corridas del limite final (nuevo, 2026-12-09, Jonathan).
# Exploratorio. Gris: limite de --antes; rosa: radios que entran en --despues; negro: limite de --despues; gris claro:
# los otros aglomerados de --despues; puntos: sedes BAHRA. Ventana = los radios que entran con 5 km de margen, o el
# limite entero con --entero.
# SALIDAS  outputs/<despues>/cambios/<slug>.png
# Uso: Rscript Rpipe/scripts/35d_mapas_cambios.R --antes limite_final_v18 --despues limite_final_v20 --slugs gran_rosario,salta [--entero]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(sf); library(ggplot2) })
sf_use_s2(FALSE)
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
RPIPE <- dirname(dirname(normalizePath(script, winslash = "/")))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) { i <- match(nombre, args); if (is.na(i) || i == length(args)) defecto else args[i + 1] }
A <- file.path(RPIPE, "outputs", arg("--antes", "limite_final_v18")); D <- file.path(RPIPE, "outputs", arg("--despues", "limite_final_v20"))
SL <- strsplit(arg("--slugs", "gran_rosario"), ",")[[1]]
res <- read.csv(file.path(D, "resumen.csv"), encoding = "UTF-8")
sd <- st_cast(st_zm(st_read(file.path(RPIPE, "raw", "localidades", "all_arg.gpkg"), quiet = TRUE)), "POINT", warn = FALSE)
nm <- intersect(c("nombre", "nam", "fna", "name"), names(sd))[1]
sd$n <- iconv(sd[[nm]], to = "ASCII//TRANSLIT", sub = "")
otros_all <- do.call(rbind, lapply(res$slug, function(s) st_read(file.path(D, s, "limite.gpkg"), "final", quiet = TRUE)[, "slug"]))
dir.create(file.path(D, "cambios"), showWarnings = FALSE)
for (s in SL) {
  f0 <- st_read(file.path(A, s, "limite.gpkg"), "final", quiet = TRUE)
  f1 <- st_read(file.path(D, s, "limite.gpkg"), "final", quiet = TRUE)
  r1 <- st_read(file.path(D, s, "limite.gpkg"), "radios", quiet = TRUE)
  p <- suppressWarnings(st_point_on_surface(st_geometry(r1)))
  nv <- r1[lengths(st_intersects(p, f1)) > 0 & lengths(st_intersects(p, f0)) == 0, ]
  caja <- if ("--entero" %in% args || !nrow(nv)) st_bbox(f1) else st_bbox(st_transform(st_buffer(st_transform(st_as_sfc(st_bbox(nv)), 3857), 5000), 4326))
  ss <- sd[lengths(st_intersects(sd, st_as_sfc(caja))) > 0, ]
  o <- otros_all[otros_all$slug != s, ]
  nombre <- res$nombre[res$slug == s]
  fig <- ggplot() +
    geom_sf(data = o, fill = "grey93", colour = "grey60", linewidth = 0.3) +
    geom_sf(data = f0, fill = "grey78", colour = NA) +
    geom_sf(data = nv, fill = "#e7298a", colour = "white", linewidth = 0.15) +
    geom_sf(data = f1, fill = NA, colour = "black", linewidth = 0.6) +
    geom_sf(data = ss, size = 0.8) + geom_sf_text(data = ss, aes(label = n), size = 2.4, nudge_y = 0.008, check_overlap = TRUE) +
    coord_sf(xlim = caja[c(1, 3)], ylim = caja[c(2, 4)]) +
    labs(title = sprintf("%s: %s -> %s", iconv(nombre, to = "ASCII//TRANSLIT"), basename(A), basename(D)),
         subtitle = sprintf("gris: %s; rosa: radios que entran (%d radios, %s personas, %s km2); negro: limite nuevo; gris claro: otros aglomerados",
                            basename(A), nrow(nv), format(sum(nv$personas), big.mark = ","), format(round(sum(nv$km2), 1), big.mark = ","))) +
    theme_void() + theme(plot.background = element_rect(fill = "white", colour = NA), plot.subtitle = element_text(size = 8))
  ggsave(file.path(D, "cambios", paste0(s, ".png")), fig, width = 10, height = 7, dpi = 140)
  cat(s, nrow(nv), "radios\n")
}
