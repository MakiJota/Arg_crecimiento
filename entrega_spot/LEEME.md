# Validación SPOT, h_v7 y mezcla · traspaso de Jonathan a Pedro

Jonathan, 2026-12-29. Para Pedro y para su Claude. Esta guía explica cómo seguir clasificando las imágenes: correr la
herramienta de etiquetado SPOT en tu computadora, agrandar la muestra y rehacer las dos capas que salen de ella:
**h_v7**, la última versión de las reglas, y la **mezcla**, que combina WSF y GISD30.

Los resultados hasta hoy están en [RESULTADOS.md](RESULTADOS.md). Ese archivo lo genera un script, no se edita a mano.

## Qué es cada cosa

| Pieza | Qué hace | Script | Sale en |
|---|---|---|---|
| Herramienta SPOT | Muestra puntos al azar por estrato sobre la imagen SPOT de 10 m de 1990 o 2000. Vos decís construido / no construido / dudoso, o dibujás polígonos. | `scripts/65_validacion.py` + `scripts/lib/validacion.html`, con doble clic en `validar.bat` | `outputs/spot_validacion/<slug>/validacion.sqlite` (local) y `validacion/<slug>/*.csv` (va a git) |
| h_v7 | Última versión de las reglas. Es h_v4 menos el terreno abierto de 10 ha o más que GISD30 tiene vacío y WSF no tiene construido a menos de unos 45 m. | `scripts/67e_hv4_visor.py` y después `scripts/67k_hv7.py` | `docs/visor/datos_h/<slug>/hv4.png`, `hv7.png`, `e7_<año>.png`; puntaje en `final_rules/HV7.md` |
| WSF + reglas | Las reglas de H aplicadas sobre WSF Evolution en vez de GISD30 (huecos, borde, censo, agua). | `scripts/68_wsf_reglas.py` | `explorar_wsf/WSF_REGLAS.md` |
| Mezcla | Dentro de H o GISD30: voto, construido si lo dicen al menos 2 de h_v7, WSF + huecos + borde y H. Afuera: regresión logística entrenada con las etiquetas (solo 1990 y 2000). En 2010 y 2020 queda solo el voto. | `scripts/68b_combinar.py` (prueba), `scripts/68c_mezcla_capa.py` (capa) | `explorar_wsf/COMBINAR.md`, `docs/visor/datos_h/<slug>/mix.png` |
| Tablas | Una fila por aglomerado y año, por capa: error total en km² y en %, lo que dice el mapa y los puntos acertados. | `scripts/68d_tablas_spot.py`, y después `scripts/68e_resultados_entrega.py` | `explorar_wsf/TABLAS_SPOT.md`, `entrega_spot/RESULTADOS.md` |

Todo es **exploratorio**: ninguna de estas cifras está en `CIFRAS_CANONICAS.json`. Si alguna pasa a un entregable, antes
se escribe su `.sql`, como manda el `CLAUDE.md` de la raíz.

## Puesta en marcha (una sola vez)

### 1. Entorno de Python

Con miniforge, desde la raíz del repo:

    mamba env create -f Rpipe/scripts/spot_georef_environment.yml

Tiene que quedar en `%LOCALAPPDATA%\miniforge3\envs\spot_georef`: `validar.bat` y `procesar_validacion.bat` lo buscan
ahí. Si lo instalás en otro lado, cambiá la línea `set "P=..."` de los dos `.bat`.

En Git Bash, antes de correr cualquier paso a mano:

    P="$LOCALAPPDATA/miniforge3/envs/spot_georef"
    export PROJ_LIB="$P/Library/share/proj" GDAL_DATA="$P/Library/share/gdal"
    cd Rpipe

Y después `"$P/python.exe" scripts/<paso>.py`. En el resto de esta guía, `python` es ese Python.

### 2. Datos que no están en git

Los datos pesados (unos 3 GB) están en un **release privado de este repo**, `datos-spot-2026-12-29`: solo los ve quien
tiene acceso al repo. Los baja y los deja en su carpeta, dentro de `Rpipe/`, el paso 69:

    gh auth login                              # una vez, con tu cuenta de GitHub (o un token en GH_TOKEN)
    python scripts/69_bajar_datos_spot.py      # todo; --listar muestra las partes, --partes spot_salta,visor_datos_h baja algunas

