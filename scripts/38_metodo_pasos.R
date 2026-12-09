# -*- coding: utf-8 -*-
# Paso 38 · Metodo del limite final paso a paso, con mapas, usando un aglomerado de ejemplo (nuevo).
# Exploratorio: ningun numero es cifra del proyecto.
#
# Rehace, solo para dibujarlas, las geometrias intermedias del paso 35 (perimetro EPH, ciudades de percolacion,
# union, buffer, anillos, cierre de huecos) a partir de lo que el paso 35 ya guardo, y dibuja un mapa por
# geoproceso, todos con la misma ventana. Cada mapa lleva en negro grueso el limite que resulta de ese paso.
# METODO.md se escribe con numeros calculados aca, ninguno a mano.
#
# ENTRADAS  outputs/<origen>/resumen.csv y <slug>/limite.gpkg (paso 35)
#           outputs/percolacion/<ventana>/percolacion.gpkg y curva.csv (paso 30)
#           outputs/percolacion_mb_<anio>/<ventana>/percolacion_mb.gpkg y curva.csv (paso 33)
#           outputs/od_aglomerados/<ventana>/mapbiomas_urbano_<anio>_<lado>km.tif (paso 29)
#           outputs/censos/radios_censos.gpkg (paso 09), raw/boundaries/aglomerados.gpkg (paso 07)
#           raw/localidades/all_arg.gpkg (sedes BAHRA, solo para rotular)
# SALIDAS   outputs/<origen>/<slug>/metodo/*.png y outputs/<origen>/<slug>/METODO.md
#
# Uso: Rscript Rpipe/scripts/38_metodo_pasos.R [--origen limite_final_v10_huecos] [--slug gran_cordoba]
#        [--cobertura 0.9] [--parte-buffer 0.9] [--parte 0.1] [--cerrar 50] [--sitio]
# --sitio escribe tambien la pagina del sitio (docs/_limite/limite_final_metodo_<slug>.md y docs/_limite/metodo.md, mapas WebP en
# docs/assets/extension/metodo_limite/<slug>/), para el repo Arg_crecimiento
# Los parametros que el paso 35 no guarda en resumen.csv (cobertura, parte-buffer, parte, cierre) se pasan aca y
# tienen que ser los de la corrida (v10_huecos: 0.9, 0.9, 0.1, 50 m).

suppressPackageStartupMessages({ library(sf); library(terra); library(ggplot2); library(patchwork) })
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
SCRIPTS <- dirname(normalizePath(script, winslash = "/"))
RPIPE <- dirname(SCRIPTS)
source(file.path(SCRIPTS, "lib", "od.R"))   # utm
args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) { i <- match(nombre, args); if (is.na(i) || i == length(args)) defecto else args[i + 1] }
ORIGEN <- arg("--origen", "limite_final_v10_huecos")
S <- arg("--slug", "gran_cordoba")
COBERTURA <- as.numeric(arg("--cobertura", "0.9"))
PARTE_BUFFER <- as.numeric(arg("--parte-buffer", "0.9"))
PARTE <- as.numeric(arg("--parte", "0.1"))
CERRAR <- as.numeric(arg("--cerrar", "50"))
ORIG <- file.path(RPIPE, "outputs", ORIGEN)
OUT <- file.path(ORIG, S, "metodo"); dir.create(OUT, showWarnings = FALSE)   # un METODO.md por aglomerado

fmt <- function(x, d = 0) format(round(x, d), big.mark = ",", nsmall = d, scientific = FALSE, trim = TRUE)
km2 <- function(g) sum(as.numeric(st_area(g))) / 1e6

res <- read.csv(file.path(ORIG, "resumen.csv"), check.names = FALSE, encoding = "UTF-8")
f <- res[res$slug == S, ]
if (!nrow(f)) stop("no esta ", S, " en ", ORIG)
W <- f$ventana; ANIO <- f$anio
ag <- st_read(file.path(RPIPE, "raw", "boundaries", "aglomerados.gpkg"), "perimetro", quiet = TRUE)
a <- ag[ag$slug == S, ]
c0 <- st_coordinates(st_centroid(st_union(st_geometry(st_transform(a, 4326)))))
crs <- utm(c0[1], c0[2])
tr <- function(x) st_transform(x, crs)
gp <- file.path(ORIG, S, "limite.gpkg")
capa <- function(f, l) st_union(st_make_valid(tr(st_geometry(st_read(f, l, quiet = TRUE)))))

# ---- geometrias del paso 35
per <- st_union(tr(st_geometry(a)))
union_sb <- capa(gp, "union_sin_buffer")
limite <- capa(gp, "limite")
final <- capa(gp, "final")
rad <- tr(st_read(gp, "radios", quiet = TRUE))
gpc <- file.path(RPIPE, "outputs", "percolacion", W, "percolacion.gpkg")
gpp <- file.path(RPIPE, "outputs", sprintf("percolacion_mb_%d", ANIO), W, "percolacion_mb.gpkg")
if (ANIO == 2022) gpp <- file.path(RPIPE, "outputs", "percolacion_mb", W, "percolacion_mb.gpkg")
cc <- capa(gpc, paste0("ciudad_", f$d_calles))
# corrida con --sin-pixeles (d_pixeles vacio): sin ciudad de pixeles
CON_PIX <- !is.na(f$d_pixeles)
cp <- if (CON_PIX) capa(gpp, paste0("ciudad_", f$d_pixeles)) else NULL
cc5 <- st_union(st_buffer(cc, f$buffer_perc_m)); cp5 <- if (CON_PIX) st_union(st_buffer(cp, f$buffer_perc_m)) else NULL
union0 <- if (CON_PIX) st_union(c(per, cc5, cp5)) else st_union(c(per, cc5))   # union antes de los cortes
buf0 <- st_union(st_buffer(union0, f$buffer_m))            # union + buffer antes de los cortes

# conjuntos del resultado, en el orden en que se agregan
en_buf <- rad$en_buffer %in% TRUE
an <- rad$anillo %in% TRUE | rad$anillo_vecino %in% TRUE
va <- rad$vecino_anillo %in% TRUE
# huecos: los radios del final (capa `final` de 35, por punto interior) que no entraron por ninguna otra regla. La
# etiqueta conjunto no alcanza: 35 marca "hueco" solo si el radio no tenia otra (un vecino azul rellenado queda "vecino")
VEC_U <- isTRUE(as.logical(f$vecinos_union))   # corrida con --vecinos-union: los azules entran en el paso 6
UE <- isTRUE(as.logical(f$union_entra))   # corrida con --union-entra: todos los grises entran en el paso 6
BORDE <- if (is.null(f$borde_comun)) NA else f$borde_comun   # corrida con --borde-comun: bahias
AIT <- if (is.null(f$anillo_iter_m) || is.na(f$anillo_iter_m)) f$anillo_m else f$anillo_iter_m   # anillo de las rondas 2+
gris_fuera <- UE & rad$en_union %in% TRUE & !en_buf
VB <- if (is.null(f$vecinos_buffer)) NA else f$vecinos_buffer   # corrida con --vecinos-buffer: azules que tocan el buffer
if (!is.na(VB)) VEC_U <- FALSE
azul_entra <- rad$vecino %in% TRUE & (VEC_U | (!is.na(VB) & rad$share_limite > VB))
e6 <- en_buf | azul_entra | gris_fuera
en_final <- lengths(st_intersects(st_point_on_surface(st_geometry(rad)), final)) > 0
hu <- en_final & !(e6 | an | va)
if (any(!en_final & (e6 | an | va))) warning("hay radios de las reglas 6-7 fuera de la capa final")
# corrida hecha con el paso 35c --densos (v21): vecinos de los radios densos, agregados despues de los 31; se cuentan con
# los huecos (el paso 8) y se describen aparte
DD <- if (is.null(f$vecinos_densos_extra)) NA else f$vecinos_densos_extra
dd <- if (is.null(rad$bahia_extra)) rep(FALSE, nrow(rad)) else rad$bahia_extra %in% TRUE & en_final
etapa <- list(e6 = e6, e7a = e6 | an, e7b = e6 | an | va, e8 = e6 | an | va | hu)
disolver <- function(m) st_union(st_make_valid(st_geometry(rad[m, ])))
lim6 <- disolver(etapa$e6); lim7a <- disolver(etapa$e7a); lim7b <- disolver(etapa$e7b); lim8 <- disolver(etapa$e8)
chk <- abs(km2(lim8) - km2(final)) / km2(final)
if (chk > 0.001) warning(sprintf("el final rehecho difiere del guardado en %.2f%%", 100 * chk))

