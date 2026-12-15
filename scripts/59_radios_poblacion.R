# -*- coding: utf-8 -*-
# Paso 59 · Poblacion, viviendas y hogares de los cuatro censos sobre los radios 2022 del
# limite final v21 (nuevo). Exploratorio: ningun numero es cifra canonica del proyecto.
#
# QUE HACE. Una fila por radio 2022 dentro del limite final v21 de los 31 aglomerados, con
# personas, viviendas y hogares de 1991, 2001, 2010 y 2022 llevados a ese radio, mas el
# aglomerado y la provincia. Ademas, los radios NATIVOS de cada censo que caen mayormente
# dentro del limite, con sus conteos sin interpolar, y un control por aglomerado y censo.
#
# FUENTES
#   - Poligonos y conteos por radio: cartografia censal CEUR-CONICET (handle 11336/149711),
#     procesada por el paso 09: outputs/censos/radios_censos.gpkg, capas radios_<anio>
#     (EPSG:4326; las areas se miden en POSGAR 2007 / Argentina 3, EPSG:5347). Definiciones
#     de personas, hogares y viviendas: las del encabezado de 09_censos_radios.R.
#   - Radios 2022 y aglomerado: compartido/limite_final_v21/radios_limite_final_v21.csv,
#     filas con en_final = TRUE (un radio esta en un solo aglomerado).
#   - Nombre de provincia: la etiqueta que traen los propios tabulados de la fuente
#     (raw/censos/<anio>/census-data.parquet, valor_provincia -> etiqueta_provincia, con la
#     codificacion INDEC): la de 2022, salvo CABA, que 2022 abrevia "Caba" y se toma de 2010.
#   - Hogares 2010: el tabulado 2010 de la fuente es la muestra del cuestionario ampliado y
#     el paso 09 los deja NA. Si se pasa --redatam2010 <censo2010_redatam_html.tar.gz>
#     (5_fuentes_crudas del OneDrive del proyecto) se leen del cuestionario basico de
#     REDATAM con la misma regla del paso 09 (suma de la tenencia, hog_<prov>.html) y se
#     escriben en outputs/radios_aglomerados/hogares_2010_redatam.csv. Si no, hh_10 queda NA:
#     no se estima.
#
# EL PESO (la misma convencion que 10_crosswalk_radios.R y scripts/ag_6_crosswalk.py).
# Para un censo viejo y el 2022, cruzando poligonos en EPSG:5347:
#     w(i, j)       = area(viejo_i interseccion nuevo_j) / sum_i area(viejo_i interseccion nuevo_j)
#     w_desde(i, j) = area(viejo_i interseccion nuevo_j) / sum_j area(viejo_i interseccion nuevo_j)
# o sea, w es la parte del radio 2022 j que viene del radio viejo i, y w_desde la parte del
# radio viejo i que cae en el radio 2022 j. Un conteo viejo se lleva al 2022 con w_desde:
#     valor_2022[j] = sum_i conteo_viejo[i] * w_desde(i, j)
# Es reparto areal (supone la gente pareja dentro del radio viejo): exacto solo cuando el
# radio 2022 junta radios viejos enteros (w_desde = 1). Si el radio 2022 es una subdivision
# de uno viejo, el total del viejo se conserva pero su reparto entre los hijos es areal.
# Los denominadores son la suma de las intersecciones, como en el paso 10: para que sean
# completos se cruzan los radios viejos que tocan el limite contra TODOS los radios 2022 que
# los tocan, no solo los del limite. Los pesos se escriben solo para los radios 2022 del
# limite (cod_hasta en v21).
#
# CALIDAD, por censo viejo (sufijo _90, _00, _10):
#   wmax_   parte del area del radio 2022 que viene de un solo radio viejo (max de w)
#   nfuen_  radios viejos que aportan al menos 1 % del area del radio 2022
#   exacto_ parte del conteo de personas llevado al radio que viene de radios viejos
#           enteros (w_desde >= 0,995); 1 = sin reparto areal. NA si el conteo es 0.
#   tipo_   igual (mismo radio: w y w_desde >= 0,995), subdivision (el radio 2022 cae entero
#           en uno viejo que se parte), agregacion (junta radios viejos enteros), mixto.
#
# NATIVOS. Un radio viejo es del aglomerado si la mitad o mas de su area (sobre la suma de
# sus intersecciones con radios 2022) cae en radios 2022 del limite de ese aglomerado.
# Para 2022 los nativos son los radios del limite.
#
# CONTROL, por aglomerado y censo: suma interpolada sobre los radios 2022, suma de los
# nativos mayormente dentro, y suma de los nativos ponderada por la parte dentro (tiene que
# dar igual a la interpolada: controla el codigo). 2022: la tabla tiene que dar exactamente
# los valores del radio, y los del csv v21.
#
# ENTRADAS  outputs/censos/radios_censos.gpkg (09), compartido/limite_final_v21/
#           radios_limite_final_v21.csv (35b), raw/censos/2010/census-data.parquet (09)
# SALIDAS
#   outputs/censos/pesos_radios_<anio>_2022_v21.csv.gz  (1991) y
#   outputs/censos/pesos_radios_2001_2022.csv.gz, pesos_radios_2010_2022.csv.gz
#       cod_desde, cod_hasta, w, w_desde, desde, hasta. Codigos como texto. El de 1991 NO
#       pisa el pesos_radios_1991_2022.csv.gz del paso 10 (otro universo): se escribe con
#       sufijo _v21 y se compara contra el del paso 10.
#   outputs/radios_aglomerados/radios_poblacion.csv           la tabla ancha
#   outputs/radios_aglomerados/radios_poblacion_nativos.csv   nativos, largo, columna censo
#   outputs/radios_aglomerados/control_poblacion.csv          el control
#   outputs/radios_aglomerados/control_pesos.csv              exactitud del cruce por censo
#
# Uso: Rscript Rpipe/scripts/59_radios_poblacion.R [--redatam2010 <ruta tar.gz>]

Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"),
           PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