Controla el sha256 de cada parte y, si se corta, al volver a correrlo retoma: no baja de nuevo lo que ya está. Los zips
pasan por `raw/_descargas/` y se borran al instalar. Deja:

- `raw/spot/<ciudad>/<año>/georef/`: escenas SPOT ya georreferenciadas (`*_coreg.tif`) y sus mosaicos
  (`mosaico_<fecha>.vrt`). Salta 1990 viene en `raw/spot/salta/georef/`. Los VRT usan rutas relativas y funcionan
  en cualquier carpeta.
- `docs/visor/datos_h/` y `docs/visor/datos_v18/`: las capas en la grilla de 30 m (GISD30, H, WSF, h_v4, h_v7,
  mezcla, Overture), que leen la herramienta y los pasos 67 y 68.
- `final_rules/cache/dens/`: la densidad censal de cada aglomerado y año en esa grilla. La rehace
  `Rscript scripts/67f_densidad_grilla.R`, si tenés la corrida de reglas v21 y `outputs/censos/radios_censos.gpkg`.
- `docs/visor/final_h_v7.html`, `final_h_v4.html`, `final_rules_h.html`: el visor, para mirar h_v7 y la mezcla
  (ver más abajo).

Todo eso está en el `.gitignore` o en el exclude local: no lo subas.

### 3. Las etiquetas vienen por git

Las etiquetas de Jonathan están en `Rpipe/validacion/<slug>/`: puntos, estratos, lotes, etiquetas vigentes,
historial completo y polígonos. La base SQLite que usa la herramienta se arma desde esos CSV:

    for s in $(ls validacion); do python scripts/65_validacion.py importar --slug $s; done

Si una base ya existe, `importar` no la pisa; con `--forzar` la reemplaza y guarda la anterior como `.bak`.

### 4. Probar

Doble clic en `Rpipe/validar.bat`. Se abre el navegador en `http://localhost:8765`. Elegí año y aglomerado: tenés que
ver los puntos de la lista y las etiquetas de Jonathan.

## Cómo se etiqueta

**Antes de la primera etiqueta, escribí tus iniciales en «Labeller»**, arriba a la derecha. Se guardan con cada
etiqueta y cada polígono; si lo dejás vacío queda «JC», que es Jonathan. El navegador las recuerda.

La pantalla tiene la imagen SPOT de cerca a la izquierda y la de lejos a la derecha, con la celda de 30 m marcada.
Mirá la celda y decidí:

| Tecla | Qué hace |
|---|---|
| `B` o `1` | construido |
| `N` o `2` | no construido |
| `U` o `3` | dudoso (no entra en las cuentas) |
| `←` `→` | punto anterior / siguiente |
| `W` | cambia el ancho de la vista |
| `D` | empieza un polígono sobre la imagen izquierda; después `B` o `N` lo cierra como construido o no construido, `Esc` lo cancela y `Retroceso` borra el último vértice |
| `Ctrl+S` | guardar |

Cada etiqueta se guarda en el momento, y cada vez se reescriben los CSV de `validacion/<slug>/`. Si en la SPOT hay más
de una fecha, se cambia con los botones de fecha. Para cerrar, cerrá la ventana negra de `validar.bat`.

Criterio que siguió Jonathan:
- **Construido** = techo o pavimento urbano en la celda.
- Parques, plazas, baldíos y canteras son **no construido**.
- Una ruta sola en el campo es **no construido**.
- Si no se distingue, **dudoso**.

Los desacuerdos de definición (parques, calles anchas) se aceptan: lo importante es usar el mismo criterio en todas las
ciudades.

**Polígonos.** Sirven para dar muchos píxeles de entrenamiento de una vez, en lugares grandes y sin dudas: un barrio
entero, un parque, un río, una pista. Los puntos de la muestra que caen adentro toman la etiqueta del polígono; si lo
borrás (✕ en la pestaña «Polygons» de la lista, o «undo last polygon»), los puntos vuelven a su etiqueta anterior.
**Los polígonos entrenan modelos y nada más.** No entran en la exactitud ni en los km², porque no son una muestra al
azar.

