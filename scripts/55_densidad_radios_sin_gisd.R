# 55 · Densidad de los radios que GISD30 no ve (Jonathan, 2026-12-11)
#
# La densidad de los radios del visor (paso 11 -> 15) es personas / km2 urbanizado, y lo urbanizado sale de GISD30.
# Donde GISD30 no ve lo construido (el centro de Rio Cuarto, bajo arboles, ni en 2020) el radio no tiene km2
# urbanizados y su densidad queda indefinida (-1): el visor lo pinta en blanco y ninguna regla de densidad lo ve.
#
# Este paso la completa, precalculada en datos_v18/<slug>/radios.json, para que el motor la tenga al cargar:
#   radio PROPIO (su punto interior cae dentro del limite final v21 del aglomerado), con personas, de menos de
#   --area-max km2 (1: radios urbanos) y sin km2 urbanizados -> dens = personas / km2 del radio entero (INDEC).
# Marca esos radios con dg = 1 (densidad del radio entero). Los radios del aglomerado vecino que caen en el marco
# (Parana en el de Santa Fe, etc.) siguen en -1: no son de este aglomerado.
# Los percentiles del motor no cambian: solo cuentan radios con km2 urbanizados.
#
# Nucleo (campo nuc, 0/1): los --nucleo (5) radios propios mas densos de cada censo (personas / km2 del radio entero)
# y los radios propios que los tocan, de menos de --area-max km2. El motor (regla "core") los da por construidos
# desde el principio, antes de la regla 0: el centro denso de cada aglomerado queda construido aunque GISD30 no lo vea.
#
# Uso: Rscript Rpipe/scripts/55_densidad_radios_sin_gisd.R [--ciudades rio_cuarto_v18] [--area-max 1]
# ENTRADAS  docs/visor/datos_v18/<slug>/radios.json + radios_<anio>.geojson (paso 15),
#           outputs/limite_final_v21/para_paso24.gpkg (capas <aglomerado>_dissolve)
# SALIDAS   el mismo radios.json, con dens completada y el campo dg

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressMessages({ library(sf); library(jsonlite) })
sf_use_s2(FALSE)
args <- commandArgs(TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
B <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
DAT <- file.path(B, "docs", "visor", "datos_v18")
LIM <- file.path(B, "outputs", "limite_final_v21", "para_paso24.gpkg")
AMAX <- as.numeric(arg("--area-max", "1"))
NNUC <- as.integer(arg("--nucleo", "5"))

# un slug por aglomerado: el de la version de limite mas alta (los que muestra el visor)
ind <- fromJSON(file.path(DAT, "indice.json"), simplifyVector = FALSE)$ciudades
sl <- vapply(ind, function(c) c$slug, "")
base <- sub("_v[0-9]+$", "", sl); ver <- as.integer(sub(".*_v", "", sl))
slugs <- sl[ave(ver, base, FUN = function(v) v == max(v)) == 1]
pedidas <- arg("--ciudades"); if (!is.null(pedidas)) slugs <- intersect(slugs, strsplit(pedidas, ",")[[1]])
capas <- st_layers(LIM)$name

for (s in slugs) {
  b <- sub("_v[0-9]+$", "", s); capa <- paste0(b, "_dissolve")
  if (!capa %in% capas) { cat(sprintf("%-26s sin limite v21 (%s), se salta\n", s, capa)); next }
  lim <- st_union(st_transform(st_read(LIM, capa, quiet = TRUE), 4326))
  fj <- file.path(DAT, s, "radios.json"); R <- fromJSON(fj, simplifyVector = TRUE)
  res <- c()
  for (y in names(R)) {
    Y <- R[[y]]; n <- length(Y$cod)
    g <- st_read(file.path(DAT, s, sprintf("radios_%s.geojson", y)), quiet = TRUE)
    g <- g[order(g$i), ]
    if (nrow(g) != n) stop(sprintf("%s %s: %d poligonos y %d radios", s, y, nrow(g), n))
    pt <- st_point_on_surface(st_make_valid(g))
    propio <- lengths(st_within(pt, lim)) > 0
    sinurb <- (Y$construido + Y$abierto) <= 0
    dg <- if (is.null(Y$dg)) rep(0L, n) else as.integer(Y$dg)
    cand <- propio & sinurb & Y$personas > 0 & Y$area > 0 & Y$area < AMAX & (Y$dens < 0 | dg == 1)
    Y$dens[cand] <- round(Y$personas[cand] / Y$area[cand], 1)
    dg[cand] <- 1L; Y$dg <- dg
    # nucleo: los NNUC radios propios mas densos (radio entero) y sus vecinos propios de primer orden
    db <- ifelse(propio & Y$personas > 0 & Y$area > 0, Y$personas / Y$area, -1)
    top <- head(order(db, decreasing = TRUE), NNUC); top <- top[db[top] > 0]
    gm <- st_make_valid(st_geometry(g))
    toca <- unique(unlist(st_intersects(gm[top], gm)))
    nuc <- rep(0L, n); nuc[top] <- 1L
    vec <- setdiff(toca, top); vec <- vec[propio[vec] & Y$area[vec] < AMAX]
    nuc[vec] <- 1L; Y$nuc <- nuc
    R[[y]] <- Y
    res <- c(res, sprintf("%s %d radios (%s personas), nucleo %d radios %.2f km2", y, sum(cand), format(sum(Y$personas[cand]), big.mark = ","),
                          sum(nuc), sum(Y$area[nuc == 1])))
  }
  # mismo formato que el paso 15: vectores siempre como arreglos
  txt <- toJSON(lapply(R, function(Y) { n <- length(Y$cod); lapply(Y, function(v) if (length(v) == n) I(v) else v) }),
                auto_unbox = TRUE, digits = NA)
  writeLines(txt, fj, useBytes = TRUE)
  cat(sprintf("%-26s %s\n", s, paste(res, collapse = " · ")))
}
