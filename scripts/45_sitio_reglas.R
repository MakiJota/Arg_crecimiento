# Paso 45: seccion del sitio (repo Arg_crecimiento, docs/) con el GISD30 corregido por las reglas y la tipologia de Angel.
#   docs/_reglas/metodo.md           el proceso paso a paso, las reglas con los valores usados y el cuadro de los aglomerados
#   docs/_reglas/aglomerados.md      la tabla de aglomerados, con enlace a cada pagina
#   docs/_reglas/reglas_<slug>.md    por aglomerado: mapa (GISD30 original contra corregido por anio, y tipologia por
#                                    periodo, sobre imagen satelital, con transparencia), lo que hace cada regla y la tipologia
#   docs/assets/reglas/<slug>/       las capas del mapa (PNG con paleta y fondo transparente) y el limite (GeoJSON)
# Todas las cifras salen de los archivos de los pasos 43 y 44 (meta.json, resumen.csv) y de la configuracion de reglas;
# los textos de cada parametro salen de la ayuda (?) de docs/visor/final_rules_cut.html. Ninguna cifra se escribe a mano.
#
# Uso: Rscript scripts/45_sitio_reglas.R --entrada outputs/gisd30_reglas/<config>
Sys.setenv(PROJ_LIB = system.file("proj", package = "terra"), PROJ_DATA = system.file("proj", package = "terra"),
           GDAL_DATA = system.file("gdal", package = "terra"))
suppressPackageStartupMessages({ library(terra); library(sf); library(jsonlite) })
args <- commandArgs(trailingOnly = TRUE)
arg <- function(k, d = NULL) { i <- match(k, args); if (is.na(i)) d else args[i + 1] }
RPIPE <- normalizePath(file.path(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))), ".."))
ENT <- arg("--entrada"); if (is.null(ENT)) stop("--entrada outputs/gisd30_reglas/<config>")
if (!dir.exists(ENT)) ENT <- file.path(RPIPE, ENT)
DOCS <- file.path(RPIPE, "docs"); COL <- file.path(DOCS, "_reglas"); ASS <- file.path(DOCS, "assets", "reglas")
dir.create(COL, showWarnings = FALSE, recursive = TRUE); dir.create(ASS, showWarnings = FALSE, recursive = TRUE)
ANIOS <- c(1990, 2000, 2010, 2020)
PERIODOS <- c("1990_2000", "2000_2010", "2010_2020", "1990_2020")
`%s%` <- function(a, b) paste0(a, b)
f1 <- function(x) formatC(x, format = "f", digits = 1, big.mark = ",")
pc <- function(x, t) ifelse(t > 0, paste0(formatC(100 * x / t, format = "f", digits = 0), " %"), "-")

# ---------- configuracion y textos de ayuda del visor ----------
cfgf <- list.files(ENT, pattern = "[.]json$", full.names = TRUE)[1]
cfg <- fromJSON(cfgf); S <- cfg$settings
html <- readLines(file.path(DOCS, "visor", "final_rules_cut.html"), encoding = "UTF-8", warn = FALSE)
i0 <- grep("^const AYUDA_R = \\{", html); i1 <- i0 + which(html[(i0 + 1):length(html)] == "};")[1]
ay <- regmatches(html[i0:i1], regexec('^  ([A-Za-z0-9]+): "(.*)",$', html[i0:i1]))
AYUDA <- setNames(vapply(ay[lengths(ay) == 3], `[`, "", 3), vapply(ay[lengths(ay) == 3], `[`, "", 2))
AYUDA <- gsub('\\\\"', '"', AYUDA)
rl <- grep("^const RL = \\{", html); rl <- paste(html[rl:(rl + 12)], collapse = " ")
m <- regmatches(rl, gregexpr('([A-Za-z0-9]+): "([^"]*)"', rl))[[1]]
RL <- setNames(sub('^[A-Za-z0-9]+: "(.*)"$', "\\1", m), sub(":.*", "", m))
etq <- function(k) {   # rotulo de la casilla o del deslizador en el visor
  if (!is.na(RL[k])) return(RL[[k]])
  l <- grep(sprintf('id="r-%s"', k), html, value = TRUE, fixed = FALSE)
  if (length(l)) { t <- sub('.*id="r-[A-Za-z0-9]+">\\s*([^<]*)<.*', "\\1", l[1]); if (nzchar(trimws(t))) return(trimws(t)) }
  k
}
REGLA <- list(
  "General" = c("rc", "pref", "nuc"),
  "Rule 0 · Overture (today's buildings, roads, water, land use, airports)" = c("on0", "oa", "op", "oc", "os", "oct", "oq", "ofa", "otc", "oab", "ofp", "ofe", "ofq", "ofh"),
  "Rule 1 · Edge ring" = c("on1", "r1m", "D", "E"),
  "Rule 2 · Fill open land inside the city" = c("on2", "p2", "tam", "gap", "p2b", "tamb", "p2t"),
  "Rule 3 · Trim built-up a tract cannot hold" = c("on3", "modo", "p3t", "p3", "k", "pf", "sx", "S", "fuera", "r3ed"))
