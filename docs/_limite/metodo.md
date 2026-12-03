---
title: "Metodo"
nav_order: 1
permalink: /extension/limite_final_metodo/
---

# Limite final: metodo

Corrida `limite_final_v10_huecos` (paso 35 del pipeline). Exploratorio: ningun numero es cifra del proyecto. Cada aglomerado tiene su pagina paso a paso, con un mapa por geoproceso.

1. TOC
{:toc}

## Para que sirve

El perimetro EPH cumple su funcion (la muestra de la encuesta). Lo que se busca aca es otra cosa: un **area de analisis que siga valiendo a medida que la ciudad crece**. Un limite cortado por densidad o por contiguidad contiene la ciudad de hoy y deja afuera, por construccion, la periferia de baja densidad donde ocurre el crecimiento. El limite final es una envolvente fija, armada con radios censales 2022 completos, que contiene la ciudad actual y su expansion plausible, y que se puede cruzar directamente con datos del censo y administrativos.

Es funcional en el sentido de la red: la percolacion de calles sigue la continuidad de la red desde el nucleo y a traves de sus centros menores, y los anillos iterativos suman los pueblos densos vecinos.

## Los pasos

1. **Perimetro EPH.** El perimetro de analisis del aglomerado (aglomerado EPH mas la ciudad continua 2022). Entra entero.
2. **Ciudad de calles.** Percolacion de las intersecciones de calles de Overture (Arcaute et al. 2015): dos intersecciones quedan en el mismo grupo si estan a menos de *d* metros. Se usa el menor *d* (de las capas guardadas) que cubre el 90% del perimetro EPH, y la ciudad se agranda 5 km para suavizarla.
3. **Ciudad de pixeles.** La misma percolacion sobre el suelo urbano de MapBiomas 2024 (City Clustering Algorithm, Rozenfeld et al.), con el mismo criterio de *d* y el mismo suavizado.
4. **Union y cortes duros.** Perimetro EPH U ciudades de percolacion. Tres cortes valen para todo lo que sigue: solo las provincias del perimetro EPH; cada radio va al aglomerado de perimetro EPH mas cercano; los aglomerados se procesan del mas chico al mas grande y cada uno descuenta lo que tomaron los anteriores. Ningun radio queda en dos.
5. **Buffer de 20 km** alrededor de la union, con los mismos cortes. Es la zona de busqueda.
6. **Radios censales con al menos 90% de su area en el buffer.** El limite se arma con radios completos.
7. **Anillos urbanos iterativos.** En los 10 km siguientes entran los radios de mas de 200 hab/km2 y sus vecinos tambien densos; alrededor de cada radio agregado se abre otro anillo de 10 km, hasta que no aparecen nuevos. Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad, una sola vez.
8. **Relleno de huecos.** Los radios encerrados por el resultado entran (con un cierre de 50 m, para que cuente el hueco entre dos pedazos que se tocan en una esquina). Las islas quedan como estan.
9. **Limite final.** La disolucion de todos los radios que entraron.

## Aglomerados

| aglomerado | radios | personas | km2 |
|---|---:|---:|---:|
| [Corrientes]({{ site.baseurl }}/extension/limite_final_metodo_corrientes/) | 532 | 476,039 | 1,429.8 |
| [Gran Buenos Aires]({{ site.baseurl }}/extension/limite_final_metodo_gran_buenos_aires/) | 16,987 | 15,553,035 | 12,837.7 |
| [Gran Córdoba]({{ site.baseurl }}/extension/limite_final_metodo_gran_cordoba/) | 3,285 | 2,224,844 | 8,620.4 |
| [Gran La Plata]({{ site.baseurl }}/extension/limite_final_metodo_gran_la_plata/) | 1,314 | 945,443 | 2,481.7 |
| [Gran Paraná]({{ site.baseurl }}/extension/limite_final_metodo_gran_parana/) | 747 | 390,117 | 2,163.1 |
| [Gran Rosario]({{ site.baseurl }}/extension/limite_final_metodo_gran_rosario/) | 2,339 | 1,598,206 | 4,411.6 |
| [Gran Tucumán - Tafí Viejo]({{ site.baseurl }}/extension/limite_final_metodo_gran_tucuman__tafi_viejo/) | 1,874 | 1,551,617 | 6,230.6 |
| [Mar del Plata - Batán]({{ site.baseurl }}/extension/limite_final_metodo_mar_del_plata__batan/) | 1,281 | 723,767 | 2,499.0 |
| [Salta]({{ site.baseurl }}/extension/limite_final_metodo_salta/) | 877 | 818,132 | 3,837.8 |
| [Santiago del Estero - La Banda]({{ site.baseurl }}/extension/limite_final_metodo_santiago_del_estero__la_banda/) | 447 | 551,632 | 3,753.7 |

Radios del censo 2022 (INDEC). Calles: Overture Maps. Suelo urbano: MapBiomas Argentina.
