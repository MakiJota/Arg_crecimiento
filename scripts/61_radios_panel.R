# 61_radios_panel.R
# Une la tabla de poblacion por radio (paso 59) con la de construido por radio (paso 60)
# en un solo panel: un radio censal 2022 por fila, dentro de los limites finales v21.
# Entradas: outputs/radios_aglomerados/radios_poblacion.csv y radios_construido.csv
#           outputs/censos/radios_censos.gpkg (capa radios_2022, poligonos CEUR-CONICET)
# Salidas:  outputs/radios_aglomerados/radios_panel.csv y radios_panel.gpkg (EPSG:5347)
# Uso: Rscript scripts/61_radios_panel.R   (desde Rpipe/)
Sys.setenv(PROJ_LIB = system.file("proj", package = "sf"), GDAL_DATA = system.file("gdal", package = "sf"))
suppressMessages({ library(sf); library(data.table) })
D <- "outputs/radios_aglomerados"
p <- fread(file.path(D, "radios_poblacion.csv"), colClasses = list(character = c("cod", "prov")))
b <- fread(file.path(D, "radios_construido.csv"), colClasses = list(character = c("cod", "prov")))
stopifnot(!anyDuplicated(p$cod), !anyDuplicated(b$cod), nrow(p) == nrow(b), setequal(p$cod, b$cod))
b2 <- merge(p[, .(cod, aglomerado, prov)], b[, .(cod, aglomerado, prov)], by = "cod")
stopifnot(all(b2$aglomerado.x == b2$aglomerado.y), all(b2$prov.x == b2$prov.y))
b[, c("aglomerado", "aglomerado_nombre", "prov") := NULL]
x <- merge(p, b, by = "cod")
setcolorder(x, c("cod", "aglomerado", "aglomerado_nombre", "prov", "prov_nombre", "km2"))
fwrite(x, file.path(D, "radios_panel.csv"))
g <- st_read("outputs/censos/radios_censos.gpkg", "radios_2022", quiet = TRUE)[, "cod"]
g <- merge(g, x, by = "cod")
stopifnot(nrow(g) == nrow(x))
f <- file.path(D, "radios_panel.gpkg"); if (file.exists(f)) file.remove(f)
st_write(g, f, "radios_panel", quiet = TRUE)
cat("filas", nrow(x), "columnas", ncol(x), "aglomerados", uniqueN(x$aglomerado), "\n")
cat(sprintf("pop_90 %.0f pop_20 %.0f built_90 %.2f km2 built_20 %.2f km2\n",
    sum(x$pop_90), sum(x$pop_20), sum(x$built_90)/1e6, sum(x$built_20)/1e6))
