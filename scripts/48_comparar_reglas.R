# -*- coding: utf-8 -*-
# Paso 48 · Compara corridas del GISD30 corregido por reglas (pasos 43-44) y escribe un reporte para decidir (nuevo).
# Exploratorio: ningun numero es cifra del proyecto. Todos los numeros del reporte salen de las salidas de 43-44.
#
# ENTRADAS  outputs/gisd30_reglas/<corrida>/ de cada corrida: <slug>/meta.json (construido antes y despues de las
#           reglas, km2 por pixel), <slug>/raw/<anio>_cls.u8 (clase de cada pixel: que regla lo cambio),
#           <slug>.gpkg (tipologia_<a>_<b>), resumen_tipologia.csv y la configuracion <corrida>.json
# SALIDAS   outputs/gisd30_reglas/<salida>/REPORTE.md y las tablas en csv
#
# Construido = construido del motor + calles (los pixeles de calle siguen construidos; regla del 2026-12-10).
#
# Uso: Rscript Rpipe/scripts/48_comparar_reglas.R --corridas a,b,c [--salida comparacion_v21] [--sin-saltos | --reusar-saltos]

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"),
           PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(terra); library(jsonlite) })
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
RPIPE <- dirname(normalizePath(dirname(script), winslash = "/"))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
CORR <- strsplit(arg("--corridas", ""), ",")[[1]]
stopifnot(length(CORR) >= 1)
BASE <- file.path(RPIPE, "outputs", "gisd30_reglas")
SAL <- file.path(BASE, arg("--salida", "comparacion_v21")); dir.create(SAL, showWarnings = FALSE, recursive = TRUE)
KN <- c("", "rb", "ru", "oo", "rr", "ro", "rf", "of", "ow", "oc", "on", "od", "re", "rx", "fa")
CLASES <- c(ow = "agua o area protegida (quita)", oc = "cultivo sin edificio (quita)", on = "sin edificio cerca (quita)",
            od = "calle (marca, sigue construido)", re = "borde, regla 1 (quita)", of = "relleno Overture (agrega)",
            fa = "aeropuerto (agrega)")
ANIOS <- c("1990", "2000", "2010", "2020")
f1 <- function(x) formatC(x, format = "f", digits = 1, big.mark = ".", decimal.mark = ",")
pc <- function(x) paste0(formatC(100 * x, format = "f", digits = 1, decimal.mark = ","), " %")
nombre_ag <- function(s) sub("_v[0-9]+$", "", s)

# ---- lectura de cada corrida -------------------------------------------------------------------------------------
leer <- function(cr) {
  d <- file.path(BASE, cr)
  metas <- Sys.glob(file.path(d, "*", "meta.json"))
  filas <- list(); clases <- list()
  for (m in metas) {
    slug <- basename(dirname(m)); j <- fromJSON(m, simplifyVector = FALSE)
    for (a in ANIOS) {
      A <- j$anios[[a]]; if (is.null(A)) next
      filas[[length(filas) + 1]] <- data.frame(corrida = cr, slug = slug, ag = nombre_ag(slug), anio = a,
                                               crudo = A$T[[1]]$cb + A$T[[1]]$ob, corregido = A$T[[5]]$cb + A$T[[5]]$ob)   # construido = cb + calles (ob)
      f <- file.path(dirname(m), "raw", paste0(a, "_cls.u8"))
      if (file.exists(f)) {
        n <- tabulate(readBin(f, "integer", n = file.size(f), size = 1, signed = FALSE) + 1L, nbins = 16)
        km <- sapply(names(CLASES), function(k) n[match(k, KN)] * A$f_km2_px)
        clases[[length(clases) + 1]] <- data.frame(corrida = cr, slug = slug, ag = nombre_ag(slug), anio = a,
                                                   clase = names(CLASES), km2 = km)
      }
    }
  }
  tip <- read.csv(file.path(d, "resumen_tipologia.csv"))
  tip <- tip[grepl("^tipologia", tip$capa), ]
  tip$corrida <- cr; tip$ag <- nombre_ag(tip$aglomerado)
  list(base = do.call(rbind, filas), clases = do.call(rbind, clases), tip = tip,
       cfg = fromJSON(file.path(d, paste0(cr, ".json")), simplifyVector = FALSE))
}
R <- lapply(CORR, leer); names(R) <- CORR
# etiquetas cortas para las tablas anchas: la corrida de referencia (la que reviso Pedro) es "Ref", las demas A, B, C...
ETQ <- if (grepl("cordoba_v18", CORR[1])) c("Ref", LETTERS[seq_len(length(CORR) - 1)]) else LETTERS[seq_along(CORR)]
names(ETQ) <- CORR
B <- do.call(rbind, lapply(R, `[[`, "base")); C <- do.call(rbind, lapply(R, `[[`, "clases"))
TP <- do.call(rbind, lapply(R, `[[`, "tip"))
n_ag <- sapply(CORR, function(cr) length(unique(B$slug[B$corrida == cr])))
if (length(unique(n_ag)) > 1) warning("las corridas no tienen los mismos aglomerados: ", paste(CORR, n_ag, collapse = ", "))

