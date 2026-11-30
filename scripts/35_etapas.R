# -*- coding: utf-8 -*-
# Paso 35 · La capa despues de cada regla (nuevo). Exploratorio: ningun numero es cifra del
# proyecto; Overture no es fuente aprobada.
#
# El paso 23 deja la clase final de cada pixel. Como cada clase la pone una sola regla y un pixel
# cambia una sola vez, la capa "despues de la regla N" se rearma sin recalcular nada: el pixel
# muestra su clase final si la regla que la puso es <= N, y si no su clase de partida (GISD30):
#   etapa 0  GISD30           rb construido de la ciudad, ru construido fuera, oo abierto de la ciudad
#   etapa 1  regla 0          ow agua o protegida, oc cultivo, on sin edificio cerca, od calle, of relleno
#   etapa 2  regla 1          rr franja del borde, re construido descontado en la franja
#   etapa 3  regla 2          rf abierto rellenado, ro abierto que queda (capturado)
#   etapa 4  regla 3          rx construido recortado
# Es lo mismo que el selector "Show the layer after" del visor.
#
# ENTRADAS  outputs/densidad/<slug>/code_<anio>.tif (11), outputs/corregido/<slug>/clases_<anio>.tif (23)
# SALIDAS   <carpeta>/img/etapas_<slug>_<anio>_<zona>.png  las cinco capas lado a lado, por zona
#           <carpeta>/etapas_<slug>.csv  km2 por clase y etapa, por anio (todo el marco de 11)
#           <carpeta>/cambios_<slug>.csv km2 que cambia cada regla, de que clase a que clase
#
# Uso: Rscript Rpipe/scripts/35_etapas.R --ciudad salta_rev --carpeta final_builtup
#        [--anios 1990,2020] [--zonas "centro:-65.411,-24.789,8;borde_sur:-65.43,-24.86,6"]
#      zona = nombre:lon,lat,lado en km

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"),
           PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(terra); library(data.table) })
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
RPIPE <- dirname(normalizePath(dirname(script), winslash = "/"))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(n, d) { i <- match(n, args); if (is.na(i) || i == length(args)) d else args[i + 1] }
SLUG <- arg("--ciudad", "salta_rev")
CARP <- file.path(RPIPE, arg("--carpeta", "final_builtup"))
ANIOS <- as.integer(strsplit(arg("--anios", "1990,2020"), ",")[[1]])
ZONAS <- arg("--zonas", "centro:-65.411,-24.789,8")
PX_KM2 <- 0.0009
terraOptions(progress = 0)

CLASES <- c(rb = 1, ru = 2, oo = 3, rr = 4, ro = 5, rf = 6, of = 7, ow = 8, oc = 9, on = 10, od = 11, re = 12, rx = 13)
ETAPA <- c(rb = 0, ru = 0, oo = 0, ow = 1, oc = 1, on = 1, od = 1, of = 1, rr = 2, re = 2, rf = 3, ro = 3, rx = 4)
# los colores del visor (RC en limpieza.html / extension.html)
COL <- c(rb = "#1f4e79", ru = "#f2c500", oo = "#dccbe6", rr = "#9ecae1", ro = "#c7a4dd", rf = "#2a9d8f",
         of = "#74c476", ow = "#8c510a", oc = "#bf812d", on = "#e31a1c", od = "#737373", re = "#e48fc0", rx = "#f08a24")
ETQ <- c(rb = "built-up kept", ru = "built outside the city", oo = "open land of the city, not yet split",
         ow = "removed: water / protected", oc = "removed: farmland", on = "removed: no building nearby",
         od = "removed: road", of = "filled by Overture", rr = "edge ring (fringe)", re = "discounted at the edge",
         rf = "filled open land", ro = "open land kept (captured)", rx = "trimmed")
TITULO <- c("Start · GISD30", "After rule 0 · Overture", "After rule 1 · edge ring", "After rule 2 · fill", "After rule 3 · trim")

