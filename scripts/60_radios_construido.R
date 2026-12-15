# -*- coding: utf-8 -*-
# Paso 60 · Construido corregido (corrida final del GISD30 con reglas) por radio censal 2022 (nuevo).
# Exploratorio: ningun numero es cifra del proyecto.
#
# QUE    Una fila por radio 2022 dentro de los limites finales v21 (en_final TRUE, 31 aglomerados) con el
#        construido corregido 1990/2000/2010/2020 y lo nuevo de cada periodo, partido en relleno (infill),
#        extension y salto (leapfrog), en m2 de superficie real y en pixeles.
#
# ENTRADAS
#   outputs/gisd30_reglas/reglas_v21_final_2026-12-11_censo_adelante/  (paso 44)
#       <run>.gpkg: construido_<anio> (0/1), tipologia_<a>_<b> (0 nunca, 1 relleno, 2 extension, 3 salto,
#       4 construido en ambos, 5 solo en el primero), EPSG:3857 ~30 m, sin dato 65535;
#       <run>/meta.json (nombre); resumen_tipologia.csv (totales por aglomerado, para el control)
#   compartido/limite_final_v21/radios_limite_final_v21.csv  (cod, aglomerado, nombre, en_final, prov)
#   outputs/censos/radios_censos.gpkg, capa radios_2022 (poligonos CEUR-CONICET, campo cod)
#
# METODO
#   - Correspondencia slug del limite <-> slug de la corrida por el nombre del aglomerado (meta.json vs CSV):
#     tiene que ser 31 <-> 31 exacto, si no se detiene.
#   - Por aglomerado (de a uno, por memoria): los radios se reproyectan a EPSG:3857 y se rasterizan sobre la
#     grilla de la corrida (cada pixel va al radio que contiene su centro). Area real de cada celda con
#     terra::cellSize (igual que el paso 44, asi las sumas cierran con resumen_tipologia.csv).
#   - Se suman pixeles y m2 por radio y clase. Nuevo del periodo = clases 1 + 2 + 3 de su tipologia.
#   - Los radios sin ningun pixel (mas chicos que una celda) quedan con 0.
#
# SALIDAS  outputs/radios_aglomerados/
#   radios_construido.csv   una fila por radio (cod como texto con ceros)
#   control_construido.csv  por aglomerado y capa: suma de radios vs resumen_tipologia.csv, lo que cae en el
#                           limite pero en ningun radio, radios sin pixel, chequeos de suma y monotonia
#
# Uso: Rscript Rpipe/scripts/60_radios_construido.R [--aglomerados gran_cordoba,salta]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(terra); library(sf); library(jsonlite) })
terraOptions(progress = 0)
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
ENT <- file.path(RPIPE, "outputs", "gisd30_reglas", "reglas_v21_final_2026-12-11_censo_adelante")
RAD_CSV <- file.path(RPIPE, "compartido", "limite_final_v21", "radios_limite_final_v21.csv")
RAD_GPKG <- file.path(RPIPE, "outputs", "censos", "radios_censos.gpkg")
SAL <- file.path(RPIPE, "outputs", "radios_aglomerados"); dir.create(SAL, showWarnings = FALSE, recursive = TRUE)
ANIOS <- c(1990, 2000, 2010, 2020)
PER <- c("1990_2000", "2000_2010", "2010_2020", "1990_2020")
suf <- function(p) paste(substr(strsplit(p, "_")[[1]], 3, 4), collapse = "_")   # -> "90_00"
TIPO <- c(`1` = "infill", `2` = "extension", `3` = "leapfrog")

# radios del limite final y correspondencia de slugs
rad <- read.csv(RAD_CSV, colClasses = c(cod = "character", prov = "character"), encoding = "UTF-8")
rad <- rad[rad$en_final %in% TRUE, c("cod", "aglomerado", "nombre", "prov")]
if (anyDuplicated(rad$cod)) stop("codigos de radio repetidos en ", RAD_CSV)
runs <- list.dirs(ENT, full.names = FALSE, recursive = FALSE)
runs <- runs[file.exists(file.path(ENT, runs, "meta.json")) & file.exists(file.path(ENT, paste0(runs, ".gpkg")))]
mapa <- data.frame(run = runs, nombre = vapply(runs, function(s) fromJSON(file.path(ENT, s, "meta.json"))$nombre, ""))
ag <- unique(rad[, c("aglomerado", "nombre")])
mapa <- merge(ag, mapa, by = "nombre", all = TRUE)
if (nrow(ag) != 31 || length(runs) != 31 || nrow(mapa) != 31 || anyNA(mapa) || anyDuplicated(mapa$run) || anyDuplicated(mapa$aglomerado)) {
  print(mapa); stop("la correspondencia aglomerado <-> corrida no es 31 <-> 31")
}
write.csv(mapa[, c("aglomerado", "run", "nombre")], file.path(SAL, "correspondencia_construido.csv"), row.names = FALSE, fileEncoding = "UTF-8")
sel <- arg("--aglomerados"); if (!is.null(sel)) mapa <- mapa[mapa$aglomerado %in% strsplit(sel, ",")[[1]], ]
res_tip <- read.csv(file.path(ENT, "resumen_tipologia.csv"))

