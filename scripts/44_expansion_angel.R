# Paso 44: del paso 43 (capas del motor de reglas) a un GeoPackage por aglomerado con
#   construido_<anio>      GISD30 corregido con las reglas: 1 construido, 0 no construido
#   mancha_<anio>          mancha urbana de Angel de esa capa: 1 construido de la mancha, 2 abierto de la mancha
#                          (franja + capturado), 3 construido fuera de la mancha, 0 resto
#   tipologia_<a>_<b>      lo nuevo entre a y b, con la tipologia de Angel (Atlas of Urban Expansion):
#                          1 relleno (infill): nuevo dentro de la mancha de a (su espacio abierto urbanizado)
#                          2 extension: nuevo fuera de la mancha de a, en una mancha (8 vecinos) de pixeles
#                            nuevos que toca la mancha de a
#                          3 salto (leapfrog): nuevo fuera de la mancha de a, en una mancha que no la toca
#                          4 construido en a y en b · 5 construido en a, no en b (lo saco una regla) · 0 nunca
#   limite                 el limite final (v18) como poligono
# Todo es solo dentro del limite final: afuera es NA (sin dato). Grilla: la del visor (EPSG:3857, la del paso 11
# de 2020 proyectada al vecino mas cercano, ~30 m). Areas: superficie real de cada celda (terra::cellSize).
#
# Uso: Rscript scripts/44_expansion_angel.R --entrada outputs/gisd30_reglas/<config> [--ciudades a,b] [--solo-resumen]
# Cada aglomerado deja <slug>/resumen.csv; al final se juntan todos en resumen_tipologia.csv.
# PostGIS deja PROJ_LIB y GDAL_DATA apuntando a su copia vieja: se usan las de terra (como en 01 y 02)
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(terra); library(sf); library(jsonlite) })
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
ENT <- arg("--entrada"); if (is.null(ENT)) stop("--entrada outputs/gisd30_reglas/<config>")
if (!dir.exists(ENT)) ENT <- file.path(RPIPE, ENT)
ANIOS <- c(1990, 2000, 2010, 2020)
PERIODOS <- list(c(1990, 2000), c(2000, 2010), c(2010, 2020), c(1990, 2020))
TIPO <- data.frame(codigo = 0:5, clase = c("never built", "infill", "extension", "leapfrog", "built in both years", "built only in the first year"))
MANCHA <- data.frame(codigo = 0:3, clase = c("outside the urban extent, not built", "built-up of the urban extent",
                                             "open space of the urban extent (fringe + captured)", "built-up outside the urban extent"))
indice <- fromJSON(file.path(RPIPE, "docs", "visor", "datos_v18", "indice.json"), simplifyVector = FALSE)
ciudades <- arg("--ciudades"); ciudades <- if (is.null(ciudades)) list.dirs(ENT, full.names = FALSE, recursive = FALSE) else strsplit(ciudades, ",")[[1]]
ciudades <- ciudades[file.exists(file.path(ENT, ciudades, "meta.json"))]
if ("--solo-resumen" %in% args) ciudades <- character(0)   # solo junta los resumen.csv de cada aglomerado
R0 <- 6378137
merc <- function(lon, lat) c(R0 * lon * pi / 180, R0 * log(tan(pi / 4 + lat * pi / 360)))