valor <- function(v) if (is.logical(v)) (if (v) "on" else "off") else as.character(v)

# ---------- datos de los aglomerados ----------
indice <- fromJSON(file.path(DOCS, "visor", "datos_v18", "indice.json"), simplifyVector = FALSE)
nombre <- function(s) { x <- Filter(function(c) c$slug == s, indice$ciudades); if (length(x)) sub(" *\\(v[0-9]+[^)]*\\)", "", x[[1]]$nombre) else s }
# slugs con su version de limite (_v18, _v21; desde 2026-12-10 las corridas mezclan: v21 donde el limite cambio)
listos <- sub("[.]gpkg$", "", list.files(ENT, pattern = "_v[0-9]+[.]gpkg$"))
listos <- listos[file.exists(file.path(ENT, listos, "resumen.csv")) & file.exists(file.path(ENT, listos, "meta.json"))]
R <- do.call(rbind, lapply(file.path(ENT, listos, "resumen.csv"), read.csv))
km <- function(s, capa, cod) { x <- R$km2[R$aglomerado == s & R$capa == capa & R$codigo == cod]; if (length(x)) x else NA }
nombres <- setNames(vapply(listos, nombre, ""), listos); listos <- listos[order(nombres[listos])]
pagina <- function(s) sub("_v[0-9]+$", "", s)
# limite de la corrida y pasos aplicados despues de las reglas, leidos de los datos (meta.json KN: "cd" paso 53, "ma"/"mo" paso 51)
LIM <- if (any(grepl("_v21$", listos))) "v21" else "v18"
KN_RUN <- unique(unlist(lapply(file.path(ENT, listos, "meta.json"), function(f) unlist(fromJSON(f)$KN))))
P53 <- "cd" %in% KN_RUN; P51A <- "ma" %in% KN_RUN; P51 <- "mo" %in% KN_RUN
UMB53 <- if (!is.null(cfg$censo_umbral)) cfg$censo_umbral else NA
COLC <- data.frame(value = 0:3, red = c(0, 31, 227, 26), green = c(0, 78, 26, 152), blue = c(0, 121, 28, 80), alpha = c(0, 210, 235, 235))
COLT <- data.frame(value = 0:5, red = c(0, 27, 217, 117, 150, 0), green = c(0, 158, 95, 112, 150, 0), blue = c(0, 119, 2, 179, 150, 0),
                   alpha = c(0, 235, 235, 235, 140, 200))
hex <- function(T, v) { r <- T[T$value == v, ]; sprintf("#%02x%02x%02x", r$red, r$green, r$blue) }
# relleno verde azulado, extension naranja, salto violeta (Dark2); construido en los dos, gris; sacado por una regla, negro