# ---- saltos de menos de 1 ha (parches de salto 8-conexos, desde los gpkg de 44) -----------------------------------
saltos <- function(cr) {
  out <- list()
  for (g in Sys.glob(file.path(BASE, cr, "*.gpkg"))) {
    slug <- sub("[.]gpkg$", "", basename(g))
    for (per in c("1990_2000", "2000_2010", "2010_2020", "1990_2020")) {
      t <- rast(g, subds = paste0("tipologia_", per)); a <- cellSize(t, unit = "km")
      p <- patches(ifel(t == 3, 1, NA), directions = 8)
      z <- zonal(a, p, "sum"); km <- if (nrow(z)) z[[2]] else numeric(0)
      out[[length(out) + 1]] <- data.frame(corrida = cr, ag = nombre_ag(slug), periodo = sub("_", "-", per),
                                           salto = sum(km), chico = sum(km[km < 0.01]), n_chico = sum(km < 0.01))
    }
  }
  do.call(rbind, out)
}
if ("--reusar-saltos" %in% args && file.exists(file.path(SAL, "saltos_1ha.csv"))) {
  S <- read.csv(file.path(SAL, "saltos_1ha.csv"))   # no depende de las calles: sale de la tipologia de 44
  faltan <- setdiff(CORR, unique(S$corrida))          # corridas nuevas: solo esas se miden
  if (length(faltan)) { S <- rbind(S, do.call(rbind, lapply(faltan, saltos))); write.csv(S, file.path(SAL, "saltos_1ha.csv"), row.names = FALSE) }
  S <- S[S$corrida %in% CORR, ]
} else if (!("--sin-saltos" %in% args)) {
  S <- do.call(rbind, lapply(CORR, saltos)); write.csv(S, file.path(SAL, "saltos_1ha.csv"), row.names = FALSE)
} else S <- NULL
write.csv(B, file.path(SAL, "construido.csv"), row.names = FALSE)
write.csv(C, file.path(SAL, "clases.csv"), row.names = FALSE)
write.csv(TP, file.path(SAL, "tipologia.csv"), row.names = FALSE)

# ---- reporte ------------------------------------------------------------------------------------------------------
L <- character(0); w <- function(...) L <<- c(L, paste0(...))
tabla <- function(df) {
  w("| ", paste(names(df), collapse = " | "), " |"); w("|", paste(rep("---", ncol(df)), collapse = "|"), "|")
  for (i in seq_len(nrow(df))) w("| ", paste(df[i, ], collapse = " | "), " |"); w("")
}
w("# GISD30 corregido por reglas: comparacion de corridas")
w("")
w("Generado por `scripts/48_comparar_reglas.R` el ", format(Sys.time(), "%Y-%m-%d %H:%M"),
  ". Exploratorio: ningun numero es cifra del proyecto. Todos salen de las salidas de los pasos 43-44 de cada corrida.")