pol_all <- st_read(RAD_GPKG, "radios_2022", quiet = TRUE)
pol_all$cod <- as.character(pol_all$cod)
faltan <- setdiff(rad$cod, pol_all$cod); if (length(faltan)) stop(length(faltan), " radios sin poligono, ej. ", faltan[1])
pol_all <- pol_all[pol_all$cod %in% rad$cod, "cod"]

filas <- list(); control <- list()
for (i in seq_len(nrow(mapa))) {
  t0 <- Sys.time(); a <- mapa$aglomerado[i]; s <- mapa$run[i]; gp <- file.path(ENT, paste0(s, ".gpkg"))
  R <- rad[rad$aglomerado == a, ]
  capas <- c(paste0("construido_", ANIOS), paste0("tipologia_", PER))
  ras <- rast(lapply(capas, function(k) rast(paste0("GPKG:", gp, ":", k))))
  names(ras) <- capas
  pol <- st_transform(pol_all[pol_all$cod %in% R$cod, ], 3857)
  pol$id <- match(pol$cod, R$cod)
  z <- rasterize(vect(pol), ras[[1]], field = "id", touches = FALSE)   # centro del pixel dentro del poligono
  idv <- values(z, mat = FALSE)
  m2v <- values(cellSize(ras[[1]], unit = "m", mask = FALSE), mat = FALSE)
  dentro <- !is.na(values(ras[["construido_2020"]], mat = FALSE))     # dentro del limite (la corrida es NA afuera)
  n <- nrow(R)
  out <- data.frame(cod = R$cod, aglomerado = a, aglomerado_nombre = R$nombre, prov = R$prov)
  # suma por radio de m2 y pixeles donde la capa vale v; tambien lo del limite sin radio
  agrega <- function(v, x) {
    k <- which(!is.na(v) & v %in% x)
    id <- idv[k]
    en <- !is.na(id)
    list(m2 = tabulate_w(id[en], m2v[k][en], n), px = tabulate(id[en], n),
         m2_lim = sum(m2v[k]), px_lim = length(k), m2_sin = sum(m2v[k][!en]), px_sin = sum(!en))
  }
  tabulate_w <- function(id, w, n) { r <- numeric(n); if (length(id)) { s_ <- rowsum(w, id); r[as.integer(rownames(s_))] <- s_[, 1] }; r }
  ctl <- function(capa, clase, A) {
    ref <- res_tip[res_tip$aglomerado == s & res_tip$capa == capa & res_tip$clase %in% clase, ]
    data.frame(aglomerado = a, run = s, capa = capa, clase = paste(clase, collapse = "+"),
               km2_radios = sum(A$m2) / 1e6, km2_limite = A$m2_lim / 1e6, km2_resumen = sum(ref$km2),
               km2_sin_radio = A$m2_sin / 1e6, px_radios = sum(A$px), px_limite = A$px_lim,
               px_resumen = sum(ref$pixeles), px_sin_radio = A$px_sin)
  }
  for (y in ANIOS) {
    k <- paste0("construido_", y); v <- values(ras[[k]], mat = FALSE); A <- agrega(v, 1)
    yy <- substr(y, 3, 4)
    out[[paste0("built_", yy)]] <- A$m2; out[[paste0("built_", yy, "_px")]] <- A$px
    control[[length(control) + 1]] <- ctl(k, "built-up after the rules", A)
  }
  for (p in PER) {
    k <- paste0("tipologia_", p); v <- values(ras[[k]], mat = FALSE); ss <- suf(p)
    A <- agrega(v, 1:3)
    out[[paste0("tot_new_", ss)]] <- A$m2; out[[paste0("tot_new_", ss, "_px")]] <- A$px
    control[[length(control) + 1]] <- ctl(k, c("infill", "extension", "leapfrog"), A)
    for (cl in names(TIPO)) {
      A <- agrega(v, as.integer(cl))
      out[[paste0(TIPO[[cl]], "_", ss)]] <- A$m2; out[[paste0(TIPO[[cl]], "_", ss, "_px")]] <- A$px
      control[[length(control) + 1]] <- ctl(k, TIPO[[cl]], A)
    }
    A <- agrega(v, 5)   # construido solo en el primer anio: debe ser 0 tras el paso sin demoliciones
    control[[length(control) + 1]] <- ctl(k, "built only in the first year", A)
  }
  out$sin_pixel <- !(seq_len(n) %in% unique(idv[dentro & !is.na(idv)]))   # ningun centro de pixel del limite
  filas[[a]] <- out
  cat(sprintf("%s (%s): %d radios, %d sin pixel, %.1f M celdas (%.0f s)\n", a, s, n, sum(out$sin_pixel),
              ncell(ras) / 1e6, as.numeric(Sys.time() - t0, units = "secs")))
  rm(ras, z, idv, m2v, dentro, v); gc(verbose = FALSE)
}
T <- do.call(rbind, filas); rownames(T) <- NULL
C <- do.call(rbind, control); rownames(C) <- NULL
C$dif_pct_radios_vs_resumen <- ifelse(C$km2_resumen > 0, 100 * (C$km2_radios - C$km2_resumen) / C$km2_resumen, NA)
C$dif_pct_limite_vs_resumen <- ifelse(C$km2_resumen > 0, 100 * (C$km2_limite - C$km2_resumen) / C$km2_resumen, NA)

