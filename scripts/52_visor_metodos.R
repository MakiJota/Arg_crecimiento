# Paso 52: visor para comparar las corridas de reglas en el mapa (nuevo, 2026-12-10).
# Un mapa por corrida, mas GISD30 como viene, todos sincronizados (mover o acercar uno mueve los demas), para un
# aglomerado y un anio: construido, o lo nuevo de un periodo por tipo (relleno, extension, salto). Fondo: imagen
# satelital de hoy (Esri), el Landsat del anio (docs/visor/datos_v18/<slug>/landsat_<anio>.jpg) o nada.
# Usa las capas que ya arma el paso 49 (outputs/gisd30_reglas/reportes/<corrida>/capas/<slug>/*.png) y los numeros de
# su datos.js; no calcula nada nuevo. Ninguna cifra se escribe a mano.
#
# Salida: outputs/gisd30_reglas/<salida>/mapas.html + mapas_datos.js (+ mapas.js, copia de scripts/lib/visor_metodos.js)
# Uso: Rscript scripts/52_visor_metodos.R --corridas ref,a,b,... [--etiquetas Ref,A,G] [--salida comparacion_v21] [--recomendada C]
suppressPackageStartupMessages(library(jsonlite))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
CORR <- strsplit(arg("--corridas", ""), ",")[[1]]; if (!length(CORR)) stop("--corridas a,b,c")
SAL <- file.path(RPIPE, "outputs", "gisd30_reglas", arg("--salida", "comparacion_v21")); dir.create(SAL, showWarnings = FALSE)
ETQ <- if (!is.null(arg("--etiquetas"))) strsplit(arg("--etiquetas"), ",")[[1]] else
  if (grepl("cordoba_v18", CORR[1])) c("Ref", LETTERS[seq_len(length(CORR) - 1)]) else LETTERS[seq_along(CORR)]
stopifnot(length(ETQ) == length(CORR)); names(ETQ) <- CORR
`%||%` <- function(a, b) if (is.null(a)) b else a
base <- function(s) sub("_v[0-9]+$", "", s)
leer <- function(cr) {
  f <- file.path(RPIPE, "outputs", "gisd30_reglas", "reportes", cr, "datos.js")
  if (!file.exists(f)) stop("falta ", f, ": correr el paso 49 para ", cr)
  tx <- paste(readLines(f, encoding = "UTF-8", warn = FALSE)[-1], collapse = "\n")
  fromJSON(sub(";\\s*$", "", sub("^window\\.REP = ", "", tx)), simplifyVector = FALSE)
}
REP <- setNames(lapply(CORR, leer), CORR)
indice <- fromJSON(file.path(RPIPE, "docs", "visor", "datos_v18", "indice.json"), simplifyVector = FALSE)$ciudades
landsat <- setNames(lapply(indice, function(c) unlist(c$landsat)), vapply(indice, `[[`, "", "slug"))
ags <- sort(unique(unlist(lapply(REP, function(r) base(unlist(r$orden))))))
GEO <- list()
A <- lapply(ags, function(a) {
  por <- list()
  for (cr in CORR) {
    r <- REP[[cr]]; s <- unlist(r$orden)[base(unlist(r$orden)) == a]; if (!length(s)) next
    d <- r$aglos[[s]]; if (is.null(GEO[[s]])) GEO[[s]] <<- d$geo
    por[[ETQ[[cr]]]] <- list(slug = s, corrida = cr, bounds = d$bounds, gisd = d$gisd, corr = d$corr,
      tip = lapply(d$tip, function(t) t[c("inf", "ext", "sal")]), nombre = d$nombre, limite = d$limite, landsat = I(landsat[[s]] %||% integer()))
  }
  nm <- REP[[length(REP)]]$aglos; nm <- nm[[unlist(REP[[length(REP)]]$orden)[base(unlist(REP[[length(REP)]]$orden)) == a][1]]]$nombre
  # vista inicial: caja de lo construido 2020 (GISD30) de la corrida recomendada o la ultima, leida de su png
  ult <- por[[length(por)]]; f <- file.path(RPIPE, "outputs", "gisd30_reglas", "reportes", ult$corrida, "capas", ult$slug, "gisd_2020.png")
  vista <- NULL
  if (file.exists(f)) {
    p <- png::readPNG(f); al <- if (length(dim(p)) == 3 && dim(p)[3] == 4) p[, , 4] else (p[, , 1] < 1)
    fi <- which(rowSums(al > 0) > 0); co <- which(colSums(al > 0) > 0)
    if (length(fi)) {
      b <- matrix(unlist(ult$bounds), 2, byrow = TRUE)  # [[lat0, lon0], [lat1, lon1]]
      lat <- function(r) b[2, 1] - (r - 1) / nrow(al) * (b[2, 1] - b[1, 1]); lon <- function(k) b[1, 2] + (k - 1) / ncol(al) * (b[2, 2] - b[1, 2])
      q <- function(x) quantile(x, c(.005, .995), names = FALSE)
      rr <- q(rep(seq_len(nrow(al)), rowSums(al > 0))); cc <- q(rep(seq_len(ncol(al)), colSums(al > 0)))
      vista <- list(c(lat(rr[2]), lon(cc[1])), c(lat(rr[1]), lon(cc[2])))
    }
  }
  list(ag = a, nombre = nm, por = por, vista = vista)
})
r1 <- REP[[1]]
M <- list(generado = format(Sys.time(), "%Y-%m-%d %H:%M"), corridas = lapply(CORR, function(cr) list(id = cr, etq = ETQ[[cr]],
    cambios = I(as.character(unlist(REP[[cr]]$cambios))))), recomendada = arg("--recomendada", ""),
  anios = r1$anios, periodos = r1$periodos, tipos = r1$tipos, aglos = A, geo = GEO)
writeLines(c("// generado por scripts/52_visor_metodos.R; no editar", sprintf("window.MAP = %s;", toJSON(M, auto_unbox = TRUE, digits = 6, null = "null"))),
           file.path(SAL, "mapas_datos.js"), useBytes = TRUE)
file.copy(file.path(RPIPE, "scripts", "lib", "visor_metodos.html"), file.path(SAL, "mapas.html"), overwrite = TRUE)
file.copy(file.path(RPIPE, "scripts", "lib", "visor_metodos.js"), file.path(SAL, "mapas.js"), overwrite = TRUE)
cat(sprintf("visor: %d corridas, %d aglomerados -> %s\n", length(CORR), length(A), file.path(SAL, "mapas.html")))