options(warn = 1)
suppressPackageStartupMessages({
  library(sf)
  library(arrow)
  library(dplyr)
})
sf_use_s2(FALSE)

script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
RPIPE <- normalizePath(file.path(dirname(script), ".."), winslash = "/")
CENSOS <- file.path(RPIPE, "outputs", "censos")
GPKG <- file.path(CENSOS, "radios_censos.gpkg")
V21 <- file.path(RPIPE, "compartido", "limite_final_v21", "radios_limite_final_v21.csv")
TAB2010 <- file.path(RPIPE, "raw", "censos", "2010", "census-data.parquet")
TAB2022 <- file.path(RPIPE, "raw", "censos", "2022", "census-data.parquet")
SAL <- file.path(RPIPE, "outputs", "radios_aglomerados")
dir.create(SAL, showWarnings = FALSE, recursive = TRUE)

args <- commandArgs(trailingOnly = TRUE)
arg <- function(nombre, defecto) {
  i <- match(nombre, args)
  if (is.na(i) || i == length(args)) defecto else args[i + 1]
}
REDATAM <- arg("--redatam2010", "")
CRS_METRICO <- 5347
ENTERO <- 0.995
VIEJOS <- c("1991" = "90", "2001" = "00", "2010" = "10")
VARS <- c(pop = "personas", homes = "viviendas", hh = "hogares")

miles <- function(x, d = 0) format(round(x, d), big.mark = ".", decimal.mark = ",", nsmall = d)
escribir_gz <- function(d, f) { con <- gzfile(f, "w"); write.csv(d, con, row.names = FALSE); close(con) }


# ---- radios 2022 del limite --------------------------------------------------------

v21 <- read.csv(V21, colClasses = c(cod = "character", prov = "character",
                                    aglomerado = "character", nombre = "character"),
                encoding = "UTF-8")
v21 <- v21[v21$en_final %in% TRUE, ]
if (anyDuplicated(v21$cod)) stop("hay radios 2022 en dos aglomerados del v21", call. = FALSE)
if (any(nchar(v21$cod) != 9)) stop("codigos 2022 que no tienen 9 caracteres", call. = FALSE)
if (any(v21$prov != substr(v21$cod, 1, 2))) stop("prov del v21 no coincide con el codigo", call. = FALSE)
cat(sprintf("v21: %s radios 2022 en %d aglomerados\n", miles(nrow(v21)), length(unique(v21$aglomerado))))