# ---------- capas del mapa por aglomerado ----------
png8 <- function(v, w, h, tab, f) {
  r <- rast(nrows = h, ncols = w, vals = v); coltab(r) <- tab
  writeRaster(r, f, datatype = "INT1U", overwrite = TRUE, gdal = "WORLDFILE=NO")
  ax <- paste0(f, ".aux.xml"); if (file.exists(ax)) file.remove(ax)
}
COL_G <- "#d7301f"; COL_C <- "#2166ac"   # GISD30 en rojo, corregido en azul
uno <- function(hx, a) { v <- col2rgb(hx); data.frame(value = 0:1, red = c(0, v[1]), green = c(0, v[2]), blue = c(0, v[3]), alpha = c(0, a)) }
FLUJOS <- list()
for (s in listos) {
  d <- file.path(ASS, pagina(s)); dir.create(d, showWarnings = FALSE)
  meta <- fromJSON(file.path(ENT, s, "meta.json"), simplifyVector = FALSE); w <- meta$w; h <- meta$h
  raw <- function(n) readBin(file.path(ENT, s, "raw", n), "integer", n = w * h, size = 1, signed = FALSE)
  for (f in list.files(d, pattern = "^cmp_.*[.]png$", full.names = TRUE)) file.remove(f)   # capas de la version anterior
  ff <- file.path(ENT, s, "flujos.json")
  nuevo <- !file.exists(ff) || file.mtime(ff) < file.mtime(file.path(ENT, s, "meta.json"))
  if (nuevo || !all(file.exists(file.path(d, c(sprintf("gisd_%d.png", ANIOS), sprintf("corr_%d.png", ANIOS)))))) {
    PM <- raw("0_PM.u8") == 1
    # superficie real de cada celda (Web Mercator): (lado * cos(lat))^2, por fila
    L0 <- meta$limites; R0 <- 6378137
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
    write_json(fl, ff, auto_unbox = TRUE, digits = NA)
  }
  FLUJOS[[s]] <- fromJSON(ff, simplifyVector = FALSE)
  gp <- file.path(ENT, paste0(s, ".gpkg"))
  for (pp in PERIODOS) {
    f <- file.path(d, sprintf("tip_%s.png", pp)); if (file.exists(f) && file.mtime(f) > file.mtime(gp)) next
    t <- values(rast(gp, subds = paste0("tipologia_", pp)), mat = FALSE); t[is.na(t)] <- 0
    png8(as.integer(t), w, h, COLT, f)
  }
  fl <- file.path(d, "limite.geojson")
  if (!file.exists(fl) || file.mtime(fl) < file.mtime(gp)) {
    l <- st_transform(st_read(gp, "limite", quiet = TRUE), 4326)
    l <- st_simplify(st_transform(l, 3857), dTolerance = 30) |> st_transform(4326)
    if (file.exists(fl)) file.remove(fl); st_write(l, fl, quiet = TRUE)
  }
  cat(s, "capas listas\n")
}

file.copy(file.path(RPIPE, "scripts", "lib", "reglas_sitio.js"), file.path(ASS, "reglas.js"), overwrite = TRUE)

# ---------- paginas ----------
fm <- function(title, parent = NULL, nav = NULL, permalink, children = FALSE) paste0("---\n", sprintf('title: "%s"\n', title),
  if (!is.null(parent)) sprintf('parent: "%s"\n', parent) else "", if (!is.null(nav)) sprintf("nav_order: %d\n", nav) else "",
  if (children) "has_children: true\n" else "", sprintf("permalink: %s\n", permalink), "---\n\n")
BASE <- "{{ site.baseurl }}"
enl <- function(s) sprintf("[%s](%s/reglas/%s/)", nombres[[s]], BASE, pagina(s))

# cuadro general: original contra corregido, y tipologia 1990-2020
fila <- function(s) {
  g90 <- km(s, "gisd30_1990", 1); c90 <- km(s, "construido_1990", 1); g20 <- km(s, "gisd30_2020", 1); c20 <- km(s, "construido_2020", 1)
  inf <- km(s, "tipologia_1990_2020", 1); ext <- km(s, "tipologia_1990_2020", 2); sal <- km(s, "tipologia_1990_2020", 3); nt <- inf + ext + sal
  sprintf("| %s | %s | %s | %s | %s | %s (%s) | %s (%s) | %s (%s) |", enl(s), f1(g90), f1(c90), f1(g20), f1(c20),
          f1(inf), pc(inf, nt), f1(ext), pc(ext, nt), f1(sal), pc(sal, nt))
}
cab <- c("| agglomeration | GISD30 1990 | corrected 1990 | GISD30 2020 | corrected 2020 | infill 1990–2020 | extension | leapfrog |",
         "|---|---:|---:|---:|---:|---:|---:|---:|")
