---
title: "Santiago del Estero - La Banda"
permalink: /extension/limite_final_metodo_santiago_del_estero__la_banda/
---

# Metodo del limite final, paso a paso: Santiago del Estero - La Banda

Corrida `limite_final_v10_huecos` (paso 35). Cada paso tiene su mapa, todos con la misma ventana; la linea negra gruesa es el limite que resulta de ese paso. Los numeros salen de los archivos de la corrida (`resumen.csv`, `santiago_del_estero__la_banda/limite.gpkg`) y del censo 2022 (radios de INDEC, paso 09); ninguno esta escrito a mano. Exploratorio: no son cifras del proyecto.

Comando de la corrida:

```
Rscript Rpipe/scripts/35_limite_final.R --buffer 20000 --capas --parte-buffer 0.9 --buffer-perc 5000 --anillo 10000 --densidad 200 --corte-provincia --mas-cercano --secuencial --cobertura 0.9 --vecinos-anillo --rellenar-huecos --cerrar-huecos --salida limite_final_v10_huecos
```

![Evolucion del limite]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/evolucion.webp)

| paso | radios | personas | km2 |
|---|---:|---:|---:|
| 1 · perimetro EPH | - | 447,801 | 190.9 |
| 4 · union | - | 463,463 | 816.1 |
| 5 · buffer (poligono) | - | 534,931 | 4,335.8 |
| 6 · radios >= 90% en el buffer | 418 | 520,477 | 2,378.3 |
| 7a · + anillos urbanos | 437 | 542,933 | 2,398.2 |
| 7b · + vecinos de los anillos | 446 | 550,070 | 3,682.1 |
| 8 · + huecos = final | 447 | 551,632 | 3,753.7 |

En los pasos 1, 4 y 5 el limite es un poligono y las personas son las de los radios cuyo punto interior cae adentro; desde el paso 6 el limite es la disolucion de radios censales completos.

## 1 · Perimetro EPH

**Que es.** El perimetro de analisis del aglomerado EPH (aglomerado EPH mas la ciudad continua 2022, paso 07). Es el punto de partida y entra entero al resultado. **Resultado:** 190.9 km2; 447,801 personas en radios con punto interior adentro. De fondo, el suelo urbano de MapBiomas 2024 (clase 24) en el cuadrado de 70 km: 186.5 km2, de los cuales 120.8 km2 caen dentro del perimetro.

![Paso 1]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso1_eph.webp)

## 2 · Ciudad de calles (percolacion de intersecciones)

**Como.** Intersecciones de la red de calles de Overture (nodos de grado 3 o mas). Dos intersecciones quedan en el mismo grupo si estan a menos de *d* metros, y se encadena (percolacion, Arcaute et al. 2015). Se prueba *d* de 20 a 2000 m; la ciudad a cada *d* es el grupo con mas intersecciones dentro del perimetro EPH. **Que d.** El primero que cubre el **90%** del perimetro EPH es 280 m; se usa la menor capa guardada con *d* igual o mayor: **d = 500 m** (cubre el 98.8%). **Suavizado.** La ciudad se agranda 5 km para que la union no tenga dientes. **Resultado:** ciudad 197.5 km2; con el suavizado, 786.2 km2.

![Paso 2]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso2_calles.webp)

## 3 · Ciudad de pixeles (MapBiomas 2024)

**Como.** Los pixeles urbanos de MapBiomas 2024 (30 m) se agrupan igual: dos pixeles quedan juntos si estan a menos de *d* metros (City Clustering Algorithm, Rozenfeld et al.). La ciudad a cada *d* es la mancha que tiene mas suelo urbano dentro del perimetro EPH, y la cobertura es la parte del suelo urbano del perimetro que queda en esa mancha. **Que d.** El primero con 90% es 150 m; capa usada **d = 150 m** (cubre el 98.9%). **Suavizado:** 5 km. **Resultado:** ciudad 167.4 km2; con el suavizado, 751.6 km2.

![Paso 3]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso3_pixeles.webp)

## 4 · Union y cortes duros