# zonas del anillo, ronda por ronda (ronda 1: union + buffer + anillo; ronda k: anillo alrededor de los
# urbanos de la ronda k-1), recortadas al limite provincial y a otros aglomerados como en 35
prov <- strsplit(as.character(f$provincias), ";")[[1]]
ext0 <- st_buffer(st_as_sfc(st_bbox(st_union(c(final, limite)))), 5000)
todos <- st_read(file.path(RPIPE, "outputs", "censos", "radios_censos.gpkg"), "radios_2022", quiet = TRUE,
                 wkt_filter = st_as_text(st_transform(st_buffer(ext0, 30000), 4326)))
todos <- st_make_valid(tr(todos))
todos$km2 <- as.numeric(st_area(todos)) / 1e6
todos$densidad <- ifelse(todos$km2 > 0, todos$personas / todos$km2, 0)
pts <- st_point_on_surface(st_geometry(todos))
otros <- st_union(st_make_valid(tr(st_geometry(ag[ag$slug != S, ]))))
antes <- ag$slug[ag$km2 < a$km2 & ag$slug %in% res$slug]
tomado <- NULL
for (s0 in antes) {
  g0 <- file.path(ORIG, s0, "limite.gpkg")
  if (file.exists(g0)) tomado <- c(tomado, list(capa(g0, "final")))
}
if (length(tomado)) {
  tomado <- st_union(do.call(c, tomado))
  otros <- st_union(c(otros, tomado))
}
corta <- function(z) {
  z <- st_make_valid(st_difference(st_union(z), otros))
  st_make_valid(st_intersection(z, st_union(st_make_valid(st_geometry(todos[todos$prov %in% prov, ])))))
}
zonas <- list(corta(st_buffer(union0, f$buffer_m + f$anillo_m)))
if (f$rondas_anillo > 1) for (k in 2:f$rondas_anillo)
  zonas[[k]] <- corta(st_buffer(st_union(st_geometry(rad[(an | rad$anillo_vecino %in% TRUE) & rad$ronda %in% (k - 1), ])), AIT))

# cierre de huecos sobre el resultado antes de rellenar
cerrado <- st_union(st_buffer(lim7b, CERRAR))
pol <- st_cast(cerrado, "POLYGON")
lleno <- st_union(st_sfc(lapply(pol, function(x) st_polygon(list(x[[1]]))), crs = st_crs(cerrado)))
lleno <- st_buffer(lleno, -CERRAR)

# ---- fondo: MapBiomas urbano (agregado a 90 m para dibujar), sedes BAHRA
lado <- read.csv(file.path(RPIPE, "outputs", "od_aglomerados", "resumen.csv"))
lado <- lado$lado_km[lado$slug == W]
fmb <- file.path(RPIPE, "outputs", "od_aglomerados", W, sprintf("mapbiomas_urbano_%d_%gkm.tif", ANIO, lado))
urb <- NULL
if (file.exists(fmb)) {
  u <- terra::rast(fmb)
  u <- terra::aggregate(u, 3, fun = "max", na.rm = TRUE)
  urb <- as.data.frame(u, xy = TRUE, na.rm = TRUE)[, 1:2]
  urb_km2 <- sum(!is.na(terra::values(terra::rast(fmb)))) * prod(terra::res(terra::rast(fmb))) / 1e6
  urb_eph_km2 <- { r0 <- terra::rast(fmb); m <- terra::rasterize(terra::vect(per), r0, field = 1)
                   sum(!is.na(terra::values(r0)) & !is.na(terra::values(m))) * prod(terra::res(r0)) / 1e6 }
}
sedes <- st_cast(st_zm(st_read(file.path(RPIPE, "raw", "localidades", "all_arg.gpkg"), quiet = TRUE)), "POINT", warn = FALSE)
sedes <- tr(sedes); sedes <- sedes[lengths(st_intersects(sedes, final)) > 0, ]
# los nombres de BAHRA traen U+FFFD en lugar de cada letra acentuada (roto en el archivo de origen): se arreglan los
# patrones frecuentes y los que siguen rotos se dibujan sin rotulo
nombres <- sedes$nam
arreglos <- c("ci\uFFFDn" = "ci\u00f3n", "R\uFFFDo" = "R\u00edo", "Mar\uFFFDa" = "Mar\u00eda", "Garc\uFFFDa" = "Garc\u00eda",
              "C\uFFFDrdoba" = "C\u00f3rdoba", "Jes\uFFFDs" = "Jes\u00fas", "Jos\uFFFD" = "Jos\u00e9", "Mart\uFFFDn" = "Mart\u00edn",
              "Ju\uFFFDrez" = "Ju\u00e1rez", "Am\uFFFDrica" = "Am\u00e9rica", "Guti\uFFFDrrez" = "Guti\u00e9rrez",
              "e\uFFFDo" = "e\u00f1o", "e\uFFFDa" = "e\u00f1a", "Pe\uFFFD" = "Pe\u00f1", "Cosqu\uFFFDn" = "Cosqu\u00edn",
              "Sald\uFFFDn" = "Sald\u00e1n", "Mass\uFFFD" = "Mass\u00e9", "S\uFFFDquiman" = "S\u00edquiman",
              "Piquill\uFFFDn" = "Piquill\u00edn", "\uFFFDngel" = "\u00c1ngel", "Gonz\uFFFDlez" = "Gonz\u00e1lez")
for (k in names(arreglos)) nombres <- gsub(k, arreglos[[k]], nombres)
sedes_xy <- data.frame(st_coordinates(sedes), nombre = ifelse(grepl("\uFFFD", nombres), "", nombres))
sin_rotulo <- sum(grepl("\uFFFD", nombres))

bb <- st_bbox(ext0)
base <- function(titulo, sub = NULL, mb = FALSE, alfa_mb = 0.85) {
  list(
    if (mb && !is.null(urb)) geom_tile(data = urb, aes(x = x, y = y), width = 90, height = 90, fill = "#7b1d3a", alpha = alfa_mb),
    labs(title = titulo, subtitle = sub, x = NULL, y = NULL),
    theme_void(base_size = 11),
    theme(plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "grey30", size = 9.5),
          plot.background = element_rect(fill = "white", colour = NA), legend.position = "bottom",
          panel.border = element_rect(fill = NA, colour = "grey80"))
  )
}
# la ventana va al final de cada mapa: un geom_sf posterior reemplaza el coord_sf anterior
vista <- function() coord_sf(xlim = bb[c(1, 3)], ylim = bb[c(2, 4)], crs = crs, datum = NA, expand = FALSE)
eph_capa <- function() geom_sf(data = per, fill = "grey88", colour = "grey35", linewidth = 0.3)
negro <- function(g) geom_sf(data = g, fill = NA, colour = "black", linewidth = 0.9)
guardar <- function(p, nombre, w = 8, h = 8.4) ggsave(file.path(OUT, nombre), p, width = w, height = h, dpi = 150)
leyenda_lineas <- function(...) {
  x <- c(...)
  scale_colour_manual(NULL, values = x, breaks = names(x))
}