cuadro <- c(cab, vapply(listos, fila, ""))
faltan <- setdiff(vapply(indice$ciudades, `[[`, "", "slug"), listos)

# metodo
reglas_md <- unlist(lapply(names(REGLA), function(g) {
  ks <- REGLA[[g]]; ks <- ks[ks %in% names(S)]
  c(sprintf("### %s", g), "", "| parameter | value | what it does |", "|---|---|---|",
    vapply(ks, function(k) sprintf("| %s (`%s`) | **%s** | %s |", etq(k), k, valor(S[[k]]), if (is.na(AYUDA[k])) "" else AYUDA[[k]]), ""), "")
}))
metodo <- c(fm("Method", parent = NULL, nav = 1, permalink = "/reglas/metodo/"),
  "# GISD30 corrected by rules, and the typology of new built-up",
  "",
  "GISD30 (Zhang et al. 2022) marks every 30 m pixel that is built-up and the year it first was. Read as a city it has two kinds of error: it sees as built what is not (bare soil, quarries, dry riverbeds, greenhouses, roads in open country, water) and it misses built-up that is there (low-rise fabric under trees, parks and squares, airports). The rules below correct both, year by year, inside the final boundary of each agglomeration (" %s% LIM %s% "), and the corrected layer is then used to measure how each agglomeration grew: what is new in each decade, and whether it filled the city, extended it or jumped away from it (Angel et al., *Atlas of Urban Expansion*).",
  "",
  sprintf("Run `%s`%s. Everything on these pages is generated by `scripts/45_sitio_reglas.R` from the files of steps 43, 44%s; no number is typed by hand. Exploratory results.",
          basename(ENT), if (!is.null(cfg$saved)) sprintf(", rules saved from the viewer on %s", substr(cfg$saved, 1, 10)) else "",
          paste0(if (P53) ", 53" else "", if (P51 || P51A) ", 51" else "")),
  "",
  "## Step by step",
  "",
  "| step | what | script |",
  "|---|---|---|",
  sprintf("| 1 | The final boundary of the agglomeration (%s, census tracts) plus 2 km, as the frame. | `24_extension_revisada.R` |", LIM),
  "| 2 | GISD30 by decade in the frame, on a 30 m grid; Angel's urban extent (built-up with at least 25 % built in the 1 km² around it, its 100 m fringe and the open patches it encloses). | `04b_angel_sin_landsat.R`, `11_radios_ciudad.R` |",
  "| 3 | Census tracts with their population and density in each year; measures the rules use. Own urban tracts (under 1 km²) where GISD30 sees no built-up get the density of the whole tract, and each census year marks its **core**: the 5 densest own tracts and their neighbours under 1 km². | `11_radios_ciudad.R`, `16_reglas.R`, `55_densidad_radios_sin_gisd.R` |",
  "| 4 | Overture Maps today: buildings, roads, water, land use, airports, on the same grid. | `20_overture_edificios.py`, `21_etiquetas.R` |",
  "| 5 | **Clip:** everything outside the final boundary is discarded before any rule runs; no rule sees it and nothing outside counts. | `43_reglas_exportar.js` |",
  "| 6 | **Rules 0 → 3**, each one on the layer the previous one hands on; after every rule the urban extent is recomputed from the corrected built-up. | `final_rules_cut.html` (the engine), run by `43_reglas_exportar.py` |",
  if (P53) sprintf("| 7 | **Census:** GISD30 sees old dense centres late (under tree canopy, Mendoza's grid only from 2000). %s a pixel that is not built becomes built if it is built in the next decade and its census tract of that year (1991 for 1990, 2001 for 2000, 2010 for 2010; INDEC) had at least %s persons per km². It only adds what the next decade already has. | `53_censo_relleno.R`%s |", if (isTRUE(cfg$censo_desde_2020)) "In 2020 a pixel that is not built becomes built if its 2022 census tract has that density (centres GISD30 misses even in 2020, such as Río Cuarto); then, going back from 2010," else "Going back from 2010,", format(as.numeric(UMB53), big.mark = ","), if (isTRUE(cfg$censo_desde_2020)) " `--desde-2020`" else "") else NULL,
  if (P51A) sprintf("| %d | **No demolitions:** going forward from 1990, a pixel built in a year stays built in every later year, 2020 included; nothing is removed. Built-up never disappears between decades. | `51_monotono.R --modo adelante` |", 7 + P53) else NULL,
  if (P51) sprintf("| %d | **Consistency:** going back from 2020, a pixel stays built in a year only if it is built in the next one. | `51_monotono.R` |", 7 + P53) else NULL,
  sprintf("| %d | Corrected built-up and urban extent per year, and the typology of what is new per period, into one GeoPackage per agglomeration. | `44_expansion_angel.R` |", 7 + P53 + (P51 || P51A)),
  "",
  "The rules run in the same code as the viewer where they were tuned ([`docs/visor/final_rules_cut.html`](https://github.com/MakiJota/Arg_crecimiento/blob/main/docs/visor/final_rules_cut.html)), so the result is exactly what was seen there.",
  "",
  "## The rules, with the values used",
  "",
  reglas_md,
  "## Typology of new built-up",
  "",
  "For each period (1990–2000, 2000–2010, 2010–2020 and 1990–2020) a pixel is **new** if it is built-up in the corrected layer of the second year and not in the first. Following the *Atlas of Urban Expansion*:",
  "",
  sprintf("- <span style=\"color:%s\">■</span> **Infill**: new built-up inside the urban extent of the first year (its urbanized open space: fringe and captured open land).", hex(COLT, 1)),
  sprintf("- <span style=\"color:%s\">■</span> **Extension**: new built-up outside that urban extent, in a patch of new pixels (8 neighbours) that touches it.", hex(COLT, 2)),
  sprintf("- <span style=\"color:%s\">■</span> **Leapfrog**: new built-up outside that urban extent, in a patch that does not touch it.", hex(COLT, 3)),
  "",
  "The GeoPackage also keeps built-up in both years and built-up of the first year that a rule removed in the second (rules can remove built-up, GISD30 alone cannot).",
  "",
  "## Results",
  "",
  sprintf("Built-up in km² inside the final boundary, GISD30 as it comes and corrected by the rules, and the new built-up of 1990–2020 by type (%% of the new). %s.",
          if (length(faltan)) sprintf("%d of 31 agglomerations so far; still running: %s", length(listos), paste(vapply(faltan, nombre, ""), collapse = ", ")) else sprintf("All %d agglomerations", length(listos))),
  "",
  cuadro,
  "",
  "## What to keep in mind",
  "",
  if (isTRUE(S$ofa)) "- Overture shows today. Its buildings, roads and land use are used to correct every year; with the 'before 2020' option on, before 2020 only removals and airports are applied (dated by the airport tests), never fills by today's buildings or public space." else "- Overture shows today. Its buildings, roads and land use are used to correct every year; with the 'before 2020' option on, before 2020 only removals are applied, never fills by today's buildings or public space. Airports are not filled: an airport's open land (runways, grass) would add several km² that are not city, so only what GISD30 sees there counts, judged like any other land.",
  "- The rules were tuned by eye on one agglomeration and year and applied to all; they may change after validation.",
  "- Grid: EPSG:3857 at about 30 m (the grid of step 11, reprojected to the nearest pixel). Areas are the real ground area of each cell.",
  "- Output per agglomeration: `outputs/gisd30_reglas/<config>/<agglomeration>_<boundary>.gpkg` (layers `construido_<year>`, `mancha_<year>`, `tipologia_<a>_<b>`, `limite`) and `resumen_tipologia.csv` with every number.")