**Como.** Perimetro EPH U ciudad de calles suavizada U ciudad de pixeles suavizada (linea roja continua). Despues, tres cortes que valen para todo lo que sigue: (1) solo las provincias del perimetro EPH (las que tienen al menos 1% de sus personas; aca, codigo INDEC 86), con los limites que salen de disolver los radios del censo; (2) cada radio va al aglomerado cuyo perimetro EPH esta mas cerca de su punto interior; (3) los aglomerados se procesan del perimetro mas chico al mas grande y cada uno descuenta lo que ya tomaron los anteriores. **Resultado:** union 816.1 km2 antes de los cortes, 816.1 km2 despues. En Santiago del Estero - La Banda: radios excluidos por provincia 0, por estar mas cerca de otro perimetro 0, tomados antes por otro aglomerado 0.

![Paso 4]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso4_union.webp)

## 5 · Buffer de 20 km

**Como.** La union se agranda 20 km (linea roja punteada) y se le aplican los mismos cortes. Es una zona de busqueda, no el limite: el limite se arma con radios censales en el paso 6. **Resultado:** 4,335.8 km2 antes de los cortes, 4,335.8 km2 despues.

![Paso 5]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso5_buffer.webp)

## 6 · Radios censales con al menos 90% en el buffer

**Como.** Entran los radios 2022 con al menos **90% de su area** dentro del buffer (el area se mide en una grilla de 20 m). Los colores solo describen la relacion con la union: gris, radios en la union (al menos 10% de su area o algun pixel urbano adentro); azul, sus vecinos de primer grado; verde, el resto. Un vecino azul que no esta 90% en el buffer no entra (contorno azul). **Resultado:** 418 radios, 520,477 personas, 2,378.3 km2: 372 grises, 22 azules y 24 verdes. Quedan afuera 11 vecinos (8,231 personas).

![Paso 6]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso6_radios_buffer.webp)

## 7 · Anillos urbanos iterativos y sus vecinos

**Como.** Lo que el buffer no alcanza pero sigue siendo ciudad. Ronda 1: en los 10 km siguientes al buffer (union + 30 km), entran los radios con al menos 10% de su area en esa zona y mas de **200 hab/km2**, y sus vecinos de primer grado tambien de mas de 200 hab/km2. Rondas siguientes: alrededor de cada radio urbano recien agregado se abre otro anillo de 10 km, con la misma regla, hasta que no aparece ninguno nuevo; siempre con los cortes del paso 4 (lineas naranjas punteadas: la zona de cada ronda). Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad, una sola vez (violeta). **Resultado:** 2 rondas, 19 radios urbanos (22,456 personas; por ronda: 1: 17; 2: 2) y 9 vecinos (7,137 personas). El limite pasa a 446 radios, 550,070 personas, 3,682.1 km2. En gris claro, los radios de mas de 200 hab/km2 de la ventana que no entran: estan fuera del alcance de los anillos o en otro aglomerado.

![Paso 7]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso7_anillos.webp)

## 8 · Relleno de huecos

**Como.** Puede quedar un radio rodeado por el resultado sin cumplir ninguna regla (un radio rural grande entre dos barrios, o uno que el 90% del buffer dejo afuera). Se cierran los pedazos 50 m (se agrandan y despues se achican) para que el hueco entre dos pedazos que se tocan en una esquina tambien cuente, se toman solo los anillos exteriores (sin agujeros) y entran los radios con al menos 90% de su area en ese poligono lleno. Las islas (pedazos separados) quedan como estan. **Resultado:** 1 radios (1,562 personas) en 1 hueco(s).

![Paso 8]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso8_huecos.webp)

## 9 · Limite final

**Resultado.** La disolucion de todos los radios que entraron: **447 radios, 551,632 personas, 3,753.7 km2** (capa `final` de `santiago_del_estero__la_banda/limite.gpkg` y capa `santiago_del_estero__la_banda` de `limites_finales.gpkg`). Por conjunto: anillo 19, buffer 24, hueco 1, union 372, vecino 22, vecino_anillo 9. Los nombres son las sedes de gobierno local (BAHRA) que caen dentro (30; 13 sin rotulo porque su nombre llega roto en el archivo de origen).

![Paso 9]({{ site.baseurl }}/assets/extension/metodo_limite/santiago_del_estero__la_banda/paso9_final.webp)

**Nota sobre el area.** El final (3,753.7 km2) es mas grande que el buffer (4,335.8 km2): 1,240.0 km2 del final quedan fuera del buffer, porque los radios entran enteros y los de los anillos y sus vecinos estan, por definicion, mas alla. Los 9 vecinos de los anillos (violeta) suman solo 7,137 personas pero 1,284.0 km2: son radios rurales grandes.

