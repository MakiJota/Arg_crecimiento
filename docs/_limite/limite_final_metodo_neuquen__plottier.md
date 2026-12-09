---
title: "Neuquén - Plottier"
parent: "Aglomerados"
permalink: /extension/limite_final_metodo_neuquen__plottier/
---

# Metodo del limite final, paso a paso: Neuquén - Plottier

Corrida `limite_final_v21` (paso 35). Cada paso tiene su mapa, todos con la misma ventana; la linea negra gruesa es el limite que resulta de ese paso. Los numeros salen de los archivos de la corrida (`resumen.csv`, `neuquen__plottier/limite.gpkg`) y del censo 2022 (radios de INDEC, paso 09); ninguno esta escrito a mano. Exploratorio: no son cifras del proyecto.

Comando de la corrida:

```
Rscript Rpipe/scripts/35_limite_final.R --buffer 5000 --capas --parte-buffer 0.9 --buffer-perc 2000 --anillo 5000 --densidad 100 --corte-provincia --mas-cercano --secuencial --cobertura 0.9 --vecinos-anillo --rellenar-huecos --cerrar-huecos --sin-pixeles --union-entra --vecinos-buffer 0.05 --borde-comun 0.9 --salida limite_final_v21
```

![Evolucion del limite]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/evolucion.webp)

| paso | radios | personas | km2 |
|---|---:|---:|---:|
| 1 · perimetro EPH | - | 499,999 | 289.5 |
| 4 · union | - | 518,108 | 718.6 |
| 5 · buffer (poligono) | - | 582,434 | 1,496.4 |
| 6 · radios >= 90% en el buffer | 807 | 588,110 | 16,752.1 |
| 7a · + anillos urbanos | 827 | 601,771 | 16,756.8 |
| 7b · + vecinos de los anillos | 831 | 603,924 | 16,915.3 |
| 8 · + huecos = final | 840 | 605,320 | 16,950.7 |

En los pasos 1, 4 y 5 el limite es un poligono y las personas son las de los radios cuyo punto interior cae adentro; desde el paso 6 el limite es la disolucion de radios censales completos.

## 1 · Perimetro EPH

**Que es.** El perimetro de analisis del aglomerado EPH (aglomerado EPH mas la ciudad continua 2022, paso 07). Es el punto de partida y entra entero al resultado. **Resultado:** 289.5 km2; 499,999 personas en radios con punto interior adentro. De fondo, el suelo urbano de MapBiomas 2024 (clase 24) en el cuadrado de 70 km: 227.4 km2, de los cuales 159.4 km2 caen dentro del perimetro.

![Paso 1]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso1_eph.webp)

## 2 · Ciudad de calles (percolacion de intersecciones)

**Como.** Intersecciones de la red de calles de Overture (nodos de grado 3 o mas). Dos intersecciones quedan en el mismo grupo si estan a menos de *d* metros, y se encadena (percolacion, Arcaute et al. 2015). Se prueba *d* de 20 a 2000 m; la ciudad a cada *d* es el grupo con mas intersecciones dentro del perimetro EPH. **Que d.** El primero que cubre el **90%** del perimetro EPH es 460 m; se usa la menor capa guardada con *d* igual o mayor: **d = 500 m** (cubre el 99.2%). **Suavizado.** La ciudad se agranda 2 km para que la union no tenga dientes. **Resultado:** ciudad 333.2 km2; con el suavizado, 717.4 km2.

![Paso 2]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso2_calles.webp)

## 3 · Sin ciudad de pixeles

Esta corrida no usa la percolacion de pixeles de MapBiomas (`--sin-pixeles`): la union del paso 4 es perimetro EPH U ciudad de calles. MapBiomas queda solo de fondo en los mapas.

## 4 · Union y cortes duros

**Como.** Perimetro EPH U ciudad de calles suavizada (linea roja continua). Despues, tres cortes que valen para todo lo que sigue: (1) solo las provincias del perimetro EPH (las que tienen al menos 1% de sus personas; aca, codigo INDEC 58, 62), con los limites que salen de disolver los radios del censo; (2) cada radio va al aglomerado cuyo perimetro EPH esta mas cerca de su punto interior; (3) los aglomerados se procesan del perimetro mas chico al mas grande y cada uno descuenta lo que ya tomaron los anteriores. **Resultado:** union 718.6 km2 antes de los cortes, 718.6 km2 despues. En Neuquén - Plottier: radios excluidos por provincia 0, por estar mas cerca de otro perimetro 0, tomados antes por otro aglomerado 0.

![Paso 4]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso4_union.webp)

## 5 · Buffer de 5 km

**Como.** La union se agranda 5 km (linea roja punteada) y se le aplican los mismos cortes. Es una zona de busqueda, no el limite: el limite se arma con radios censales en el paso 6. **Resultado:** 1,496.4 km2 antes de los cortes, 1,496.4 km2 despues.