**Agregar puntos.** Abajo del panel hay tres botones:
- «+100 points for this year»: suma un lote nuevo, al azar dentro de cada estrato, sin repetir celdas.
- «+100 near & far points»: suma puntos solo donde ninguna capa ve construido, cerca y lejos de la ciudad. Esas zonas son grandes y cargan casi toda la
  incertidumbre de los km².
- «delete unlabelled points»: saca de la muestra los puntos del año que no tienen etiqueta. Quedan en una tabla de
  respaldo y las estimaciones no cambian.

Desde la consola se agrega un lote igual:

    python scripts/65_validacion.py muestra --slug salta_v21 --anio 1990

Por defecto son 500 puntos y el lote refuerza los estratos donde GISD30 y la corrección no coinciden. **Mínimo 500
puntos por caso** (regla de Jonathan).

**Dónde conviene seguir.** La tabla de etiquetas de [RESULTADOS.md](RESULTADOS.md) dice qué casos tienen la muestra
armada pero sin etiquetar, y cuáles tienen menos puntos en 2000.

## Resultados en la herramienta

En el panel de resultados, cada capa tiene su fila: GISD30, WSF crudo, H, h_v4, h_v7, la capa del modelo y la mezcla.
Se ven los km² que dice el mapa, los km² mal dichos construidos, los omitidos y los puntos acertados, todo dentro del
marco SPOT.

| Estrato | Qué es |
|---|---|
| 1 | GISD30 y H construidos |
| 2 | agregado por la corrección |
| 3 | quitado por la corrección |
| 4 | ninguno, a 1 km o menos de lo construido |
| 5 | ninguno, a más de 1 km |

Cada punto pesa por los km² de su estrato en el marco (Stehman 2014; Olofsson 2014). Los botones de modelo corren lo
mismo que la consola:

- **«▶ test the model»** corre 68b, unos 3 minutos. Deja `explorar_wsf/COMBINAR.md` con todas las combinaciones,
  medidas dejando una ciudad afuera.
- **«▶ update ML map»** corre 68b y después 68c, unos 20 minutos. Reescribe `mix.png` de los 31 aglomerados en
  tu computadora.
- **«bar for built»** (umbral): cuánta seguridad le pide a la logística para decir construido. Más alto: menos construido falso y más
  omitido.

## Rehacer capas y tablas después de etiquetar

En este orden, desde `Rpipe/`:

    python scripts/68b_combinar.py            # prueba: ¿la mezcla sigue bajando el error? -> explorar_wsf/COMBINAR.md
    python scripts/68c_mezcla_capa.py         # capa mix.png para los 31 (unos 20 min)
    python scripts/68d_tablas_spot.py         # tablas por aglomerado -> explorar_wsf/TABLAS_SPOT.md
    python scripts/68e_resultados_entrega.py  # todo junto -> entrega_spot/RESULTADOS.md

Las reglas solo se rehacen si cambian sus parámetros, no por etiquetar más:

    python scripts/67e_hv4_visor.py   # h_v4
    python scripts/67k_hv7.py         # h_v7 (lee hv4.png) y final_rules/HV7.md
    python scripts/68_wsf_reglas.py   # WSF como base [--hueco 2] [--share 0.6] [--dens 2000]
    python scripts/57h_visor_hv4.py   # rearma docs/visor/final_h_v7.html

**Ver el visor.** Desde `Rpipe/docs/visor`, correr `python -m http.server 8791` y abrir
`http://localhost:8791/final_h_v7.html`. Con doble clic no funciona, porque el navegador no deja leer los PNG desde
`file://`. La mezcla está en la leyenda, en violeta, apagada al empezar; GISD30, WSF y la regla 4 también están ahí.
Sin `notas_config.json`, el panel de notas queda apagado.

## Sumar aglomerados o años con SPOT

Los aglomerados y años que ya tienen escenas procesadas son los que trae el zip en `raw/spot/` y los que tienen carpeta en `validacion/`. Para otro caso:

1. **Catálogo.** `python scripts/25b_spot_catalogo.py` lista las escenas SPOT World Heritage (CNES) que cubren cada
   límite. El catálogo es público.
