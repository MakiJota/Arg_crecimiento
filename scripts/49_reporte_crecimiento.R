# Paso 49: reporte local (una pagina HTML) del GISD30 corregido por las reglas y del crecimiento, para UNA corrida de
# reglas y los 31 aglomerados. No es el sitio (eso es el paso 45, que escribe en docs/): se abre con doble clic.
#   1 · los 31 juntos: construido por anio (GISD30 y corregido), sankey de GISD30 al corregido, lo nuevo por tipo y
#       por decada, y un grafico por aglomerado (construido 2020 = lo que ya estaba en 1990 + lo nuevo por tipo)
#   2 · un aglomerado a eleccion: mapas (GISD30 contra corregido, tipologia por periodo), graficos, sankey y tablas
# Salida: outputs/gisd30_reglas/reportes/<config>/index.html + datos.js + capas/<aglomerado>/*.png
# (las capas son las mismas que arma el paso 45; el reparto de lo sacado y lo sumado por causa se guarda en
# <entrada>/<aglomerado>/flujos.json, igual que en 45, y se rehace solo si meta.json es mas nuevo).
# Todas las cifras salen de los archivos de los pasos 43 y 44 (meta.json, raw/*.u8, resumen.csv). Ninguna a mano.
#
# Uso: Rscript scripts/49_reporte_crecimiento.R --entrada outputs/gisd30_reglas/<config> [--rehacer]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(terra); library(sf); library(jsonlite) })
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
ENT <- arg("--entrada"); if (is.null(ENT)) stop("--entrada outputs/gisd30_reglas/<config>")
if (!dir.exists(ENT)) ENT <- file.path(RPIPE, ENT)
ENT <- normalizePath(ENT); CORRIDA <- basename(ENT); REHACER <- "--rehacer" %in% args
SAL <- file.path(RPIPE, "outputs", "gisd30_reglas", "reportes", CORRIDA)
dir.create(file.path(SAL, "capas"), showWarnings = FALSE, recursive = TRUE)
ANIOS <- c(1990, 2000, 2010, 2020)
PERIODOS <- c("1990_2000", "2000_2010", "2010_2020", "1990_2020")

# ---------- configuracion de la corrida ----------
cfgf <- list.files(ENT, pattern = "[.]json$", full.names = TRUE)[1]
cfg <- fromJSON(cfgf, simplifyVector = FALSE)

# ---------- aglomerados listos ----------
indice <- fromJSON(file.path(RPIPE, "docs", "visor", "datos_v18", "indice.json"), simplifyVector = FALSE)
nombre <- function(s) { x <- Filter(function(c) c$slug == s, indice$ciudades); if (length(x)) sub(" *\\(v[0-9]+[^)]*\\)", "", x[[1]]$nombre) else s }
listos <- sub("[.]gpkg$", "", list.files(ENT, pattern = "_v[0-9]+[.]gpkg$"))
listos <- listos[file.exists(file.path(ENT, listos, "resumen.csv")) & file.exists(file.path(ENT, listos, "meta.json"))]
if (!length(listos)) stop("no hay aglomerados terminados en ", ENT)
ver <- sub(".*_(v[0-9]+)$", "\\1", listos); VMAX <- max(ver)
limite_de <- function(s) { v <- sub(".*_(v[0-9]+)$", "\\1", s); if (v == VMAX || VMAX == "v18") v else sprintf("%s (same as %s)", VMAX, v) }
nombres <- setNames(vapply(listos, nombre, ""), listos); listos <- listos[order(nombres[listos])]
R <- do.call(rbind, lapply(file.path(ENT, listos, "resumen.csv"), read.csv))
km <- function(s, capa, cod) { x <- R$km2[R$aglomerado == s & R$capa == capa & R$codigo == cod]; if (length(x)) x else 0 }

# ---------- capas y flujos por aglomerado (misma cuenta que el paso 45) ----------
png8 <- function(v, w, h, tab, f) {
  r <- rast(nrows = h, ncols = w, vals = v); coltab(r) <- tab
  writeRaster(r, f, datatype = "INT1U", overwrite = TRUE, gdal = "WORLDFILE=NO")
  ax <- paste0(f, ".aux.xml"); if (file.exists(ax)) file.remove(ax)
}
COL_G <- "#d7301f"; COL_C <- "#2166ac"
COLT <- data.frame(value = 0:5, red = c(0, 27, 217, 117, 150, 0), green = c(0, 158, 95, 112, 150, 0), blue = c(0, 119, 2, 179, 150, 0),
                   alpha = c(0, 235, 235, 235, 140, 200))