# ---- 1 · perimetro EPH
p1 <- ggplot() + base("Paso 1 · Perimetro EPH", sprintf("%s km2. Fondo: MapBiomas %d urbano (vino).", fmt(km2(per), 1), ANIO), mb = TRUE, alfa_mb = 0.5) +
  geom_sf(data = per, fill = NA, colour = "black", linewidth = 0.9) + vista()
guardar(p1, "paso1_eph.png")

# ---- 2 y 3 · percolaciones: curva de cobertura + ciudad elegida
curva_y_mapa <- function(cv, dsel, ciudad, ciudad5, titulo, etiqueta, color) {
  k <- which(cv$cobertura_eph >= COBERTURA); dc <- if (length(k)) cv$d[min(k)] else NA
  g1 <- ggplot(cv, aes(d, 100 * cobertura_eph)) + geom_line(colour = "grey30") + geom_point(size = 0.7, colour = "grey30") +
    geom_hline(yintercept = 100 * COBERTURA, linetype = "22", colour = "#d7191c") +
    geom_vline(xintercept = dsel, colour = color, linewidth = 0.8) +
    scale_x_log10() + labs(x = "d (m, escala log)", y = sprintf("%% del perimetro EPH cubierto"), title = etiqueta,
                            subtitle = sprintf("primer d con %g%%: %s m; capa usada: d = %s m", 100 * COBERTURA, dc, dsel)) +
    theme_minimal(base_size = 10) + theme(plot.title = element_text(face = "bold"), plot.subtitle = element_text(size = 8.5))
  g2 <- ggplot() + base(titulo, sprintf("ciudad a d = %s m: %s km2; con %g km de suavizado: %s km2", dsel, fmt(km2(ciudad), 1),
                                        f$buffer_perc_m / 1000, fmt(km2(ciudad5), 1))) +
    eph_capa() + geom_sf(data = ciudad, fill = color, colour = NA, alpha = 0.75) +
    geom_sf(data = ciudad5, fill = NA, colour = color, linetype = "42", linewidth = 0.5) + negro(ciudad5) + vista()
  list(g = g1 + g2 + plot_layout(widths = c(1, 1.6)), dc = dc)
}
cvc <- read.csv(file.path(dirname(gpc), "curva.csv"))
r2 <- curva_y_mapa(cvc, f$d_calles, cc, cc5, "Paso 2 · Ciudad de calles", "Percolacion de intersecciones", "#2c7fb8")
guardar(r2$g, "paso2_calles.png", w = 12, h = 6.6)
unlink(file.path(OUT, "paso3_pixeles.png"))
if (CON_PIX) {
  cvp <- read.csv(file.path(dirname(gpp), "curva.csv"))
  r3 <- curva_y_mapa(cvp, f$d_pixeles, cp, cp5, sprintf("Paso 3 · Ciudad de pixeles (MapBiomas %d)", ANIO),
                     "Percolacion de pixeles urbanos", "#7b1d3a")
  guardar(r3$g, "paso3_pixeles.png", w = 12, h = 6.6)
  cob_p <- cvp$cobertura_eph[cvp$d == f$d_pixeles]
}
cob_c <- cvc$cobertura_eph[cvc$d == f$d_calles]

# ---- 4 · union
LAB_C <- sprintf("calles + %g km", f$buffer_perc_m / 1000); LAB_P <- sprintf("pixeles + %g km", f$buffer_perc_m / 1000)
p4 <- ggplot() + base("Paso 4 · Union", if (CON_PIX) sprintf("EPH U calles (%g km) U pixeles (%g km), recortada: %s km2",
                                                              f$buffer_perc_m / 1000, f$buffer_perc_m / 1000, fmt(km2(union_sb), 1)) else
                       sprintf("EPH U calles (%g km), recortada: %s km2", f$buffer_perc_m / 1000, fmt(km2(union_sb), 1))) +
  geom_sf(data = union_sb, fill = "#fde0dd", colour = NA) + eph_capa() +
  geom_sf(data = cc5, aes(colour = LAB_C), fill = NA, linewidth = 0.45, linetype = "42") +
  { if (CON_PIX) geom_sf(data = cp5, aes(colour = LAB_P), fill = NA, linewidth = 0.45, linetype = "42") } +
  geom_sf(data = union_sb, aes(colour = "union (linea roja)"), fill = NA, linewidth = 0.6) + negro(union_sb) +
  scale_colour_manual(NULL, values = setNames(c("#2c7fb8", "#7b1d3a", "#d7191c"), c(LAB_C, LAB_P, "union (linea roja)")),
                      breaks = c(LAB_C, if (CON_PIX) LAB_P, "union (linea roja)")) + vista()
guardar(p4, "paso4_union.png")

# ---- 5 · buffer
p5 <- ggplot() + base("Paso 5 · Buffer", sprintf("union + %g km, recortada por provincia y otros aglomerados: %s km2", f$buffer_m / 1000,
                                                fmt(km2(limite), 1))) +
  geom_sf(data = limite, fill = "#fff5eb", colour = NA) + eph_capa() +
  geom_sf(data = union_sb, aes(colour = "union"), fill = NA, linewidth = 0.55) +
  geom_sf(data = limite, aes(colour = "buffer (roja punteada)"), fill = NA, linewidth = 0.6, linetype = "22") + negro(limite) +
  leyenda_lineas("union" = "#d7191c", "buffer (roja punteada)" = "#d7191c") + vista()
guardar(p5, "paso5_buffer.png")

# ---- 6 · radios con al menos 90% en el buffer
# con --vecinos-union un azul entra por el paso 6 aunque su etiqueta sea anillo (la marca vecino manda)
vflag <- if (VEC_U || !is.na(VB)) rad$vecino %in% TRUE else rad$conjunto %in% "vecino"
LAB_VE <- if (VEC_U) "vecino fuera del buffer: entra igual" else sprintf("vecino con mas de %g%% en el buffer: entra", 100 * VB)
cat6 <- ifelse(rad$conjunto %in% "union", "en la union (gris)",
        ifelse(vflag & en_buf, "vecino de la union, en el buffer (azul)",
        ifelse(rad$conjunto %in% "buffer", "solo buffer (verde)",
        ifelse(vflag & azul_entra, LAB_VE, ifelse(vflag, "vecino fuera del buffer: no entra", NA)))))
r6 <- rad[!is.na(cat6), ]; r6$cat <- cat6[!is.na(cat6)]
col6 <- c("en la union (gris)" = "grey70", "vecino de la union, en el buffer (azul)" = "#a9cce3",
          "solo buffer (verde)" = "#a1d99b")
col6 <- c(col6, setNames("#3182bd", LAB_VE), "vecino fuera del buffer: no entra" = "#f2f7fb")
col6 <- col6[names(col6) %in% r6$cat]
p6 <- ggplot() + base(if (VEC_U) "Paso 6 · Radios con al menos 90% en el buffer y vecinos de la union" else
                        if (!is.na(VB) || UE) "Paso 6 · Radios en el buffer, la union entera y los vecinos que tocan el buffer" else
                          "Paso 6 · Radios censales con al menos 90% en el buffer",
                      sprintf("%s radios, %s personas, %s km2", fmt(sum(etapa$e6)), fmt(sum(rad$personas[etapa$e6])), fmt(km2(lim6), 1))) +
  geom_sf(data = r6, aes(fill = cat), colour = "white", linewidth = 0.03) +
  geom_sf(data = r6[r6$cat == "vecino fuera del buffer: no entra", ], fill = NA, colour = "#3182bd", linewidth = 0.25) +
  scale_fill_manual(NULL, values = col6, breaks = names(col6)) +
  geom_sf(data = union_sb, fill = NA, colour = "#d7191c", linewidth = 0.45) +
  geom_sf(data = limite, fill = NA, colour = "#d7191c", linewidth = 0.5, linetype = "22") + negro(lim6) +
  guides(fill = guide_legend(nrow = 2)) + vista()