leer <- function(y) {
  g <- st_read(GPKG, layer = paste0("radios_", y), quiet = TRUE)
  g <- st_transform(g[, c("cod", "prov", "personas", "hogares", "viviendas", "km2")], CRS_METRICO)
  mal <- !st_is_valid(g)
  if (any(mal)) st_geometry(g)[mal] <- st_make_valid(st_geometry(g)[mal])
  g
}

r22 <- leer("2022")
falta <- setdiff(v21$cod, r22$cod)
if (length(falta)) stop(length(falta), " radios del v21 no estan en radios_2022", call. = FALSE)
S <- r22[match(v21$cod, r22$cod), ]
S$aglomerado <- v21$aglomerado


# ---- hogares 2010 (REDATAM) --------------------------------------------------------

redatam_2010 <- function(tar) {
  # la misma lectura que redatam_2010() de 09_censos_radios.R: tras cada codigo de 9
  # digitos vienen las 6 columnas de la tenencia (hog_*.html); hogares = su suma
  tmp <- tempfile("redatam_")
  on.exit(unlink(tmp, recursive = TRUE), add = TRUE)
  todos <- untar(tar, list = TRUE)
  quiero <- todos[grepl("^hog_\\d+\\.html$", basename(todos))]
  untar(tar, files = quiero, exdir = tmp)
  hog <- c()
  for (n in quiero) {
    s <- paste(readLines(file.path(tmp, n), encoding = "latin1", warn = FALSE), collapse = " ")
    s <- gsub("&[a-zA-Z#0-9]+;", " ", gsub("<[^>]+>", " ", s))
    tok <- strsplit(trimws(s), "\\s+")[[1]]
    for (i in which(grepl("^\\d{9}$", tok))) {
      sig <- tok[i + 1:6]
      if (length(sig) == 6 && all(grepl("^\\d+$", sig))) hog[tok[i]] <- sum(as.numeric(sig))
    }
  }
  hog
}


# ---- cruce de un censo viejo con 2022 ----------------------------------------------

cruce <- function(viejo, y) {
  # radios viejos que tocan el limite; contra todos los 2022 que los tocan
  E <- viejo[lengths(st_intersects(viejo, S)) > 0, ]
  N <- r22[lengths(st_intersects(r22, E)) > 0, ]
  x <- suppressWarnings(st_intersection(st_sf(cod_desde = E$cod, geometry = st_geometry(E)),
                                        st_sf(cod_hasta = N$cod, geometry = st_geometry(N))))
  t <- data.frame(cod_desde = x$cod_desde, cod_hasta = x$cod_hasta, a = as.numeric(st_area(x)))
  t <- t[t$a > 0, ]
  t <- aggregate(a ~ cod_desde + cod_hasta, t, sum)
  t$w <- t$a / ave(t$a, t$cod_hasta, FUN = sum)        # completo solo para los 2022 del limite
  t$w_desde <- t$a / ave(t$a, t$cod_desde, FUN = sum)  # completo: N tiene todos los 2022 que tocan E
  # cobertura: cuanto del radio viejo cubren los radios 2022 (diferencias de dibujo)
  area_E <- setNames(as.numeric(st_area(E)), E$cod)
  cob <- tapply(t$a, t$cod_desde, sum) / area_E[names(tapply(t$a, t$cod_desde, sum))]
  cat(sprintf("  %s: %s radios viejos tocan el limite, %s radios 2022 los tocan, %s pares; cobertura mediana %.4f\n",
              y, miles(nrow(E)), miles(nrow(N)), miles(nrow(t)), median(cob)))
  t
}


# ---- principal ---------------------------------------------------------------------

t0 <- Sys.time()
out <- data.frame(cod = S$cod, aglomerado = v21$aglomerado, aglomerado_nombre = v21$nombre,
                  prov = v21$prov, stringsAsFactors = FALSE)