writeLines(metodo, file.path(COL, "metodo.md"), useBytes = TRUE)

# resumen para la portada del sitio (docs/index.md lo incluye con {% include reglas_inicio.md %}; 08_sitio.R tambien)
tot <- function(y, k) sum(vapply(listos, function(s) { v <- FLUJOS[[s]][[as.character(y)]][[k]]; if (is.null(v)) 0 else v }, 0))
tt <- function(cod) sum(vapply(listos, function(s) { v <- km(s, "tipologia_1990_2020", cod); if (is.na(v)) 0 else v }, 0))
ti <- tt(1); te <- tt(2); tl <- tt(3); tn <- ti + te + tl
dir.create(file.path(DOCS, "_includes"), showWarnings = FALSE)
writeLines(c(
  sprintf("GISD30 read as a city has errors both ways, so it is corrected pixel by pixel by rules (Overture buildings, roads, water and land use; census density; no demolitions between decades) inside each agglomeration's final boundary (%s). Across the %d agglomerations, corrected built-up goes from %s km² in 1990 to %s km² in 2020 (GISD30 as it comes: %s and %s km²). Of the %s km² of new built-up in 1990–2020, %s km² (%s) is infill, %s km² (%s) extension and %s km² (%s) leapfrog.",
    LIM, length(listos), f1(tot(1990, "corr")), f1(tot(2020, "corr")), f1(tot(1990, "gisd")), f1(tot(2020, "gisd")),
    f1(tn), f1(ti), pc(ti, tn), f1(te), pc(te, tn), f1(tl), pc(tl, tn)),
  "",
  sprintf("- [Method of the correction](%s/reglas/metodo/): every rule with its value, the census and no-demolition steps, the typology.", BASE),
  sprintf("- [Agglomerations](%s/reglas/aglomerados/): per agglomeration, GISD30 against the corrected layer (swipe map), what each rule removed and added, and the new built-up by type.", BASE),
  sprintf("- Run `%s`, generated by `scripts/45_sitio_reglas.R`.", basename(ENT))),
  file.path(DOCS, "_includes", "reglas_inicio.md"), useBytes = TRUE)