for (s in ciudades) {
  t0 <- Sys.time(); resumen <- list()
  m <- fromJSON(file.path(ENT, s, "meta.json"), simplifyVector = FALSE)
  w <- m$w; h <- m$h; L <- m$limites
  a <- merc(L[[1]][[2]], L[[1]][[1]]); b <- merc(L[[2]][[2]], L[[2]][[1]])
  plant <- rast(nrows = h, ncols = w, xmin = a[1], xmax = b[1], ymin = a[2], ymax = b[2], crs = "EPSG:3857")
  leer <- function(n) {
    f <- file.path(ENT, s, "raw", n); v <- readBin(f, "integer", n = w * h, size = 1, signed = FALSE)
    if (length(v) != w * h) stop(f, ": ", length(v), " bytes, se esperaban ", w * h)
    setValues(plant, v)   # el visor guarda fila por fila desde el norte, igual que terra
  }
  PM <- leer("0_PM.u8"); fuera <- PM == 0
  km2 <- cellSize(plant, unit = "km")
  E <- lapply(setNames(ANIOS, ANIOS), function(y) leer(sprintf("%d_E4.u8", y)))
  B <- lapply(E, function(e) mask(e %% 2, fuera, maskvalues = 1))                   # bit 1: construido
  C <- lapply(E, function(e) mask((e %/% 2) %% 2, fuera, maskvalues = 1))           # bit 2: mancha urbana
  G <- lapply(setNames(ANIOS, ANIOS), function(y) mask(leer(sprintf("%d_E0.u8", y)) %% 2, fuera, maskvalues = 1))   # GISD30 sin reglas
  MAN <- lapply(setNames(ANIOS, ANIOS), function(y) { k <- as.character(y); ifel(C[[k]] == 1, ifel(B[[k]] == 1, 1, 2), ifel(B[[k]] == 1, 3, 0)) })
  area <- function(r, v) global(ifel(r == v, km2, 0), "sum", na.rm = TRUE)[[1]]
  npx <- function(r, v) global(r == v, "sum", na.rm = TRUE)[[1]]

  TIP <- list()
  for (p in PERIODOS) {
    k1 <- as.character(p[1]); k2 <- as.character(p[2])
    nuevo <- B[[k2]] == 1 & B[[k1]] == 0
    relleno <- nuevo & C[[k1]] == 1
    resto <- nuevo & C[[k1]] == 0
    # manchas de lo nuevo que no es relleno; extension si alguna celda toca la mancha de a (8 vecinos)
    pa <- patches(ifel(resto, 1, NA), directions = 8)
    cerca <- focal(ifel(is.na(C[[k1]]), 0, C[[k1]]), w = 3, fun = "max", na.rm = TRUE)
    ids <- unique(values(mask(pa, cerca, maskvalues = 0), mat = FALSE)); ids <- ids[!is.na(ids)]
    ext_ <- !is.na(pa) & (pa %in% ids)
    t <- ifel(relleno, 1, ifel(ext_, 2, ifel(resto, 3, ifel(B[[k1]] == 1 & B[[k2]] == 1, 4, ifel(B[[k1]] == 1, 5, 0)))))
    t <- mask(t, fuera, maskvalues = 1)
    nm <- sprintf("tipologia_%s_%s", k1, k2); TIP[[nm]] <- t
    for (v in 0:5) resumen[[length(resumen) + 1]] <- data.frame(aglomerado = s, capa = nm, periodo = paste(k1, k2, sep = "-"),
      codigo = v, clase = TIPO$clase[v + 1], km2 = area(t, v), pixeles = npx(t, v))
  }
  for (y in ANIOS) {
    k <- as.character(y)
    for (v in 0:3) resumen[[length(resumen) + 1]] <- data.frame(aglomerado = s, capa = paste0("mancha_", k), periodo = k,
      codigo = v, clase = MANCHA$clase[v + 1], km2 = area(MAN[[k]], v), pixeles = npx(MAN[[k]], v))
    resumen[[length(resumen) + 1]] <- data.frame(aglomerado = s, capa = paste0("construido_", k), periodo = k, codigo = 1,
      clase = "built-up after the rules", km2 = area(B[[k]], 1), pixeles = npx(B[[k]], 1))
    resumen[[length(resumen) + 1]] <- data.frame(aglomerado = s, capa = paste0("gisd30_", k), periodo = k, codigo = 1,
      clase = "built-up GISD30 before the rules (not in the GeoPackage)", km2 = area(G[[k]], 1), pixeles = npx(G[[k]], 1))
  }

  # GeoPackage: una tabla raster por capa (UInt16, sin dato = 65535) y el limite como poligono
  gp <- file.path(ENT, paste0(s, ".gpkg")); if (file.exists(gp)) file.remove(gp)
  capas <- c(setNames(B, paste0("construido_", names(B))), setNames(MAN, paste0("mancha_", names(MAN))), TIP)
  # terra no declara el "sin dato" en GeoPackage (y GDAL no escribe las teselas todo 0): se pasa por un GeoTIFF
  # y gdal_translate crea cada tabla raster con -a_nodata desde el principio
  for (j in seq_along(capas)) {
    tif <- tempfile(fileext = ".tif")
    writeRaster(capas[[j]], tif, datatype = "INT2U", NAflag = 65535, overwrite = TRUE)
    sf::gdal_utils("translate", tif, gp, options = c("-of", "GPKG", "-ot", "UInt16", "-a_nodata", "65535",
      "-co", paste0("RASTER_TABLE=", names(capas)[j]), "-co", paste0("RASTER_DESCRIPTION=", names(capas)[j]),
      if (j > 1) c("-co", "APPEND_SUBDATASET=YES")))
    file.remove(tif)
  }
  ci <- Filter(function(x) x$slug == s, indice$ciudades)[[1]]
  lim <- st_read(toJSON(ci$perimetro, auto_unbox = TRUE, digits = NA), quiet = TRUE)
  lim <- st_sf(aglomerado = s, geometry = st_union(st_make_valid(st_geometry(lim))))
  st_write(st_transform(lim, 3857), gp, layer = "limite", append = TRUE, quiet = TRUE)
  write.csv(do.call(rbind, resumen), file.path(ENT, s, "resumen.csv"), row.names = FALSE)
  cat(sprintf("%s: %d capas raster + limite en %s (%.0f s)\n", s, length(capas), basename(gp), as.numeric(Sys.time() - t0, units = "secs")))
}
# resumen de todos los aglomerados que ya tienen el suyo
fs <- list.files(ENT, pattern = "^resumen[.]csv$", recursive = TRUE, full.names = TRUE)
R <- do.call(rbind, lapply(fs, read.csv))
write.csv(R, file.path(ENT, "resumen_tipologia.csv"), row.names = FALSE)
write.csv(rbind(cbind(capa = "tipologia_*", TIPO), cbind(capa = "mancha_*", MANCHA),
                data.frame(capa = "construido_*", codigo = 0:1, clase = c("not built", "built-up"))),
          file.path(ENT, "codigos.csv"), row.names = FALSE)
cat("resumen:", file.path(ENT, "resumen_tipologia.csv"), "\n")
