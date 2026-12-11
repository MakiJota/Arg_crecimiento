# Paso 50: hallazgos a traves de las corridas de reglas (los "metodos"), en un markdown.
# Lee de cada corrida outputs/gisd30_reglas/reportes/<config>/datos.js (paso 49: las mismas cifras que su pagina y su
# REPORTE.md de 49b) y, si esta, <salida>/saltos_1ha.csv (paso 48: parches de salto de menos de 1 ha).
#   1 · las corridas y que cambia cada una
#   2 · los 31 juntos, por corrida: construido 1990 y 2020, crecimiento, lo nuevo por tipo, salto sin parches < 1 ha,
#       construido que desaparece en la decada siguiente
#   3 · que hace cada cambio (cada corrida contra la anterior)
#   4 · los casos de la revision de Pedro
#   5 · por aglomerado: corregido 2020, crecimiento, salto, y avisos (perdidas grandes contra GISD30, lo que desaparece)
#   6 · lectura y recomendacion (texto armado con las cifras de arriba)
# Salida: outputs/gisd30_reglas/<salida>/HALLAZGOS.md y la misma comparacion como pagina (index.html, metodos.js,
# datos_metodos.js; plantilla scripts/lib/reporte_metodos.*). Construido incluye las calles. Ninguna cifra se escribe a mano.
#
# Uso: Rscript scripts/50_hallazgos_reglas.R --corridas ref,a,b,... [--salida comparacion_v21] [--avisos C]
suppressPackageStartupMessages(library(jsonlite))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
CORR <- strsplit(arg("--corridas", ""), ",")[[1]]; if (!length(CORR)) stop("--corridas a,b,c")
SAL <- file.path(RPIPE, "outputs", "gisd30_reglas", arg("--salida", "comparacion_v21")); dir.create(SAL, showWarnings = FALSE)
CASOS <- c("ushuaia", "rawson", "neuquen", "buenos_aires", "rio_cuarto", "salta", "cordoba")   # revision de Pedro, 2026-12-09
ETQ <- if (grepl("cordoba_v18", CORR[1])) c("Ref", LETTERS[seq_len(length(CORR) - 1)]) else LETTERS[seq_along(CORR)]; names(ETQ) <- CORR
f1 <- function(x) formatC(x, format = "f", digits = 1, big.mark = ",")
p0 <- function(x) ifelse(is.finite(x), paste0(formatC(100 * x, format = "f", digits = 0), " %"), "–")
p1 <- function(x) ifelse(is.finite(x), paste0(formatC(100 * x, format = "f", digits = 1), " %"), "–")
sg <- function(x) paste0(ifelse(x >= 0, "+", "−"), f1(abs(x)))
spp <- function(x) paste0(ifelse(x >= 0, "+", "−"), formatC(100 * abs(x), format = "f", digits = 1), " pts")
tabla <- function(d) c(paste0("| ", paste(names(d), collapse = " | "), " |"),
  paste0("|", paste(ifelse(sapply(d, function(v) all(grepl("^[-+−]?[0-9]", v) | v == "–")), "---:", "---"), collapse = "|"), "|"),
  apply(d, 1, function(r) paste0("| ", paste(r, collapse = " | "), " |")), "")
base <- function(s) sub("_v[0-9]+$", "", s)

# ---------- lectura ----------
leer <- function(cr) {
  f <- file.path(RPIPE, "outputs", "gisd30_reglas", "reportes", cr, "datos.js")
  if (!file.exists(f)) stop("falta ", f, ": correr el paso 49 para ", cr)
  tx <- paste(readLines(f, encoding = "UTF-8", warn = FALSE)[-1], collapse = "\n")
  fromJSON(sub(";\\s*$", "", sub("^window\\.REP = ", "", tx)), simplifyVector = FALSE)
}
REP <- setNames(lapply(CORR, leer), CORR)
# una fila por corrida x aglomerado, con todo lo que se usa
filas <- list()
for (cr in CORR) for (s in unlist(REP[[cr]]$orden)) {
  d <- REP[[cr]]$aglos[[s]]; t <- d$tip
  nv <- function(p) t[[p]]$inf + t[[p]]$ext + t[[p]]$sal
  filas[[length(filas) + 1]] <- data.frame(corrida = cr, ag = base(s), slug = s, nombre = d$nombre, limite = d$limite,
    g90 = d$gisd[["1990"]], g20 = d$gisd[["2020"]], c90 = d$corr[["1990"]], c00 = d$corr[["2000"]], c10 = d$corr[["2010"]], c20 = d$corr[["2020"]],
    nuevo = nv("1990_2020"), inf = t[["1990_2020"]]$inf, ext = t[["1990_2020"]]$ext, sal = t[["1990_2020"]]$sal,
    sac = t[["1990_2000"]]$sac + t[["2000_2010"]]$sac + t[["2010_2020"]]$sac,
    sal_dec = t[["1990_2000"]]$sal + t[["2000_2010"]]$sal + t[["2010_2020"]]$sal,
    nuevo_dec = nv("1990_2000") + nv("2000_2010") + nv("2010_2020"))
}
D <- do.call(rbind, filas)
n_ag <- tapply(D$ag, D$corrida, length)[CORR]
comunes <- Reduce(intersect, split(D$ag, D$corrida))
SA <- file.path(SAL, "saltos_1ha.csv"); S <- if (file.exists(SA)) read.csv(SA) else NULL
chico <- function(cr, ags = comunes) if (is.null(S)) NA else sum(S$chico[S$corrida == cr & S$periodo == "1990-2020" & S$ag %in% ags])

