---
title: "Metodo"
nav_order: 1
permalink: /extension/limite_final_metodo/
---

# Limite final: metodo

Corrida `limite_final_v16` (paso 35 del pipeline). Exploratorio: ningun numero es cifra del proyecto. Cada aglomerado tiene su pagina paso a paso, con un mapa por geoproceso.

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
6. **Radios censales completos.** Entran los radios con al menos 90% de su area en el buffer; **todos los grises**, esten o no en el buffer; y **los azules que tienen alguna parte en el buffer**. Gris: radios con al menos 10% de su area, o con suelo urbano, dentro de la union; azul: sus vecinos de primer grado.
7. **Anillos urbanos iterativos.** En los 10 km siguientes al buffer entran los radios de mas de 100 hab/km2 y sus vecinos tambien densos; alrededor de cada radio agregado se abre otro anillo de 5 km, hasta que no aparecen nuevos. Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad, una sola vez.
8. **Relleno de huecos.** Los radios encerrados por el resultado entran (con un cierre de 50 m, para que cuente el hueco entre dos pedazos que se tocan en una esquina). Las islas quedan como estan.
9. **Limite final.** La disolucion de todos los radios que entraron.

## Parametros de la corrida

| parametro | valor |
|---|---:|
| cobertura del perimetro EPH que fija el *d* de la percolacion | 90% |
| suavizado de la ciudad de calles (linea roja continua) | 2 km |
| buffer alrededor de la union (linea roja punteada) | 5 km |
| parte del radio dentro del buffer | 90% |
| radios de la union (grises) | entran todos |
| vecinos de la union (azules) | entran si tocan el buffer por dentro |
| primer anillo urbano, despues del buffer (linea naranja punteada) | 10 km |
| anillo alrededor de cada radio agregado | 5 km |
| densidad urbana | mas de 100 hab/km2 |
| cierre antes de rellenar huecos | 50 m |

## Aglomerados

Los 31 aglomerados tienen su pagina paso a paso, en la seccion **Aglomerados** del menu. Totales: 38,762 radios, 32,043,495 personas, 156,545 km2.

| aglomerado | radios | personas | km2 |
|---|---:|---:|---:|
| [Bahía Blanca - Cerri]({{ site.baseurl }}/extension/limite_final_metodo_bahia_blanca__cerri/) | 574 | 396,650 | 2,380.0 |
| [Comodoro Rivadavia - Rada Tilly]({{ site.baseurl }}/extension/limite_final_metodo_comodoro_rivadavia__rada_tilly/) | 327 | 214,761 | 1,654.7 |
| [Concordia]({{ site.baseurl }}/extension/limite_final_metodo_concordia/) | 246 | 189,958 | 611.5 |
| [Corrientes]({{ site.baseurl }}/extension/limite_final_metodo_corrientes/) | 527 | 475,494 | 1,325.0 |
| [Formosa]({{ site.baseurl }}/extension/limite_final_metodo_formosa/) | 338 | 263,466 | 2,869.7 |
| [Gran Buenos Aires]({{ site.baseurl }}/extension/limite_final_metodo_gran_buenos_aires/) | 16,720 | 15,414,916 | 9,860.3 |
| [Gran Catamarca]({{ site.baseurl }}/extension/limite_final_metodo_gran_catamarca/) | 289 | 244,000 | 2,210.5 |
| [Gran Córdoba]({{ site.baseurl }}/extension/limite_final_metodo_gran_cordoba/) | 3,179 | 2,160,232 | 6,933.5 |
| [Gran La Plata]({{ site.baseurl }}/extension/limite_final_metodo_gran_la_plata/) | 1,272 | 926,345 | 1,843.1 |
| [Gran Mendoza]({{ site.baseurl }}/extension/limite_final_metodo_gran_mendoza/) | 1,709 | 1,500,030 | 8,520.3 |
| [Gran Paraná]({{ site.baseurl }}/extension/limite_final_metodo_gran_parana/) | 609 | 334,837 | 974.7 |
| [Gran Resistencia]({{ site.baseurl }}/extension/limite_final_metodo_gran_resistencia/) | 570 | 433,864 | 1,745.8 |
| [Gran Rosario]({{ site.baseurl }}/extension/limite_final_metodo_gran_rosario/) | 2,245 | 1,536,351 | 3,567.7 |
| [Gran San Juan]({{ site.baseurl }}/extension/limite_final_metodo_gran_san_juan/) | 754 | 726,855 | 12,351.7 |
| [Gran Santa Fe]({{ site.baseurl }}/extension/limite_final_metodo_gran_santa_fe/) | 985 | 685,611 | 5,706.6 |
| [Gran Tucumán - Tafí Viejo]({{ site.baseurl }}/extension/limite_final_metodo_gran_tucuman__tafi_viejo/) | 1,591 | 1,361,414 | 3,639.4 |
| [Jujuy - Palpalá]({{ site.baseurl }}/extension/limite_final_metodo_jujuy__palpala/) | 534 | 488,939 | 2,732.6 |
| [La Rioja]({{ site.baseurl }}/extension/limite_final_metodo_la_rioja/) | 294 | 232,530 | 22,673.9 |
| [Mar del Plata - Batán]({{ site.baseurl }}/extension/limite_final_metodo_mar_del_plata__batan/) | 1,262 | 722,314 | 2,141.4 |
| [Neuquén - Plottier]({{ site.baseurl }}/extension/limite_final_metodo_neuquen__plottier/) | 841 | 605,373 | 18,335.4 |
| [Posadas]({{ site.baseurl }}/extension/limite_final_metodo_posadas/) | 564 | 410,103 | 1,028.2 |
| [Rawson - Trelew]({{ site.baseurl }}/extension/limite_final_metodo_rawson__trelew/) | 252 | 156,160 | 9,930.7 |
| [Río Cuarto]({{ site.baseurl }}/extension/limite_final_metodo_rio_cuarto/) | 377 | 197,626 | 2,019.3 |
| [Río Gallegos]({{ site.baseurl }}/extension/limite_final_metodo_rio_gallegos/) | 165 | 115,634 | 10,867.9 |
| [Salta]({{ site.baseurl }}/extension/limite_final_metodo_salta/) | 873 | 819,295 | 3,343.6 |
| [San Luis - El Chorrillo]({{ site.baseurl }}/extension/limite_final_metodo_san_luis__el_chorrillo/) | 342 | 259,411 | 2,516.0 |
| [San Nicolás - Villa Constitución]({{ site.baseurl }}/extension/limite_final_metodo_san_nicolas__villa_constitucion/) | 342 | 266,321 | 1,571.3 |
| [Santa Rosa - Toay]({{ site.baseurl }}/extension/limite_final_metodo_santa_rosa__toay/) | 236 | 136,039 | 1,851.7 |
| [Santiago del Estero - La Banda]({{ site.baseurl }}/extension/limite_final_metodo_santiago_del_estero__la_banda/) | 399 | 505,884 | 2,841.5 |
| [Ushuaia - Río Grande]({{ site.baseurl }}/extension/limite_final_metodo_ushuaia__rio_grande/) | 211 | 178,392 | 4,878.5 |
| [Viedma - Carmen de Patagones]({{ site.baseurl }}/extension/limite_final_metodo_viedma__carmen_de_patagones/) | 135 | 84,690 | 3,618.7 |

Radios del censo 2022 (INDEC). Calles: Overture Maps. Suelo urbano: MapBiomas Argentina.
