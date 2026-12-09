# -*- coding: utf-8 -*-
# Paso 35c · Una vuelta extra de bahias sobre los limites finales ya terminados (nuevo, 2026-12-09, Jonathan).
# Exploratorio: ningun numero es cifra del proyecto.
#
# Para que: cerrar muescas del borde como la de Arroyo Seco (radio 820847704, 43 % de su borde contra Gran Rosario),
# que el paso 35 deja afuera porque el corte del aglomerado mas cercano mide contra el limite final de San Nicolas.
# Hacerlo dentro del paso 35 (--bahias-extra) cambia a los aglomerados que se procesan despues (los anillos se recortan
# distinto: Jujuy perdia 4 radios urbanos de Perico cuando Salta tomaba sus bahias). Por eso va despues, sobre los
# limites ya terminados, y ningun radio que ya esta en un aglomerado se mueve.
#
# Regla: entra a un aglomerado el radio 2022 que
#   - toca su limite final y tiene al menos --umbral de su borde contra ese limite (banda de 30 m, como --borde-comun);
#   - no esta en el limite final de NINGUN aglomerado;
#   - es de una provincia del aglomerado (columna provincias de resumen.csv) y tiene menos de la mitad de su area en el
#     perimetro EPH de otro aglomerado.
# Una sola vuelta (con varias, las bahias se encadenan y entran pueblos enteros: Acebal, Uranga, Godoy). Si un radio
# califica para dos aglomerados va al de mayor parte de borde comun.
#
# ENTRADAS  outputs/<origen>/ (paso 35: resumen.csv, <slug>/limite.gpkg, <slug>/radios.csv)
#           outputs/compartir/<origen>/radios_<origen>.csv (35b: en_final por radio; si no esta, compartido/<origen>/), outputs/censos/radios_censos.gpkg (09),
#           raw/boundaries/aglomerados.gpkg (07)
# SALIDAS   outputs/<salida>/: copia de <origen> con los radios nuevos en las capas final y radios de cada limite.gpkg
#           (conjunto "hueco", bahia_extra = TRUE), radios.csv, resumen.csv (radios_final, personas_final, km2_final y
#           columnas bahias_extra, radios_bahia_extra, personas_bahia_extra) y bahias_extra.csv (los radios que entran)
#
# Uso: Rscript Rpipe/scripts/35c_bahias_extra.R [--origen limite_final_v18] [--salida limite_final_v20] [--umbral 0.4]

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages(library(sf))
sf_use_s2(FALSE)
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
SCRIPTS <- dirname(normalizePath(script, winslash = "/"))
RPIPE <- dirname(SCRIPTS)
source(file.path(SCRIPTS, "lib", "od.R"))   # utm()
args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) { i <- match(nombre, args); if (is.na(i) || i == length(args)) defecto else args[i + 1] }
ORIGEN <- arg("--origen", "limite_final_v18")
SALIDA <- arg("--salida", "limite_final_v20")
UMBRAL <- as.numeric(arg("--umbral", "0.4"))
# --densos N (2026-12-09, Jonathan): en lugar de bahias, entran los vecinos de primer grado de los radios del limite final
# con MAS de N hab/km2 (personas / area del radio), con las mismas exclusiones y una sola vuelta. Cierra el pedazo de
# Arroyo Seco (820847704, vecino de 820847713, 3.165 hab/km2) sin traer Fighiera (vecino de segundo grado)
DENSOS <- as.numeric(arg("--densos", NA))
O <- file.path(RPIPE, "outputs", ORIGEN); S <- file.path(RPIPE, "outputs", SALIDA)
RADIOS <- file.path(RPIPE, "outputs", "censos", "radios_censos.gpkg")