2. **Descarga.** `python scripts/25c_spot_bajar.py` baja las escenas con un token de sesión del portal
   regards.cnes.fr. El login por script lo rechaza el firewall del CNES; el token sí funciona.
   - Entrá al portal con tu cuenta en Firefox y abrí F12 → Red.
   - Bajá cualquier archivo y copiá el parámetro `token=` de esa pedida.
   - Ponelo en el `.env` de la raíz como `SWH_TOKEN=...`. Vence a las pocas horas. El `.env` no se sube nunca.
3. **Procesamiento.** `procesar_validacion.bat` corre `scripts/26c_cadena_validacion.sh`. Por cada caso
   `slug:año`, georreferencia cada escena contra Landsat (paso 26b → 26, alrededor de una hora y media por escena) y
   saca la muestra (paso 65).
   - Para elegir los casos: `bash scripts/26c_cadena_validacion.sh salta_v21:2000 posadas_v18:2000`.
   - Retoma donde quedó. El registro queda en `outputs/logs/otros/cadena_validacion.log`; «LISTO» quiere decir que el
     caso ya aparece en la herramienta.

## Guardar el trabajo

Lo que va a git: `Rpipe/validacion/` (las etiquetas) y, si los rehiciste, `explorar_wsf/*.md`, `final_rules/HV7.md` y
`entrega_spot/RESULTADOS.md`. La base SQLite y las capas de `docs/` no van. Al cerrar la sesión hacen falta una entrada
en `BITACORA.md` y el commit, como siempre.

Si trabajan los dos a la vez sobre el **mismo** aglomerado, se pisan los CSV: repartan por aglomerado, y anótenlo en
`TRABAJANDO.md`.

## Lo que quedó abierto

- **¿h_v7 o la mezcla?** Dejando una ciudad afuera, la mezcla tiene el menor error total de todas las capas
  probadas (ver [RESULTADOS.md](RESULTADOS.md), sección de combinaciones). Pero llama construido más de lo que debería, sobre todo en
  San Juan: el suelo seco se confunde con techo. Una opción es poner las quitas de h_v7 encima de la mezcla en las
  ciudades secas. No está probada.
- **La logística solo existe en 1990 y 2000**, porque solo hay etiquetas de esos años. En 2010 y 2020 la mezcla es solo
  el voto. Jonathan decidió no armar una capa con modelo para 2010 y 2020.
- **Casi todo el error está lejos de la ciudad** (estratos 4 y 5). Ahí hay pocos construidos por punto, así que lo que
  más ayuda son puntos lejanos y polígonos de pueblos y barrios sueltos.
- Hay casos con la muestra armada y sin etiquetar (ver la tabla de etiquetas).

## Para el Claude de Pedro

- Antes que nada, `Rpipe/CLAUDE.md` describe la carpeta. Este traspaso es de los pasos 65 a 68e.
- **Bits de los PNG**, en la grilla del visor y canal R salvo que se diga otra cosa:
  - `wsf.png`: 1 = 1990, 2 = 2000, 4 = 2010, 8 = WSF 2015, 16 = WSF 2019. Para 2020 se usa `8 | 16`: es el error que
    Pedro encontró el 2026-12-21, y está corregido en 67e, 67k y 68.
  - `hv4.png`, `hv7.png`, `mix.png`: 1 = 1990, 2 = 2000, 4 = 2010, 8 = 2020.
  - `e_<año>.png`: R bit 1 = GISD30, G bit 1 = H.
- Las capas no tienen demoliciones: lo construido en un año sigue construido en los siguientes.
- No edites un script mientras corre. Los pasos de R leen el archivo a medida que avanzan.
- `65_validacion.py` acepta `VALIDACION_BASE` y `VALIDACION_CSV` (variables de entorno) para probar sobre una copia
  sin tocar las etiquetas reales. Usalo en las pruebas.
- Las tablas de 68d **favorecen a la mezcla**, porque aprendió de esas mismas etiquetas. Para comparar capas de forma
  justa está 68b, que deja una ciudad afuera.
- Ninguna cifra se escribe a mano: los md los generan los scripts. Si cambian las etiquetas, se corren los pasos de
  nuevo.