![Paso 5]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso5_buffer.webp)

## 6 · Radios censales con al menos 90% en el buffer

**Como.** Entran los radios 2022 con al menos **90% de su area** dentro del buffer (el area se mide en una grilla de 20 m). Los colores solo describen la relacion con la union: gris, radios en la union (al menos 10% de su area o algun pixel urbano adentro); azul, sus vecinos de primer grado; verde, el resto. Un vecino azul que no tiene mas de 5% en el buffer no entra (contorno azul). **Resultado:** 807 radios, 588,110 personas, 16,752.1 km2: 713 grises, 41 azules y 39 verdes. Quedan afuera 45 vecinos (20,412 personas).

**Azules que tocan el buffer (`--vecinos-buffer 0.05`).** Un vecino de primer grado de la union entra si tiene mas del 5% de su area en el buffer (linea roja punteada): 7 radios, 4,471 personas, 76.0 km2 ademas de los que ya estaban 90% adentro (azul fuerte).

**Grises fuera del buffer (`--union-entra`).** Todo radio de la union (gris) entra, aunque no este 90% en el buffer: 7 radios, 3,550 personas.

![Paso 6]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso6_radios_buffer.webp)

## 7 · Anillos urbanos iterativos y sus vecinos

**Como.** Lo que el buffer no alcanza pero sigue siendo ciudad. Ronda 1: en los 5 km siguientes al buffer (union + 10 km), entran los radios con al menos 10% de su area en esa zona y mas de **100 hab/km2**, y sus vecinos de primer grado tambien de mas de 100 hab/km2. Rondas siguientes: alrededor de cada radio urbano recien agregado se abre otro anillo de 5 km, con la misma regla, hasta que no aparece ninguno nuevo; siempre con los cortes del paso 4 (lineas naranjas punteadas: la zona de cada ronda). Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad, una sola vez (violeta). **Resultado:** 5 rondas, 20 radios urbanos (13,661 personas; por ronda: 1: 6; 2: 4; 3: 1; 4: 3; 5: 6) y 4 vecinos (2,153 personas). El limite pasa a 831 radios, 603,924 personas, 16,915.3 km2. En gris claro, los radios de mas de 100 hab/km2 de la ventana que no entran: estan fuera del alcance de los anillos o en otro aglomerado.

![Paso 7]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso7_anillos.webp)

## 8 · Relleno de huecos

**Como.** Puede quedar un radio rodeado por el resultado sin cumplir ninguna regla (un radio rural grande entre dos barrios, o uno que el 90% del buffer dejo afuera). Se cierran los pedazos 50 m (se agrandan y despues se achican) para que el hueco entre dos pedazos que se tocan en una esquina tambien cuente, se toman solo los anillos exteriores (sin agujeros) y entran los radios con al menos 90% de su area en ese poligono lleno. Las islas (pedazos separados) quedan como estan. **Bahias** (`--borde-comun 0.9`): un radio casi encerrado pero abierto al exterior por una franja tambien entra si al menos el 90% de su borde toca el resultado; se repite hasta que no entra ninguno. Se cuentan junto con los huecos. **Resultado:** 9 radios (1,396 personas) en 6 hueco(s).

**Vecinos de los radios densos (paso 35c, `limite_final_v21`).** Despues de terminar los 31 aglomerados, todo radio del resultado con mas de 1000 hab/km2 suma a sus vecinos de primer grado, una sola vez y sin el corte del aglomerado mas cercano (no entra nada que ya este en otro aglomerado, de otra provincia o con la mitad de su area en otro perimetro EPH). En este aglomerado: 1 radios (594 personas), contados arriba con los huecos.

![Paso 8]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso8_huecos.webp)

## 9 · Limite final

**Resultado.** La disolucion de todos los radios que entraron: **840 radios, 605,320 personas, 16,950.7 km2** (capa `final` de `neuquen__plottier/limite.gpkg` y capa `neuquen__plottier` de `limites_finales.gpkg`). Por conjunto: anillo 17, anillo_vecino 3, buffer 39, hueco 9, union 720, vecino 48, vecino_anillo 4. Los nombres son las sedes de gobierno local (BAHRA) que caen dentro (12; 3 sin rotulo porque su nombre llega roto en el archivo de origen).

![Paso 9]({{ site.baseurl }}/assets/extension/metodo_limite/neuquen__plottier/paso9_final.webp)

**Nota sobre el area.** El final (16,950.7 km2) es mas grande que el buffer (1,496.4 km2): 15,474.8 km2 del final quedan fuera del buffer, porque los radios entran enteros y los de los anillos y sus vecinos estan, por definicion, mas alla. Los 4 vecinos de los anillos (violeta) suman solo 2,153 personas pero 158.5 km2: son radios rurales grandes.