guardar(p6, "paso6_radios_buffer.png")

# ---- 7 · anillos urbanos iterativos y vecinos de los anillos
densos <- todos[todos$densidad > f$densidad_umbral & !(todos$cod %in% rad$cod[etapa$e8]), ]
r7 <- rad[an | va, ]
r7$cat <- ifelse(r7$vecino_anillo %in% TRUE, "vecino del anillo (violeta)", paste("ronda", r7$ronda))
rondas_n <- sort(unique(rad$ronda[an]))
col7 <- c(setNames(colorRampPalette(c("#fdae61", "#a63603"))(length(rondas_n)), paste0("ronda ", rondas_n)[seq_along(rondas_n)]),
          "vecino del anillo (violeta)" = "#c2a5cf")
zon <- do.call(rbind, lapply(seq_along(zonas), function(k) st_sf(ronda = k, geometry = st_union(zonas[[k]]))))
p7 <- ggplot() + base(if (AIT != f$anillo_m) sprintf("Paso 7 · Anillo urbano de %g km, despues %g km alrededor de cada radio agregado",
                                                    f$anillo_m / 1000, AIT / 1000) else
                        sprintf("Paso 7 · Anillos urbanos de %g km, iterativos", f$anillo_m / 1000),
                      sprintf("%d rondas: +%s radios urbanos, +%s vecinos de cualquier densidad. Gris claro: radios > %g hab/km2 que no entran",
                              f$rondas_anillo, fmt(sum(an)), fmt(sum(va)), f$densidad_umbral)) +
  geom_sf(data = densos, fill = "grey85", colour = NA) +
  geom_sf(data = rad[etapa$e6, ], fill = "grey96", colour = NA) +
  geom_sf(data = r7, aes(fill = cat), colour = "white", linewidth = 0.05) +
  geom_sf(data = r7[r7$cat != "vecino del anillo (violeta)", ], aes(fill = cat, colour = cat), linewidth = 0.6, show.legend = FALSE) +
  scale_fill_manual(NULL, values = col7, breaks = names(col7)) + scale_colour_manual(NULL, values = col7, guide = "none") +
  geom_sf(data = zon, fill = NA, colour = "#e66101", linetype = "13", linewidth = 0.5) +
  geom_sf(data = lim6, fill = NA, colour = "grey40", linewidth = 0.35) + negro(lim7b) +
  guides(fill = guide_legend(nrow = 1)) + vista()
guardar(p7, "paso7_anillos.png")

# ---- 8 · huecos: un panel por grupo de radios rellenados
hu_g <- st_geometry(rad[hu, ])
grupos <- if (length(hu_g)) igraph::components(igraph::graph_from_adjacency_matrix(
  st_is_within_distance(hu_g, hu_g, 2000, sparse = FALSE)))$membership else integer(0)
paneles <- lapply(sort(unique(grupos)), function(k) {
  g <- hu_g[grupos == k]
  z <- st_bbox(st_buffer(st_union(g), 2500))
  ggplot() +
    geom_sf(data = rad[etapa$e7b, ], fill = "grey90", colour = "white", linewidth = 0.1) +
    geom_sf(data = rad[hu, ], fill = "#8c8c8c", colour = "white", linewidth = 0.1) +
    geom_sf(data = cerrado, fill = NA, colour = "#3182bd", linewidth = 0.35, linetype = "42") +
    geom_sf(data = lim7b, fill = NA, colour = "grey40", linewidth = 0.4) + negro(lim8) +
    coord_sf(xlim = z[c(1, 3)], ylim = z[c(2, 4)], crs = crs, datum = NA, expand = FALSE) +
    labs(title = sprintf("hueco %d: %d radio(s), %s personas", k, length(g), fmt(sum(rad$personas[hu][grupos == k])))) +
    theme_void(base_size = 10) + theme(panel.border = element_rect(fill = NA, colour = "grey70"))
})
if (length(paneles)) {
  cen <- do.call(rbind, lapply(sort(unique(grupos)), function(k) data.frame(k = k, st_coordinates(st_centroid(st_union(hu_g[grupos == k]))))))
  ubic <- ggplot() + geom_sf(data = lim8, fill = "grey90", colour = "black", linewidth = 0.4) +
    geom_point(data = cen, aes(X, Y), shape = 21, size = 6, colour = "#d7191c", stroke = 0.9) +
    geom_text(data = cen, aes(X, Y, label = k), size = 3, fontface = "bold") + vista() + labs(title = "ubicacion") +
    theme_void(base_size = 10) + theme(panel.border = element_rect(fill = NA, colour = "grey70"))
  paneles <- c(list(ubic), paneles)
  p8 <- wrap_plots(paneles) + plot_annotation(
    title = "Paso 8 · Relleno de huecos",
    subtitle = sprintf(paste("Gris oscuro: radios encerrados por el resultado, que entran. Azul punteado: el resultado agrandado %g m\n",
                             "(cierre), para que cuente el hueco entre dos pedazos que se tocan en una esquina. Primer panel: donde estan."), CERRAR),
    theme = theme(plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "grey30", size = 9.5)))
  guardar(p8, "paso8_huecos.png", w = 12, h = 4.6 * ceiling(length(paneles) / 3))
}

# ---- 9 · resultado
col9 <- c(union = "grey70", vecino = "#a9cce3", buffer = "#a1d99b", anillo = "#fdae61", anillo_vecino = "#fee08b",
          vecino_anillo = "#c2a5cf", hueco = "#8c8c8c")
r9 <- rad[etapa$e8, ]
r9$conjunto[hu[etapa$e8]] <- "hueco"   # para el mapa y la tabla: los rellenados como hueco
p9 <- ggplot() + base("Paso 9 · Limite final",
                      sprintf("%s radios censales 2022, %s personas, %s km2", fmt(f$radios_final), fmt(f$personas_final), fmt(f$km2_final, 1))) +
  geom_sf(data = r9, aes(fill = conjunto), colour = "white", linewidth = 0.03) +
  scale_fill_manual(NULL, values = col9, breaks = names(col9)) +
  geom_sf(data = union_sb, fill = NA, colour = "#d7191c", linewidth = 0.4) +
  geom_sf(data = limite, fill = NA, colour = "#d7191c", linewidth = 0.45, linetype = "22") + negro(final) +
  geom_point(data = sedes_xy, aes(X, Y), size = 0.7) +
  ggrepel::geom_text_repel(data = sedes_xy, aes(X, Y, label = nombre), size = 2.2, max.overlaps = 25, segment.size = 0.15,
                           min.segment.length = 0.2, colour = "grey15") +
  guides(fill = guide_legend(nrow = 1)) + vista()
guardar(p9, "paso9_final.png", h = 8.8)

# ---- evolucion del limite
evo <- list("1 · EPH" = per, "4 · union" = union_sb, "5 · buffer" = limite, "6 · radios >= 90%" = lim6,
            "7 · + anillos" = lim7b, "9 · final" = final)