# ---------- totales por corrida (solo los aglomerados presentes en todas, para comparar) ----------
tot <- function(cr, ags = comunes) { x <- D[D$corrida == cr & D$ag %in% ags, ]; as.list(colSums(x[, sapply(x, is.numeric)])) }
TOT <- setNames(lapply(CORR, tot), CORR)
md <- c("# Findings across the rule runs", "",
  sprintf("Generated %s by `Rpipe/scripts/50_hallazgos_reglas.R` from the data of each run's report (step 49: the same numbers as its `index.html` and `REPORTE.md`)%s. No number is typed by hand. Areas in km² inside the final boundary of each agglomeration.",
          format(Sys.time(), "%Y-%m-%d %H:%M"), if (!is.null(S)) " and the leapfrog patches of step 48 (`saltos_1ha.csv`)" else ""), "")
if (length(unique(n_ag)) > 1 || length(comunes) < max(n_ag))
  md <- c(md, sprintf("**Not every run has the same agglomerations** (%s). Totals and comparisons use the %d present in all.",
                      paste(sprintf("%s %d", ETQ[CORR], n_ag), collapse = ", "), length(comunes)), "")

# 1 · corridas
md <- c(md, "## 1 · The runs", "",
  tabla(data.frame(run = ETQ[CORR], folder = paste0("`", CORR, "`"), boundary = sapply(CORR, function(cr) { l <- unique(D$limite[D$corrida == cr]); if (any(grepl("^v21", l))) "v21" else paste(l, collapse = ", ") }),
    `based on` = sapply(CORR, function(cr) { b <- REP[[cr]]$base; if (nzchar(b)) paste0("`", sub("[.]json$", "", b), "`") else "–" }),
    `what changes` = sapply(CORR, function(cr) { x <- unlist(REP[[cr]]$cambios); if (length(x)) gsub("\\|", "/", paste(x, collapse = "; ")) else "–" }),
    report = sprintf("[page](../reportes/%s/index.html) · [md](../reportes/%s/REPORTE.md)", CORR, CORR), check.names = FALSE)))

# 2 · los 31 juntos
fila2 <- function(cr) { x <- TOT[[cr]]; ch <- chico(cr)
  data.frame(run = ETQ[[cr]], `GISD30 1990` = f1(x$g90), `corrected 1990` = f1(x$c90), `GISD30 2020` = f1(x$g20), `corrected 2020` = f1(x$c20),
    `corrected / GISD30, 2020` = p0(x$c20 / x$g20), `growth 1990–2020` = sprintf("%s (%s)", sg(x$c20 - x$c90), p0((x$c20 - x$c90) / x$c90)),
    `new 1990–2020` = f1(x$nuevo), infill = p0(x$inf / x$nuevo), extension = p0(x$ext / x$nuevo), leapfrog = p0(x$sal / x$nuevo),
    `leapfrog without < 1 ha` = if (is.na(ch)) "–" else p0((x$sal - ch) / (x$nuevo - ch)), `in patches < 1 ha` = if (is.na(ch)) "–" else f1(ch),
    `disappears next decade` = sprintf("%s (%s of the decades' new)", f1(x$sac), p0(x$sac / x$nuevo_dec)), check.names = FALSE) }
md <- c(md, sprintf("## 2 · All %d agglomerations together", length(comunes)), "",
  "- **corrected / GISD30**: how much of GISD30's 2020 built-up survives the rules (net of what they add).",
  "- **new 1990–2020** split by type (Angel): infill inside the 1990 urban extent, extension touching it, leapfrog away from it. **Leapfrog without < 1 ha** drops leapfrog patches under 1 ha (about 11 pixels), mostly isolated pixels.",
  "- **disappears next decade**: built-up of one decade that the corrected layer of the next decade no longer has (1990→2000, 2000→2010, 2010→2020 summed). Real built-up rarely disappears, so this measures the rules' inconsistency between years; ideally zero.", "",
  tabla(do.call(rbind, lapply(CORR, fila2))))