hex <- function(T, v) { r <- T[T$value == v, ]; sprintf("#%02x%02x%02x", r$red, r$green, r$blue) }
uno <- function(hx, a) { v <- col2rgb(hx); data.frame(value = 0:1, red = c(0, v[1]), green = c(0, v[2]), blue = c(0, v[3]), alpha = c(0, a)) }
AGL <- list()
for (s in listos) {
  d <- file.path(SAL, "capas", s); dir.create(d, showWarnings = FALSE)
  mf <- file.path(ENT, s, "meta.json"); gp <- file.path(ENT, paste0(s, ".gpkg"))
  meta <- fromJSON(mf, simplifyVector = FALSE); w <- meta$w; h <- meta$h
  raw <- function(n) readBin(file.path(ENT, s, "raw", n), "integer", n = w * h, size = 1, signed = FALSE)
  ff <- file.path(ENT, s, "flujos.json")
  nuevo <- REHACER || !file.exists(ff) || file.mtime(ff) < file.mtime(mf)
  pngs <- file.path(d, c(sprintf("gisd_%d.png", ANIOS), sprintf("corr_%d.png", ANIOS)))
  if (nuevo || !all(file.exists(pngs)) || any(file.mtime(pngs[file.exists(pngs)]) < file.mtime(mf))) {
    PM <- raw("0_PM.u8") == 1
    L0 <- meta$limites; R0 <- 6378137   # superficie real de cada celda (Web Mercator): (lado * cos(lat))^2, por fila
    y1 <- R0 * log(tan(pi / 4 + L0[[2]][[1]] * pi / 360)); y0 <- R0 * log(tan(pi / 4 + L0[[1]][[1]] * pi / 360))
    rx <- R0 * (L0[[2]][[2]] - L0[[1]][[2]]) * pi / 180 / w; ry <- (y1 - y0) / h
    lat <- 2 * atan(exp((y1 - (seq_len(h) - 0.5) * ry) / R0)) - pi / 2
    A <- rep(rx * ry * cos(lat)^2 / 1e6, each = w)
    KN <- unlist(meta$KN); KN[KN == ""] <- "x"
    fl <- list()
    for (y in ANIOS) {
      g <- raw(sprintf("%d_E0.u8", y)) %% 2 == 1 & PM; p <- raw(sprintf("%d_E4.u8", y)) %% 2 == 1 & PM
      png8(as.integer(g), w, h, uno(COL_G, 235), file.path(d, sprintf("gisd_%d.png", y)))
      png8(as.integer(p), w, h, uno(COL_C, 235), file.path(d, sprintf("corr_%d.png", y)))
      cl <- KN[raw(sprintf("%d_cls.u8", y)) + 1]
      ambos <- g & p; rm_ <- g & !p; ad <- !g & p
      por <- function(m) { x <- tapply(A[m], cl[m], sum); if (is.null(x) || !length(x)) list() else as.list(x[!is.na(x)]) }
      fl[[as.character(y)]] <- list(bb = sum(A[ambos & cl != "od"]), road = sum(A[ambos & cl == "od"]), rem = por(rm_), add = por(ad),
                                    gisd = sum(A[g]), corr = sum(A[p]))
    }
    if (nuevo) write_json(fl, ff, auto_unbox = TRUE, digits = NA)
  }
  for (pp in PERIODOS) {
    f <- file.path(d, sprintf("tip_%s.png", pp)); if (!REHACER && file.exists(f) && file.mtime(f) > file.mtime(gp)) next
    t <- values(rast(gp, subds = paste0("tipologia_", pp)), mat = FALSE); t[is.na(t)] <- 0
    png8(as.integer(t), w, h, COLT, f)
  }
  l <- st_read(gp, "limite", quiet = TRUE) |> st_transform(3857) |> st_simplify(dTolerance = 30) |> st_transform(4326)
  tf <- tempfile(fileext = ".geojson"); st_write(st_sf(geometry = st_geometry(l)), tf, quiet = TRUE)
  lim <- fromJSON(paste(readLines(tf, warn = FALSE), collapse = ""), simplifyVector = FALSE); unlink(tf)
  FL <- fromJSON(ff, simplifyVector = FALSE)
  T <- lapply(ANIOS, function(y) { x <- meta$anios[[as.character(y)]]$T   # una fila por paso: {cb, ob, co, fr, add, rem}
    setNames(lapply(c("cb", "ob", "add", "rem"), function(k) vapply(x, function(r) as.numeric(r[[k]]), 0)), c("cb", "ob", "add", "rem")) })
  AGL[[s]] <- list(slug = s, nombre = nombres[[s]], limite = limite_de(s), dir = paste0("capas/", s, "/"),
    bounds = list(unlist(meta$limites[[1]]), unlist(meta$limites[[2]])),   # [lat, lon] SO y NE
    gisd = setNames(lapply(ANIOS, function(y) FL[[as.character(y)]]$gisd), ANIOS),
    corr = setNames(lapply(ANIOS, function(y) FL[[as.character(y)]]$corr), ANIOS),
    flujos = FL,
    construido = setNames(lapply(ANIOS, function(y) km(s, paste0("construido_", y), 1)), ANIOS),
    mancha = setNames(lapply(ANIOS, function(y) km(s, paste0("mancha_", y), 1) + km(s, paste0("mancha_", y), 2)), ANIOS),
    tip = setNames(lapply(PERIODOS, function(pp) { cp <- paste0("tipologia_", pp)
      list(inf = km(s, cp, 1), ext = km(s, cp, 2), sal = km(s, cp, 3), amb = km(s, cp, 4), sac = km(s, cp, 5)) }), PERIODOS),
    pasos = setNames(T, ANIOS), geo = lim)
  cat(s, "listo\n")
}