etiquetas <- function(f) {
  e <- open_dataset(f) |> distinct(valor_provincia, etiqueta_provincia) |> collect()
  e$etiqueta_provincia <- trimws(e$etiqueta_provincia)
  if (anyDuplicated(e$valor_provincia)) stop("provincia con dos etiquetas en ", f, call. = FALSE)
  setNames(e$etiqueta_provincia, e$valor_provincia)
}
e10 <- etiquetas(TAB2010)
e22 <- etiquetas(TAB2022)
# la de 2022 salvo donde abrevia (02 = "Caba"): si las dos difieren mas que en mayusculas,
# la de 2010 ("Ciudad Autonoma de Buenos Aires"); 2010 escribe "Rio negro"
nom <- ifelse(tolower(e22[names(e10)]) == tolower(e10), e22[names(e10)], e10)
names(nom) <- names(e10)
out$prov_nombre <- unname(nom[out$prov])
if (anyNA(out$prov_nombre)) stop("provincia sin nombre", call. = FALSE)
out$km2 <- S$km2

nativos <- list()
calidad <- list()
pares <- list()
hh10_fuente <- "NA (sin --redatam2010)"

for (y in names(VIEJOS)) {
  sfx <- VIEJOS[[y]]
  g <- leer(y)
  if (y == "2010") {
    if (nzchar(REDATAM)) {
      if (!file.exists(REDATAM)) stop("no esta ", REDATAM, call. = FALSE)
      hog <- redatam_2010(REDATAM)
      g$hogares <- as.numeric(hog[g$cod])
      g$hogares[is.na(g$hogares)] <- 0   # en REDATAM un radio sin hogares no aparece: es 0
      write.csv(data.frame(cod = g$cod, hogares = g$hogares),
                file.path(SAL, "hogares_2010_redatam.csv"), row.names = FALSE)
      hh10_fuente <- paste("REDATAM", basename(REDATAM))
      cat(sprintf("  2010: hogares de REDATAM, %s radios con dato, %s hogares en el pais\n",
                  miles(sum(g$cod %in% names(hog))), miles(sum(g$hogares))))
    } else {
      g$hogares <- NA_real_
    }
  }
  t <- cruce(g, y)
  dentro <- t[t$cod_hasta %in% S$cod, ]
  pares[[y]] <- dentro
  f <- file.path(CENSOS, if (y == "1991") "pesos_radios_1991_2022_v21.csv.gz" else sprintf("pesos_radios_%s_2022.csv.gz", y))
  escribir_gz(data.frame(cod_desde = dentro$cod_desde, cod_hasta = dentro$cod_hasta,
                         w = round(dentro$w, 6), w_desde = round(dentro$w_desde, 6),
                         desde = y, hasta = "2022"), f)
  cat(sprintf("  escrito %s\n", basename(f)))

  # conteos al radio 2022
  i <- match(dentro$cod_desde, g$cod)
  for (k in names(VARS)) {
    v <- g[[VARS[[k]]]][i] * dentro$w_desde
    s <- tapply(v, dentro$cod_hasta, sum)
    out[[paste0(k, "_", sfx)]] <- unname(s[out$cod])
  }
  # calidad
  entero <- dentro$w_desde >= ENTERO
  pe <- g$personas[i] * dentro$w_desde
  q <- data.frame(
    cod = names(tapply(dentro$w, dentro$cod_hasta, max)),
    wmax = as.vector(tapply(dentro$w, dentro$cod_hasta, max)),
    nfuen = as.vector(tapply(dentro$w >= 0.01, dentro$cod_hasta, sum)),
    exacto = as.vector(tapply(pe * entero, dentro$cod_hasta, sum) / tapply(pe, dentro$cod_hasta, sum)),
    w_desde_main = as.vector(tapply(seq_len(nrow(dentro)), dentro$cod_hasta,
                                    function(r) dentro$w_desde[r][which.max(dentro$w[r])])),
    todos_enteros = as.vector(tapply(entero | dentro$w < 0.01, dentro$cod_hasta, all)))
  q$tipo <- ifelse(q$wmax >= ENTERO & q$w_desde_main >= ENTERO, "igual",
            ifelse(q$wmax >= ENTERO, "subdivision",
            ifelse(q$todos_enteros, "agregacion", "mixto")))
  q$exacto[!is.finite(q$exacto)] <- NA
  m <- match(out$cod, q$cod)
  out[[paste0("wmax_", sfx)]] <- round(q$wmax[m], 4)
  out[[paste0("nfuen_", sfx)]] <- q$nfuen[m]
  out[[paste0("exacto_", sfx)]] <- round(q$exacto[m], 4)
  out[[paste0("tipo_", sfx)]] <- q$tipo[m]
  calidad[[y]] <- data.frame(
    censo = y, radios_2022 = nrow(out),
    sin_fuente = sum(is.na(m)),
    nido_995 = sum(q$wmax[m] >= ENTERO, na.rm = TRUE),
    nido_995_pct = round(100 * mean(q$wmax[m] >= ENTERO, na.rm = TRUE), 2),
    igual = sum(q$tipo[m] == "igual", na.rm = TRUE),
    subdivision = sum(q$tipo[m] == "subdivision", na.rm = TRUE),
    agregacion = sum(q$tipo[m] == "agregacion", na.rm = TRUE),
    mixto = sum(q$tipo[m] == "mixto", na.rm = TRUE),
    personas = sum(out[[paste0("pop_", sfx)]], na.rm = TRUE),
    personas_sin_reparto_pct = round(100 * sum(pe[entero]) / sum(pe), 2))

  # nativos: parte del radio viejo en el limite de cada aglomerado
  t$aglomerado <- S$aglomerado[match(t$cod_hasta, S$cod)]
  td <- t[!is.na(t$aglomerado), ]
  sh <- aggregate(w_desde ~ cod_desde + aglomerado, td, sum)
  sh <- sh[order(sh$cod_desde, -sh$w_desde), ]
  sh <- sh[!duplicated(sh$cod_desde), ]
  pond <- sh   # para el control ponderado se usan todas las partes, abajo
  may <- sh[sh$w_desde >= 0.5, ]
  gi <- match(may$cod_desde, g$cod)
  nativos[[y]] <- data.frame(censo = y, cod = may$cod_desde, aglomerado = may$aglomerado,
                             prov = g$prov[gi], personas = g$personas[gi],
                             viviendas = g$viviendas[gi], hogares = g$hogares[gi],
                             km2 = g$km2[gi], parte_dentro = round(may$w_desde, 4))
  # ponderado por la parte dentro, todas las partes (control del codigo)
  gi <- match(td$cod_desde, g$cod)
  attr(nativos[[y]], "ponderado") <- data.frame(
    aglomerado = td$aglomerado, personas = g$personas[gi] * td$w_desde,
    viviendas = g$viviendas[gi] * td$w_desde, hogares = g$hogares[gi] * td$w_desde)
  rm(g); gc(verbose = FALSE)
}

