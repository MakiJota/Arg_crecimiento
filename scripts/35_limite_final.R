# -*- coding: utf-8 -*-
# Paso 35 · Limite final de cada aglomerado y sus radios censales 2022, con margen (nuevo).
# Exploratorio: ningun numero es cifra del proyecto.
#
# Una zona segura: el limite junta todo lo que alguno de los metodos considera aglomerado, y los
# radios se eligen con un criterio inclusivo; despues se agrega un anillo de radios vecinos para
# ver que el entorno quede cubierto.
#
#   1. Limite = perimetro de analisis EPH (paso 07, entero: tambien las partes fuera del cuadrado)
#      U ciudad por percolacion de calles (paso 30) al d que cubre el 99% del EPH
#      U ciudad por percolacion de pixeles MapBiomas ANIO (paso 33) al d que cubre el 99% del EPH.
#      Si una percolacion no llega al 99% a 2000 m, entra su ciudad a 2000 m.
#   2. Recorte: se le quita lo que cae dentro del perimetro EPH de otro aglomerado (La Plata y Gran
#      Buenos Aires, Parana y Santa Fe, Corrientes y Resistencia...). Se informa cuanto se recorta.
#   3. Radios del limite: los radios 2022 con al menos PARTE de su area dentro del limite, o con al
#      menos una celda urbana de MapBiomas ANIO dentro del limite. Fuera del cuadrado del paso 29 no
#      hay MapBiomas recortado: ahi solo cuenta el area.
#   4. Vecinos: los radios que tocan a los del limite (un anillo).
#   En 3 y 4 no entran los radios con la mitad o mas de su area en el perimetro de otro aglomerado.
#   Areas y shares en raster de CELDA m, como en los pasos 30 y 33.
#   Gran Buenos Aires usa la ventana de 100 km del paso 29 (la de 50 km corta el perimetro).
#
# ENTRADAS  raw/boundaries/aglomerados.gpkg (07), outputs/censos/radios_censos.gpkg (09),
#           outputs/percolacion/ resumen.csv y <slug>/percolacion.gpkg (30),
#           outputs/percolacion_mb_<anio>/ resumen.csv y <slug>/percolacion_mb.gpkg (33 --anio),
#           outputs/od_aglomerados/<slug>/mapbiomas_urbano_<anio>_<lado>km.tif (29 / 33)
# SALIDAS   outputs/limite_final/<slug>/ limite.gpkg (capas limite, radios), radios.csv, mapa.png;
#           outputs/limite_final/ resumen.csv, HALLAZGOS.md
#
# Uso: Rscript Rpipe/scripts/35_limite_final.R [--aglomerados salta] [--anio 2024] [--parte 0.1]
#        [--solo-texto]

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"),
           PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(sf); library(ggplot2) })
sf_use_s2(FALSE)
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
SCRIPTS <- normalizePath(dirname(script), winslash = "/")
RPIPE <- dirname(SCRIPTS)
source(file.path(SCRIPTS, "lib", "od.R"))   # utm

args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) {
  i <- match(nombre, args)
  if (is.na(i) || i == length(args)) defecto else args[i + 1]
}
ANIO <- as.integer(arg("--anio", "2024"))
PARTE <- as.numeric(arg("--parte", "0.1"))
SOLO_AREA <- "--solo-area" %in% args   # radio = al menos PARTE de su area dentro, sin la condicion del urbano
# --capas: tres capas de radios. (1) los que tocan la union SIN buffer (al menos PARTE de su area o urbano
# dentro), (2) sus vecinos de primer grado, (3) con el buffer, los que tienen al menos PARTE_BUFFER de su
# area dentro del limite con buffer.
CAPAS <- "--capas" %in% args
PARTE_BUFFER <- as.numeric(arg("--parte-buffer", "0.9"))
BUFFER <- as.numeric(arg("--buffer", "0"))   # m alrededor de la union, antes de recortar y elegir radios
BUFFER_PERC <- as.numeric(arg("--buffer-perc", "0"))   # m alrededor de cada ciudad de percolacion, para suavizar la union
ANILLO <- as.numeric(arg("--anillo", "0"))   # m mas alla del buffer donde se buscan radios urbanos por densidad
ANILLO_IT <- as.numeric(arg("--anillo-iter", as.character(ANILLO)))   # v15: m alrededor de cada radio agregado, rondas 2 en adelante
VEC_BUF <- as.numeric(arg("--vecinos-buffer", NA))   # v16: un azul entra si tiene MAS de esta parte de su area en el buffer (0 = lo toca)
BORDE_COMUN <- as.numeric(arg("--borde-comun", NA))   # v18: radio con al menos esta parte de su borde contra el resultado entra (bahias)
UNION_ENTRA <- "--union-entra" %in% args   # v15: todos los radios grises (de la union) entran, esten o no 90% en el buffer
DENS <- as.numeric(arg("--densidad", "200"))   # hab/km2 desde la que un radio del anillo cuenta como urbano
CORTE_PROV <- "--corte-provincia" %in% args   # solo las provincias del perimetro EPH (corte duro)
MAS_CERCANO <- "--mas-cercano" %in% args   # cada radio va al aglomerado de perimetro EPH mas cercano
# --cercano-solo-eph (v19, 2026-12-09, Jonathan): en --mas-cercano la distancia al "otro" se mide solo contra los perimetros
# EPH de los otros aglomerados, como dice el metodo. Hasta v18 se media tambien contra el FINAL de los ya procesados
# (--secuencial), que incluye radios rurales grandes: el segundo aglomerado perdia pueblos cuyo perimetro EPH mas cercano
# era el suyo (Fighiera quedaba fuera de Rosario y de San Nicolas). Los radios ya tomados siguen excluidos (TOMADOS_COD)
CERCANO_EPH <- "--cercano-solo-eph" %in% args
# --bahias-sin-cercano (2026-12-09, Jonathan): las bahias (--borde-comun) no miran el corte del aglomerado mas cercano;
# siguen excluidos los radios de otra provincia, los ya tomados por otro aglomerado y los que tienen la mitad o mas de
# su area en otro. Para cerrar muescas del borde (Arroyo Seco, radio 820847704) sin cambiar el corte para el resto
BAHIAS_SIN_CERCANO <- "--bahias-sin-cercano" %in% args
BAHIAS_RONDAS <- as.integer(arg("--bahias-rondas", "1000"))   # vueltas de las bahias (por defecto, hasta que no entra ninguna)
# --bahias-extra P (v20, 2026-12-09, Jonathan): despues de las bahias de --borde-comun, UNA vuelta mas con umbral P que no
# mira el corte del aglomerado mas cercano (como --bahias-sin-cercano). Cierra muescas como la de Arroyo Seco (radio
# 820847704, 43 % de su borde contra Rosario) sin traer pueblos enteros: con varias vueltas las bahias se encadenan
BAHIAS_EXTRA <- as.numeric(arg("--bahias-extra", NA))
D_CALLES_FIJO <- as.numeric(arg("--d-calles", NA))   # d fijo para la percolacion de calles (si no, d cubre 99%)
D_PIX_FIJO <- as.numeric(arg("--d-pixeles", NA))   # idem pixeles
# --sin-pixeles: sin la ciudad de percolacion de pixeles; union = perimetro EPH U ciudad de calles (2026-12-03, Jonathan).
# MapBiomas sigue usandose solo para describir (gris = radio con urbano en la union) y de fondo en los mapas
SIN_PIX <- "--sin-pixeles" %in% args
# --mostrar a,b: el md y las tablas muestran solo esos aglomerados (el calculo sigue siendo sobre --aglomerados, para que
# los cortes secuenciales respeten a los vecinos)
MOSTRAR <- strsplit(arg("--mostrar", ""), ",")[[1]]
# --secuencial: los aglomerados se procesan del perimetro EPH mas chico al mas grande, y cada uno descuenta el
# resultado final (radios y poligono) de los ya procesados: La Plata antes que Gran Buenos Aires
SECUENCIAL <- "--secuencial" %in% args
VECINOS_DENSOS <- "--vecinos-densos" %in% args   # azules al final solo con densidad > DENS
# --vecinos-union (v14, 2026-12-03, Jonathan): todos los vecinos de primer grado de la union (azules) entran al final,
# esten o no 90% en el buffer y sin mirar densidad (mismos cortes). No abren anillo.
VEC_UNION <- "--vecinos-union" %in% args
VEC_DE_DENSOS <- "--vecinos-de-densos" %in% args   # cada radio final con densidad > DENS suma sus vecinos
# --vecinos-de-densos-umbral N (v19, 2026-12-09, Jonathan): todo radio del resultado con MAS de N hab/km2 suma sus vecinos
# de primer grado (cualquier densidad, una sola vez, mismos cortes), antes del relleno de huecos y de las bahias. Con su
# propio umbral, independiente del del anillo (--densidad)
VEC_DD <- as.numeric(arg("--vecinos-de-densos-umbral", NA))
if (!is.na(VEC_DD)) VEC_DE_DENSOS <- TRUE
DD_UMB <- if (is.na(VEC_DD)) DENS else VEC_DD
VEC_ANILLO <- "--vecinos-anillo" %in% args   # v10: los radios urbanos agregados por el anillo suman sus vecinos (cualquier densidad)
CERRAR <- if ("--cerrar-huecos" %in% args) 50 else 0   # m de cierre antes de rellenar: une pedazos que se tocan en una esquina
RELLENAR <- "--rellenar-huecos" %in% args   # radios encerrados por el resultado final (al menos PARTE_BUFFER) entran
COBERTURA <- as.numeric(arg("--cobertura", "0.99"))   # cobertura del EPH que fija el d de las percolaciones
MAX_RONDAS <- as.integer(arg("--max-rondas", "20"))   # rondas del anillo iterativo
SOLO_TEXTO <- "--solo-texto" %in% args
CELDA <- 20
D_MAX <- 2000
VENTANA <- c(gran_buenos_aires = "gran_buenos_aires_100km")   # aglomerado -> ventana de 29/30/33
PERIM <- file.path(RPIPE, "raw", "boundaries", "aglomerados.gpkg")
RADIOS <- file.path(RPIPE, "outputs", "censos", "radios_censos.gpkg")
OD <- file.path(RPIPE, "outputs", "od_aglomerados")
CALLES <- file.path(RPIPE, "outputs", "percolacion")
PIX <- file.path(RPIPE, "outputs", if (ANIO == 2022) "percolacion_mb" else sprintf("percolacion_mb_%d", ANIO))
SAL <- if (!is.na(arg("--salida", NA))) file.path(RPIPE, "outputs", arg("--salida", NA)) else
  file.path(RPIPE, "outputs", paste0(if (BUFFER > 0) sprintf("limite_final_b%gkm", BUFFER / 1000) else "limite_final",
                                         if (SOLO_AREA) sprintf("_area%g", 100 * PARTE) else "",
                                         if (CAPAS) sprintf("_capas%g", 100 * PARTE_BUFFER) else ""))