w("Aglomerados por corrida: ", paste(paste0(CORR, " ", n_ag), collapse = ", "), ". Limite: final v21 (los 21 aglomerados ",
  "cuyo limite no cambio entre v18 y v21 usan sus capas `_v18`, que son las mismas).")
w("")
w("## 1. Las corridas")
w("")
w("Cada corrida cambia una cosa respecto de la anterior, salvo la primera, que cambia varias respecto de la de Pedro.")
w("")
cf <- data.frame(etiqueta = ETQ, corrida = paste0("`", CORR, "`"),
                 base = sapply(R, function(x) paste0("`", sub("[.]json$", "", x$cfg$based_on %||% ""), "`")),
                 cambios = sapply(R, function(x) if (is.null(x$cfg$changes)) "configuracion revisada por Pedro el 2026-12-09" else
                   paste(paste0("**", names(x$cfg$changes), "**: ", unlist(x$cfg$changes)), collapse = "<br>")),
                 carpeta = paste0("`outputs/gisd30_reglas/", CORR, "/`"))
tabla(cf)
w("Que hace cada regla, en pocas palabras (motor: `docs/visor/final_rules_cut.html`):")
w("")
w("- **Regla 0, Overture** (lo que hay hoy en el mapa). Quita: pixeles de agua (`oa`), de area protegida (`op`; con `opb`, ",
  "salvo si hay un edificio a 30 m o menos), de cultivo sin edificio cerca (`oc`) y sin ningun edificio cerca (`os`); ",
  "estas dos ultimas solo fuera de la ciudad y en radios por debajo del percentil `oq`. Agrega: aeropuertos activos ",
  "(`ofa`) y, si esta prendido, el relleno con edificios (`ofe`) y espacios publicos de hoy (`ofp`), que con `ofh` ",
  "solo actua en 2020.")
w("- **Regla 1, borde** (`D`, `E`): en una franja de `D` m del borde de la ciudad, quita el construido con menos de `E` % ",
  "construido alrededor (150 m). Con `E` = 0 no quita nada, pero la franja sigue marcada y la regla 2 no la rellena.")
w("- **Regla 2, relleno**: rellena lo abierto dentro de la ciudad en radios densos: parches de hasta `tam` ha desde el ",
  "percentil `p2`, de hasta `tamb` ha desde `p2b`, y todo lo abierto desde `p2t`.")
w("- **Regla 3, recorte**: recorta construido en radios donde el construido supera la huella de los edificios (`p3`, `pf`).")
w("- **`pref`**: los cortes de densidad (percentiles) se fijan una vez con los radios 2022; apagado, se recalculan en cada ",
  "anio y despues de cada regla.")
w("")

w("## 2. Construido de los 31, antes y despues de las reglas (km2)")
w("")
w("Construido incluye las calles: un pixel de calle sigue construido.")
w("")
t2 <- aggregate(cbind(crudo, corregido) ~ corrida + anio, B, sum)
crudo <- t2[t2$corrida == CORR[1], c("anio", "crudo")]
d2 <- data.frame(anio = crudo$anio, `GISD30 sin reglas` = f1(crudo$crudo), check.names = FALSE)
for (cr in CORR) d2[[cr]] <- f1(t2$corregido[t2$corrida == cr][match(d2$anio, t2$anio[t2$corrida == cr])])
tabla(d2)

w("## 3. Consistencia: construido que la correccion borra en la decada siguiente (km2)")
w("")
w("GISD30 solo suma: un pixel construido en un anio sigue construido despues. Lo que aparece aca es construido corregido ",
  "de un anio que el corregido del anio siguiente ya no tiene (clase \"built only in the first year\" de la tipologia). ",
  "Lo ideal es cero.")