res <- read.csv(file.path(O, "resumen.csv"), check.names = FALSE, encoding = "UTF-8")
ft <- file.path(RPIPE, "outputs", "compartir", ORIGEN, sprintf("radios_%s.csv", ORIGEN))   # 35b
if (!file.exists(ft)) ft <- file.path(RPIPE, "compartido", ORIGEN, sprintf("radios_%s.csv", ORIGEN))   # copia en git
tab <- read.csv(ft, colClasses = c(cod = "character"))
en_algun_final <- unique(tab$cod[tab$en_final %in% c(TRUE, "TRUE")])
per <- st_read(file.path(RPIPE, "raw", "boundaries", "aglomerados.gpkg"), "perimetro", quiet = TRUE)
names(per)[1] <- "slug"

# 1. candidatos de cada aglomerado
cands <- list()
for (s in res$slug) {
  g <- file.path(O, s, "limite.gpkg")
  f4 <- st_read(g, "final", quiet = TRUE)
  c0 <- st_coordinates(st_centroid(st_geometry(f4)))
  crs <- utm(c0[1], c0[2])
  fin <- st_union(st_make_valid(st_transform(st_geometry(f4), crs)))
  zona <- st_transform(st_buffer(st_as_sfc(st_bbox(fin)), 5000), 4326)
  rad <- st_read(RADIOS, "radios_2022", quiet = TRUE, wkt_filter = st_as_text(zona))
  rad <- st_make_valid(st_transform(rad, crs))
  provs <- strsplit(as.character(res$provincias[res$slug == s]), ";")[[1]]
  toca <- lengths(st_intersects(rad, fin)) > 0
  if (!is.na(DENSOS)) {
    propios <- tab$cod[tab$aglomerado == s & tab$en_final %in% c(TRUE, "TRUE")]
    dens <- rad$personas / (as.numeric(st_area(rad)) / 1e6)
    dn <- rad$cod %in% propios & dens > DENSOS
    toca <- if (any(dn)) lengths(st_intersects(rad, rad[dn, ])) > 0 else toca & FALSE
  }
  c1 <- which(toca & !(rad$cod %in% en_algun_final) & rad$prov %in% provs)
  if (!length(c1)) next
  otros <- st_union(st_make_valid(st_transform(st_geometry(per[per$slug != s, ]), crs)))
  area <- as.numeric(st_area(rad[c1, ]))
  en_otro <- vapply(seq_along(c1), function(k) {
    x <- st_intersection(st_geometry(rad)[c1[k]], otros)
    if (length(x)) sum(as.numeric(st_area(x))) else 0
  }, 0) / area
  c1 <- c1[en_otro < 0.5]
  if (!length(c1)) next
  banda <- st_buffer(st_boundary(fin), 30)
  sh <- vapply(c1, function(i) {
    b <- st_boundary(st_geometry(rad)[i])
    sum(as.numeric(st_length(st_intersection(b, banda)))) / sum(as.numeric(st_length(b)))
  }, 0)
  ok <- if (is.na(DENSOS)) sh >= UMBRAL else rep(TRUE, length(c1))
  k <- c1[ok]
  if (length(k)) cands[[s]] <- data.frame(slug = s, cod = rad$cod[k], borde = round(sh[ok], 3),
                                          personas = rad$personas[k], km2 = round(as.numeric(st_area(rad[k, ])) / 1e6, 4))
}
cand <- do.call(rbind, cands)
# un radio que califica para dos aglomerados va al de mayor borde comun
cand <- cand[order(cand$cod, -cand$borde), ]
cand <- cand[!duplicated(cand$cod), ]

