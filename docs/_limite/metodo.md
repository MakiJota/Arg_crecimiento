---
title: "Metodo"
nav_order: 1
permalink: /extension/limite_final_metodo/
---

# Limite final: metodo

Corrida `limite_final_v18` (paso 35 del pipeline). Exploratorio: ningun numero es cifra del proyecto. Cada aglomerado tiene su pagina paso a paso, con un mapa por geoproceso.

1. TOC
{:toc}

## Para que sirve

El perimetro EPH cumple su funcion (la muestra de la encuesta). Lo que se busca aca es otra cosa: un **area de analisis que siga valiendo a medida que la ciudad crece**. Un limite cortado por densidad o por contiguidad contiene la ciudad de hoy y deja afuera, por construccion, la periferia de baja densidad donde ocurre el crecimiento. El limite final es una envolvente fija, armada con radios censales 2022 completos, que contiene la ciudad actual y su expansion plausible, y que se puede cruzar directamente con datos del censo y administrativos.

Es funcional en el sentido de la red: la percolacion de calles sigue la continuidad de la red desde el nucleo y a traves de sus centros menores, y los anillos iterativos suman los pueblos densos vecinos.

## Los pasos

1. **Perimetro EPH.** El perimetro de analisis del aglomerado (aglomerado EPH mas la ciudad continua 2022). Entra entero.
2. **Ciudad de calles.** Percolacion de las intersecciones de calles de Overture (Arcaute et al. 2015): dos intersecciones quedan en el mismo grupo si estan a menos de *d* metros. Se usa el menor *d* (de las capas guardadas) que cubre el 90% del perimetro EPH, y la ciudad se agranda 2 km para suavizarla.
3. **Sin ciudad de pixeles** en esta corrida: la union es solo perimetro EPH y ciudad de calles.
4. **Union y cortes duros.** Perimetro EPH U ciudades de percolacion. Tres cortes valen para todo lo que sigue: solo las provincias del perimetro EPH; cada radio va al aglomerado de perimetro EPH mas cercano; los aglomerados se procesan del mas chico al mas grande y cada uno descuenta lo que tomaron los anteriores. Ningun radio queda en dos.
5. **Buffer de 5 km** alrededor de la union, con los mismos cortes. Es la zona de busqueda.
6. **Radios censales completos.** Entran los radios con al menos 90% de su area en el buffer; **todos los grises**, esten o no en el buffer; y los azules con mas de 5% en el buffer. Gris: radios con al menos 10% de su area, o con suelo urbano, dentro de la union; azul: sus vecinos de primer grado.
7. **Anillos urbanos iterativos.** En los 5 km siguientes al buffer entran los radios de mas de 100 hab/km2 y sus vecinos tambien densos; alrededor de cada radio agregado se abre otro anillo de 5 km, hasta que no aparecen nuevos. Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad, una sola vez.
8. **Relleno de huecos.** Los radios encerrados por el resultado entran (con un cierre de 50 m, para que cuente el hueco entre dos pedazos que se tocan en una esquina). Las islas quedan como estan. Tambien entran las **bahias**: radios con al menos el 90% de su borde contra el resultado, aunque una franja los abra al exterior.
9. **Limite final.** La disolucion de todos los radios que entraron.

## Parametros de la corrida

| parametro | valor |
|---|---:|
| cobertura del perimetro EPH que fija el *d* de la percolacion | 90% |
| suavizado de la ciudad de calles (linea roja continua) | 2 km |
| buffer alrededor de la union (linea roja punteada) | 5 km |
| parte del radio dentro del buffer | 90% |
| radios de la union (grises) | entran todos |
| vecinos de la union (azules) | entran si tienen mas de 5% en el buffer |
| primer anillo urbano, despues del buffer (linea naranja punteada) | 5 km |
| anillo alrededor de cada radio agregado | 5 km |
| densidad urbana | mas de 100 hab/km2 |
| cierre antes de rellenar huecos | 50 m |
| bahias: parte del borde del radio que toca el resultado | al menos 90% |

## Aglomerados

Los 31 aglomerados tienen su pagina paso a paso, en la seccion **Aglomerados** del menu. Totales: 38,328 radios, 31,779,693 personas, 119,668 km2.