# 2022: los valores del radio, sin interpolar
out$pop_20 <- S$personas
out$homes_20 <- S$viviendas
out$hh_20 <- S$hogares
dif_v21 <- c(personas = sum(out$pop_20 != v21$personas), viviendas = sum(out$homes_20 != v21$viviendas),
             hogares = sum(out$hh_20 != v21$hogares))
cat(sprintf("\n2022: radios que difieren del csv v21  personas %d  viviendas %d  hogares %d\n",
            dif_v21[1], dif_v21[2], dif_v21[3]))
if (any(dif_v21 > 0)) stop("los valores 2022 no coinciden con el csv v21", call. = FALSE)
nativos[["2022"]] <- data.frame(censo = "2022", cod = S$cod, aglomerado = S$aglomerado, prov = S$prov,
                                personas = S$personas, viviendas = S$viviendas, hogares = S$hogares,
                                km2 = S$km2, parte_dentro = 1)

# orden de columnas
cuentas <- unlist(lapply(names(VARS), function(k) paste0(k, "_", c("90", "00", "10", "20"))))
cal <- unlist(lapply(VIEJOS, function(s) paste0(c("wmax_", "nfuen_", "exacto_", "tipo_"), s)))
out <- out[, c("cod", "aglomerado", "aglomerado_nombre", "prov", "prov_nombre", "km2", cuentas, cal)]
for (k in cuentas) out[[k]] <- round(out[[k]], 2)
out <- out[order(out$aglomerado, out$cod), ]
write.csv(out, file.path(SAL, "radios_poblacion.csv"), row.names = FALSE, na = "")

nat <- do.call(rbind, nativos)
nat <- nat[order(nat$censo, nat$aglomerado, nat$cod), ]
write.csv(nat, file.path(SAL, "radios_poblacion_nativos.csv"), row.names = FALSE, na = "")


# ---- control ----------------------------------------------------------------------