# 3 · que hace cada cambio
efecto <- function(i) { a <- CORR[i - 1]; b <- CORR[i]; x <- TOT[[a]]; y <- TOT[[b]]
  sx <- x$sal / x$nuevo; sy <- y$sal / y$nuevo
  data.frame(change = sprintf("%s → %s", ETQ[[a]], ETQ[[b]]), `corrected 1990` = sg(y$c90 - x$c90), `corrected 2020` = sg(y$c20 - x$c20),
    `new 1990–2020` = sg(y$nuevo - x$nuevo), `leapfrog share` = spp(sy - sx), `disappears next decade` = sg(y$sac - x$sac), check.names = FALSE) }
if (length(CORR) > 1) md <- c(md, "## 3 · What each change does", "",
  "Each run against the one before it, all agglomerations together (km², and percentage points for the leapfrog share).", "",
  tabla(do.call(rbind, lapply(seq_along(CORR)[-1], efecto))))

# 4 · casos de Pedro
md <- c(md, "## 4 · The cases in Pedro's review", "")
for (cs in CASOS) {
  x <- D[D$ag == cs, ]; if (!nrow(x)) next
  x <- x[match(CORR, x$corrida), ]; x <- x[!is.na(x$corrida), ]
  md <- c(md, sprintf("**%s** (GISD30 2020: %s km²)", x$nombre[1], f1(x$g20[1])), "",
    tabla(data.frame(run = ETQ[x$corrida], boundary = x$limite, `corrected 1990` = f1(x$c90), `corrected 2020` = f1(x$c20),
      `corrected / GISD30, 2020` = p0(x$c20 / x$g20), `growth 1990–2020` = p0((x$c20 - x$c90) / x$c90),
      leapfrog = p0(x$sal / x$nuevo), `disappears next decade` = f1(x$sac), check.names = FALSE)))
}

# 5 · por aglomerado
ancho <- function(f, fmt) { ags <- sort(unique(D$ag)); r <- data.frame(agglomeration = sapply(ags, function(a) D$nombre[D$ag == a][1]))
  for (cr in CORR) { x <- D[D$corrida == cr, ]; r[[ETQ[[cr]]]] <- sapply(ags, function(a) { i <- which(x$ag == a); if (length(i)) fmt(f(x[i, ])) else "–" }) }
  r[order(r$agglomeration), ] }
md <- c(md, "## 5 · Each agglomeration", "",
  "### Corrected built-up 2020 as a share of GISD30 2020", "", "Below 100 %: the rules removed more than they added.", "",
  tabla(ancho(function(x) x$c20 / x$g20, p0)),
  "### Growth of the corrected built-up, 1990–2020", "", tabla(ancho(function(x) (x$c20 - x$c90) / x$c90, p0)),
  "### Leapfrog share of the new built-up, 1990–2020", "", tabla(ancho(function(x) x$sal / x$nuevo, p0)),
  "### Built-up that disappears in the next decade (km², three decades summed)", "", tabla(ancho(function(x) x$sac, f1)))

# avisos: datos, no opinion
ult <- arg("--avisos", CORR[length(CORR)]); if (ult %in% ETQ) ult <- names(ETQ)[ETQ == ult]; x <- D[D$corrida == ult, ]   # corrida de los avisos (etiqueta o carpeta)
md <- c(md, sprintf("### Flags in run %s", ETQ[[ult]]), "",
  sprintf("- Corrected 2020 below 80 %% of GISD30 2020: %s.", { y <- x[x$c20 / x$g20 < 0.8, ]; if (nrow(y)) paste(sprintf("%s (%s)", y$nombre, p0(y$c20 / y$g20))[order(y$c20 / y$g20)], collapse = ", ") else "none" }),
  sprintf("- Built-up that disappears above 10 %% of the decades' new built-up: %s.", { y <- x[x$sac / x$nuevo_dec > 0.1, ]; if (nrow(y)) paste(sprintf("%s (%s km², %s)", y$nombre, f1(y$sac), p0(y$sac / y$nuevo_dec))[order(-y$sac / y$nuevo_dec)], collapse = ", ") else "none" }),
  sprintf("- Leapfrog above 50 %% of the new built-up 1990–2020: %s.", { y <- x[x$sal / x$nuevo > 0.5, ]; if (nrow(y)) paste(sprintf("%s (%s)", y$nombre, p0(y$sal / y$nuevo))[order(-y$sal / y$nuevo)], collapse = ", ") else "none" }), "")