REGLA_TXT <- if (SOLO_AREA) sprintf("al menos %g%% de su area dentro del limite", 100 * PARTE) else
  sprintf("al menos %g%% de su area dentro del limite, o urbano de MapBiomas dentro", 100 * PARTE)
dir.create(SAL, showWarnings = FALSE, recursive = TRUE)

ag <- st_read(PERIM, "perimetro", quiet = TRUE)
ag <- st_make_valid(ag)
res_c <- read.csv(file.path(CALLES, "resumen.csv"))
res_p <- read.csv(file.path(PIX, "resumen.csv"))
res_od <- read.csv(file.path(OD, "resumen.csv"), check.names = FALSE, encoding = "UTF-8")
# sedes de gobierno local de BAHRA/IGN (las de los pasos 29 y 31), para rotular los mapas
SEDES <- file.path(RPIPE, "raw", "localidades", "all_arg.gpkg")
sedes <- if (file.exists(SEDES)) st_cast(st_zm(st_read(SEDES, quiet = TRUE)), "POINT", warn = FALSE) else NULL
AGLOS <- strsplit(arg("--aglomerados", paste(ag$slug, collapse = ",")), ",")[[1]]
if (SECUENCIAL) AGLOS <- AGLOS[order(ag$km2[match(AGLOS, ag$slug)])]
# --primero a,b (2026-12-09, Jonathan): esos aglomerados se procesan antes que el resto, en ese orden (con --secuencial,
# el resto sigue del perimetro EPH mas chico al mas grande). Rosario antes que San Nicolas: con el orden por tamano el
# final de San Nicolas deja sin aglomerado a radios (Fighiera) cuyo perimetro EPH mas cercano es el de Rosario
PRIMERO <- strsplit(arg("--primero", ""), ",")[[1]]
if (length(PRIMERO)) AGLOS <- c(PRIMERO[PRIMERO %in% AGLOS], setdiff(AGLOS, PRIMERO))
TOMADOS_COD <- character(0)   # radios ya asignados a un aglomerado procesado antes
TOMADOS_POL <- list()          # sus poligonos finales (EPSG:4326)
fmt <- function(x) ifelse(is.na(x), "-", format(x, big.mark = ",", scientific = FALSE, trim = TRUE))
km2 <- function(g) sum(as.numeric(st_area(g))) / 1e6


ciudad <- function(dir, gp_nombre, res, w, crs, fijo = NA) {
  # la ciudad de una percolacion a su d cubre 99% (D_MAX si no lo alcanza), o a un d fijo
  d <- if (!is.na(fijo)) fijo else res$d_cubre99[res$slug == w]
  if (!length(d)) return(list(geom = NULL, d = NA))
  if (is.na(d)) d <- D_MAX
  gp <- file.path(dir, w, gp_nombre)
  if (is.na(fijo) && COBERTURA < 0.99) {
    # d que cubre COBERTURA de la curva; se usa la menor ciudad guardada con d >= ese valor
    cv <- read.csv(file.path(dir, w, "curva.csv"))
    k <- which(cv$cobertura_eph >= COBERTURA)
    dc <- if (length(k)) cv$d[min(k)] else D_MAX
    hay <- as.numeric(sub("ciudad_", "", grep("^ciudad_", st_layers(gp)$name, value = TRUE)))
    d <- if (any(hay >= dc)) min(hay[hay >= dc]) else max(hay)
  }
  capa <- paste0("ciudad_", d)
  if (!file.exists(gp) || !capa %in% st_layers(gp)$name) { message("falta ", capa, " en ", gp); return(list(geom = NULL, d = d)) }
  list(geom = st_union(st_make_valid(st_transform(st_read(gp, capa, quiet = TRUE), crs))), d = d)
}