writeLines(c(fm("Agglomerations", nav = 2, permalink = "/reglas/aglomerados/", children = TRUE),
  "# Agglomerations", "", "Each page has the map (GISD30 against the corrected layer, and the typology of new built-up) and the numbers. Method: [Method](" %s% BASE %s% "/reglas/metodo/).", "",
  cuadro), file.path(COL, "aglomerados.md"), useBytes = TRUE)

# una pagina por aglomerado: parte 1 construido (mapa con barra, graficos, sankey), parte 2 crecimiento
NOMBRES <- list(bb = "kept as built-up", od = "road (still built-up, rule 0)", ow = "water or protected area (rule 0)",
  oc = "farmland, no building (rule 0)", on = "no building nearby (rule 0)", re = "edge discount (rule 1)", rx = "trimmed (rule 3)",
  fa = "airport (rule 0)", nc = "core: densest census tracts", of = "public space, buildings today (rule 0)", rf = "open land filled (rule 2)", cd = "dense census tract (step 53)", ma = "built the decade before, kept (step 51, no demolitions)", mo = "gone in the next decade (step 51)", x = "other")
COLORES <- list(gisd = COL_G, corr = COL_C, bb = COL_C, od = "#737373", ow = "#8c510a", oc = "#dfc27d", on = "#e7298a", re = "#b2abd2",
  rx = "#f08a24", fa = "#6a3d9a", of = "#74c476", rf = "#2a9d8f", nc = "#8c2d04", cd = "#b8860b", ma = "#5e3c99", mo = "#4d4d4d", x = "#bdbdbd")
TIPOS <- list(list(k = "inf", t = "infill", c = hex(COLT, 1)), list(k = "ext", t = "extension", c = hex(COLT, 2)),
  list(k = "sal", t = "leapfrog", c = hex(COLT, 3)), list(k = "amb", t = "built in both years", c = hex(COLT, 4)),
  list(k = "sac", t = "removed by a rule", c = hex(COLT, 5)))