pe <- wrap_plots(lapply(names(evo), function(n) ggplot() + geom_sf(data = per, fill = "grey88", colour = NA) +
  geom_sf(data = evo[[n]], fill = "#fde0dd", colour = "black", linewidth = 0.5) +
  coord_sf(xlim = bb[c(1, 3)], ylim = bb[c(2, 4)], crs = crs, datum = NA, expand = FALSE) +
  labs(title = n, subtitle = sprintf("%s km2", fmt(km2(evo[[n]]), 1))) + theme_void(base_size = 10) +
  theme(plot.title = element_text(face = "bold"), panel.border = element_rect(fill = NA, colour = "grey80"))), nrow = 2)
guardar(pe, "evolucion.png", w = 12, h = 8.4)

# ---- personas por etapa (radios con punto interior dentro, para las etapas que son poligonos)
pers_en <- function(g) sum(todos$personas[lengths(st_intersects(pts, g)) > 0])
tab <- data.frame(
  paso = c("1 · perimetro EPH", "4 · union", "5 · buffer (poligono)", "6 · radios >= 90% en el buffer", "7a · + anillos urbanos",
           "7b · + vecinos de los anillos", "8 · + huecos = final"),
  radios = c(NA, NA, NA, sum(etapa$e6), sum(etapa$e7a), sum(etapa$e7b), sum(etapa$e8)),
  personas = c(pers_en(per), pers_en(union_sb), pers_en(limite), sum(rad$personas[etapa$e6]), sum(rad$personas[etapa$e7a]),
               sum(rad$personas[etapa$e7b]), sum(rad$personas[etapa$e8])),
  km2 = c(km2(per), km2(union_sb), km2(limite), km2(lim6), km2(lim7a), km2(lim7b), km2(lim8)))