w("")
q <- aggregate(km2 ~ corrida + periodo, TP[TP$codigo == 5, ], sum)
d3 <- data.frame(periodo = c("1990-2000", "2000-2010", "2010-2020"))
for (cr in CORR) d3[[cr]] <- f1(q$km2[q$corrida == cr][match(d3$periodo, q$periodo[q$corrida == cr])])
tabla(d3)

w("## 4. Crecimiento y tipologia (los 31)")
w("")
w("Nuevo = relleno + extension + salto de la tipologia de Angel sobre el corregido. Salto sin parches chicos: los ",
  "parches de salto de menos de 1 ha (8-conexos) se sacan del salto y de lo nuevo.")
w("")
nu <- aggregate(km2 ~ corrida + periodo + clase, TP[TP$codigo %in% 1:3, ], sum)
filas <- list()
for (cr in CORR) for (per in c("1990-2000", "2000-2010", "2010-2020", "1990-2020")) {
  x <- nu[nu$corrida == cr & nu$periodo == per, ]; tot <- sum(x$km2)
  sal <- sum(x$km2[x$clase == "leapfrog"])
  r <- data.frame(corrida = cr, periodo = per, nuevo = f1(tot), relleno = pc(sum(x$km2[x$clase == "infill"]) / tot),
                  extension = pc(sum(x$km2[x$clase == "extension"]) / tot), salto = pc(sal / tot))
  if (!is.null(S)) { s <- S[S$corrida == cr & S$periodo == per, ]; ch <- sum(s$chico)
    r$`salto sin < 1 ha` <- pc((sal - ch) / (tot - ch)); r$`km2 en parches < 1 ha` <- f1(ch) }
  filas[[length(filas) + 1]] <- r
}
tabla(do.call(rbind, filas))

w("## 5. Que hace cada regla de Overture (regla 0), los 31 (km2)")
w("")
for (a in c("1990", "2020")) {
  w("**", a, "**"); w("")
  cc <- aggregate(km2 ~ corrida + clase, C[C$anio == a, ], sum)
  d5 <- data.frame(clase = unname(CLASES))
  for (cr in CORR) d5[[cr]] <- f1(cc$km2[cc$corrida == cr][match(names(CLASES), cc$clase[cc$corrida == cr])])
  tabla(d5)
}

w("## 6. Casos de la revision de Pedro")
w("")
w("Construido 2020 sin reglas y corregido, y nuevo 2010-2020 corregido (km2). Rio Grande y Rawson los borraba el area ",
  "protegida; Neuquen y Gran Buenos Aires perdian mucho dentro de la ciudad; Rio Cuarto ganaba mucho con el relleno.")
w("")
casos <- c("ushuaia", "rawson", "neuquen", "buenos_aires", "rio_cuarto", "salta", "cordoba")
filas <- list()
for (ag in casos) {
  x <- B[B$ag == ag & B$anio == "2020", ]; if (!nrow(x)) next
  r <- data.frame(aglomerado = ag, `sin reglas` = f1(x$crudo[1]), check.names = FALSE)
  for (cr in CORR) {
    y <- x[x$corrida == cr, ]; n <- TP[TP$corrida == cr & TP$ag == ag & TP$periodo == "2010-2020" & TP$codigo %in% 1:3, ]
    r[[cr]] <- if (nrow(y)) paste0(f1(y$corregido), " · nuevo ", f1(sum(n$km2))) else "-"
  }
  filas[[length(filas) + 1]] <- r
}
tabla(do.call(rbind, filas))
w("Lo que quita cada regla en 2020 en esos aglomerados (km2):")
w("")
filas <- list()
for (ag in casos) for (cr in CORR) {
  x <- C[C$ag == ag & C$anio == "2020" & C$corrida == cr, ]; if (!nrow(x)) next
  r <- data.frame(aglomerado = ag, corrida = cr); for (k in c("ow", "oc", "on", "of", "fa")) r[[k]] <- f1(x$km2[x$clase == k])
  filas[[length(filas) + 1]] <- r
}
tabla(do.call(rbind, filas))
w("ow agua o protegida · oc cultivo · on sin edificio cerca · of relleno Overture · fa aeropuerto.")
w("")