resumen <- list()
for (s in if (SOLO_TEXTO) character(0) else AGLOS) {
  t0 <- Sys.time()
  a <- ag[ag$slug == s, ]
  w <- if (s %in% names(VENTANA)) VENTANA[[s]] else s
  c0 <- st_coordinates(st_centroid(st_geometry(st_transform(a, 4326))))
  crs <- utm(c0[1], c0[2])
  per <- st_union(st_transform(st_geometry(a), crs))
  otros <- st_union(st_make_valid(st_transform(st_geometry(ag[ag$slug != s, ]), crs)))
  otros_eph <- otros
  tomado_pol <- if (length(TOMADOS_POL)) st_union(st_make_valid(st_transform(do.call(c, TOMADOS_POL), crs))) else NULL
  if (!is.null(tomado_pol)) otros <- st_union(c(otros, tomado_pol))

  cc <- ciudad(CALLES, "percolacion.gpkg", res_c, w, crs, D_CALLES_FIJO)
  cp <- if (SIN_PIX) list(geom = NULL, d = NA) else ciudad(PIX, "percolacion_mb.gpkg", res_p, w, crs, D_PIX_FIJO)
  perc <- Filter(Negate(is.null), list(cc$geom, cp$geom))
  if (BUFFER_PERC > 0) perc <- lapply(perc, function(g) st_union(st_buffer(g, BUFFER_PERC)))
  partes <- c(list(per), perc)
  union0 <- st_union(do.call(c, partes))
  km2_sin_buffer <- km2(union0)
  # la union sin buffer (EPH U calles U pixeles), recortada igual, para dibujarla en rojo y guardarla
  union_sb <- st_make_valid(st_difference(union0, otros))
  if (!length(union_sb) || st_is_empty(union_sb)) union_sb <- union0
  union_base <- union0
  if (BUFFER > 0) union0 <- st_union(st_buffer(union0, BUFFER))
  limite <- st_make_valid(st_difference(union0, otros))
  if (!length(limite) || st_is_empty(limite)) limite <- union0
  km2_union <- km2(union0); km2_lim <- km2(limite)

  # radios 2022 alrededor del limite (con margen para el anillo de vecinos)
  # ventana de lectura amplia: los vecinos de radios rurales grandes pueden quedar lejos del limite
  zona <- st_buffer(st_as_sfc(st_bbox(limite)), 40000)
  rad <- st_read(RADIOS, "radios_2022", quiet = TRUE, wkt_filter = st_as_text(st_transform(zona, 4326)))
  rad <- st_make_valid(st_transform(rad, crs))
  rad$km2 <- as.numeric(st_area(rad)) / 1e6
  rad$densidad <- ifelse(rad$km2 > 0, rad$personas / rad$km2, 0)
  pts <- st_point_on_surface(st_geometry(rad))

  # corte provincial: las provincias que tienen al menos 1% de las personas del perimetro EPH; sus
  # limites salen de disolver los radios del censo (coinciden con los radios, no con un mapa aparte)
  en_per <- lengths(st_intersects(pts, per)) > 0
  pp <- tapply(rad$personas[en_per], rad$prov[en_per], sum, na.rm = TRUE)
  provs <- names(pp)[pp >= 0.01 * sum(pp)]
  fuera_prov <- if (CORTE_PROV) !(rad$prov %in% provs) else rep(FALSE, nrow(rad))
  if (CORTE_PROV) {
    prov_pol <- st_union(st_make_valid(st_geometry(rad[rad$prov %in% provs, ])))
    union_sb <- st_make_valid(st_intersection(union_sb, prov_pol))
    limite <- st_make_valid(st_intersection(limite, prov_pol))
  }
  # radio mas cercano: va al aglomerado cuyo perimetro EPH esta mas cerca de su punto interior
  if (MAS_CERCANO) {
    d_propio <- as.numeric(st_distance(pts, per))
    d_otro <- as.numeric(st_distance(pts, if (CERCANO_EPH) otros_eph else otros))
    de_otro <- d_otro < d_propio
  } else de_otro <- rep(FALSE, nrow(rad))
  km2_lim <- km2(limite)

  # shares en raster: limite y otros aglomerados
  pl <- terra::rast(terra::ext(as.vector(st_bbox(zona))[c(1, 3, 2, 4)]), resolution = CELDA, crs = crs)
  rid <- terra::values(terra::rasterize(terra::vect(rad), pl, field = seq_len(nrow(rad))), mat = FALSE)
  n_r <- tabulate(rid, nrow(rad))
  interior <- terra::vect(st_point_on_surface(st_geometry(rad)))
  share <- function(g) {
    m <- terra::rasterize(terra::vect(g), pl, field = 1)
    z <- tabulate(rid[!is.na(terra::values(m, mat = FALSE))], nrow(rad))
    as.numeric(ifelse(n_r > 0, z / n_r, !is.na(terra::extract(m, interior, ID = FALSE)[[1]])))
  }
  rad$share_limite <- share(limite)
  rad$share_otro <- share(otros)
  rad$share_union <- share(union_sb)

  # MapBiomas: celdas urbanas de cada radio dentro del limite
  lado <- res_od$lado_km[res_od$slug == w]
  fmb <- file.path(OD, w, sprintf("mapbiomas_urbano_%d_%gkm.tif", ANIO, lado))
  rad$urbano_en_limite_km2 <- 0; rad$urbano_km2 <- NA
  if (file.exists(fmb)) {
    u <- terra::rast(fmb)
    uv <- !is.na(terra::values(u, mat = FALSE))
    ur <- terra::values(terra::rasterize(terra::vect(rad), u, field = seq_len(nrow(rad))), mat = FALSE)
    ul <- !is.na(terra::values(terra::rasterize(terra::vect(limite), u, field = 1), mat = FALSE))
    c1 <- prod(terra::res(u)) / 1e6
    rad$urbano_km2 <- tabulate(ur[uv], nrow(rad)) * c1
    rad$urbano_en_limite_km2 <- tabulate(ur[uv & ul], nrow(rad)) * c1
    uu <- !is.na(terra::values(terra::rasterize(terra::vect(union_sb), u, field = 1), mat = FALSE))
    rad$urbano_en_union_km2 <- tabulate(ur[uv & uu], nrow(rad)) * c1
  } else rad$urbano_en_union_km2 <- 0

  fuera_otro <- rad$share_otro >= 0.5 | fuera_prov | de_otro | rad$cod %in% TOMADOS_COD
  if (CAPAS) {
    en_union <- (rad$share_union >= PARTE | (!SOLO_AREA & rad$urbano_en_union_km2 > 0)) & !fuera_otro
    vec <- lengths(st_intersects(rad, rad[en_union, ])) > 0 & !en_union & !fuera_otro
    en_buf <- rad$share_limite >= PARTE_BUFFER & !fuera_otro
    rad$en_union <- en_union; rad$vecino <- vec; rad$en_buffer <- en_buf
    # anillo: radios fuera del buffer pero en los ANILLO m siguientes, con densidad urbana, y sus vecinos
    # de primer grado tambien urbanos
    rad$anillo <- FALSE; rad$anillo_vecino <- FALSE; rad$vecino_anillo <- FALSE
    rondas <- 0L; rad$ronda <- NA_integer_
    if (ANILLO > 0) {
      # ronda 1: el anillo de ANILLO m alrededor del buffer. Rondas siguientes: un buffer de ANILLO m alrededor de
      # los radios urbanos recien agregados; siempre con los mismos cortes (otros aglomerados, provincia)
      zona_de <- function(g) {
        z <- st_make_valid(st_difference(st_union(g), otros))
        if (CORTE_PROV) z <- st_make_valid(st_intersection(z, prov_pol))
        z
      }
      urbanos <- function(sh, ya) {
        n1 <- !ya & !fuera_otro & sh >= PARTE & rad$densidad > DENS
        n2 <- if (any(n1)) lengths(st_intersects(rad, rad[n1, ])) > 0 & !ya & !n1 & !fuera_otro & rad$densidad > DENS else n1 & FALSE
        list(n1 = n1, n2 = n2)
      }
      zona_an <- zona_de(st_buffer(union_base, BUFFER + ANILLO))
      rad$share_anillo <- share(zona_an)
      ya0 <- en_buf | (UNION_ENTRA & en_union) | (!is.na(VEC_BUF) & vec & rad$share_limite > VEC_BUF)
      u1 <- urbanos(rad$share_anillo, ya0)
      an <- u1$n1; anv <- u1$n2; nuevos <- an | anv
      rad$ronda[nuevos] <- 1L; rondas <- if (any(nuevos)) 1L else 0L
      zonas <- list(zona_an)
      while (any(nuevos) && rondas < MAX_RONDAS) {
        z <- zona_de(st_buffer(st_union(st_geometry(rad[nuevos, ])), ANILLO_IT))
        uk <- urbanos(share(z), ya0 | an | anv)
        nuevos <- uk$n1 | uk$n2
        if (!any(nuevos)) break
        rondas <- rondas + 1L
        zonas[[length(zonas) + 1]] <- z
        an <- an | uk$n1; anv <- anv | uk$n2; rad$ronda[nuevos] <- rondas
      }
      zona_an <- st_union(do.call(c, zonas))
      rad$anillo <- an; rad$anillo_vecino <- anv
      # --vecinos-anillo: los vecinos de primer grado de los radios urbanos agregados (naranja y amarillo), de cualquier
      # densidad, una sola vez (no abren anillo nuevo), mismos cortes
      if (VEC_ANILLO && any(an | anv))
        rad$vecino_anillo <- lengths(st_intersects(rad, rad[an | anv, ])) > 0 & !(ya0 | an | anv) & !fuera_otro
    }
    rad$conjunto <- ifelse(en_union, "union", ifelse(rad$anillo, "anillo", ifelse(rad$anillo_vecino, "anillo_vecino", ifelse(rad$vecino_anillo, "vecino_anillo",
                     ifelse(vec, "vecino", ifelse(en_buf, "buffer", NA))))))
    en_lim <- en_union
  } else {
    en_lim <- (rad$share_limite >= PARTE | (!SOLO_AREA & rad$urbano_en_limite_km2 > 0)) & !fuera_otro
    toca <- lengths(st_intersects(rad, rad[en_lim, ])) > 0
    vecino <- toca & !en_lim & !fuera_otro
    rad$conjunto <- ifelse(en_lim, "limite", ifelse(vecino, "vecino", NA))
  }
  sel <- rad[!is.na(rad$conjunto), ]

  d_out <- file.path(SAL, s); dir.create(d_out, showWarnings = FALSE)
  gp <- file.path(d_out, "limite.gpkg"); if (file.exists(gp)) invisible(file.remove(gp))
  st_write(st_sf(slug = s, nombre = a$nombre, km2 = round(km2_lim, 2), geometry = st_transform(limite, 4326)),
           gp, "limite", quiet = TRUE)
  st_write(st_sf(slug = s, km2 = round(km2(union_sb), 2), geometry = st_transform(union_sb, 4326)),
           gp, "union_sin_buffer", quiet = TRUE, append = TRUE)
  # resultado final: los radios con al menos PARTE_BUFFER de su area dentro del limite con buffer (en --capas),
  # sean grises, azules o verdes; sin --capas, los del limite
  # --vecinos-densos: los vecinos de primer grado (azules) entran solo si su densidad supera DENS, esten o no en el buffer
  if (CAPAS && VECINOS_DENSOS) {
    # v8: grises en el buffer siempre; verdes (solo buffer) y azules solo con densidad > DENS; vecinos de primer grado
    # de los verdes densos tambien con densidad > DENS; anillos como antes; y al final se rellenan los huecos
    verde <- rad$en_buffer & !rad$en_union & !rad$vecino
    verde_d <- verde & rad$densidad > DENS
    verde_v <- lengths(st_intersects(rad, rad[verde_d, ])) > 0 & !verde_d & !rad$en_union & !fuera_otro & rad$densidad > DENS
    en_fin <- (rad$en_union & rad$en_buffer) | verde_d | verde_v | (rad$vecino & rad$densidad > DENS) | rad$anillo | rad$anillo_vecino |
      rad$vecino_anillo
    rad$verde_vecino <- verde_v
    # --vecinos-de-densos: todo radio del resultado con densidad > DENS suma sus vecinos de primer grado (cualquier
    # densidad, una sola vez, mismos cortes)
    rad$vecino_de_denso <- FALSE
    if (VEC_DE_DENSOS) {
      dn <- en_fin & rad$densidad > DENS
      vd <- lengths(st_intersects(rad, rad[dn, ])) > 0 & !en_fin & !fuera_otro
      rad$vecino_de_denso <- vd; en_fin <- en_fin | vd
    }
  } else en_fin <- if (CAPAS) rad$cod %in% sel$cod[sel$en_buffer | sel$anillo | sel$anillo_vecino | sel$vecino_anillo |
                                                     (VEC_UNION & sel$vecino) | (UNION_ENTRA & sel$en_union) |
                                                     (!is.na(VEC_BUF) & sel$vecino & sel$share_limite > VEC_BUF)] else
    rad$cod %in% sel$cod[sel$conjunto %in% "limite"]
  if (CAPAS && !VECINOS_DENSOS && !is.na(VEC_DD)) {
    dn <- en_fin & rad$densidad > VEC_DD
    vd <- if (any(dn)) lengths(st_intersects(rad, rad[dn, ])) > 0 & !en_fin & !fuera_otro else en_fin & FALSE
    rad$vecino_de_denso <- vd; rad$conjunto[vd] <- "vecino_denso"; en_fin <- en_fin | vd
  }
  # --rellenar-huecos (en cualquier modo): los radios encerrados por el limite final entran. Antes de rellenar se cierran
  # 50 m los pedazos que se tocan solo en una esquina, para que el hueco entre dos pedazos tambien cuente. Las islas
  # (pedazos separados) quedan como estan.
  rad$hueco <- FALSE
  if (RELLENAR && any(en_fin)) {
    g <- st_union(st_buffer(st_make_valid(st_geometry(rad[en_fin, ])), CERRAR))
    pol <- st_cast(g, "POLYGON")
    lleno <- st_union(st_sfc(lapply(pol, function(x) st_polygon(list(x[[1]]))), crs = st_crs(g)))
    if (CERRAR > 0) lleno <- st_buffer(lleno, -CERRAR)
    hueco <- !en_fin & !fuera_otro & share(lleno) >= PARTE_BUFFER
    rad$hueco <- hueco; en_fin <- en_fin | hueco
  }
  # --borde-comun P: "bahias", radios casi encerrados pero abiertos al exterior por una franja (el relleno de huecos
  # no los ve). Entra el radio con al menos P de su borde contra el resultado (tolerancia 30 m); se repite hasta que
  # no entra ninguno. Se marcan como hueco.
  bahias <- function(umbral, rondas, sin_cercano) {
    nuevas <- integer(0); ronda_b <- 0L
    repeat {
      ronda_b <- ronda_b + 1L
      if (ronda_b > rondas) break
      fing <- st_union(st_make_valid(st_geometry(rad[en_fin, ])))
      banda <- st_buffer(st_boundary(fing), 30)
      fuera_b <- if (sin_cercano) rad$share_otro >= 0.5 | fuera_prov | rad$cod %in% TOMADOS_COD else fuera_otro
      cand <- which(!en_fin & !fuera_b & lengths(st_intersects(rad, fing)) > 0)
      if (!length(cand)) break
      sh <- vapply(cand, function(i) {
        b <- st_boundary(st_make_valid(st_geometry(rad)[i]))
        sum(as.numeric(st_length(st_intersection(b, banda)))) / sum(as.numeric(st_length(b)))
      }, numeric(1))
      nuevos <- cand[sh >= umbral]
      if (!length(nuevos)) break
      en_fin[nuevos] <<- TRUE; nuevas <- c(nuevas, nuevos)
    }
    nuevas
  }
  if (!is.na(BORDE_COMUN) && any(en_fin)) rad$hueco[bahias(BORDE_COMUN, BAHIAS_RONDAS, BAHIAS_SIN_CERCANO)] <- TRUE
  rad$bahia_extra <- FALSE
  if (!is.na(BAHIAS_EXTRA) && any(en_fin)) { be <- bahias(BAHIAS_EXTRA, 1L, TRUE); rad$hueco[be] <- TRUE; rad$bahia_extra[be] <- TRUE }
  if (CAPAS) {
    if (!is.null(rad$vecino_de_denso)) rad$conjunto[rad$vecino_de_denso %in% TRUE & is.na(rad$conjunto)] <- "vecino_denso"
    rad$conjunto[rad$hueco & is.na(rad$conjunto)] <- "hueco"
  }
  sel <- rad[!is.na(rad$conjunto) | en_fin, ]
  fin <- rad[en_fin, ]
  final <- st_union(st_make_valid(st_geometry(fin)))
  TOMADOS_COD <- c(TOMADOS_COD, fin$cod)
  TOMADOS_POL[[s]] <- st_transform(final, 4326)
  st_write(st_sf(slug = s, radios = nrow(fin), personas = sum(fin$personas, na.rm = TRUE), km2 = round(km2(final), 2),
                 geometry = st_transform(final, 4326)), gp, "final", quiet = TRUE, append = TRUE)
  cols <- c("cod", "conjunto", "personas", "hogares", "viviendas", "km2", "share_limite", "urbano_km2", "urbano_en_limite_km2",
            if (CAPAS) c("share_union", "urbano_en_union_km2", "en_union", "vecino", "en_buffer", "densidad", "anillo",
                         "anillo_vecino", "vecino_anillo", "ronda", "prov", "hueco"))
  st_write(st_transform(sel[, cols], 4326), gp, "radios", quiet = TRUE, append = TRUE)
  write.csv(st_drop_geometry(sel[, cols]), file.path(d_out, "radios.csv"), row.names = FALSE)

  L_ <- sel[sel$conjunto %in% c("limite", "union"), ]; V_ <- sel[sel$conjunto == "vecino", ]
  B_ <- sel[sel$conjunto %in% "buffer", ]
  capa_cols <- if (CAPAS) data.frame(
    radios_buffer_solo = nrow(B_), personas_buffer_solo = sum(B_$personas, na.rm = TRUE), km2_radios_buffer_solo = round(sum(B_$km2), 1),
    radios_en_buffer = sum(sel$en_buffer), personas_en_buffer = sum(sel$personas[sel$en_buffer], na.rm = TRUE),
    vecinos_en_buffer = sum(sel$vecino & sel$en_buffer), union_en_buffer = sum(sel$en_union & sel$en_buffer)) else NULL
  fila <- data.frame(slug = s, nombre = a$nombre, ventana = w, anio = ANIO,
                     d_calles = cc$d, d_pixeles = cp$d, km2_eph = round(km2(per), 1),
                     km2_union_sin_buffer = round(km2(union_sb), 1), buffer_m = BUFFER,   # recortada, como la linea roja
                     km2_union = round(km2_union, 1), km2_recortado = round(km2_union - km2_lim, 1),
                     km2_limite = round(km2_lim, 1),
                     radios_limite = nrow(L_), personas_limite = sum(L_$personas, na.rm = TRUE),
                     km2_radios_limite = round(sum(L_$km2), 1),
                     radios_vecinos = nrow(V_), personas_vecinos = sum(V_$personas, na.rm = TRUE),
                     km2_radios_vecinos = round(sum(V_$km2), 1),
                     vecinos_con_urbano = sum(V_$urbano_km2 > 0, na.rm = TRUE),
                     urbano_vecinos_km2 = round(sum(V_$urbano_km2, na.rm = TRUE), 2))
  if (CAPAS) fila <- cbind(fila, capa_cols)
  if (CAPAS) fila <- cbind(fila, radios_anillo = sum(sel$anillo), personas_anillo = sum(sel$personas[sel$anillo], na.rm = TRUE),
                           radios_anillo_vecino = sum(sel$anillo_vecino),
                           personas_anillo_vecino = sum(sel$personas[sel$anillo_vecino], na.rm = TRUE),
                           radios_vecino_anillo = sum(sel$vecino_anillo),
                           personas_vecino_anillo = sum(sel$personas[sel$vecino_anillo], na.rm = TRUE),
                           radios_excluidos_provincia = sum(fuera_prov & (rad$share_limite >= PARTE_BUFFER)),
                           radios_excluidos_mas_cercano = sum(de_otro & !fuera_prov & (rad$share_limite >= PARTE_BUFFER)),
                           provincias = paste(provs, collapse = ";"), buffer_perc_m = BUFFER_PERC, anillo_m = ANILLO, anillo_iter_m = ANILLO_IT, union_entra = UNION_ENTRA, vecinos_buffer = VEC_BUF, borde_comun = BORDE_COMUN,
                           densidad_umbral = DENS, rondas_anillo = rondas, vecinos_union = VEC_UNION, cercano_solo_eph = CERCANO_EPH, bahias_sin_cercano = BAHIAS_SIN_CERCANO, bahias_rondas = BAHIAS_RONDAS, bahias_extra = BAHIAS_EXTRA, radios_bahia_extra = sum(rad$bahia_extra & en_fin),
                           personas_bahia_extra = sum(rad$personas[rad$bahia_extra & en_fin], na.rm = TRUE),
                           vecinos_de_densos_umbral = VEC_DD, radios_vecino_denso = sum(sel$conjunto %in% "vecino_denso"),
                           personas_vecino_denso = sum(sel$personas[sel$conjunto %in% "vecino_denso"], na.rm = TRUE),
                           radios_tomados_antes = sum(rad$cod %in% TOMADOS_COD & !(rad$cod %in% fin$cod)))
  fila <- cbind(fila, radios_final = nrow(fin), personas_final = sum(fin$personas, na.rm = TRUE), km2_final = round(km2(final), 1))
  resumen[[s]] <- fila

  # mapa
  urb_df <- if (file.exists(fmb)) as.data.frame(terra::crop(terra::rast(fmb), terra::vect(st_buffer(st_as_sfc(st_bbox(sel)), 2000))),
                                                xy = TRUE, na.rm = TRUE) else NULL
  niveles <- if (CAPAS) c("union", "vecino", "buffer", "anillo", "anillo_vecino", if (VEC_ANILLO) "vecino_anillo",
                         if (VEC_DE_DENSOS) "vecino_denso", if (RELLENAR) "hueco") else c("limite", "vecino")
  sel$conjunto <- factor(sel$conjunto, levels = niveles)
  colores <- if (CAPAS) c(union = "grey70", vecino = "#a9cce3", buffer = "#a1d99b", anillo = "#fdae61", anillo_vecino = "#fee08b", vecino_anillo = "#c2a5cf", vecino_denso = "#e7298a", hueco = "#8c8c8c") else
    c(limite = "grey75", vecino = "#a9cce3")
  etiquetas <- c(sprintf("%s: %s radios, %s personas, %s km2", if (CAPAS) "tocan la union sin buffer (linea roja)" else "radios del limite",
                         fmt(fila$radios_limite), fmt(fila$personas_limite), fmt(fila$km2_radios_limite)),
                 sprintf("vecinos de primer grado: %s radios, %s personas, %s km2 (%s con urbano)", fmt(fila$radios_vecinos),
                         fmt(fila$personas_vecinos), fmt(fila$km2_radios_vecinos), fmt(fila$vecinos_con_urbano)),
                 if (CAPAS) sprintf("solo en el buffer (al menos %g%% dentro de la linea roja punteada): %s radios, %s personas, %s km2",
                                    100 * PARTE_BUFFER, fmt(fila$radios_buffer_solo), fmt(fila$personas_buffer_solo),
                                    fmt(fila$km2_radios_buffer_solo)),
                 if (CAPAS) sprintf("anillos de %g km, urbanos (mas de %g hab/km2), %s ronda(s): %s radios, %s personas", ANILLO / 1000,
                                    DENS, fmt(fila$rondas_anillo), fmt(fila$radios_anillo), fmt(fila$personas_anillo)),
                 if (CAPAS) sprintf("vecinos urbanos de esos: %s radios, %s personas", fmt(fila$radios_anillo_vecino),
                                    fmt(fila$personas_anillo_vecino)),
                 if (CAPAS && VEC_ANILLO) sprintf("vecinos de primer grado de los urbanos agregados (cualquier densidad): %s radios, %s personas",
                                                  fmt(fila$radios_vecino_anillo), fmt(fila$personas_vecino_anillo)),
                 if (CAPAS && VEC_DE_DENSOS) sprintf("vecinos de radios con mas de %g hab/km2 (cualquier densidad): %s radios, %s personas",
                                                     DD_UMB, fmt(sum(sel$conjunto %in% "vecino_denso")),
                                                     fmt(sum(sel$personas[sel$conjunto %in% "vecino_denso"], na.rm = TRUE))),
                 if (CAPAS && RELLENAR) sprintf("encerrados por el limite (huecos rellenados): %s radios, %s personas",
                                                fmt(sum(sel$conjunto %in% "hueco")), fmt(sum(sel$personas[sel$conjunto %in% "hueco"], na.rm = TRUE))))
  p <- ggplot() +
    geom_sf(data = sel, aes(fill = conjunto), colour = "white", linewidth = 0.05) +
    scale_fill_manual(values = colores, labels = etiquetas, name = NULL, drop = FALSE) +
    { if (CAPAS) geom_sf(data = sel[sel$en_buffer & sel$conjunto != "buffer", ], fill = NA, colour = "#238b45", linewidth = 0.35) } +
    { if (!is.null(urb_df) && nrow(urb_df)) geom_tile(data = urb_df, aes(x = x, y = y), width = 30, height = 30, fill = "#7b1d3a") } +
    { if (!is.null(tomado_pol)) geom_sf(data = tomado_pol, fill = "white", alpha = 0.9, colour = "grey45", linewidth = 0.3,
                                        linetype = "42") } +
    geom_sf(data = per, fill = NA, colour = "grey25", linetype = 2, linewidth = 0.35) +
    { if (!is.null(sedes)) {
        sd <- st_transform(sedes, crs)
        sd <- sd[lengths(st_intersects(sd, st_as_sfc(st_bbox(sel)))) > 0, ]
        if (nrow(sd)) list(geom_sf(data = sd, shape = 21, size = 1.6, fill = "white", colour = "black", stroke = 0.5),
                           geom_sf_text(data = sd, aes(label = nam), size = 2.1, nudge_y = 700, colour = "black",
                                        fontface = "bold", check_overlap = TRUE))
      } } +
    geom_sf(data = limite, fill = NA, colour = "#d7191c", linetype = "22", linewidth = 0.6) +
    { if (CAPAS && ANILLO > 0) geom_sf(data = zona_an, fill = NA, colour = "#e66101", linetype = "13", linewidth = 0.45) } +
    geom_sf(data = final, fill = NA, colour = "black", linewidth = 1.1) +
    { if (BUFFER > 0) geom_sf(data = union_sb, fill = NA, colour = "#d7191c", linewidth = 0.55) } +
    coord_sf(xlim = st_bbox(sel)[c(1, 3)], ylim = st_bbox(sel)[c(2, 4)], datum = crs) +
    labs(title = sprintf("%s · limite final y radios censales 2022", a$nombre),
         subtitle = sprintf(paste0(if (BUFFER > 0) sprintf("linea roja continua: union sin buffer (%s km2).\n", fmt(round(km2(union_sb), 1))) else "",
                                   paste("limite (linea roja punteada) = perimetro EPH U calles (d = %s m)%s%s,\nmenos",
                                         "otros aglomerados: %s km2 (%s km2 recortados).\n%s")),
                            fmt(cc$d), if (SIN_PIX) "" else sprintf(" U pixeles MapBiomas %d (d = %s m)", ANIO, fmt(cp$d)), if (BUFFER > 0) sprintf(", mas un buffer de %g km", BUFFER / 1000) else "",
                            fmt(fila$km2_limite), fmt(fila$km2_recortado),
                            if (CAPAS) sprintf(paste("Gris: radios con al menos %g%% de su area o urbano dentro de la linea roja. Azul: sus",
                                                     "vecinos. Verde: al menos %g%% dentro de la linea roja punteada\n(relleno si no es gris ni azul;",
                                                     "borde verde si ademas es gris o azul: %s vecinos y %s de la union)."),
                                               100 * PARTE, 100 * PARTE_BUFFER, fmt(fila$vecinos_en_buffer), fmt(fila$union_en_buffer))
                            else sprintf("Radio del limite: %s. Vecinos: radios que tocan a los del limite.", REGLA_TXT)),
         caption = sprintf(paste0("Negro grueso: resultado final, ", if (CAPAS) sprintf("los radios con al menos %g%%%% de su area dentro de la linea roja punteada (sean grises, azules o verdes)", 100 * PARTE_BUFFER) else "los radios del limite", ".
Vino: urbano de MapBiomas %d. Punteado gris: perimetro de analisis (EPH). Puntos: sedes de gobierno local (BAHRA/IGN). Personas: censo 2022 por radio (paso 09)."), ANIO),
         x = NULL, y = NULL) +
    theme_minimal(base_size = 8) + theme(axis.text = element_blank(), panel.grid = element_blank(),
                                         legend.position = "bottom", legend.direction = "vertical",
                                         plot.caption = element_text(size = 6, colour = "grey40", hjust = 0))
  ggsave(file.path(d_out, "mapa.png"), p, width = 8.5, height = 9.4, dpi = 150, bg = "white")
  cat(sprintf("%-32s limite %8.1f km2 (recortado %6.1f) · %5d radios %9s pers. · vecinos %4d (%d con urbano) · %.0f s\n",
              s, km2_lim, fila$km2_recortado, fila$radios_limite, fmt(fila$personas_limite), fila$radios_vecinos,
              fila$vecinos_con_urbano, as.numeric(Sys.time() - t0, units = "secs")))
}
if (length(resumen)) {
  x <- do.call(rbind, resumen)
  f <- file.path(SAL, "resumen.csv")
  if (file.exists(f)) { v <- read.csv(f); if (identical(names(v), names(x))) x <- rbind(v[!v$slug %in% x$slug, ], x) }
  write.csv(x[order(match(x$slug, ag$slug)), ], f, row.names = FALSE, fileEncoding = "UTF-8")
}


# ---- HALLAZGOS.md del modo --capas: Salta como ejemplo, d usados, efecto del buffer, todos ------
# Todo sale de los resumen.csv (este y los de las otras corridas de Salta, si existen); nada a mano.
f <- file.path(SAL, "resumen.csv")
variantes_md <- function(fila) {
  # otras corridas del mismo aglomerado: carpetas outputs/<esta carpeta>_<algo> con ese slug (p. ej. Cordoba d500)
  dirs <- list.dirs(file.path(RPIPE, "outputs"), recursive = FALSE)
  dirs <- dirs[startsWith(basename(dirs), paste0(basename(SAL), "_")) & file.exists(file.path(dirs, fila$slug, "mapa.png"))]
  if (!length(dirs)) return(NULL)
  filas <- lapply(dirs, function(d) { x <- read.csv(file.path(d, "resumen.csv"), check.names = FALSE); x[x$slug == fila$slug, ] })
  out <- c(sprintf("Versiones de %s con otros d (las dos percolaciones al mismo d):", fila$nombre), "",
           "| version | d calles (m) | d pixeles (m) | radios final | personas | km2 |", "|---|---:|---:|---:|---:|---:|",
           sprintf("| principal | %s | %s | %s | %s | %s |", fmt(fila$d_calles), fmt(fila$d_pixeles), fmt(fila$radios_final),
                   fmt(fila$personas_final), fmt(fila$km2_final)),
           unlist(Map(function(d, x) sprintf("| %s | %s | %s | %s | %s | %s |", sub(".*_", "", basename(d)), fmt(x$d_calles),
                                              fmt(x$d_pixeles), fmt(x$radios_final), fmt(x$personas_final), fmt(x$km2_final)),
                      dirs, filas)), "")
  c(out, unlist(lapply(dirs, function(d) c(sprintf("![%s, %s](../%s/%s/mapa.png)", fila$nombre, sub(".*_", "", basename(d)),
                                                    basename(d), fila$slug), ""))))
}
if (CAPAS && file.exists(f)) {
  r <- read.csv(f, check.names = FALSE, encoding = "UTF-8")
  r <- r[order(match(r$slug, ag$slug)), ]
  if (length(MOSTRAR) && any(nzchar(MOSTRAR))) r <- r[r$slug %in% MOSTRAR, ]
  ej <- if ("salta" %in% r$slug) "salta" else r$slug[1]
  e <- r[r$slug == ej, ]
  llega <- function(res, w) { d <- res$d_cubre99[res$slug == w]; length(d) && !is.na(d) }
  d_txt <- function(d, ok) if (ok) fmt(d) else sprintf("%s (no llega al 99%%)", fmt(d))
  rel <- function(...) file.path("..", ...)   # rutas relativas desde outputs/<esta carpeta>/
  # efecto del buffer en el ejemplo: las corridas guardadas de ese aglomerado
  otras <- c("limite_final", sprintf("limite_final_b%dkm", c(5, 10, 15)))
  comp <- do.call(rbind, lapply(otras, function(o) {
    fo <- file.path(RPIPE, "outputs", o, "resumen.csv")
    if (!file.exists(fo)) return(NULL)
    x <- read.csv(fo, check.names = FALSE); x <- x[x$slug == ej, ]
    if (!nrow(x)) return(NULL)
    data.frame(buffer = if (is.null(x$buffer_m)) 0 else x$buffer_m, km2 = x$km2_limite, radios = x$radios_limite,
               personas = x$personas_limite, km2_radios = x$km2_radios_limite)
  }))
  capas_otras <- do.call(rbind, lapply(c(10, 15), function(k) {
    fo <- file.path(RPIPE, "outputs", sprintf("limite_final_b%dkm_capas%g", k, 100 * PARTE_BUFFER), "resumen.csv")
    if (!file.exists(fo)) return(NULL)
    x <- read.csv(fo, check.names = FALSE); x <- x[x$slug == ej, ]
    if (!nrow(x)) return(NULL)
    data.frame(buffer = k, km2 = x$km2_limite, verdes = x$radios_buffer_solo, personas_verdes = x$personas_buffer_solo,
               km2_verdes = x$km2_radios_buffer_solo, en_buffer = x$radios_en_buffer, personas_en_buffer = x$personas_en_buffer)
  }))
  # ---- radios de cada aglomerado por regla, en el orden en que entran (buffer, azules, anillos, vecinos, huecos) ----
  # Salen de <aglomerado>/limite.gpkg (capas radios y final). La marca de hueco no se exporta en las corridas viejas y
  # la etiqueta conjunto de un hueco puede ser "vecino" o "union": el hueco se deduce (esta en el final sin otra regla).
  capas_de <- function(s, vec_u, u_entra = FALSE, vb = NA) {
    gp <- file.path(SAL, s, "limite.gpkg")
    rr <- st_transform(st_read(gp, "radios", quiet = TRUE), 3857)
    fi <- st_union(st_make_valid(st_transform(st_read(gp, "final", quiet = TRUE), 3857)))
    en_f <- lengths(st_intersects(st_point_on_surface(st_make_valid(st_geometry(rr))), fi)) > 0
    b <- function(x) if (is.null(x)) rep(FALSE, nrow(rr)) else x %in% TRUE
    e_buf <- b(rr$en_buffer)
    gfuera <- u_entra & b(rr$en_union) & !e_buf
    vfuera <- (vec_u | (!is.na(vb) & rr$share_limite > vb)) & b(rr$vecino) & !e_buf & !gfuera
    e6 <- e_buf | gfuera | vfuera
    e7 <- (b(rr$anillo) | b(rr$anillo_vecino)) & !e6
    e7v <- (b(rr$vecino_anillo) | rr$conjunto %in% "vecino_denso") & !e6 & !e7
    hu <- en_f & !(e6 | e7 | e7v)
    if (any(!en_f & (e6 | e7 | e7v))) warning(s, ": hay radios de las reglas fuera de la capa final")
    P <- function(m) sum(rr$personas[m], na.rm = TRUE); K <- function(m) round(sum(rr$km2[m], na.rm = TRUE), 1)
    data.frame(slug = s, r_buf = sum(e_buf), p_buf = P(e_buf), k_buf = K(e_buf), r_gf = sum(gfuera), p_gf = P(gfuera),
               k_gf = K(gfuera), r_vf = sum(vfuera), p_vf = P(vfuera),
               k_vf = K(vfuera), r_an = sum(e7), p_an = P(e7), r_va = sum(e7v), p_va = P(e7v), r_hu = sum(hu), p_hu = P(hu),
               r_tot = sum(en_f))
  }
  vu <- if (is.null(r$vecinos_union)) rep(FALSE, nrow(r)) else as.logical(r$vecinos_union) %in% TRUE
  VU <- any(vu)
  ue <- if (is.null(r$union_entra)) rep(FALSE, nrow(r)) else as.logical(r$union_entra) %in% TRUE
  UE <- any(ue)
  ait <- if (is.null(r$anillo_iter_m)) rep(ANILLO, nrow(r)) else r$anillo_iter_m
  vb <- if (is.null(r$vecinos_buffer)) rep(NA, nrow(r)) else r$vecinos_buffer
  VB <- any(!is.na(vb)); VU <- VU || VB
  cap <- do.call(rbind, Map(capas_de, r$slug, vu, ue, vb))
  malos <- cap$slug[cap$r_tot != r$radios_final]
  if (length(malos)) warning("la suma de las reglas no da radios_final en: ", paste(malos, collapse = ", "))
  ce <- cap[cap$slug == ej, ]

  # --comparar <carpeta>: otra corrida de 35, para la tabla de cambios
  COMPARAR <- arg("--comparar", "")
  cmp <- NULL
  if (nzchar(COMPARAR)) {
    fo <- file.path(RPIPE, "outputs", COMPARAR, "resumen.csv")
    if (file.exists(fo)) {
      x <- read.csv(fo, check.names = FALSE, encoding = "UTF-8")
      cmp <- x[match(r$slug, x$slug), c("radios_final", "personas_final", "km2_final")]
      if (anyNA(cmp$radios_final)) { warning(COMPARAR, " no tiene todos los aglomerados: no se compara"); cmp <- NULL }
    } else warning("no existe ", fo)
  }
  a_ <- args; i_ <- match("--comparar", a_); if (!is.na(i_)) a_ <- a_[-c(i_, i_ + 1)]
  cmd <- paste(c("Rscript Rpipe/scripts/35_limite_final.R", a_[a_ != "--solo-texto"]), collapse = " ")
  pct <- function(x) sprintf("%g%%", 100 * x)
  d_txt2 <- function(d, res, w) if (COBERTURA < 0.99) fmt(d) else d_txt(d, llega(res, w))
  rp <- function(n, p) sprintf("%s (%s)", fmt(n), fmt(p))
  var_pct <- function(a, b) sprintf("%+.1f%%", 100 * (b / a - 1))
  tot <- function(x) fmt(round(sum(x), 1))
  o3 <- if (VU) head(order(-cap$k_vf / r$km2_final), 3) else integer(0)

  L <- c(sprintf("# Limite de cada aglomerado: union%s, buffer de %g km y anillo de %g km%s", if (VU) " con sus vecinos" else "",
                 BUFFER / 1000, ANILLO / 1000, if (any(ait != ANILLO)) sprintf(" (despues, %g km alrededor de cada radio agregado)", ait[1] / 1000) else ""), "",
    sprintf("Corrida `%s`, generada el %s con:", basename(SAL), format(Sys.Date())), "", "```", cmd, "```", "",
    paste("Exploratorio: ningun numero es cifra del proyecto. Todo sale de `resumen.csv` y de `<aglomerado>/limite.gpkg`",
          "(capas `radios` y `final`); nada esta escrito a mano."), "",

    "## Hallazgos", "",
    sprintf("- **Resultado (%d aglomerados):** %s radios, %s personas, %s km2.", nrow(r), fmt(sum(r$radios_final)),
            fmt(sum(r$personas_final)), tot(r$km2_final)),
    if (!is.null(cmp)) sprintf(paste("- **Contra `%s`:** radios %s -> %s; personas %s -> %s (%s); km2 %s -> %s (%s)."),
                               COMPARAR, fmt(sum(cmp$radios_final)), fmt(sum(r$radios_final)), fmt(sum(cmp$personas_final)),
                               fmt(sum(r$personas_final)), var_pct(sum(cmp$personas_final), sum(r$personas_final)),
                               tot(cmp$km2_final), tot(r$km2_final), var_pct(sum(cmp$km2_final), sum(r$km2_final))),
    if (VU) sprintf(paste("- **Azules fuera del buffer** (vecinos de primer grado de la union que no estan %s en el buffer;",
                          "entran por %s): %s radios, %s personas, %s km2 de radios. Son el %s de las personas",
                          "y el %s del area del resultado: casi todo campo pegado a la union."),
                    pct(PARTE_BUFFER), if (VB) { v1 <- vb[!is.na(vb)][1]; sprintf("`--vecinos-buffer %g`, porque tienen %s en el buffer", v1, if (v1 == 0) "alguna parte" else sprintf("mas del %g%% de su area", 100 * v1)) } else "`--vecinos-union`", fmt(sum(cap$r_vf)), fmt(sum(cap$p_vf)), tot(cap$k_vf),
                    sprintf("%.2f%%", 100 * sum(cap$p_vf) / sum(r$personas_final)), sprintf("%.1f%%", 100 * sum(cap$k_vf) / sum(r$km2_final))),
    if (VU) sprintf("- **Donde mas area suman:** %s.",
                    paste(sprintf("%s, %s radios, %s personas, %s km2 (%.0f%% de su area final)", r$nombre[o3], fmt(cap$r_vf[o3]),
                                  fmt(cap$p_vf[o3]), fmt(cap$k_vf[o3]), 100 * cap$k_vf[o3] / r$km2_final[o3]), collapse = "; ")),
    if (UE) sprintf(paste("- **Grises fuera del buffer** (radios de la union que no estan %s en el buffer; entran por",
                          "`--union-entra`): %s radios, %s personas, %s km2 de radios."), pct(PARTE_BUFFER), fmt(sum(cap$r_gf)),
                    fmt(sum(cap$p_gf)), tot(cap$k_gf)),
    if (RELLENAR) sprintf("- **Huecos rellenados:** %s radios (%s personas). %s.", fmt(sum(cap$r_hu)), fmt(sum(cap$p_hu)),
                          if (any(cap$r_hu > 0)) paste(sprintf("%s: %s", r$nombre[cap$r_hu > 0], fmt(cap$r_hu[cap$r_hu > 0])), collapse = "; ") else "Ninguno"),
    "",

    sprintf("## El metodo, con %s como ejemplo", e$nombre), "",
    "### 1. Perimetro EPH y percolacion", "",
    "- **Perimetro de analisis EPH** (paso 07): el perimetro con el que trabaja el proyecto. Entra entero.",
    sprintf(paste("- **Ciudad de calles** (paso 30): percolacion de las intersecciones de calles de Overture (Arcaute et al.",
                  "2015). Dos intersecciones se unen si estan a menos de *d* metros; *d* es el menor con el que la ciudad cubre",
                  "el %s del perimetro EPH%s. En %s, **d = %s m**."), pct(COBERTURA),
            if (COBERTURA < 0.99) " (se usa la menor capa guardada con *d* igual o mayor)" else "", e$nombre,
            d_txt2(e$d_calles, res_c, e$ventana)),
    if (SIN_PIX) "- **Sin ciudad de pixeles** (`--sin-pixeles`): MapBiomas no entra en la union." else
      sprintf(paste("- **Ciudad de pixeles** (paso 33): la misma percolacion sobre el urbano de MapBiomas %d (30 m; City",
                    "Clustering Algorithm, Rozenfeld et al. 2008), con el mismo criterio de *d*. En %s, **d = %s m**."), ANIO,
              e$nombre, d_txt2(e$d_pixeles, res_p, e$ventana)),
    "", sprintf("![curva de la percolacion de calles](%s)", rel("percolacion", e$ventana, "curva.png")), "",

    "### 2. La union (linea roja continua)", "",
    sprintf(paste("%s. Se le quita lo que cae dentro del perimetro EPH de otro aglomerado, para que ningun radio quede en dos.",
                  "En %s: **%s km2** (el perimetro EPH solo: %s km2)."),
            if (SIN_PIX) "Perimetro EPH U ciudad de calles" else "Perimetro EPH U ciudad de calles U ciudad de pixeles",
            e$nombre, fmt(e$km2_union_sin_buffer), fmt(e$km2_eph)), "",
    if (BUFFER_PERC > 0) c(sprintf(paste("**Suavizado:** la ciudad de %s se agranda **%g km** antes de unirla con el perimetro",
                                         "EPH, para que la union no tenga dientes."),
                                   if (SIN_PIX) "calles" else "calles y la de pixeles", BUFFER_PERC / 1000), "") else NULL,
    if (CORTE_PROV) c(paste("**Corte provincial (duro):** el aglomerado solo toma las provincias de su perimetro EPH (las que tienen",
                            "al menos 1% de sus personas). Los limites provinciales salen de disolver los radios del censo, asi que",
                            "coinciden exactamente con los radios. Por eso Parana no toma la orilla santafesina, ni Resistencia",
                            "la correntina, ni Rosario la entrerriana."), "") else NULL,
    if (MAS_CERCANO) c(paste("**Cada radio a su aglomerado mas cercano:** un radio va al aglomerado cuyo perimetro EPH esta mas",
                             "cerca de su punto interior. Resuelve los aglomerados vecinos de la misma provincia (La Plata y Gran",
                             "Buenos Aires) y garantiza que ningun radio quede en dos aglomerados."), "") else NULL,
    if (SECUENCIAL) c(paste("**Orden:** los aglomerados se procesan del perimetro EPH mas chico al mas grande, y cada uno descuenta",
                            "el resultado final de los ya procesados (radios y poligono): La Plata se resuelve antes que Gran Buenos",
                            "Aires, que empieza con La Plata ya recortado. En los mapas, lo de otros aglomerados aparece tapado en",
                            "blanco."), "") else NULL,

    sprintf("### 3. El buffer de %g km (linea roja punteada)", BUFFER / 1000), "",
    sprintf("Alrededor de la union, %g km de margen, con los mismos cortes. Es la zona de busqueda. En %s: **%s km2**.",
            BUFFER / 1000, e$nombre, fmt(e$km2_limite)), "",

    "### 4. Radios censales 2022: buffer y vecinos de la union", "",
    sprintf("- **Gris**: radios con al menos %s de su area, o con urbano de MapBiomas, dentro de la union.", pct(PARTE)),
    "- **Azul**: sus vecinos de primer grado (los radios que tocan a los grises).",
    sprintf("- **Verde**: radios con al menos %s de su area en el buffer que no son grises ni azules.", pct(PARTE_BUFFER)),
    "- No entra ningun radio con la mitad o mas de su area en el perimetro de otro aglomerado.", "",
    if (VU || UE) sprintf(paste("**Que entra:** los radios con al menos %s de su area en el buffer y, ademas, **todos los %s**,",
                                "esten o no en el buffer (%s)."), pct(PARTE_BUFFER),
                          paste(c(if (UE) "grises", if (VU) "azules"), collapse = " y "),
                          paste(c(if (UE) "`--union-entra`", if (VU) "`--vecinos-union`"), collapse = ", ")) else
      sprintf(paste("**Que entra:** los radios con al menos %s de su area en el buffer, sean grises, azules o verdes. Un azul",
                    "que no esta %s en el buffer no entra."), pct(PARTE_BUFFER), pct(PARTE_BUFFER)), "",
    sprintf(paste("En %s: %s grises (%s personas), %s azules (%s personas) y %s verdes (%s personas). Al menos %s en el",
                  "buffer: %s radios (%s personas).%s"),
            e$nombre, fmt(e$radios_limite), fmt(e$personas_limite), fmt(e$radios_vecinos), fmt(e$personas_vecinos),
            fmt(e$radios_buffer_solo), fmt(e$personas_buffer_solo), pct(PARTE_BUFFER), fmt(ce$r_buf), fmt(ce$p_buf),
            paste0(if (UE) sprintf(" Grises fuera del buffer que entran igual: %s radios, %s personas, %s km2.", fmt(ce$r_gf),
                                   fmt(ce$p_gf), fmt(ce$k_gf)) else "",
                   if (VU) sprintf(" Azules fuera del buffer que entran igual: %s radios, %s personas, %s km2.", fmt(ce$r_vf),
                                   fmt(ce$p_vf), fmt(ce$k_vf)) else "")), "",

    if (ANILLO > 0) c(sprintf("### 5. Anillos urbanos de %g km (linea naranja punteada)", ANILLO / 1000), "",
      sprintf(paste("Lo que el buffer no captura. Los radios que no estan al menos %s en el buffer pero tienen al menos %s de su",
                    "area en los %g km siguientes y mas de **%g hab/km2** entran (naranja), y tambien sus vecinos de primer grado",
                    "con mas de %g hab/km2 (amarillo). Alrededor de cada radio agregado se abre otro anillo de %g km y se repite",
                    "hasta que no aparecen radios nuevos (como mucho %d rondas), siempre con los mismos cortes. En %s: %s",
                    "radios de los anillos (%s personas) y %s vecinos urbanos (%s personas), en %s ronda(s)."),
              pct(PARTE_BUFFER), pct(PARTE), ANILLO / 1000, DENS, DENS, ait[r$slug == ej] / 1000, MAX_RONDAS, e$nombre,
              fmt(e$radios_anillo), fmt(e$personas_anillo), fmt(e$radios_anillo_vecino), fmt(e$personas_anillo_vecino),
              fmt(e$rondas_anillo)), "",
      if (VEC_ANILLO) c(sprintf(paste("**Vecinos de los radios agregados (violeta):** al terminar las rondas, cada radio agregado por",
                                      "los anillos suma sus vecinos de primer grado, de cualquier densidad, una sola vez. En %s: %s",
                                      "radios (%s personas)."), e$nombre, fmt(e$radios_vecino_anillo), fmt(e$personas_vecino_anillo)),
                        "") else NULL) else NULL,

    if (RELLENAR) c("### 6. Relleno de huecos", "",
      sprintf(paste("Los radios encerrados por el resultado (al menos %s de su area en el poligono sin agujeros, despues de un",
                    "cierre de %g m) entran. Las islas quedan como estan. En %s: %s radios (%s personas)."),
              pct(PARTE_BUFFER), CERRAR, e$nombre, fmt(ce$r_hu), fmt(ce$p_hu)), "") else NULL,

    "### Limite final (linea negra gruesa)", "",
    sprintf("La disolucion de todos los radios que entraron. En %s: **%s radios, %s personas, %s km2**.", e$nombre,
            fmt(e$radios_final), fmt(e$personas_final), fmt(e$km2_final)), "",
    sprintf("![%s](%s/mapa.png)", e$nombre, ej), "",

    if (!SIN_PIX && !is.null(comp) && nrow(comp)) c("### Que cambia con el tamano del buffer", "",
      sprintf(paste("En %s, en corridas anteriores con la regla de radios inclusiva (al menos 10%% del area o urbano dentro del",
                    "limite), segun el buffer alrededor de la union:"), e$nombre), "",
      "| buffer | limite (km2) | radios | personas | km2 de esos radios |", "|---:|---:|---:|---:|---:|",
      sprintf("| %g km | %s | %s | %s | %s |", comp$buffer / 1000, fmt(comp$km2), fmt(comp$radios), fmt(comp$personas),
              fmt(comp$km2_radios)), "") else NULL,

    "## Radios por regla", "",
    sprintf("Radios (personas). Cada radio se cuenta en la primera regla que lo hace entrar, asi que las columnas suman el final."),
    "",
    paste0("| aglomerado | al menos ", pct(PARTE_BUFFER), " en el buffer | ", if (UE) "grises fuera del buffer | ", if (VU) "azules fuera del buffer | ",
           if (ANILLO > 0) "anillos | vecinos de los anillos | ", if (RELLENAR) "huecos | ", "**final: radios** | **personas** | **km2** |"),
    paste0("|---|---:|", if (UE) "---:|", if (VU) "---:|", if (ANILLO > 0) "---:|---:|", if (RELLENAR) "---:|", "---:|---:|---:|"),
    sprintf("| %s | %s | %s%s%s%s**%s** | **%s** | **%s** |", r$nombre, rp(cap$r_buf, cap$p_buf),
            if (UE) paste0(rp(cap$r_gf, cap$p_gf), sprintf(", %s km2 | ", fmt(cap$k_gf))) else "",
            if (VU) paste0(rp(cap$r_vf, cap$p_vf), sprintf(", %s km2 | ", fmt(cap$k_vf))) else "",
            if (ANILLO > 0) sprintf("%s | %s | ", rp(cap$r_an, cap$p_an), rp(cap$r_va, cap$p_va)) else "",
            if (RELLENAR) sprintf("%s | ", rp(cap$r_hu, cap$p_hu)) else "",
            fmt(r$radios_final), fmt(r$personas_final), fmt(r$km2_final)),
    sprintf("| **Total** | %s | %s%s%s%s**%s** | **%s** | **%s** |", rp(sum(cap$r_buf), sum(cap$p_buf)),
            if (UE) paste0(rp(sum(cap$r_gf), sum(cap$p_gf)), sprintf(", %s km2 | ", tot(cap$k_gf))) else "",
            if (VU) paste0(rp(sum(cap$r_vf), sum(cap$p_vf)), sprintf(", %s km2 | ", tot(cap$k_vf))) else "",
            if (ANILLO > 0) sprintf("%s | %s | ", rp(sum(cap$r_an), sum(cap$p_an)), rp(sum(cap$r_va), sum(cap$p_va))) else "",
            if (RELLENAR) sprintf("%s | ", rp(sum(cap$r_hu), sum(cap$p_hu))) else "",
            fmt(sum(r$radios_final)), fmt(sum(r$personas_final)), tot(r$km2_final)), "",

    if (!is.null(cmp)) c(sprintf("## Cambios contra `%s`", COMPARAR), "",
      "| aglomerado | radios antes | radios ahora | personas antes | personas ahora | km2 antes | km2 ahora | km2 |",
      "|---|---:|---:|---:|---:|---:|---:|---:|",
      sprintf("| %s | %s | %s | %s | %s | %s | %s | %s |", r$nombre, fmt(cmp$radios_final), fmt(r$radios_final),
              fmt(cmp$personas_final), fmt(r$personas_final), fmt(cmp$km2_final), fmt(r$km2_final),
              var_pct(cmp$km2_final, r$km2_final)),
      if (SECUENCIAL) c("", paste("Un aglomerado puede perder personas aunque gane radios: con `--secuencial` los aglomerados mas",
                                  "chicos se procesan antes y, si crecen, toman radios que antes eran del mas grande (La Plata",
                                  "de Gran Buenos Aires).")) else NULL, "") else NULL,

    "## Areas", "",
    "| aglomerado | union (km2) | limite con buffer (km2) | recortado por otros (km2) | final (km2) |", "|---|---:|---:|---:|---:|",
    sprintf("| %s | %s | %s | %s | %s |", r$nombre, fmt(r$km2_union_sin_buffer), fmt(r$km2_limite), fmt(r$km2_recortado),
            fmt(r$km2_final)), "",
    "La union es la ya recortada por otros aglomerados, la misma que la linea roja.", "",

    "## Los d de cada aglomerado", "",
    if (SIN_PIX) c("| aglomerado | d calles (m) |", "|---|---:|",
                   sprintf("| %s | %s |", r$nombre, mapply(function(d, w) d_txt2(d, res_c, w), r$d_calles, r$ventana))) else
      c("| aglomerado | d calles (m) | d pixeles (m) |", "|---|---:|---:|",
        sprintf("| %s | %s | %s |", r$nombre, mapply(function(d, w) d_txt2(d, res_c, w), r$d_calles, r$ventana),
                mapply(function(d, w) d_txt2(d, res_p, w), r$d_pixeles, r$ventana))), "",
    if (COBERTURA >= 0.99) c(sprintf("Cuando la percolacion no llega a cubrir el 99%% a %g m, entra su ciudad a %g m.", D_MAX, D_MAX), "") else NULL,
    "## Por aglomerado", "")
  for (i in seq_len(nrow(r))) {
    L <- c(L, sprintf("### %s", r$nombre[i]), "",
           sprintf(paste("Calles a d = %s m%s. Union %s km2, limite con buffer %s km2 (%s km2 recortados por otros aglomerados).",
                         "Al menos %s en el buffer: %s radios (%s personas)%s%s%s. **Final: %s radios, %s personas, %s km2.**"),
                   d_txt2(r$d_calles[i], res_c, r$ventana[i]),
                   if (SIN_PIX) "" else sprintf(", pixeles a d = %s m", d_txt2(r$d_pixeles[i], res_p, r$ventana[i])),
                   fmt(r$km2_union_sin_buffer[i]), fmt(r$km2_limite[i]), fmt(r$km2_recortado[i]), pct(PARTE_BUFFER),
                   fmt(cap$r_buf[i]), fmt(cap$p_buf[i]),
                   if (VU) sprintf("; azules fuera del buffer: %s (%s personas, %s km2)", fmt(cap$r_vf[i]), fmt(cap$p_vf[i]),
                                   fmt(cap$k_vf[i])) else "",
                   if (ANILLO > 0) sprintf("; anillos: %s (%s personas), en %s ronda(s); vecinos de los anillos: %s (%s personas)",
                                           fmt(cap$r_an[i]), fmt(cap$p_an[i]), fmt(r$rondas_anillo[i]), fmt(cap$r_va[i]),
                                           fmt(cap$p_va[i])) else "",
                   if (RELLENAR) sprintf("; huecos: %s (%s personas)", fmt(cap$r_hu[i]), fmt(cap$p_hu[i])) else "",
                   fmt(r$radios_final[i]), fmt(r$personas_final[i]), fmt(r$km2_final[i])), "",
           sprintf("![%s](%s/mapa.png)", r$nombre[i], r$slug[i]), "",
           variantes_md(r[i, ]),
           sprintf(paste("Radios: `%s/radios.csv` (columnas `conjunto`, `en_union`, `vecino`, `en_buffer`, `anillo`,",
                         "`anillo_vecino`, `vecino_anillo`) y `%s/limite.gpkg` (capas `union_sin_buffer`, `limite`, `final`, `radios`)."),
                   r$slug[i], r$slug[i]), "")
  }
  L <- c(L, "## Limitaciones", "",
         sprintf("- La union hereda los supuestos de la percolacion (paso 30%s) y del perimetro de analisis.", if (SIN_PIX) "" else " y 33"),
         "- La regla gris es inclusiva: radios rurales grandes entran si tienen un poco de construido dentro de la union.",
         if (VU) paste("- Los azules entran sin mirar el buffer ni su densidad: un radio rural grande pegado a la union suma mucha",
                       "area y poca gente (ver Hallazgos). Si eso no se quiere, hace falta un tope de area o un piso de densidad.") else NULL,
         paste("- Al recortar por el perimetro de otro aglomerado pueden quedar islas: pedazos del buffer en huecos de ese",
               "perimetro, con algun radio suelto (La Plata, del lado de Gran Buenos Aires). Conviene revisarlos a mano."),
         if ("ushuaia__rio_grande" %in% r$slug) "- Fuera del cuadrado del paso 29 (Rio Grande) no hay MapBiomas recortado: ahi los radios entran solo por area." else NULL,
         "- Personas: censo 2022 por radio (paso 09, copia CEUR-CONICET de los datos del INDEC).")
  writeLines(enc2utf8(L), file.path(SAL, "HALLAZGOS.md"), useBytes = TRUE)
  cat("HALLAZGOS.md escrito\n")
}
if (!CAPAS && file.exists(f)) {
  r <- read.csv(f, check.names = FALSE, encoding = "UTF-8")
  r <- r[order(match(r$slug, ag$slug)), ]
  if (length(MOSTRAR) && any(nzchar(MOSTRAR))) r <- r[r$slug %in% MOSTRAR, ]
  L <- c("# Limite final de cada aglomerado y sus radios censales 2022", "",
    sprintf(paste("Generado por `Rpipe/scripts/35_limite_final.R` el %s. Exploratorio: ningun numero es cifra del",
                  "proyecto. Todo sale de `resumen.csv` y de `<aglomerado>/radios.csv`."), format(Sys.Date())), "",
    "## Metodo, paso a paso", "",
    paste("Una zona segura: el limite junta todo lo que alguno de los metodos considera aglomerado y los radios se",
          "eligen con un criterio inclusivo; despues se agrega un anillo de vecinos para ver que el entorno quede cubierto."), "",
    sprintf(paste("1. **Limite.** Union del perimetro de analisis EPH (entero), la ciudad por percolacion de calles al d",
                  "que cubre el 99%% del EPH y la ciudad por percolacion de pixeles de MapBiomas %d al d que cubre el 99%%",
                  "del EPH. Si una percolacion no llega al 99%% a %g m, entra su ciudad a %g m."), ANIO, D_MAX, D_MAX),
    if (BUFFER > 0) sprintf(paste("   Despues, un **buffer de %g km** alrededor de esa union, como margen de seguridad",
                                  "(antes de recortar y de elegir radios)."), BUFFER / 1000) else NULL,
    paste("2. **Recorte.** Se le quita lo que cae dentro del perimetro EPH de otro aglomerado, para que ningun radio quede",
          "en dos aglomerados."),
    sprintf("3. **Radios del limite.** Los radios 2022 con %s%s.", REGLA_TXT,
            if (SOLO_AREA) "" else sprintf(" (de %d, al menos una celda)", ANIO)),
    "4. **Vecinos.** Los radios que tocan a los del limite: un anillo, para revisar que el entorno quede cubierto.",
    paste("En 3 y 4 no entran los radios con la mitad o mas de su area en el perimetro de otro aglomerado. Gran Buenos",
          "Aires usa la ventana de 100 km."), "",
    "## Resumen", "",
    paste("| aglomerado | d calles (m) | d pixeles (m) | perimetro EPH (km2) | limite (km2) | recortado (km2) |",
          "radios del limite | personas | km2 de esos radios | vecinos | personas vecinos | vecinos con urbano |"),
    "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    sprintf("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |", r$nombre, fmt(r$d_calles), fmt(r$d_pixeles),
            fmt(r$km2_eph), fmt(r$km2_limite), fmt(r$km2_recortado), fmt(r$radios_limite), fmt(r$personas_limite),
            fmt(r$km2_radios_limite), fmt(r$radios_vecinos), fmt(r$personas_vecinos), fmt(r$vecinos_con_urbano)),
    "", sprintf("Total: %s radios en los limites (%s personas) y %s vecinos (%s personas).",
                fmt(sum(r$radios_limite)), fmt(sum(r$personas_limite)), fmt(sum(r$radios_vecinos)),
                fmt(sum(r$personas_vecinos))), "",
    "## Por aglomerado", "")
  for (i in seq_len(nrow(r))) {
    L <- c(L, sprintf("### %s", r$nombre[i]), "",
           sprintf(paste("Limite de %s km2 (perimetro EPH: %s km2; %s km2 recortados por otros aglomerados), con la ciudad de",
                         "calles a d = %s m y la de pixeles a d = %s m. **%s radios** (%s personas, %s km2) y **%s vecinos**",
                         "(%s personas, %s km2; %s con urbano de MapBiomas, %s km2 de urbano)."),
                   fmt(r$km2_limite[i]), fmt(r$km2_eph[i]), fmt(r$km2_recortado[i]), fmt(r$d_calles[i]), fmt(r$d_pixeles[i]),
                   fmt(r$radios_limite[i]), fmt(r$personas_limite[i]), fmt(r$km2_radios_limite[i]), fmt(r$radios_vecinos[i]),
                   fmt(r$personas_vecinos[i]), fmt(r$km2_radios_vecinos[i]), fmt(r$vecinos_con_urbano[i]),
                   fmt(r$urbano_vecinos_km2[i])), "",
           sprintf("![limite final](%s/mapa.png)", r$slug[i]), "",
           sprintf("La lista de radios esta en `%s/radios.csv` (columna `conjunto`: limite o vecino) y en `%s/limite.gpkg`.",
                   r$slug[i], r$slug[i]), "")
  }
  L <- c(L, "## Limitaciones", "",
         "- El limite hereda los supuestos de las percolaciones (pasos 30 y 33) y del perimetro de analisis.",
         "- El criterio de radios es inclusivo a proposito: radios rurales grandes entran si tienen un poco de construido dentro del limite.",
         "- Fuera del cuadrado del paso 29 (Rio Grande) no hay MapBiomas recortado: ahi los radios entran solo por area.",
         "- Personas: censo 2022 por radio (paso 09, copia CEUR-CONICET de los datos del INDEC).")
  writeLines(enc2utf8(L), file.path(SAL, "HALLAZGOS.md"), useBytes = TRUE)
  cat("HALLAZGOS.md escrito\n")
}