# ---- METODO.md
n <- f$nombre
nr <- function(m) fmt(sum(m)); np <- function(m) fmt(sum(rad$personas[m]))
vec_fuera <- if (VEC_U) vflag & !en_buf else vflag & !en_buf & !azul_entra   # con --vecinos-union: los que entran; si no, los que quedan afuera
azul_vb <- !VEC_U & azul_entra & !en_buf
por_ronda <- vapply(rondas_n, function(k) sum(an & rad$ronda %in% k), numeric(1))
md <- c(
  sprintf("# Metodo del limite final, paso a paso: %s", n), "",
  sprintf(paste("Corrida `%s` (paso 35). Cada paso tiene su mapa, todos con la misma ventana; la linea negra gruesa es el",
                "limite que resulta de ese paso. Los numeros salen de los archivos de la corrida (`resumen.csv`,",
                "`%s/limite.gpkg`) y del censo 2022 (radios de INDEC, paso 09); ninguno esta escrito a mano. Exploratorio:",
                "no son cifras del proyecto."), ORIGEN, S), "",
  "Comando de la corrida:", "",
  "```",
  sprintf(paste("Rscript Rpipe/scripts/35_limite_final.R --buffer %d --capas --parte-buffer %g --buffer-perc %d --anillo %d",
                "--densidad %g --corte-provincia --mas-cercano --secuencial --cobertura %g --vecinos-anillo --rellenar-huecos",
                "--cerrar-huecos%s%s%s%s%s%s%s --salida %s"), f$buffer_m, PARTE_BUFFER, f$buffer_perc_m, f$anillo_m, f$densidad_umbral, COBERTURA,
          if (CON_PIX) "" else " --sin-pixeles", if (VEC_U) " --vecinos-union" else "", if (UE) " --union-entra" else "", if (!is.na(VB)) sprintf(" --vecinos-buffer %g", VB) else "",
          if (AIT != f$anillo_m) sprintf(" --anillo-iter %d", AIT) else "",
          if (isTRUE(f$borde_comun > 0)) sprintf(" --borde-comun %g", f$borde_comun) else "",
          if (isTRUE(as.logical(f$cercano_solo_eph))) " --cercano-solo-eph" else "", ORIGEN),
  "```", "",
  "![Evolucion del limite](metodo/evolucion.png)", "",
  "| paso | radios | personas | km2 |", "|---|---:|---:|---:|",
  sprintf("| %s | %s | %s | %s |", tab$paso, ifelse(is.na(tab$radios), "-", fmt(tab$radios)), fmt(tab$personas), fmt(tab$km2, 1)), "",
  paste("En los pasos 1, 4 y 5 el limite es un poligono y las personas son las de los radios cuyo punto interior cae adentro;",
        "desde el paso 6 el limite es la disolucion de radios censales completos."), "",

  "## 1 · Perimetro EPH",
  "",
  sprintf(paste("**Que es.** El perimetro de analisis del aglomerado EPH (aglomerado EPH mas la ciudad continua 2022, paso 07).",
                "Es el punto de partida y entra entero al resultado. **Resultado:** %s km2; %s personas en radios con punto",
                "interior adentro.%s"), fmt(km2(per), 1), fmt(tab$personas[1]),
          if (!is.null(urb)) sprintf(paste(" De fondo, el suelo urbano de MapBiomas %d (clase 24) en el cuadrado de %g km:",
                                           "%s km2, de los cuales %s km2 caen dentro del perimetro."), ANIO, lado, fmt(urb_km2, 1),
                                     fmt(urb_eph_km2, 1)) else ""), "",
  "![Paso 1](metodo/paso1_eph.png)", "",

  "## 2 · Ciudad de calles (percolacion de intersecciones)",
  "",
  sprintf(paste("**Como.** Intersecciones de la red de calles de Overture (nodos de grado 3 o mas). Dos intersecciones quedan",
                "en el mismo grupo si estan a menos de *d* metros, y se encadena (percolacion, Arcaute et al. 2015). Se prueba",
                "*d* de 20 a 2000 m; la ciudad a cada *d* es el grupo con mas intersecciones dentro del perimetro EPH. **Que",
                "d.** El primero que cubre el **%g%%** del perimetro EPH es %s m; se usa la menor capa guardada con *d* igual",
                "o mayor: **d = %s m** (cubre el %s%%). **Suavizado.** La ciudad se agranda %g km para que la union no tenga",
                "dientes. **Resultado:** ciudad %s km2; con el suavizado, %s km2."),
          100 * COBERTURA, r2$dc, f$d_calles, fmt(100 * cob_c, 1), f$buffer_perc_m / 1000, fmt(km2(cc), 1), fmt(km2(cc5), 1)), "",
  "![Paso 2](metodo/paso2_calles.png)", "",

  if (!CON_PIX) c("## 3 · Sin ciudad de pixeles", "",
                 paste("Esta corrida no usa la percolacion de pixeles de MapBiomas (`--sin-pixeles`): la union del paso 4 es",
                       "perimetro EPH U ciudad de calles. MapBiomas queda solo de fondo en los mapas."), "") else c(
  sprintf("## 3 · Ciudad de pixeles (MapBiomas %d)", ANIO),
  "",
  sprintf(paste("**Como.** Los pixeles urbanos de MapBiomas %d (30 m) se agrupan igual: dos pixeles quedan juntos si estan a",
                "menos de *d* metros (City Clustering Algorithm, Rozenfeld et al.). La ciudad a cada *d* es la mancha que tiene",
                "mas suelo urbano dentro del perimetro EPH, y la cobertura es la parte del suelo urbano del perimetro que queda",
                "en esa mancha. **Que d.** El primero con %g%% es %s m; capa usada **d = %s m** (cubre el %s%%). **Suavizado:**",
                "%g km. **Resultado:** ciudad %s km2; con el suavizado, %s km2."),
          ANIO, 100 * COBERTURA, r3$dc, f$d_pixeles, fmt(100 * cob_p, 1), f$buffer_perc_m / 1000, fmt(km2(cp), 1), fmt(km2(cp5), 1)), "",
  "![Paso 3](metodo/paso3_pixeles.png)", ""),

  "## 4 · Union y cortes duros",
  "",
  sprintf(paste("**Como.** Perimetro EPH U ciudad de calles suavizada%s (linea roja continua).",
                "Despues, tres cortes que valen para todo lo que sigue: (1) solo las provincias del perimetro EPH (las que tienen",
                "al menos 1%% de sus personas; aca, codigo INDEC %s), con los limites que salen de disolver los radios del censo; (2) cada",
                "radio va al aglomerado cuyo perimetro EPH esta mas cerca de su punto interior; (3) los aglomerados se procesan",
                "del perimetro mas chico al mas grande y cada uno descuenta lo que ya tomaron los anteriores. **Resultado:**",
                "union %s km2 antes de los cortes, %s km2 despues. En %s: radios excluidos por provincia %s, por estar mas",
                "cerca de otro perimetro %s, tomados antes por otro aglomerado %s."),
          if (CON_PIX) " U ciudad de pixeles suavizada" else "", paste(prov, collapse = ", "), fmt(km2(union0), 1), fmt(km2(union_sb), 1), n, fmt(f$radios_excluidos_provincia),
          fmt(f$radios_excluidos_mas_cercano), fmt(f$radios_tomados_antes)), "",
  "![Paso 4](metodo/paso4_union.png)", "",

  sprintf("## 5 · Buffer de %g km", f$buffer_m / 1000),
  "",
  sprintf(paste("**Como.** La union se agranda %g km (linea roja punteada) y se le aplican los mismos cortes. Es una zona de",
                "busqueda, no el limite: el limite se arma con radios censales en el paso 6. **Resultado:** %s km2 antes de",
                "los cortes, %s km2 despues."), f$buffer_m / 1000, fmt(km2(buf0), 1), fmt(km2(limite), 1)), "",
  "![Paso 5](metodo/paso5_buffer.png)", "",

  if (VEC_U) "## 6 · Radios con al menos 90% en el buffer y vecinos de primer grado de la union" else
  "## 6 · Radios censales con al menos 90% en el buffer",
  "",
  if (VEC_U) sprintf(paste("**Como.** Entran los radios 2022 con al menos **%g%% de su area** dentro del buffer (el area se mide",
                "en una grilla de 20 m) y, ademas, **todos los vecinos de primer grado de la union** (`--vecinos-union`), esten o",
                "no en el buffer. Gris, radios en la union (al menos %g%% de su area o algun pixel urbano adentro); azul claro,",
                "vecinos dentro del buffer; azul fuerte, vecinos que no estan %g%% en el buffer y entran igual; verde, el resto.",
                "**Resultado:** %s radios, %s personas, %s km2: %s grises, %s azules (%s de ellos fuera del buffer, %s personas)",
                "y %s verdes."),
          100 * PARTE_BUFFER, 100 * PARTE, 100 * PARTE_BUFFER, nr(etapa$e6), np(etapa$e6), fmt(km2(lim6), 1),
          nr(rad$conjunto %in% "union" & etapa$e6), nr(vflag & etapa$e6), nr(vec_fuera), np(vec_fuera),
          nr(rad$conjunto %in% "buffer" & etapa$e6)) else
  sprintf(paste("**Como.** Entran los radios 2022 con al menos **%g%% de su area** dentro del buffer (el area se mide en una",
                "grilla de 20 m). Los colores solo describen la relacion con la union: gris, radios en la union (al menos %g%%",
                "de su area o algun pixel urbano adentro); azul, sus vecinos de primer grado; verde, el resto. Un vecino azul",
                "que no %s no entra (contorno azul). **Resultado:** %s radios, %s personas, %s km2:",
                "%s grises, %s azules y %s verdes. Quedan afuera %s vecinos (%s personas)."),
          100 * PARTE_BUFFER, 100 * PARTE,
          if (is.na(VB)) sprintf("esta %g%% en el buffer", 100 * PARTE_BUFFER) else if (VB == 0) "toca el buffer (ninguna parte adentro)" else
            sprintf("tiene mas de %g%% en el buffer", 100 * VB),
          nr(etapa$e6), np(etapa$e6), fmt(km2(lim6), 1),
          nr(rad$conjunto %in% "union" & en_buf), nr(rad$conjunto %in% "vecino" & en_buf), nr(rad$conjunto %in% "buffer"),
          nr(vec_fuera), np(vec_fuera)), "",
  if (!is.na(VB)) c(sprintf(paste("**Azules que tocan el buffer (`--vecinos-buffer %g`).** Un vecino de primer grado de la union",
                                  "entra si tiene mas del %g%% de su area en el buffer (linea roja punteada): %s radios, %s personas, %s km2",
                                  "ademas de los que ya estaban %g%% adentro (azul fuerte)."), VB, 100 * VB, nr(azul_vb), np(azul_vb),
                            fmt(sum(rad$km2[azul_vb]), 1), 100 * PARTE_BUFFER), "") else NULL,
  if (UE) c(sprintf(paste("**Grises fuera del buffer (`--union-entra`).** Todo radio de la union (gris) entra, aunque no este %g%%",
                          "en el buffer: %s radios, %s personas."), 100 * PARTE_BUFFER, nr(gris_fuera), np(gris_fuera)), "") else NULL,
  "![Paso 6](metodo/paso6_radios_buffer.png)", "",

  "## 7 · Anillos urbanos iterativos y sus vecinos",
  "",
  sprintf(paste("**Como.** Lo que el buffer no alcanza pero sigue siendo ciudad. Ronda 1: en los %g km siguientes al buffer",
                "(union + %g km), entran los radios con al menos %g%% de su area en esa zona y mas de **%g hab/km2**, y sus",
                "vecinos de primer grado tambien de mas de %g hab/km2. Rondas siguientes: alrededor de cada radio urbano recien",
                "agregado se abre otro anillo de %g km, con la misma regla, hasta que no aparece ninguno nuevo; siempre con los",
                "cortes del paso 4 (lineas naranjas punteadas: la zona de cada ronda). Al final, los vecinos de primer grado de",
                "los radios agregados entran sin mirar su densidad, una sola vez (violeta). **Resultado:** %d rondas, %s radios",
                "urbanos (%s personas; por ronda: %s) y %s vecinos (%s personas). El limite pasa a %s radios, %s personas,",
                "%s km2. En gris claro, los radios de mas de %g hab/km2 de la ventana que no entran: estan fuera del alcance de",
                "los anillos o en otro aglomerado."),
          f$anillo_m / 1000, (f$buffer_m + f$anillo_m) / 1000, 100 * PARTE, f$densidad_umbral, f$densidad_umbral, AIT / 1000,
          f$rondas_anillo, nr(an), np(an), paste(sprintf("%d: %s", rondas_n, fmt(por_ronda)), collapse = "; "), nr(va), np(va),
          nr(etapa$e7b), np(etapa$e7b), fmt(km2(lim7b), 1), f$densidad_umbral), "",
  "![Paso 7](metodo/paso7_anillos.png)", "",

  "## 8 · Relleno de huecos",
  "",
  sprintf(paste("**Como.** Puede quedar un radio rodeado por el resultado sin cumplir ninguna regla (un radio rural grande",
                "entre dos barrios, o uno que el 90%% del buffer dejo afuera). Se cierran los pedazos %g m (se agrandan y",
                "despues se achican) para que el hueco entre dos pedazos que se tocan en una esquina tambien cuente, se toman",
                "solo los anillos exteriores (sin agujeros) y entran los radios con al menos %g%% de su area en ese poligono",
                "lleno. Las islas (pedazos separados) quedan como estan.%s **Resultado:** %s radios (%s personas) en %d hueco(s)."),
          CERRAR, 100 * PARTE_BUFFER,
          if (is.na(BORDE)) "" else sprintf(paste(" **Bahias** (`--borde-comun %g`): un radio casi encerrado pero abierto al exterior",
                                                 "por una franja tambien entra si al menos el %g%% de su borde toca el resultado; se repite hasta",
                                                 "que no entra ninguno. Se cuentan junto con los huecos."), BORDE, 100 * BORDE),
          nr(hu), np(hu), length(unique(grupos))), "",
  if (!is.na(DD)) c(sprintf(paste("**Vecinos de los radios densos (paso 35c, `%s`).** Despues de terminar los 31 aglomerados, todo radio",
                                  "del resultado con mas de %g hab/km2 suma a sus vecinos de primer grado, una sola vez y sin el corte del",
                                  "aglomerado mas cercano (no entra nada que ya este en otro aglomerado, de otra provincia o con la mitad",
                                  "de su area en otro perimetro EPH). En este aglomerado: %s radios (%s personas), contados arriba con los",
                                  "huecos."), ORIGEN, DD, nr(dd), np(dd)), "") else NULL,
  if (length(paneles)) c("![Paso 8](metodo/paso8_huecos.png)", "") else NULL,

  "## 9 · Limite final",
  "",
  sprintf(paste("**Resultado.** La disolucion de todos los radios que entraron: **%s radios, %s personas, %s km2** (capa",
                "`final` de `%s/limite.gpkg` y capa `%s` de `limites_finales.gpkg`). Por conjunto: %s. Los nombres son las",
                "sedes de gobierno local (BAHRA) que caen dentro (%s; %s sin rotulo porque su nombre llega roto en el archivo de origen)."),
          fmt(f$radios_final), fmt(f$personas_final), fmt(f$km2_final, 1), S, S,
          paste(sprintf("%s %s", names(table(r9$conjunto)), fmt(as.numeric(table(r9$conjunto)))), collapse = ", "),
          fmt(nrow(sedes_xy)), fmt(sin_rotulo)), "",
  "![Paso 9](metodo/paso9_final.png)", "",
  sprintf(paste("**Nota sobre el area.** El final (%s km2) es mas grande que el buffer (%s km2): %s km2 del final quedan fuera",
                "del buffer, porque los radios entran enteros y los de los anillos y sus vecinos estan, por definicion, mas alla.",
                "Los %s vecinos de los anillos (violeta) suman solo %s personas pero %s km2: son radios rurales grandes."),
          fmt(f$km2_final, 1), fmt(km2(limite), 1), fmt(km2(st_difference(final, limite)), 1), nr(va), np(va),
          fmt(km2(lim7b) - km2(lim7a), 1)), "")