# 2. copia de la corrida de origen y radios nuevos en cada limite.gpkg
unlink(S, recursive = TRUE); dir.create(S)
invisible(file.copy(list.files(O, full.names = TRUE), S, recursive = TRUE))
res$bahias_extra <- if (is.na(DENSOS)) UMBRAL else NA; res$vecinos_densos_extra <- DENSOS; res$radios_bahia_extra <- 0L; res$personas_bahia_extra <- 0
for (s in unique(cand$slug)) {
  nv <- cand[cand$slug == s, ]
  g <- file.path(S, s, "limite.gpkg")
  f4 <- st_read(g, "final", quiet = TRUE)
  r4 <- st_read(g, "radios", quiet = TRUE)
  c0 <- st_coordinates(st_centroid(st_geometry(f4))); crs <- utm(c0[1], c0[2])
  rn <- st_read(RADIOS, "radios_2022", quiet = TRUE,
                query = sprintf("SELECT * FROM radios_2022 WHERE cod IN (%s)", paste0("'", nv$cod, "'", collapse = ",")))
  rn <- st_make_valid(rn)
  km2n <- as.numeric(st_area(st_transform(rn, crs))) / 1e6
  nuevo <- r4[0, ][seq_len(nrow(rn)), ]
  st_geometry(nuevo) <- st_geometry(st_transform(rn, st_crs(r4)))
  for (v in names(st_drop_geometry(r4))) nuevo[[v]] <- if (is.logical(r4[[v]])) FALSE else NA
  nuevo$cod <- rn$cod; nuevo$conjunto <- "hueco"; nuevo$hueco <- TRUE
  nuevo$personas <- rn$personas; nuevo$hogares <- rn$hogares; nuevo$viviendas <- rn$viviendas
  nuevo$km2 <- km2n; nuevo$densidad <- ifelse(km2n > 0, rn$personas / km2n, 0); nuevo$prov <- rn$prov
  r4$bahia_extra <- FALSE; nuevo$bahia_extra <- TRUE
  r4 <- rbind(r4[!(r4$cod %in% rn$cod), ], nuevo)
  fin <- st_union(st_make_valid(c(st_transform(st_geometry(f4), crs), st_transform(st_geometry(rn), crs))))
  i <- match(s, res$slug)
  res$radios_final[i] <- res$radios_final[i] + nrow(rn)
  res$personas_final[i] <- res$personas_final[i] + sum(rn$personas, na.rm = TRUE)
  res$km2_final[i] <- round(sum(as.numeric(st_area(fin))) / 1e6, 1)
  res$radios_bahia_extra[i] <- nrow(rn); res$personas_bahia_extra[i] <- sum(rn$personas, na.rm = TRUE)
  f4 <- st_sf(slug = s, radios = res$radios_final[i], personas = res$personas_final[i], km2 = round(res$km2_final[i], 2),
              geometry = st_transform(fin, 4326))
  st_write(f4, g, "final", quiet = TRUE, delete_layer = TRUE)
  st_write(r4, g, "radios", quiet = TRUE, delete_layer = TRUE)
  rc <- read.csv(file.path(S, s, "radios.csv"), colClasses = c(cod = "character"))
  rc$bahia_extra <- FALSE
  nc <- st_drop_geometry(nuevo)[, intersect(names(rc), names(nuevo))]
  rc <- rbind(rc[!(rc$cod %in% rn$cod), ], nc[, names(rc)])
  write.csv(rc, file.path(S, s, "radios.csv"), row.names = FALSE)
}
# la columna bahia_extra en todos los aglomerados (35b junta las capas radios de los 31)
for (s in setdiff(res$slug, cand$slug)) {
  g <- file.path(S, s, "limite.gpkg"); r4 <- st_read(g, "radios", quiet = TRUE); r4$bahia_extra <- FALSE
  st_write(r4, g, "radios", quiet = TRUE, delete_layer = TRUE)
  rc <- read.csv(file.path(S, s, "radios.csv"), colClasses = c(cod = "character")); rc$bahia_extra <- FALSE
  write.csv(rc, file.path(S, s, "radios.csv"), row.names = FALSE)
}
write.csv(res, file.path(S, "resumen.csv"), row.names = FALSE, fileEncoding = "UTF-8")
cand$nombre <- res$nombre[match(cand$slug, res$slug)]
write.csv(cand, file.path(S, "bahias_extra.csv"), row.names = FALSE, fileEncoding = "UTF-8")
cat(sprintf("%d radios entran en %d aglomerados (%s personas, %.1f km2 de radios). Salida: %s\n", nrow(cand),
            length(unique(cand$slug)), format(sum(cand$personas), big.mark = ","), sum(cand$km2), S))