CSS <- '<style>
.rg-bar{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:6px 0;font-size:14px}
.rg-btns{display:inline-flex;border:1px solid #ccc;border-radius:6px;overflow:hidden}
.rg-btns button{border:0;border-left:1px solid #ddd;background:#fff;padding:4px 11px;cursor:pointer;font:inherit}
.rg-btns button:first-child{border-left:0}.rg-btns button.on{background:#1f4e79;color:#fff}
.rg-swipe{position:relative;height:620px;border:1px solid #ddd;border-radius:6px;overflow:hidden}
.rg-swipe .leaflet-container,div#rg-m1{height:100%}
div#rg-m2{height:600px;border:1px solid #ddd;border-radius:6px}
.rg-swipe input[type=range]{position:absolute;inset:0;width:100%;height:100%;margin:0;z-index:1000;background:transparent;-webkit-appearance:none;appearance:none;pointer-events:none}
.rg-swipe input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;pointer-events:auto;width:34px;height:34px;border-radius:50%;background:#fff;border:2px solid #333;cursor:ew-resize;box-shadow:0 1px 4px rgba(0,0,0,.4)}
.rg-swipe input[type=range]::-moz-range-thumb{pointer-events:auto;width:30px;height:30px;border-radius:50%;background:#fff;border:2px solid #333;cursor:ew-resize}
.rg-swipe input[type=range]::-webkit-slider-runnable-track{background:transparent}.rg-swipe input[type=range]::-moz-range-track{background:transparent}
.rg-linea{position:absolute;top:0;bottom:0;width:3px;margin-left:-1px;background:#fff;z-index:999;pointer-events:none;box-shadow:0 0 3px rgba(0,0,0,.5)}
.rg-et{position:absolute;top:10px;z-index:999;background:rgba(255,255,255,.92);padding:3px 8px;border-radius:5px;font-size:13px;font-weight:600;pointer-events:none}
.rg-et.izq{left:52px;color:#b2182b}.rg-et.der{right:10px;color:#2166ac}
.rg-pix{image-rendering:pixelated}
.rg-ley{font-size:12.5px;color:#555;margin:2px 0 14px}.rg-li{white-space:nowrap;margin-right:10px}
.rg-li i,.rg-tab i{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:4px;vertical-align:-1px}
.rg-tit{font-weight:600;margin:10px 0 2px}.rg-tab{font-size:13px}.rg-tab td,.rg-tab th{padding:2px 8px}
</style>'
for (s in listos) {
  meta <- fromJSON(file.path(ENT, s, "meta.json"), simplifyVector = TRUE); L <- meta$limites; FL <- FLUJOS[[s]]
  url <- paste0(BASE, "/assets/reglas/", pagina(s), "/")
  tipd <- setNames(lapply(PERIODOS, function(pp) { cp <- paste0("tipologia_", pp)
    list(inf = km(s, cp, 1), ext = km(s, cp, 2), sal = km(s, cp, 3), amb = km(s, cp, 4), sac = km(s, cp, 5)) }), PERIODOS)
  D <- list(url = url, bounds = list(c(L[1, 1], L[1, 2]), c(L[2, 1], L[2, 2])), anios = ANIOS,
    gisd = setNames(lapply(ANIOS, function(y) FL[[as.character(y)]]$gisd), ANIOS),
    corr = setNames(lapply(ANIOS, function(y) FL[[as.character(y)]]$corr), ANIOS),
    flujos = FL, periodos = PERIODOS, tip = tipd, tipos = TIPOS, colores = COLORES, nombres = NOMBRES,
    orden_rem = c("ow", "oc", "on", "re", "rx", "mo", "x"), orden_add = c("nc", "fa", "of", "rf", "cd", "ma", "x"))
  et <- c("start (GISD30)", "after rule 0", "after rule 1", "after rule 2", "after rule 3")
  pasos <- c("| layer | " %s% paste(ANIOS, collapse = " | ") %s% " |", "|---|" %s% paste(rep("---:", 4), collapse = "|") %s% "|")
  for (j in 1:5) pasos <- c(pasos, sprintf("| %s | %s |", et[j], paste(vapply(ANIOS, function(y) { T <- meta$anios[[as.character(y)]]$T
    tx <- f1(T$cb[j] + T$ob[j]); if (j > 1) tx <- sprintf("%s <small>(+%s / −%s)</small>", tx, f1(T$add[j]), f1(T$rem[j])); tx }, ""), collapse = " | ")))
  fy <- function(k) vapply(ANIOS, function(y) FL[[as.character(y)]][[k]], 0)
  cmp <- c("| km² | " %s% paste(ANIOS, collapse = " | ") %s% " |", "|---|" %s% paste(rep("---:", 4), collapse = "|") %s% "|",
    sprintf("| GISD30 | %s |", paste(f1(fy("gisd")), collapse = " | ")),
    sprintf("| corrected | %s |", paste(f1(fy("corr")), collapse = " | ")),
    sprintf("| difference | %s |", paste(sprintf("%s%s", ifelse(fy("corr") >= fy("gisd"), "+", "−"), f1(abs(fy("corr") - fy("gisd")))), collapse = " | ")),
    sprintf("| urban extent of the corrected layer | %s |", paste(f1(vapply(ANIOS, function(y) km(s, paste0("mancha_", y), 1) + km(s, paste0("mancha_", y), 2), 0)), collapse = " | ")))
  tip <- c("| period | infill | extension | leapfrog | new, total | km² a year | removed by a rule |", "|---|---:|---:|---:|---:|---:|---:|")
  for (pp in PERIODOS) { x <- tipd[[pp]]; n <- x$inf + x$ext + x$sal; anos <- diff(as.numeric(strsplit(pp, "_")[[1]]))
    tip <- c(tip, sprintf("| %s | %s (%s) | %s (%s) | %s (%s) | %s | %s | %s |", sub("_", "–", pp), f1(x$inf), pc(x$inf, n), f1(x$ext), pc(x$ext, n),
                          f1(x$sal), pc(x$sal, n), f1(n), f1(n / anos), f1(x$sac))) }
  writeLines(c(fm(nombres[[s]], parent = "Agglomerations", permalink = sprintf("/reglas/%s/", pagina(s))),
    sprintf("# %s", nombres[[s]]), "",
    sprintf("Everything inside the final boundary (white dashed line). Method and rule values: [Method](%s/reglas/metodo/).", BASE), "",
    CSS, "",
    '<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">',
    '<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>', "",
    "## 1 · Built-up: GISD30 and the corrected layer", "",
    "Drag the white handle: to its left, GISD30 as it comes (red); to its right, the layer corrected by the rules (blue).", "",
    '<div class="rg-bar"><span><b>Year</b> <span class="rg-btns" id="rg-anios"></span></span><span><b>Transparency</b> <input type="range" id="rg-op1" min="0" max="100" value="15" style="vertical-align:middle"></span></div>',
    '<div class="rg-swipe"><div id="rg-m1"></div><div class="rg-linea" id="rg-linea"></div><input type="range" id="rg-sw" min="0" max="1" step="0.001" value="0.5" aria-label="Swipe between GISD30 and the corrected layer"><span class="rg-et izq" id="rg-et-izq"></span><span class="rg-et der" id="rg-et-der"></span></div>', "",
    "### How much built-up", "", '<div id="rg-g1"></div>', "", cmp, "",
    "### What the rules removed and added", "", "By cause and year: what GISD30 marks as built that the rules took out (below the line), and what they added (above).", "",
    '<div id="rg-g2"></div>', "",
    "### From GISD30 to the corrected layer", "", "The year chosen on the map. Hover a band for its numbers.", "",
    '<div id="rg-sankey"></div>', "",
    "### Rule by rule", "",
    "Built-up in km² after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel, so the last decimal can differ from the tables above).", "",
    pasos, "",
    "## 2 · Growth: what is new, and where", "",
    "New built-up of each period in the corrected layer, by type: **infill** inside the urban extent of the first year, **extension** in patches that touch it, **leapfrog** in patches that do not.", "",
    '<div class="rg-bar"><span><b>Period</b> <span class="rg-btns" id="rg-periodos"></span></span><span><b>Transparency</b> <input type="range" id="rg-op2" min="0" max="100" value="10" style="vertical-align:middle"></span></div>',
    '<div id="rg-m2"></div>', '<div class="rg-ley" id="rg-ley2"></div>', "",
    "### How much is new, by type", "", '<div id="rg-g3"></div>', "",
    "### Pace", "", '<div id="rg-g4"></div>', "", tip, "",
    sprintf("<script>window.RG = %s;</script>", toJSON(D, auto_unbox = TRUE, digits = 6)),
    sprintf('<script src="%s/assets/reglas/reglas.js"></script>', BASE), ""),
    file.path(COL, sprintf("reglas_%s.md", pagina(s))), useBytes = TRUE)
}
cat(sprintf("sitio: %d aglomerados en docs/_reglas/\n", length(listos)))