ctl <- list()
for (y in c(names(VIEJOS), "2022")) {
  sfx <- if (y == "2022") "20" else VIEJOS[[y]]
  for (k in names(VARS)) {
    v <- VARS[[k]]
    interp <- tapply(out[[paste0(k, "_", sfx)]], out$aglomerado, sum)
    nm <- nativos[[y]]
    nat_may <- tapply(nm[[v]], nm$aglomerado, sum)
    pond <- if (y == "2022") nat_may else {
      p <- attr(nativos[[y]], "ponderado"); tapply(p[[v]], p$aglomerado, sum) }
    a <- names(interp)
    ctl[[paste(y, k)]] <- data.frame(
      censo = y, variable = v, aglomerado = a,
      radios_2022 = as.vector(table(out$aglomerado)[a]),
      radios_nativos = as.vector(table(nm$aglomerado)[a]),
      interpolado = round(as.vector(interp[a]), 1),
      nativo_mayoria = as.vector(nat_may[a]),
      nativo_ponderado = round(as.vector(pond[a]), 1),
      dif_mayoria_pct = round(100 * (as.vector(interp[a]) / as.vector(nat_may[a]) - 1), 3),
      dif_ponderado_pct = round(100 * (as.vector(interp[a]) / as.vector(pond[a]) - 1), 6))
  }
}
ctl <- do.call(rbind, ctl)
rownames(ctl) <- NULL
write.csv(ctl, file.path(SAL, "control_poblacion.csv"), row.names = FALSE, na = "")
cal_t <- do.call(rbind, calidad)
write.csv(cal_t, file.path(SAL, "control_pesos.csv"), row.names = FALSE)

# 1991: comparar con el pesos_radios_1991_2022 del paso 10
p10f <- file.path(CENSOS, "pesos_radios_1991_2022.csv.gz")
if (file.exists(p10f)) {
  p10 <- read.csv(p10f, colClasses = c(cod_desde = "character", cod_hasta = "character",
                                       desde = "character", hasta = "character"))
  mio <- pares[["1991"]]
  p10 <- p10[p10$cod_hasta %in% S$cod, ]
  k1 <- paste(mio$cod_desde, mio$cod_hasta); k2 <- paste(p10$cod_desde, p10$cod_hasta)
  comunes <- intersect(k1, k2)
  d_w <- abs(mio$w[match(comunes, k1)] - p10$w[match(comunes, k2)])
  d_wd <- abs(mio$w_desde[match(comunes, k1)] - p10$w_desde[match(comunes, k2)])
  cat(sprintf("\n1991 contra el paso 10: radios 2022 del limite sin pares en el paso 10 %s; pares comunes %s, solo aca %s, solo paso 10 %s; |dif w| max %.6f; |dif w_desde| > 0,001 en %s pares\n",
              miles(length(setdiff(S$cod, p10$cod_hasta))), miles(length(comunes)),
              miles(length(setdiff(k1, k2))), miles(length(setdiff(k2, k1))),
              max(d_w), miles(sum(d_wd > 0.001))))
}

cat("\nExactitud del cruce (radios 2022 del limite):\n")
print(cal_t, row.names = FALSE)
cat(sprintf("\nhh_10: %s\n", hh10_fuente))
cat("\nControl, diferencias de mas de 1 % entre interpolado y nativos mayormente dentro:\n")
gr <- ctl[!is.na(ctl$dif_mayoria_pct) & abs(ctl$dif_mayoria_pct) > 1, ]
print(gr[, c("censo", "variable", "aglomerado", "interpolado", "nativo_mayoria", "dif_mayoria_pct")], row.names = FALSE)
cat(sprintf("\nControl de codigo: max |interpolado / ponderado - 1| = %.6f %%\n",
            max(abs(ctl$dif_ponderado_pct), na.rm = TRUE)))
cat(sprintf("\nEscrito %s (%s filas, %d columnas)\nEscrito %s (%s filas)\nEscrito %s\n(%.1f min)\n",
            file.path(SAL, "radios_poblacion.csv"), miles(nrow(out)), ncol(out),
            file.path(SAL, "radios_poblacion_nativos.csv"), miles(nrow(nat)),
            file.path(SAL, "control_poblacion.csv"),
            as.numeric(difftime(Sys.time(), t0, units = "mins"))))
