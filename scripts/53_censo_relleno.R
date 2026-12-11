# Paso 53: GISD30 corregido con los centros densos que el censo ya tenia (nuevo, 2026-12-10).
# GISD30 fecha tarde los centros viejos: bajo la copa de los arboles (Mendoza) los ve recien en 2000-2010, y las reglas
# no pueden rellenar un hueco de cientos de hectareas. El censo dice otra cosa: si un radio de 1991 ya tenia mucha gente
# por km2, su suelo estaba construido en 1990.
# Regla: yendo de 2010 hacia atras, un pixel no construido pasa a construido en un anio si esta construido en el anio
# siguiente (ya corregido) y su radio del censo de ese anio (1991 para 1990, 2001 para 2000, 2010 para 2010) tiene una
# densidad de al menos --umbral personas por km2 (personas / km2 del radio entero, INDEC via el paso 09). 2020 no cambia.
# Solo suma lo que el anio siguiente ya tiene, asi que no crea construido que desaparece (se puede correr el 51 despues).
# Los pixeles que suma llevan la clase "cd" (agregada a meta.json KN); en meta.json se suman al construido final (T[5]$cb).
#
# ENTRADAS  outputs/gisd30_reglas/<corrida>/ (pasos 43-44), outputs/censos/radios_censos.gpkg (paso 09)
# SALIDAS   outputs/gisd30_reglas/<salida>/ con la misma forma; despues correr el 44 (y el 51 si se quiere) sobre esa carpeta
#
# Uso: Rscript scripts/53_censo_relleno.R --entrada <corrida> --salida <corrida nueva> [--umbral 2000] [--ciudades a,b]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(jsonlite); library(sf); library(terra) })
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
B <- file.path(RPIPE, "outputs", "gisd30_reglas")
ENT <- arg("--entrada"); SALN <- arg("--salida"); if (is.null(ENT) || is.null(SALN)) stop("--entrada <corrida> --salida <corrida nueva>")
UMB <- as.numeric(arg("--umbral", "2000"))
E0 <- file.path(B, ENT); SAL <- file.path(B, SALN); dir.create(SAL, showWarnings = FALSE)
CENSO <- c("1990" = 1991, "2000" = 2001, "2010" = 2010, "2020" = 2022)
# --desde-2020: tambien 2020, con el censo 2022. Ahi no hay decada siguiente: un pixel no construido pasa a construido si su
# radio 2022 tiene la densidad del umbral (centros que GISD30 no ve ni en 2020, como Rio Cuarto). Despues sigue hacia atras.
D2020 <- "--desde-2020" %in% commandArgs(TRUE)
GPKG <- file.path(RPIPE, "outputs", "censos", "radios_censos.gpkg")

cf <- fromJSON(file.path(E0, paste0(ENT, ".json")), simplifyVector = FALSE)
cf$based_on <- paste0(ENT, ".json")
cf$censo_umbral <- UMB; cf$censo_desde_2020 <- D2020
cf$changes <- c(cf$changes, list(censo = sprintf("dense census tracts: going back from 2010, a pixel built in the next decade becomes built if its tract of the census (1991, 2001, 2010) has >= %s persons/km2 (step 53)", format(UMB, big.mark = ","))))
cf$use <- sprintf("Rscript Rpipe/scripts/53_censo_relleno.R --entrada %s --salida %s --umbral %s; then 44 on the new folder", ENT, SALN, UMB)
write_json(cf, file.path(SAL, paste0(SALN, ".json")), auto_unbox = TRUE, pretty = TRUE, digits = NA)

slugs <- basename(dirname(Sys.glob(file.path(E0, "*", "meta.json"))))
pedidas <- arg("--ciudades"); if (!is.null(pedidas)) slugs <- intersect(slugs, strsplit(pedidas, ",")[[1]])
R0 <- 6378137; X <- function(lo) R0 * lo * pi / 180; Y <- function(la) R0 * log(tan(pi / 4 + la * pi / 360))
for (s in slugs) {
  d0 <- file.path(E0, s); d1 <- file.path(SAL, s); dir.create(file.path(d1, "raw"), recursive = TRUE, showWarnings = FALSE)
  m <- fromJSON(file.path(d0, "meta.json"), simplifyVector = FALSE); n <- m$w * m$h
  rd <- function(f) readBin(f, "integer", n = n, size = 1, signed = FALSE)
  wr <- function(v, f) writeBin(as.raw(v), f)
  for (f in list.files(file.path(d0, "raw"))) file.copy(file.path(d0, "raw", f), file.path(d1, "raw", f), overwrite = TRUE)
  KN <- unlist(m$KN); if (!"cd" %in% KN) { KN <- c(KN, "cd"); m$KN <- as.list(KN) }
  CD <- match("cd", KN) - 1L
  # la grilla de las capas: Web Mercator, columnas parejas en longitud, filas parejas en Mercator (como el visor)
  L <- m$limites
  plant <- rast(nrows = m$h, ncols = m$w, xmin = X(L[[1]][[2]]), xmax = X(L[[2]][[2]]), ymin = Y(L[[1]][[1]]), ymax = Y(L[[2]][[1]]), crs = "EPSG:3857")
  bb <- st_as_text(st_as_sfc(st_bbox(c(xmin = L[[1]][[2]], ymin = L[[1]][[1]], xmax = L[[2]][[2]], ymax = L[[2]][[1]]), crs = 4326)))
  PM <- rd(file.path(d1, "raw", "0_PM.u8")) == 1
  sig <- rep(TRUE, n)   # en 2020 (si --desde-2020) no hay decada siguiente que exigir
  if (!D2020) sig <- rd(file.path(d1, "raw", "2020_E4.u8")) %% 2 == 1
  res <- c()
  for (y in c(if (D2020) "2020", "2010", "2000", "1990")) {
    r <- st_read(GPKG, sprintf("radios_%d", CENSO[[y]]), quiet = TRUE, wkt_filter = bb)
    r$dens <- ifelse(r$km2 > 0, r$personas / r$km2, 0)
    den <- values(rasterize(vect(st_transform(r, 3857)), plant, field = "dens", fun = "max", background = 0))[, 1]
    fe <- file.path(d1, "raw", paste0(y, "_E4.u8")); fc <- file.path(d1, "raw", paste0(y, "_cls.u8"))
    e <- rd(fe); cl <- rd(fc); b <- e %% 2 == 1
    suma <- !b & sig & PM & den >= UMB
    e[suma] <- e[suma] + 1L; cl[suma] <- CD
    wr(e, fe); wr(cl, fc)
    f <- m$anios[[y]]$f_km2_px; T5 <- m$anios[[y]]$T[[5]]
    T5$cb <- T5$cb + sum(suma) * f; m$anios[[y]]$T[[5]] <- T5
    res <- c(res, sprintf("%s +%.2f km2", y, sum(suma) * f))
    sig <- b | suma
  }
  write_json(m, file.path(d1, "meta.json"), auto_unbox = TRUE, digits = NA)
  cat(sprintf("%-26s sumado: %s\n", s, paste(res, collapse = " · ")))
}
