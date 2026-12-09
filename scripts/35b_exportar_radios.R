# Paso 35b: exporta una corrida del paso 35 para compartir (p. ej. con Pedro), sin tener que reproducirla.
#   radios_<corrida>.csv      un renglon por radio 2022 evaluado: aglomerado, conjunto por el que entro, si esta en el
#                             limite final, y POR QUE esta en la union (motivo_union): "area" (al menos PARTE de su area
#                             en la union), "urbano" (solo por tener algun pixel urbano de MapBiomas en la union) o "ambos"
#   limites_finales.gpkg      capa limites (un poligono por aglomerado: la capa final de cada limite.gpkg)
#                             y capa radios (los mismos radios del CSV, con geometria)
#   resumen.csv               el de la corrida, copiado
#   35_limite_final.R         el script de la corrida, copiado
# El limite final se recalcula con la regla del paso 35 en modo --capas (sin --vecinos-densos) y se verifica contra
# radios_final de resumen.csv: si no coincide en algun aglomerado, el script se detiene.
#
# Uso: Rscript scripts/35b_exportar_radios.R [--corrida limite_final_v18] [--parte 0.1] [--vecinos-buffer 0.05]
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages(library(sf))
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
CORR <- arg("--corrida", "limite_final_v18")
PARTE <- as.numeric(arg("--parte", "0.1"))            # el --parte de la corrida (v18: por defecto, 0.1)
VEC_BUF <- as.numeric(arg("--vecinos-buffer", "0.05"))  # el --vecinos-buffer de la corrida (v18: 0.05)
ENT <- file.path(RPIPE, "outputs", CORR)
SAL <- file.path(RPIPE, "outputs", "compartir", CORR); dir.create(SAL, recursive = TRUE, showWarnings = FALSE)
res <- read.csv(file.path(ENT, "resumen.csv"), colClasses = c(slug = "character"))
gp <- file.path(SAL, "limites_finales.gpkg"); if (file.exists(gp)) file.remove(gp)
todos <- list(); lims <- list()
for (s in res$slug) {
  f <- file.path(ENT, s, "limite.gpkg")
  r <- st_read(f, "radios", quiet = TRUE)
  r$cod <- formatC(as.character(r$cod), width = 9, flag = "0")   # codigo de radio 2022: texto de 9 digitos
  r$cod <- gsub(" ", "0", r$cod)
  # limite final, como lo arma 35 en modo --capas con --union-entra, --vecinos-buffer y --rellenar-huecos / --borde-comun
  r$en_final <- r$en_union | r$en_buffer | r$anillo | r$anillo_vecino | r$vecino_anillo | r$hueco |
    (r$vecino & r$share_limite > VEC_BUF)
  esperado <- res$radios_final[res$slug == s]
  if (sum(r$en_final) != esperado) stop(sprintf("%s: %d radios en el limite recalculado, resumen.csv dice %d", s, sum(r$en_final), esperado))
  a <- r$share_union >= PARTE; u <- r$urbano_en_union_km2 > 0
  r$motivo_union <- ifelse(!r$en_union, NA, ifelse(a & u, "ambos", ifelse(a, "area", ifelse(u, "urbano", "?"))))
  r$gris_fuera_90 <- r$en_union & !r$en_buffer   # gris que entra sin tener el 90 % de su area en el buffer
  r$aglomerado <- s; r$nombre <- res$nombre[res$slug == s]
  todos[[s]] <- r
  fin <- st_read(f, "final", quiet = TRUE); fin$nombre <- res$nombre[res$slug == s]
  lims[[s]] <- fin
  cat(sprintf("%-32s %5d radios evaluados, %5d en el limite (= resumen), grises por area %d, solo por urbano %d, ambos %d\n",
              s, nrow(r), sum(r$en_final), sum(r$motivo_union %in% "area"), sum(r$motivo_union %in% "urbano"), sum(r$motivo_union %in% "ambos")))
}
R <- do.call(rbind, todos)
cols <- c("cod", "aglomerado", "nombre", "conjunto", "en_final", "motivo_union", "gris_fuera_90", "en_union", "share_union",
          "urbano_en_union_km2", "en_buffer", "vecino", "share_limite", "anillo", "anillo_vecino", "vecino_anillo", "hueco",
          "ronda", "densidad", "personas", "hogares", "viviendas", "km2", "urbano_km2", "urbano_en_limite_km2", "prov")
R <- R[, cols]
write.csv(st_drop_geometry(R), file.path(SAL, sprintf("radios_%s.csv", CORR)), row.names = FALSE)
st_write(do.call(rbind, lims), gp, "limites", quiet = TRUE)
st_write(R, gp, "radios", quiet = TRUE, append = TRUE)
file.copy(file.path(ENT, "resumen.csv"), file.path(SAL, "resumen.csv"), overwrite = TRUE)
file.copy(file.path(RPIPE, "scripts", "35_limite_final.R"), file.path(SAL, "35_limite_final.R"), overwrite = TRUE)
g <- R[R$gris_fuera_90, ]
cat(sprintf("\nTotal: %d radios evaluados, %d en limites finales. Grises fuera del 90 %%: %d radios, %.0f km2 (por area %d, solo por urbano %d, ambos %d)\n",
            nrow(R), sum(R$en_final), nrow(g), sum(g$km2), sum(g$motivo_union %in% "area"), sum(g$motivo_union %in% "urbano"), sum(g$motivo_union %in% "ambos")))
cat("Escrito en", SAL, "\n")
