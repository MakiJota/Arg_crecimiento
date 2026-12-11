# Paso 51: GISD30 corregido sin construido que desaparece (nuevo, 2026-12-10).
# Toma las capas finales de una corrida de reglas (paso 43: <slug>/raw/<anio>_E4.u8, bit 0 = construido) y exige que
# lo construido no desaparezca: yendo de 2020 hacia atras, un pixel queda construido en un anio solo si tambien lo esta
# en el anio siguiente (2010 si 2020, 2000 si 2010, 1990 si 2000). 2020 no cambia.
# Por que: las reglas corrigen cada anio por separado; lo que una suma en 1990 y la del anio siguiente no tiene aparece
# como "construido que desaparece", y el construido real casi nunca desaparece. Con el relleno de Overture en todos los
# anios (Pedro), los edificios de hoy rellenan los centros densos de 1990 que GISD30 ve salpicados; como siguen en 2020,
# quedan. Lo que sobra (lo que el anio siguiente ya no tiene) se va.
# Los pixeles que saca llevan la clase "mo" (codigo 15 en <anio>_cls.u8, agregado a meta.json KN); en meta.json se
# descuentan del construido final de cada anio (T[5]: cb, y ob si eran calle).
#
# ENTRADAS  outputs/gisd30_reglas/<corrida>/ (pasos 43-44)
# SALIDAS   outputs/gisd30_reglas/<salida>/ con la misma forma (meta.json, raw/, la configuracion .json); despues
#           correr el 44 sobre esa carpeta
#
# --modo adelante (2026-12-10, Jonathan: "asumamos que no hay demoliciones"): al reves, hacia adelante desde 1990; lo
#   construido en un anio se suma a todos los siguientes (clase "ma"), 2020 incluido. Nada se saca.
# Uso: Rscript scripts/51_monotono.R --entrada <corrida> --salida <corrida nueva> [--modo atras|adelante] [--ciudades a,b]
suppressPackageStartupMessages(library(jsonlite))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
B <- file.path(RPIPE, "outputs", "gisd30_reglas")
ENT <- arg("--entrada"); SALN <- arg("--salida"); if (is.null(ENT) || is.null(SALN)) stop("--entrada <corrida> --salida <corrida nueva>")
E0 <- file.path(B, ENT); SAL <- file.path(B, SALN); dir.create(SAL, showWarnings = FALSE)
ANIOS <- c("1990", "2000", "2010", "2020")
ADELANTE <- identical(arg("--modo", "atras"), "adelante")

# configuracion: la de la entrada, con lo que cambia
cf <- fromJSON(file.path(E0, paste0(ENT, ".json")), simplifyVector = FALSE)
cf$based_on <- paste0(ENT, ".json")
cf$changes <- c(cf$changes, if (ADELANTE) list(mono = "no demolitions: going forward from 1990, a pixel built in a year stays built in every later year, 2020 included (step 51 --modo adelante)") else
  list(mono = "built-up cannot disappear: going back from 2020, a pixel stays built in a year only if it is built in the next one (step 51)"))
cf$use <- sprintf("Rscript Rpipe/scripts/51_monotono.R --entrada %s --salida %s; then 44 on the new folder", ENT, SALN)
write_json(cf, file.path(SAL, paste0(SALN, ".json")), auto_unbox = TRUE, pretty = TRUE, digits = NA)

slugs <- basename(dirname(Sys.glob(file.path(E0, "*", "meta.json"))))
pedidas <- arg("--ciudades"); if (!is.null(pedidas)) slugs <- intersect(slugs, strsplit(pedidas, ",")[[1]])
for (s in slugs) {
  d0 <- file.path(E0, s); d1 <- file.path(SAL, s); dir.create(file.path(d1, "raw"), recursive = TRUE, showWarnings = FALSE)
  m <- fromJSON(file.path(d0, "meta.json"), simplifyVector = FALSE); n <- m$w * m$h
  rd <- function(f) readBin(f, "integer", n = n, size = 1, signed = FALSE)
  wr <- function(v, f) writeBin(as.raw(v), f)
  for (f in list.files(file.path(d0, "raw"))) file.copy(file.path(d0, "raw", f), file.path(d1, "raw", f), overwrite = TRUE)
  if (ADELANTE) {
    # hacia adelante (sin demoliciones): lo construido en un anio sigue construido en todos los siguientes, 2020 incluido
    KN <- unlist(m$KN); if (!"ma" %in% KN) { KN <- c(KN, "ma"); m$KN <- as.list(KN) }
    MA <- match("ma", KN) - 1L
    ant <- rd(file.path(d1, "raw", "1990_E4.u8")) %% 2 == 1
    res <- c()
    for (y in ANIOS[-1]) {
      fe <- file.path(d1, "raw", paste0(y, "_E4.u8")); fc <- file.path(d1, "raw", paste0(y, "_cls.u8"))
      e <- rd(fe); cl <- rd(fc); b <- e %% 2 == 1
      suma <- ant & !b
      e[suma] <- e[suma] + 1L; cl[suma] <- MA
      wr(e, fe); wr(cl, fc)
      f <- m$anios[[y]]$f_km2_px; T5 <- m$anios[[y]]$T[[5]]
      T5$cb <- T5$cb + sum(suma) * f; m$anios[[y]]$T[[5]] <- T5
      res <- c(res, sprintf("%s +%.2f km2", y, sum(suma) * f))
      ant <- b | suma
    }
    write_json(m, file.path(d1, "meta.json"), auto_unbox = TRUE, digits = NA)
    cat(sprintf("%-26s sumado: %s\n", s, paste(res, collapse = " · ")))
    next
  }
  KN <- unlist(m$KN); if (!"mo" %in% KN) { KN <- c(KN, "mo"); m$KN <- as.list(KN) }
  MO <- match("mo", KN) - 1L; OD <- match("od", KN) - 1L
  sig <- rd(file.path(d1, "raw", "2020_E4.u8")) %% 2 == 1
  res <- c()
  for (y in rev(ANIOS[-4])) {
    fe <- file.path(d1, "raw", paste0(y, "_E4.u8")); fc <- file.path(d1, "raw", paste0(y, "_cls.u8"))
    e <- rd(fe); cl <- rd(fc); b <- e %% 2 == 1
    sale <- b & !sig
    e[sale] <- e[sale] - 1L; road <- sale & cl == OD; cl[sale] <- MO
    wr(e, fe); wr(cl, fc)
    f <- m$anios[[y]]$f_km2_px; T5 <- m$anios[[y]]$T[[5]]
    T5$cb <- T5$cb - sum(sale & !road) * f; T5$ob <- T5$ob - sum(road) * f; m$anios[[y]]$T[[5]] <- T5
    res <- c(res, sprintf("%s %.2f km2", y, sum(sale) * f))
    sig <- b & !sale
  }
  write_json(m, file.path(d1, "meta.json"), auto_unbox = TRUE, digits = NA)
  cat(sprintf("%-26s sacado: %s\n", s, paste(res, collapse = " · ")))
}