etapa_de <- function(cls, c0, s) {
  # clase (codigo de CLASES) que muestra cada pixel despues de la etapa s
  base <- ifelse(c0 == 1, 1L, ifelse(c0 == 3, 2L, ifelse(c0 == 2, 3L, 0L)))
  e <- ifelse(cls > 0, ETAPA[names(CLASES)][pmax(cls, 1)], 99)
  out <- ifelse(cls > 0 & e <= s, cls, base)
  out[is.na(out)] <- 0L
  out
}

dir.create(file.path(CARP, "img"), recursive = TRUE, showWarnings = FALSE)
filas <- list(); cambios <- list()
for (a in ANIOS) {
  code <- rast(file.path(RPIPE, "outputs", "densidad", SLUG, sprintf("code_%d.tif", a)))
  cl <- rast(file.path(RPIPE, "outputs", "corregido", SLUG, sprintf("clases_%d.tif", a)))
  c0 <- values(code, mat = FALSE); c0[is.na(c0)] <- 0
  cls <- values(cl, mat = FALSE); cls[is.na(cls)] <- 0
  capas <- lapply(0:4, function(s) etapa_de(cls, c0, s))
  for (s in 0:4) {
    t <- tabulate(capas[[s + 1]], nbins = length(CLASES))
    filas[[length(filas) + 1]] <- data.table(anio = a, etapa = s, clase = names(CLASES), km2 = round(t * PX_KM2, 2))
    if (s > 0) {
      ch <- capas[[s]] != capas[[s + 1]]
      if (any(ch)) {
        d <- data.table(de = capas[[s]][ch], a = capas[[s + 1]][ch])[, .(km2 = round(.N * PX_KM2, 2)), by = .(de, a)]
        nom <- c("none", names(CLASES))
        cambios[[length(cambios) + 1]] <- data.table(anio = a, regla = s - 1, de = nom[d$de + 1], a_clase = nom[d$a + 1], km2 = d$km2)
      }
    }
  }
  # mapas por zona: las cinco etapas lado a lado
  for (z in strsplit(ZONAS, ";")[[1]]) {
    p <- strsplit(z, ":")[[1]]; v <- as.numeric(strsplit(p[2], ",")[[1]])
    cen <- project(vect(cbind(v[1], v[2]), crs = "EPSG:4326"), crs(code))
    xy <- crds(cen); h <- v[3] * 500
    e <- ext(xy[1] - h, xy[1] + h, xy[2] - h, xy[2] + h)
    png(file.path(CARP, "img", sprintf("etapas_%s_%d_%s.png", SLUG, a, p[1])), width = 2400, height = 640, res = 130)
    layout(matrix(c(1:5, rep(6, 5)), 2, byrow = TRUE), heights = c(5, 1.1))
    par(mar = c(0.3, 0.3, 2.2, 0.3))
    for (s in 0:4) {
      r <- rast(code); values(r) <- capas[[s + 1]]
      r <- crop(r, e)
      m <- as.matrix(r, wide = TRUE)
      col <- c("#ffffff", COL[names(CLASES)])
      image(t(m[nrow(m):1, ]), col = col, breaks = seq(-0.5, length(CLASES) + 0.5, 1), axes = FALSE, asp = 1)
      box(col = "grey60")
      title(TITULO[s + 1], cex.main = 1.05, font.main = 1)
    }
    par(mar = c(0, 0, 0, 0)); plot.new()
    presentes <- names(CLASES)[names(CLASES) %in% unique(unlist(lapply(capas, function(x) names(CLASES)[unique(x[x > 0])])))]
    legend("center", legend = ETQ[presentes], fill = COL[presentes], border = NA, ncol = 5, bty = "n", cex = 0.95)
    dev.off()
  }
  cat(sprintf("  %d listo\n", a))
}
fwrite(rbindlist(filas), file.path(CARP, sprintf("etapas_%s.csv", SLUG)))
fwrite(rbindlist(cambios), file.path(CARP, sprintf("cambios_%s.csv", SLUG)))
cat("Escrito", CARP, "\n")
