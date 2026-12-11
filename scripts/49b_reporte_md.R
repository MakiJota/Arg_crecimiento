# Paso 49b: la version markdown del reporte del paso 49, para UNA corrida de reglas. Lee los mismos datos que la pagina
# (outputs/gisd30_reglas/reportes/<config>/datos.js, que escribe 49), asi las cifras son identicas a las del HTML.
#   1 · los 31 juntos: construido por anio, de GISD30 al corregido por causa (el sankey en tabla), lo nuevo por tipo,
#       y la tabla por aglomerado
#   2 · cada aglomerado: construido por anio, lo que las reglas sacaron y sumaron en 2020, lo nuevo por tipo y periodo
# Salida: outputs/gisd30_reglas/reportes/<config>/REPORTE.md. Ninguna cifra se escribe a mano.
#
# Uso: Rscript scripts/49b_reporte_md.R --corrida <config>      (antes, el paso 49 de esa corrida)
suppressPackageStartupMessages(library(jsonlite))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
CORRIDA <- arg("--corrida"); if (is.null(CORRIDA)) stop("--corrida <config>")
DIR <- file.path(RPIPE, "outputs", "gisd30_reglas", "reportes", CORRIDA)
tx <- paste(readLines(file.path(DIR, "datos.js"), encoding = "UTF-8", warn = FALSE)[-1], collapse = "\n")
R <- fromJSON(sub(";\\s*$", "", sub("^window\\.REP = ", "", tx)), simplifyVector = FALSE)
A <- as.character(unlist(R$anios)); P <- unlist(R$periodos); N <- R$nombres; orden <- unlist(R$orden)
f1 <- function(x) formatC(x, format = "f", digits = 1, big.mark = ",")
pc <- function(x, t) ifelse(t > 0, paste0(formatC(100 * x / t, format = "f", digits = 0), " %"), "–")
sg <- function(x) paste0(ifelse(x >= 0, "+", "−"), f1(abs(x)))
per <- function(p) sub("_", "–", p)
nuevo <- function(t) t$inf + t$ext + t$sal
REM <- unlist(R$orden_rem); ADD <- unlist(R$orden_add)
ag <- R$aglos[orden]

# ---------- total de los aglomerados (misma suma que la pagina) ----------
sumar <- function(f) Reduce(`+`, lapply(ag, f))
TT <- list(gisd = setNames(lapply(A, function(y) sumar(function(d) d$gisd[[y]])), A),
           corr = setNames(lapply(A, function(y) sumar(function(d) d$corr[[y]])), A),
           mancha = setNames(lapply(A, function(y) sumar(function(d) d$mancha[[y]])), A),
           tip = setNames(lapply(P, function(p) setNames(lapply(c("inf", "ext", "sal", "amb", "sac"), function(k) sumar(function(d) d$tip[[p]][[k]])),
                                                       c("inf", "ext", "sal", "amb", "sac"))), P),
           flujos = setNames(lapply(A, function(y) {
             cl <- function(k, c) sumar(function(d) { v <- d$flujos[[y]][[k]][[c]]; if (is.null(v)) 0 else v })
             list(bb = sumar(function(d) d$flujos[[y]]$bb), road = sumar(function(d) d$flujos[[y]]$road),
                  rem = setNames(lapply(REM, function(c) cl("rem", c)), REM), add = setNames(lapply(ADD, function(c) cl("add", c)), ADD)) }), A))
val <- function(l, k) { v <- l[[k]]; if (is.null(v)) 0 else v }

# ---------- tablas ----------
t_construido <- function(D) c(
  sprintf("| km² | %s |", paste(A, collapse = " | ")), sprintf("|---|%s|", paste(rep("---:", length(A)), collapse = "|")),
  sprintf("| GISD30 | %s |", paste(f1(sapply(A, function(y) D$gisd[[y]])), collapse = " | ")),
  sprintf("| corrected | %s |", paste(f1(sapply(A, function(y) D$corr[[y]])), collapse = " | ")),
  sprintf("| corrected minus GISD30 | %s |", paste(sg(sapply(A, function(y) D$corr[[y]] - D$gisd[[y]])), collapse = " | ")),
  sprintf("| urban extent of the corrected layer | %s |", paste(f1(sapply(A, function(y) D$mancha[[y]])), collapse = " | ")))
t_flujos <- function(D, anios = A) {
  b0 <- function(y) { F <- D$flujos[[y]]; F$bb + F$road + sum(sapply(REM, function(c) val(F$rem, c))) }
  fila <- function(et, f, signo = "") {
    v <- sapply(anios, function(y) f(D$flujos[[y]])); if (all(v == 0)) return(NULL)
    sprintf("| %s | %s |", et, paste(sprintf("%s%s (%s)", signo, f1(v), pc(v, sapply(anios, b0))), collapse = " | ")) }
  c(sprintf("| km² (%% of GISD30) | %s |", paste(anios, collapse = " | ")), sprintf("|---|%s|", paste(rep("---:", length(anios)), collapse = "|")),
    sprintf("| GISD30 built-up | %s |", paste(f1(sapply(anios, b0)), collapse = " | ")),
    fila(N$bb, function(F) F$bb), fila(N$od, function(F) F$road),
    unlist(lapply(REM, function(c) fila(paste("removed:", N[[c]]), function(F) val(F$rem, c), "−"))),
    unlist(lapply(ADD, function(c) fila(paste("added:", N[[c]]), function(F) val(F$add, c), "+"))),
    sprintf("| corrected built-up | %s |", paste(f1(sapply(anios, function(y) D$corr[[y]])), collapse = " | ")))
}
t_tipo <- function(D) c("| period | infill | extension | leapfrog | new, total | km² a year | removed by a rule |", "|---|---:|---:|---:|---:|---:|---:|",
  sapply(P, function(p) { t <- D$tip[[p]]; n <- nuevo(t); an <- as.numeric(substr(p, 6, 9)) - as.numeric(substr(p, 1, 4))
    sprintf("| %s | %s (%s) | %s (%s) | %s (%s) | %s | %s | %s |", per(p), f1(t$inf), pc(t$inf, n), f1(t$ext), pc(t$ext, n),
            f1(t$sal), pc(t$sal, n), f1(n), f1(n / an), f1(t$sac)) }))