| aglomerado | radios | personas | km2 |
|---|---:|---:|---:|
| [Bahía Blanca - Cerri]({{ site.baseurl }}/extension/limite_final_metodo_bahia_blanca__cerri/) | 572 | 396,395 | 2,078.7 |
| [Comodoro Rivadavia - Rada Tilly]({{ site.baseurl }}/extension/limite_final_metodo_comodoro_rivadavia__rada_tilly/) | 327 | 214,761 | 1,654.7 |
| [Concordia]({{ site.baseurl }}/extension/limite_final_metodo_concordia/) | 240 | 188,080 | 525.1 |
| [Corrientes]({{ site.baseurl }}/extension/limite_final_metodo_corrientes/) | 477 | 442,238 | 701.4 |
| [Formosa]({{ site.baseurl }}/extension/limite_final_metodo_formosa/) | 337 | 263,454 | 2,670.3 |
| [Gran Buenos Aires]({{ site.baseurl }}/extension/limite_final_metodo_gran_buenos_aires/) | 16,717 | 15,413,775 | 9,872.2 |
| [Gran Catamarca]({{ site.baseurl }}/extension/limite_final_metodo_gran_catamarca/) | 286 | 242,921 | 2,028.7 |
| [Gran Córdoba]({{ site.baseurl }}/extension/limite_final_metodo_gran_cordoba/) | 3,073 | 2,094,461 | 6,112.9 |
| [Gran La Plata]({{ site.baseurl }}/extension/limite_final_metodo_gran_la_plata/) | 1,271 | 926,306 | 1,834.4 |
| [Gran Mendoza]({{ site.baseurl }}/extension/limite_final_metodo_gran_mendoza/) | 1,693 | 1,496,589 | 5,838.5 |
| [Gran Paraná]({{ site.baseurl }}/extension/limite_final_metodo_gran_parana/) | 558 | 309,281 | 797.5 |
| [Gran Resistencia]({{ site.baseurl }}/extension/limite_final_metodo_gran_resistencia/) | 565 | 433,352 | 1,493.5 |
| [Gran Rosario]({{ site.baseurl }}/extension/limite_final_metodo_gran_rosario/) | 2,194 | 1,501,497 | 2,600.7 |
| [Gran San Juan]({{ site.baseurl }}/extension/limite_final_metodo_gran_san_juan/) | 747 | 718,277 | 9,862.8 |
| [Gran Santa Fe]({{ site.baseurl }}/extension/limite_final_metodo_gran_santa_fe/) | 977 | 682,331 | 5,200.5 |
| [Gran Tucumán - Tafí Viejo]({{ site.baseurl }}/extension/limite_final_metodo_gran_tucuman__tafi_viejo/) | 1,590 | 1,361,400 | 3,596.8 |
| [Jujuy - Palpalá]({{ site.baseurl }}/extension/limite_final_metodo_jujuy__palpala/) | 538 | 493,622 | 2,487.2 |
| [La Rioja]({{ site.baseurl }}/extension/limite_final_metodo_la_rioja/) | 271 | 215,561 | 11,866.3 |
| [Mar del Plata - Batán]({{ site.baseurl }}/extension/limite_final_metodo_mar_del_plata__batan/) | 1,251 | 715,037 | 2,095.4 |
| [Neuquén - Plottier]({{ site.baseurl }}/extension/limite_final_metodo_neuquen__plottier/) | 839 | 604,726 | 16,928.0 |
| [Posadas]({{ site.baseurl }}/extension/limite_final_metodo_posadas/) | 561 | 409,475 | 994.3 |
| [Rawson - Trelew]({{ site.baseurl }}/extension/limite_final_metodo_rawson__trelew/) | 251 | 156,153 | 6,827.1 |
| [Río Cuarto]({{ site.baseurl }}/extension/limite_final_metodo_rio_cuarto/) | 375 | 197,219 | 1,660.9 |
| [Río Gallegos]({{ site.baseurl }}/extension/limite_final_metodo_rio_gallegos/) | 164 | 115,606 | 5,012.3 |
| [Salta]({{ site.baseurl }}/extension/limite_final_metodo_salta/) | 808 | 763,839 | 2,592.0 |
| [San Luis - El Chorrillo]({{ site.baseurl }}/extension/limite_final_metodo_san_luis__el_chorrillo/) | 335 | 257,299 | 1,992.2 |
| [San Nicolás - Villa Constitución]({{ site.baseurl }}/extension/limite_final_metodo_san_nicolas__villa_constitucion/) | 339 | 264,947 | 1,413.1 |
| [Santa Rosa - Toay]({{ site.baseurl }}/extension/limite_final_metodo_santa_rosa__toay/) | 231 | 133,861 | 1,752.5 |
| [Santiago del Estero - La Banda]({{ site.baseurl }}/extension/limite_final_metodo_santiago_del_estero__la_banda/) | 398 | 504,396 | 2,554.6 |
| [Ushuaia - Río Grande]({{ site.baseurl }}/extension/limite_final_metodo_ushuaia__rio_grande/) | 210 | 178,287 | 3,867.4 |
| [Viedma - Carmen de Patagones]({{ site.baseurl }}/extension/limite_final_metodo_viedma__carmen_de_patagones/) | 133 | 84,547 | 756.3 |

Radios del censo 2022 (INDEC). Calles: Overture Maps. Suelo urbano: MapBiomas Argentina.