w("## 7. Aglomerado por aglomerado")
w("")
w("Corridas: ", paste(paste0("**", ETQ, "** `", CORR, "`"), collapse = " · "), ".")
w("")
ags <- sort(unique(B$ag))
celda <- function(cr, f) tryCatch(f(cr), error = function(e) "-")

w("### 7.1 Construido 2020 corregido · nuevo 1990-2020 (km2)")
w("")
filas <- list()
for (ag in ags) {
  x <- B[B$ag == ag & B$anio == "2020", ]
  r <- data.frame(aglomerado = ag, `sin reglas 2020` = f1(x$crudo[1]), check.names = FALSE)
  for (cr in CORR) r[[ETQ[cr]]] <- celda(cr, function(cr) {
    y <- x[x$corrida == cr, ]; if (!nrow(y)) return("-")
    n <- TP[TP$corrida == cr & TP$ag == ag & TP$periodo == "1990-2020" & TP$codigo %in% 1:3, ]
    paste0(f1(y$corregido), " · ", f1(sum(n$km2))) })
  filas[[length(filas) + 1]] <- r
}
tabla(do.call(rbind, filas))

w("### 7.2 Construido que desaparece en la decada siguiente, suma de las tres decadas (km2; ideal 0)")
w("")
filas <- list()
for (ag in ags) {
  r <- data.frame(aglomerado = ag)
  for (cr in CORR) r[[ETQ[cr]]] <- f1(sum(TP$km2[TP$corrida == cr & TP$ag == ag & TP$codigo == 5 &
                                                 TP$periodo %in% c("1990-2000", "2000-2010", "2010-2020")]))
  filas[[length(filas) + 1]] <- r
}
tabla(do.call(rbind, filas))

for (a in c("1990", "2020")) {
  w("### 7.", if (a == "1990") "3" else "4", " Lo que hace la regla 0 en ", a, " (km2)")
  w("")
  w("Cada celda: agua o protegida / cultivo / sin edificio cerca quitados · relleno Overture / aeropuerto agregados.")
  w("")
  filas <- list()
  for (ag in ags) {
    r <- data.frame(aglomerado = ag)
    for (cr in CORR) r[[ETQ[cr]]] <- celda(cr, function(cr) {
      x <- C[C$ag == ag & C$anio == a & C$corrida == cr, ]; if (!nrow(x)) return("-")
      k <- function(z) f1(x$km2[x$clase == z])
      paste0(k("ow"), " / ", k("oc"), " / ", k("on"), " · +", k("of"), " / +", k("fa")) })
    filas[[length(filas) + 1]] <- r
  }
  tabla(do.call(rbind, filas))
}

w("### 7.5 Tipologia de lo nuevo 1990-2020: relleno / extension / salto (salto sin parches < 1 ha)")
w("")
filas <- list()
for (ag in ags) {
  r <- data.frame(aglomerado = ag)
  for (cr in CORR) r[[ETQ[cr]]] <- celda(cr, function(cr) {
    x <- TP[TP$corrida == cr & TP$ag == ag & TP$periodo == "1990-2020" & TP$codigo %in% 1:3, ]
    tot <- sum(x$km2); if (!tot) return("-")
    sal <- sum(x$km2[x$clase == "leapfrog"])
    t <- paste0(pc(sum(x$km2[x$clase == "infill"]) / tot), " / ", pc(sum(x$km2[x$clase == "extension"]) / tot), " / ", pc(sal / tot))
    if (!is.null(S)) { ch <- sum(S$chico[S$corrida == cr & S$ag == ag & S$periodo == "1990-2020"]); t <- paste0(t, " (", pc((sal - ch) / (tot - ch)), ")") }
    t })
  filas[[length(filas) + 1]] <- r
}
tabla(do.call(rbind, filas))
writeLines(L, file.path(SAL, "REPORTE.md"), useBytes = FALSE)
cat("reporte:", file.path(SAL, "REPORTE.md"), "\n")