t_aglos <- function() {
  fila <- function(nm, lim, d) { t <- d$tip[["1990_2020"]]; n <- nuevo(t); c0 <- d$corr[["1990"]]; c1 <- d$corr[["2020"]]
    sprintf("| %s | %s | %s | %s | %s | %s | %s (%s) | %s | %s (%s) | %s (%s) | %s (%s) |", nm, lim, f1(d$gisd[["1990"]]), f1(c0), f1(d$gisd[["2020"]]), f1(c1),
            sg(c1 - c0), pc(c1 - c0, c0), f1(n), f1(t$inf), pc(t$inf, n), f1(t$ext), pc(t$ext, n), f1(t$sal), pc(t$sal, n)) }
  c("| agglomeration | boundary | GISD30 1990 | corrected 1990 | GISD30 2020 | corrected 2020 | growth 1990–2020 | new 1990–2020 | infill | extension | leapfrog |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    sapply(orden, function(s) fila(sprintf("[%s](#%s)", ag[[s]]$nombre, s), ag[[s]]$limite, ag[[s]])),
    fila(sprintf("**All %d**", length(ag)), "", TT))
}

# ---------- documento ----------
t <- TT$tip[["1990_2020"]]; n <- nuevo(t); c0 <- TT$corr[["1990"]]; c1 <- TT$corr[["2020"]]
cab <- c(sprintf("# Built-up and growth · run `%s`", CORRIDA), "",
  sprintf("GISD30 corrected by the rules, inside the final boundary of each agglomeration. %d of 31 agglomerations%s. Generated %s by `Rpipe/scripts/49b_reporte_md.R` from the data of the interactive page ([index.html](index.html), maps and sankey), so every number is the same as there; none is typed by hand.",
          length(ag), if (length(R$faltan)) paste0(" (missing: ", paste(unlist(R$faltan), collapse = ", "), ")") else "", R$generado), "")
if (nzchar(R$base) || length(R$cambios)) cab <- c(cab, sprintf("Rules: based on `%s`%s.", R$base,
  if (length(R$cambios)) paste0("; changes: ", paste(unlist(R$cambios), collapse = "; ")) else ""), "")
md <- c(cab,
  "## 1 · All agglomerations together", "",
  sprintf("- Corrected built-up: **%s km²** in 1990 and **%s km²** in 2020 (GISD30 as it comes: %s and %s km²).", f1(c0), f1(c1), f1(TT$gisd[["1990"]]), f1(TT$gisd[["2020"]])),
  sprintf("- Growth 1990–2020: %s km² (%s).", sg(c1 - c0), pc(c1 - c0, c0)),
  sprintf("- New built-up 1990–2020: %s km², of which infill %s km² (%s), extension %s km² (%s), leapfrog %s km² (%s).",
          f1(n), f1(t$inf), pc(t$inf, n), f1(t$ext), pc(t$ext, n), f1(t$sal), pc(t$sal, n)), "",
  "### Built-up per year", "", t_construido(TT), "",
  "### From GISD30 to the corrected layer", "",
  "What GISD30 marks as built that the rules keep, remove (by cause) and add; the table form of the sankey. In brackets, share of GISD30's built-up that year.", "",
  t_flujos(TT), "",
  "### What is new, by type", "",
  "New built-up in the corrected layer: **infill** inside the urban extent of the first year, **extension** in patches touching it, **leapfrog** in patches that do not (Angel et al., *Atlas of Urban Expansion*).", "",
  t_tipo(TT), "",
  "### Each agglomeration", "", "km² inside the final boundary.", "", t_aglos(), "",
  "## 2 · Each agglomeration", "")
for (s in orden) {
  d <- ag[[s]]; t <- d$tip[["1990_2020"]]; n <- nuevo(t); c0 <- d$corr[["1990"]]; c1 <- d$corr[["2020"]]
  md <- c(md, sprintf('<a id="%s"></a>', s), sprintf("### %s", d$nombre), "",
    sprintf("Boundary %s. Corrected built-up %s km² in 1990 and %s km² in 2020 (%s, %s); new built-up 1990–2020 %s km²: infill %s, extension %s, leapfrog %s. Maps: [index.html#%s](index.html#%s).",
            d$limite, f1(c0), f1(c1), sg(c1 - c0), pc(c1 - c0, c0), f1(n), pc(t$inf, n), pc(t$ext, n), pc(t$sal, n), s, s), "",
    t_construido(d), "", "From GISD30 to the corrected layer, 1990 and 2020:", "", t_flujos(d, c("1990", "2020")), "",
    t_tipo(d), "")
}
md <- c(md, "## Notes", "",
  "- Overture (buildings, roads, land use, airports) shows today and is used to correct every year.",
  "- Areas are the real ground area of each 30 m cell. The rule-by-rule numbers of the rules engine use its own km² per pixel, so the last decimal can differ.",
  "- Exploratory results; the rules were tuned by eye and may change after validation.")
writeLines(md, file.path(DIR, "REPORTE.md"), useBytes = TRUE)
cat(sprintf("REPORTE.md: %d aglomerados -> %s\n", length(ag), file.path(DIR, "REPORTE.md")))