writeLines(enc2utf8(md), file.path(ORIG, S, "METODO.md"), useBytes = TRUE)

# --sitio: la misma pagina en el sitio (docs/, coleccion extension, repo Arg_crecimiento), con los mapas en WebP
if ("--sitio" %in% args) {
  # Seccion propia del sitio (coleccion `limite`, titulo "Limite final: metodo paso a paso" en el menu, como "Extension
  # del aglomerado"): una pagina "Metodo" general y una pagina paso a paso por aglomerado. Las URLs se mantienen en
  # /extension/limite_final_metodo*/ (ya compartidas).
  DOCS <- file.path(RPIPE, "docs")
  DCOL <- file.path(DOCS, "_limite"); dir.create(DCOL, showWarnings = FALSE)
  dimg <- file.path(DOCS, "assets", "extension", "metodo_limite", S)
  unlink(dimg, recursive = TRUE)   # sin mapas viejos de otra corrida (p. ej. paso3_pixeles)
  dir.create(dimg, recursive = TRUE, showWarnings = FALSE)
  for (fp in list.files(OUT, "png$", full.names = TRUE)) {
    im <- magick::image_read(fp)
    if (magick::image_info(im)$width > 1600) im <- magick::image_resize(im, "1600x")
    magick::image_write(im, file.path(dimg, sub("png$", "webp", basename(fp))), format = "webp", quality = 85)
  }
  pag <- gsub("\\]\\(metodo/([^)]+)\\.png\\)", sprintf("]({{ site.baseurl }}/assets/extension/metodo_limite/%s/\\1.webp)", S), md)
  pag <- c("---", sprintf('title: "%s"', n), 'parent: "Aglomerados"', sprintf("permalink: /extension/limite_final_metodo_%s/", S), "---", "", pag)
  writeLines(enc2utf8(pag), file.path(DCOL, sprintf("limite_final_metodo_%s.md", S)), useBytes = TRUE)
  cat("pagina del sitio: docs/_limite/", sprintf("limite_final_metodo_%s.md", S), "\n", sep = "")

  # pagina "Metodo": el metodo general y la lista de aglomerados con pagina (se reescribe en cada corrida)
  hijas <- list.files(DCOL, "^limite_final_metodo_.+\\.md$")
  slugs <- sub("^limite_final_metodo_(.+)\\.md$", "\\1", hijas)
  rr <- res[match(slugs, res$slug), ]
  rr <- rr[order(rr$nombre), ]
  con_pix <- !all(is.na(res$d_pixeles))
  km <- function(m) m / 1000
  metodo <- c(
    "---", 'title: "Metodo"', "nav_order: 1", "permalink: /extension/limite_final_metodo/", "---", "",
    "# Limite final: metodo", "",
    sprintf(paste("Corrida `%s` (paso 35 del pipeline). Exploratorio: ningun numero es cifra del proyecto. Cada aglomerado tiene",
                  "su pagina paso a paso, con un mapa por geoproceso."), ORIGEN), "",
    "1. TOC", "{:toc}", "",
    "## Para que sirve", "",
    paste("El perimetro EPH cumple su funcion (la muestra de la encuesta). Lo que se busca aca es otra cosa: un **area de analisis",
          "que siga valiendo a medida que la ciudad crece**. Un limite cortado por densidad o por contiguidad contiene la ciudad",
          "de hoy y deja afuera, por construccion, la periferia de baja densidad donde ocurre el crecimiento. El limite final es",
          "una envolvente fija, armada con radios censales 2022 completos, que contiene la ciudad actual y su expansion",
          "plausible, y que se puede cruzar directamente con datos del censo y administrativos."), "",
    paste("Es funcional en el sentido de la red: la percolacion de calles sigue la continuidad de la red desde el nucleo y a",
          "traves de sus centros menores, y los anillos iterativos suman los pueblos densos vecinos."), "",
    "## Los pasos", "",
    "1. **Perimetro EPH.** El perimetro de analisis del aglomerado (aglomerado EPH mas la ciudad continua 2022). Entra entero.",
    sprintf(paste("2. **Ciudad de calles.** Percolacion de las intersecciones de calles de Overture (Arcaute et al. 2015): dos",
                  "intersecciones quedan en el mismo grupo si estan a menos de *d* metros. Se usa el menor *d* (de las capas",
                  "guardadas) que cubre el %g%% del perimetro EPH, y la ciudad se agranda %g km para suavizarla."),
            100 * COBERTURA, km(f$buffer_perc_m)),
    if (con_pix) sprintf(paste("3. **Ciudad de pixeles.** La misma percolacion sobre el suelo urbano de MapBiomas %d (City",
                               "Clustering Algorithm, Rozenfeld et al.), con el mismo criterio de *d* y el mismo suavizado."), ANIO) else
      "3. **Sin ciudad de pixeles** en esta corrida: la union es solo perimetro EPH y ciudad de calles.",
    paste("4. **Union y cortes duros.** Perimetro EPH U ciudades de percolacion. Tres cortes valen para todo lo que sigue:",
          "solo las provincias del perimetro EPH; cada radio va al aglomerado de perimetro EPH mas cercano; los aglomerados se",
          "procesan del mas chico al mas grande y cada uno descuenta lo que tomaron los anteriores. Ningun radio queda en dos."),
    sprintf("5. **Buffer de %g km** alrededor de la union, con los mismos cortes. Es la zona de busqueda.", km(f$buffer_m)),
    if (!is.na(VB) || UE) sprintf(paste("6. **Radios censales completos.** Entran los radios con al menos %g%% de su area en el",
                                        "buffer%s%s. Gris: radios con al menos %g%% de su area, o con suelo urbano, dentro de la",
                                        "union; azul: sus vecinos de primer grado."), 100 * PARTE_BUFFER,
                                  if (UE) "; **todos los grises**, esten o no en el buffer" else "",
                                  if (!is.na(VB)) (if (VB == 0) "; y **los azules que tienen alguna parte en el buffer**" else
                                                     sprintf("; y los azules con mas de %g%% en el buffer", 100 * VB)) else "",
                                  100 * PARTE) else
    if (VEC_U) sprintf(paste("6. **Radios censales con al menos %g%% de su area en el buffer, mas los vecinos de primer grado",
                             "de la union** (los radios que tocan a los de la union entran aunque no esten en el buffer). El",
                             "limite se arma con radios completos."), 100 * PARTE_BUFFER) else
    sprintf("6. **Radios censales con al menos %g%% de su area en el buffer%s.** El limite se arma con radios completos.",
            100 * PARTE_BUFFER, if (UE) ", mas todos los radios de la union (grises), esten o no en el buffer" else ""),
    sprintf(paste("7. **Anillos urbanos iterativos.** En los %g km siguientes al buffer entran los radios de mas de %g hab/km2 y sus",
                  "vecinos tambien densos; alrededor de cada radio agregado se abre otro anillo de %g km, hasta que no",
                  "aparecen nuevos. Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad,",
                  "una sola vez."), km(f$anillo_m), f$densidad_umbral, km(AIT)),
    sprintf(paste("8. **Relleno de huecos.** Los radios encerrados por el resultado entran (con un cierre de %g m, para que",
                  "cuente el hueco entre dos pedazos que se tocan en una esquina). Las islas quedan como estan.%s"), CERRAR,
            if (is.na(BORDE)) "" else sprintf(paste(" Tambien entran las **bahias**: radios con al menos el %g%% de su borde contra",
                                                   "el resultado, aunque una franja los abra al exterior."), 100 * BORDE)),
    if (!is.na(DD)) sprintf(paste("8b. **Vecinos de los radios densos** (paso 35c, despues de los 31 aglomerados). Todo radio del",
                                  "resultado con mas de %g hab/km2 suma a sus vecinos de primer grado, una sola vez y sin el corte del",
                                  "aglomerado mas cercano; no entra nada que ya este en otro aglomerado, de otra provincia o con la",
                                  "mitad de su area en otro perimetro EPH. Ningun radio cambia de aglomerado. Cierra muescas como la de",
                                  "Arroyo Seco en Gran Rosario."), DD) else NULL,
    "9. **Limite final.** La disolucion de todos los radios que entraron.", "",
    "## Parametros de la corrida", "",
    "| parametro | valor |", "|---|---:|",
    sprintf("| cobertura del perimetro EPH que fija el *d* de la percolacion | %g%% |", 100 * COBERTURA),
    sprintf("| suavizado de la ciudad de calles (linea roja continua) | %g km |", km(f$buffer_perc_m)),
    sprintf("| buffer alrededor de la union (linea roja punteada) | %g km |", km(f$buffer_m)),
    sprintf("| parte del radio dentro del buffer | %g%% |", 100 * PARTE_BUFFER),
    if (UE) "| radios de la union (grises) | entran todos |" else NULL,
    if (!is.na(VB)) sprintf("| vecinos de la union (azules) | entran si %s |", if (VB == 0) "tocan el buffer por dentro" else sprintf("tienen mas de %g%% en el buffer", 100 * VB)) else NULL,
    sprintf("| primer anillo urbano, despues del buffer (linea naranja punteada) | %g km |", km(f$anillo_m)),
    sprintf("| anillo alrededor de cada radio agregado | %g km |", km(AIT)),
    sprintf("| densidad urbana | mas de %g hab/km2 |", f$densidad_umbral),
    sprintf("| cierre antes de rellenar huecos | %g m |", CERRAR),
    if (!is.na(BORDE)) sprintf("| bahias: parte del borde del radio que toca el resultado | al menos %g%% |", 100 * BORDE) else NULL, "",
    "## Descarga", "",
    sprintf(paste("[limites_finales_%s.gpkg]({{ site.baseurl }}/assets/limite/limites_finales_%s.gpkg): GeoPackage con una capa por",
                  "aglomerado (el poligono del limite final, EPSG:4326). La lista de radios de cada aglomerado esta en su pagina."),
            ORIGEN, ORIGEN), "",
    "## Aglomerados", "",
    sprintf(paste("Los %d aglomerados tienen su pagina paso a paso, en la seccion **Aglomerados** del menu. Totales:",
                  "%s radios, %s personas, %s km2."), nrow(rr), fmt(sum(rr$radios_final)), fmt(sum(rr$personas_final)),
            fmt(round(sum(rr$km2_final), 1))), "",
    "| aglomerado | radios | personas | km2 |", "|---|---:|---:|---:|",
    sprintf("| [%s]({{ site.baseurl }}/extension/limite_final_metodo_%s/) | %s | %s | %s |", rr$nombre, rr$slug,
            fmt(rr$radios_final), fmt(rr$personas_final), fmt(rr$km2_final, 1)), "",
    "Radios del censo 2022 (INDEC). Calles: Overture Maps. Suelo urbano: MapBiomas Argentina.")
  # el GeoPackage del paso 37 para descargar desde la pagina Metodo
  gpk <- file.path(ORIG, "limites_finales.gpkg")
  if (file.exists(gpk)) {
    dir.create(file.path(DOCS, "assets", "limite"), showWarnings = FALSE)
    file.copy(gpk, file.path(DOCS, "assets", "limite", sprintf("limites_finales_%s.gpkg", ORIGEN)), overwrite = TRUE)
  }
  writeLines(enc2utf8(metodo), file.path(DCOL, "metodo.md"), useBytes = TRUE)
  # pagina "Aglomerados": encabezado del menu con un hijo por aglomerado
  ag_pag <- c("---", 'title: "Aglomerados"', "nav_order: 2", "has_children: true",
              "permalink: /extension/limite_final_metodo/aglomerados/", "---", "",
              "# Aglomerados", "",
              sprintf("El limite final de cada aglomerado, paso a paso (corrida `%s`). El metodo esta en [Metodo]({{ site.baseurl }}/extension/limite_final_metodo/).", ORIGEN), "",
              "| aglomerado | radios | personas | km2 |", "|---|---:|---:|---:|",
              sprintf("| [%s]({{ site.baseurl }}/extension/limite_final_metodo_%s/) | %s | %s | %s |", rr$nombre, rr$slug,
                      fmt(rr$radios_final), fmt(rr$personas_final), fmt(rr$km2_final, 1)))
  writeLines(enc2utf8(ag_pag), file.path(DCOL, "aglomerados.md"), useBytes = TRUE)
}
cat("METODO.md y", length(list.files(OUT, "png$")), "mapas en", ORIG, "\n")
print(tab)