LECTURA <- file.path(RPIPE, "scripts", "lib", "hallazgos_lectura.R")   # texto de lectura y recomendacion, con cifras de D/TOT
LEC <- character()
if (file.exists(LECTURA)) { source(LECTURA, local = TRUE); LEC <- lectura(); md <- c(md, LEC) }
writeLines(md, file.path(SAL, "HALLAZGOS.md"), useBytes = TRUE)
cat("HALLAZGOS.md ->", file.path(SAL, "HALLAZGOS.md"), "\n")

# ---------- la misma comparacion como pagina: <salida>/index.html + metodos.js + datos_metodos.js ----------
PER <- c("1990_2000", "2000_2010", "2010_2020", "1990_2020")
totrun <- function(cr) {   # suma de los aglomerados comunes, con el reparto por causa de cada anio (como el sankey)
  R0 <- REP[[cr]]; ss <- unlist(R0$orden); ss <- ss[base(ss) %in% comunes]; A0 <- as.character(unlist(R0$anios))
  sm <- function(f) Reduce(`+`, lapply(ss, function(s) f(R0$aglos[[s]])))
  cl <- function(y, k) { ks <- unique(unlist(lapply(ss, function(s) names(R0$aglos[[s]]$flujos[[y]][[k]]))))
    setNames(lapply(ks, function(c) sm(function(d) { v <- d$flujos[[y]][[k]][[c]]; if (is.null(v)) 0 else v })), ks) }
  list(gisd = setNames(lapply(A0, function(y) sm(function(d) d$gisd[[y]])), A0), corr = setNames(lapply(A0, function(y) sm(function(d) d$corr[[y]])), A0),
       flujos = setNames(lapply(A0, function(y) list(bb = sm(function(d) d$flujos[[y]]$bb), road = sm(function(d) d$flujos[[y]]$road),
                                                     rem = cl(y, "rem"), add = cl(y, "add"))), A0),
       tip = setNames(lapply(PER, function(p) setNames(lapply(c("inf", "ext", "sal", "amb", "sac"), function(k) sm(function(d) d$tip[[p]][[k]])),
                                                      c("inf", "ext", "sal", "amb", "sac"))), PER),
       chico = setNames(lapply(PER, function(p) if (is.null(S)) NA else sum(S$chico[S$corrida == cr & S$periodo == sub("_", "-", p) & S$ag %in% comunes])), PER))
}
r1 <- REP[[CORR[1]]]
M <- list(generado = format(Sys.time(), "%Y-%m-%d %H:%M"), salida = basename(SAL), n = length(comunes),
  recomendada = if ("C" %in% ETQ && length(LEC)) "C" else "",
  corridas = lapply(CORR, function(cr) list(id = cr, etq = ETQ[[cr]], base = REP[[cr]]$base, cambios = I(as.character(unlist(REP[[cr]]$cambios))),
                                             n = n_ag[[cr]], limite = if (any(grepl("^v21", D$limite[D$corrida == cr]))) "v21" else "v18")),
  anios = r1$anios, periodos = I(PER), colores = r1$colores, nombres = r1$nombres, tipos = r1$tipos,
  orden_rem = r1$orden_rem, orden_add = r1$orden_add, tot = setNames(lapply(CORR, totrun), ETQ[CORR]),
  aglos = lapply(sort(comunes), function(a) { x <- D[D$ag == a, ]
    list(ag = a, nombre = x$nombre[1], por = setNames(lapply(CORR, function(cr) { y <- x[x$corrida == cr, ]
      list(slug = y$slug, g20 = y$g20, c90 = y$c90, c20 = y$c20, nuevo = y$nuevo, inf = y$inf, ext = y$ext, sal = y$sal, sac = y$sac, nuevo_dec = y$nuevo_dec,
           chico = if (is.null(S)) NA else sum(S$chico[S$corrida == cr & S$ag == a & S$periodo == "1990-2020"])) }), ETQ[CORR])) }),
  casos = I(CASOS[CASOS %in% comunes]), lectura = I(LEC))
writeLines(c("// generado por scripts/50_hallazgos_reglas.R; no editar", sprintf("window.MET = %s;", toJSON(M, auto_unbox = TRUE, digits = 6, null = "null", na = "null"))),
           file.path(SAL, "datos_metodos.js"), useBytes = TRUE)
file.copy(file.path(RPIPE, "scripts", "lib", "reporte_metodos.html"), file.path(SAL, "index.html"), overwrite = TRUE)
file.copy(file.path(RPIPE, "scripts", "lib", "reporte_metodos.js"), file.path(SAL, "metodos.js"), overwrite = TRUE)
cat("pagina ->", file.path(SAL, "index.html"), "\n")