# chequeos por radio
tol <- 1e-6
for (p in PER) {
  ss <- suf(p)
  d <- T[[paste0("infill_", ss)]] + T[[paste0("extension_", ss)]] + T[[paste0("leapfrog_", ss)]] - T[[paste0("tot_new_", ss)]]
  dp <- T[[paste0("infill_", ss, "_px")]] + T[[paste0("extension_", ss, "_px")]] + T[[paste0("leapfrog_", ss, "_px")]] - T[[paste0("tot_new_", ss, "_px")]]
  cat(sprintf("suma de tipos = tot_new %s: %d radios fallan (m2), %d (px)\n", ss, sum(abs(d) > tol), sum(dp != 0)))
  if (any(abs(d) > tol) || any(dp != 0)) stop("infill + extension + leapfrog != tot_new en ", ss)
}
yy <- substr(ANIOS, 3, 4)
for (j in 2:4) {
  baja <- sum(T[[paste0("built_", yy[j], "_px")]] < T[[paste0("built_", yy[j - 1], "_px")]])
  cat(sprintf("radios con construido %s < %s: %d\n", ANIOS[j], ANIOS[j - 1], baja))
}
# nuevo del periodo = construido(b) - construido(a), por radio (la corrida no tiene demoliciones)
for (p in PER) {
  ab <- substr(strsplit(p, "_")[[1]], 3, 4); ss <- suf(p)
  d <- T[[paste0("built_", ab[2], "_px")]] - T[[paste0("built_", ab[1], "_px")]] - T[[paste0("tot_new_", ss, "_px")]]
  cat(sprintf("built_%s - built_%s = tot_new_%s (px): %d radios no cierran\n", ab[2], ab[1], ss, sum(d != 0)))
}
chk <- data.frame(aglomerado = "TODOS", run = "", capa = c(paste0("suma_tipos_", sapply(PER, suf)), paste0("monotonia_", yy[-1])),
                  clase = "radios que fallan", km2_radios = NA, km2_limite = NA, km2_resumen = NA, km2_sin_radio = NA,
                  px_radios = c(sapply(PER, function(p) { ss <- suf(p)
                    sum(T[[paste0("infill_", ss, "_px")]] + T[[paste0("extension_", ss, "_px")]] + T[[paste0("leapfrog_", ss, "_px")]] != T[[paste0("tot_new_", ss, "_px")]]) }),
                    sapply(2:4, function(j) sum(T[[paste0("built_", yy[j], "_px")]] < T[[paste0("built_", yy[j - 1], "_px")]]))),
                  px_limite = NA, px_resumen = NA, px_sin_radio = NA, dif_pct_radios_vs_resumen = NA, dif_pct_limite_vs_resumen = NA)
sinpx <- aggregate(sin_pixel ~ aglomerado, T, sum)
C$radios_sin_pixel <- sinpx$sin_pixel[match(C$aglomerado, sinpx$aglomerado)]
chk$radios_sin_pixel <- NA
C <- rbind(C, chk)

orden <- c("cod", "aglomerado", "aglomerado_nombre", "prov", paste0("built_", yy), paste0("built_", yy, "_px"),
           paste0("tot_new_", sapply(PER, suf)),
           unlist(lapply(sapply(PER, suf), function(ss) paste0(c("infill_", "extension_", "leapfrog_"), ss))),
           paste0("tot_new_", sapply(PER, suf), "_px"),
           unlist(lapply(sapply(PER, suf), function(ss) paste0(c("infill_", "extension_", "leapfrog_"), ss, "_px"))),
           "sin_pixel")
T <- T[, orden]
sufijo <- if (is.null(sel)) "" else "_parcial"
write.csv(T, file.path(SAL, paste0("radios_construido", sufijo, ".csv")), row.names = FALSE, fileEncoding = "UTF-8")
write.csv(C, file.path(SAL, paste0("control_construido", sufijo, ".csv")), row.names = FALSE, fileEncoding = "UTF-8")
g <- C[C$aglomerado != "TODOS" & !is.na(C$dif_pct_radios_vs_resumen), ]
cat(sprintf("\n%d filas, %d columnas. Capas con |radios - resumen| > 0,5 %%: %d; limite vs resumen max |dif| %.4f %%\n",
            nrow(T), ncol(T), sum(abs(g$dif_pct_radios_vs_resumen) > 0.5), max(abs(g$dif_pct_limite_vs_resumen))))
cat("salidas:", file.path(SAL, paste0("radios_construido", sufijo, ".csv")), "y control_construido", sufijo, ".csv\n", sep = "")