# ---------- otras corridas con reporte, para enlazarlas ----------
otras <- setdiff(basename(list.dirs(file.path(RPIPE, "outputs", "gisd30_reglas", "reportes"), recursive = FALSE)), CORRIDA)
otras <- otras[file.exists(file.path(RPIPE, "outputs", "gisd30_reglas", "reportes", otras, "index.html"))]

NOMBRES <- list(bb = "kept as built-up", od = "road (still built-up, rule 0)", ow = "water or protected area (rule 0)",
  oc = "farmland, no building (rule 0)", on = "no building nearby (rule 0)", re = "edge discount (rule 1)", rx = "trimmed (rule 3)",
  fa = "airport (rule 0)", of = "public space, buildings today (rule 0)", rf = "open land filled (rule 2)",
  mo = "gone in the next decade (step 51)", ma = "built the decade before, kept (step 51, no demolitions)", cd = "dense census tract (step 53)", nc = "core: densest census tracts", x = "other")
COLORES <- list(gisd = COL_G, corr = COL_C, bb = COL_C, od = "#737373", ow = "#8c510a", oc = "#dfc27d", on = "#e7298a", re = "#b2abd2",
  rx = "#f08a24", fa = "#6a3d9a", of = "#74c476", rf = "#2a9d8f", mo = "#4d4d4d", ma = "#5e3c99", cd = "#8c510a", nc = "#8c2d04", x = "#bdbdbd")
TIPOS <- list(list(k = "inf", t = "infill", c = hex(COLT, 1)), list(k = "ext", t = "extension", c = hex(COLT, 2)),
  list(k = "sal", t = "leapfrog", c = hex(COLT, 3)), list(k = "amb", t = "built in both years", c = hex(COLT, 4)),
  list(k = "sac", t = "removed by a rule", c = "#404040"))
cambios <- if (length(cfg$changes)) vapply(names(cfg$changes), function(k) sprintf("%s: %s", k, cfg$changes[[k]]), "") else character()
REP <- list(corrida = CORRIDA, base = if (is.null(cfg$based_on)) "" else cfg$based_on, cambios = I(unname(cambios)),
  generado = format(Sys.time(), "%Y-%m-%d %H:%M"), anios = ANIOS, periodos = PERIODOS, aglos = AGL, orden = I(listos),
  colores = COLORES, nombres = NOMBRES, tipos = TIPOS, orden_rem = c("ow", "oc", "on", "re", "rx", "mo", "x"), orden_add = c("nc", "fa", "of", "rf", "cd", "ma", "x"),
  otras = I(otras), faltan = I(setdiff(sub("_v[0-9]+$", "", vapply(indice$ciudades, `[[`, "", "slug")) |> unique(), sub("_v[0-9]+$", "", listos))))
writeLines(c("// generado por scripts/49_reporte_crecimiento.R; no editar", sprintf("window.REP = %s;", toJSON(REP, auto_unbox = TRUE, digits = 6, null = "null"))),
           file.path(SAL, "datos.js"), useBytes = TRUE)
pl <- readLines(file.path(RPIPE, "scripts", "lib", "reporte_crecimiento.html"), encoding = "UTF-8", warn = FALSE)
pl <- gsub("{{CORRIDA}}", CORRIDA, pl, fixed = TRUE)
writeLines(pl, file.path(SAL, "index.html"), useBytes = TRUE)
file.copy(file.path(RPIPE, "scripts", "lib", "reporte_crecimiento.js"), file.path(SAL, "reporte.js"), overwrite = TRUE)
cat(sprintf("reporte: %d aglomerados -> %s\n", length(listos), file.path(SAL, "index.html")))
