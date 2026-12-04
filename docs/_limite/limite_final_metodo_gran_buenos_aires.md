---
title: "Gran Buenos Aires"
parent: "Aglomerados"
permalink: /extension/limite_final_metodo_gran_buenos_aires/
---

# Metodo del limite final, paso a paso: Gran Buenos Aires

Corrida `limite_final_v16` (paso 35). Cada paso tiene su mapa, todos con la misma ventana; la linea negra gruesa es el limite que resulta de ese paso. Los numeros salen de los archivos de la corrida (`resumen.csv`, `gran_buenos_aires/limite.gpkg`) y del censo 2022 (radios de INDEC, paso 09); ninguno esta escrito a mano. Exploratorio: no son cifras del proyecto.

Comando de la corrida:

```
Rscript Rpipe/scripts/35_limite_final.R --buffer 5000 --capas --parte-buffer 0.9 --buffer-perc 2000 --anillo 10000 --densidad 100 --corte-provincia --mas-cercano --secuencial --cobertura 0.9 --vecinos-anillo --rellenar-huecos --cerrar-huecos --sin-pixeles --union-entra --vecinos-buffer 0 --anillo-iter 5000 --salida limite_final_v16
```

![Evolucion del limite]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/evolucion.webp)

| paso | radios | personas | km2 |
|---|---:|---:|---:|
| 1 · perimetro EPH | - | 15,076,764 | 5,469.7 |
| 4 · union | - | 15,103,914 | 6,110.6 |
| 5 · buffer (poligono) | - | 15,140,311 | 7,836.7 |
| 6 · radios >= 90% en el buffer | 16,374 | 15,139,263 | 8,408.1 |
| 7a · + anillos urbanos | 16,668 | 15,408,680 | 8,518.4 |
| 7b · + vecinos de los anillos | 16,716 | 15,414,596 | 9,848.6 |
| 8 · + huecos = final | 16,720 | 15,414,916 | 9,860.3 |

En los pasos 1, 4 y 5 el limite es un poligono y las personas son las de los radios cuyo punto interior cae adentro; desde el paso 6 el limite es la disolucion de radios censales completos.

## 1 · Perimetro EPH

**Que es.** El perimetro de analisis del aglomerado EPH (aglomerado EPH mas la ciudad continua 2022, paso 07). Es el punto de partida y entra entero al resultado. **Resultado:** 5,469.7 km2; 15,076,764 personas en radios con punto interior adentro. De fondo, el suelo urbano de MapBiomas 2024 (clase 24) en el cuadrado de 100 km: 2,763.0 km2, de los cuales 2,370.1 km2 caen dentro del perimetro.

![Paso 1]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso1_eph.webp)

## 2 · Ciudad de calles (percolacion de intersecciones)

**Como.** Intersecciones de la red de calles de Overture (nodos de grado 3 o mas). Dos intersecciones quedan en el mismo grupo si estan a menos de *d* metros, y se encadena (percolacion, Arcaute et al. 2015). Se prueba *d* de 20 a 2000 m; la ciudad a cada *d* es el grupo con mas intersecciones dentro del perimetro EPH. **Que d.** El primero que cubre el **90%** del perimetro EPH es 210 m; se usa la menor capa guardada con *d* igual o mayor: **d = 500 m** (cubre el 98.4%). **Suavizado.** La ciudad se agranda 2 km para que la union no tenga dientes. **Resultado:** ciudad 3,317.9 km2; con el suavizado, 4,974.4 km2.

![Paso 2]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso2_calles.webp)

## 3 · Sin ciudad de pixeles

Esta corrida no usa la percolacion de pixeles de MapBiomas (`--sin-pixeles`): la union del paso 4 es perimetro EPH U ciudad de calles. MapBiomas queda solo de fondo en los mapas.

## 4 · Union y cortes duros

**Como.** Perimetro EPH U ciudad de calles suavizada (linea roja continua). Despues, tres cortes que valen para todo lo que sigue: (1) solo las provincias del perimetro EPH (las que tienen al menos 1% de sus personas; aca, codigo INDEC 02, 06), con los limites que salen de disolver los radios del censo; (2) cada radio va al aglomerado cuyo perimetro EPH esta mas cerca de su punto interior; (3) los aglomerados se procesan del perimetro mas chico al mas grande y cada uno descuenta lo que ya tomaron los anteriores. **Resultado:** union 6,546.1 km2 antes de los cortes, 6,110.6 km2 despues. En Gran Buenos Aires: radios excluidos por provincia 0, por estar mas cerca de otro perimetro 0, tomados antes por otro aglomerado 1,272.

![Paso 4]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso4_union.webp)

## 5 · Buffer de 5 km

**Como.** La union se agranda 5 km (linea roja punteada) y se le aplican los mismos cortes. Es una zona de busqueda, no el limite: el limite se arma con radios censales en el paso 6. **Resultado:** 9,483.4 km2 antes de los cortes, 7,836.7 km2 despues.

![Paso 5]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso5_buffer.webp)

## 6 · Radios censales con al menos 90% en el buffer

**Como.** Entran los radios 2022 con al menos **90% de su area** dentro del buffer (el area se mide en una grilla de 20 m). Los colores solo describen la relacion con la union: gris, radios en la union (al menos 10% de su area o algun pixel urbano adentro); azul, sus vecinos de primer grado; verde, el resto. Un vecino azul que no toca el buffer (ninguna parte adentro) no entra (contorno azul). **Resultado:** 16,374 radios, 15,139,263 personas, 8,408.1 km2: 16,274 grises, 48 azules y 24 verdes. Quedan afuera 4 vecinos (2,454 personas).

**Azules que tocan el buffer (`--vecinos-buffer 0`).** Un vecino de primer grado de la union entra si tiene mas del 0% de su area en el buffer (linea roja punteada): 26 radios, 2,208 personas, 1,340.1 km2 ademas de los que ya estaban 90% adentro (azul fuerte).

**Grises fuera del buffer (`--union-entra`).** Todo radio de la union (gris) entra, aunque no este 90% en el buffer: 2 radios, 442 personas.

![Paso 6]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso6_radios_buffer.webp)

## 7 · Anillos urbanos iterativos y sus vecinos

**Como.** Lo que el buffer no alcanza pero sigue siendo ciudad. Ronda 1: en los 10 km siguientes al buffer (union + 15 km), entran los radios con al menos 10% de su area en esa zona y mas de **100 hab/km2**, y sus vecinos de primer grado tambien de mas de 100 hab/km2. Rondas siguientes: alrededor de cada radio urbano recien agregado se abre otro anillo de 5 km, con la misma regla, hasta que no aparece ninguno nuevo; siempre con los cortes del paso 4 (lineas naranjas punteadas: la zona de cada ronda). Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad, una sola vez (violeta). **Resultado:** 4 rondas, 294 radios urbanos (269,417 personas; por ronda: 1: 169; 2: 9; 3: 114; 4: 2) y 48 vecinos (5,916 personas). El limite pasa a 16,716 radios, 15,414,596 personas, 9,848.6 km2. En gris claro, los radios de mas de 100 hab/km2 de la ventana que no entran: estan fuera del alcance de los anillos o en otro aglomerado.

![Paso 7]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso7_anillos.webp)

## 8 · Relleno de huecos

**Como.** Puede quedar un radio rodeado por el resultado sin cumplir ninguna regla (un radio rural grande entre dos barrios, o uno que el 90% del buffer dejo afuera). Se cierran los pedazos 50 m (se agrandan y despues se achican) para que el hueco entre dos pedazos que se tocan en una esquina tambien cuente, se toman solo los anillos exteriores (sin agujeros) y entran los radios con al menos 90% de su area en ese poligono lleno. Las islas (pedazos separados) quedan como estan. **Resultado:** 4 radios (320 personas) en 4 hueco(s).

![Paso 8]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso8_huecos.webp)

## 9 · Limite final

**Resultado.** La disolucion de todos los radios que entraron: **16,720 radios, 15,414,916 personas, 9,860.3 km2** (capa `final` de `gran_buenos_aires/limite.gpkg` y capa `gran_buenos_aires` de `limites_finales.gpkg`). Por conjunto: anillo 291, anillo_vecino 3, buffer 24, hueco 4, union 16,276, vecino 74, vecino_anillo 48. Los nombres son las sedes de gobierno local (BAHRA) que caen dentro (36; 10 sin rotulo porque su nombre llega roto en el archivo de origen).

![Paso 9]({{ site.baseurl }}/assets/extension/metodo_limite/gran_buenos_aires/paso9_final.webp)

**Nota sobre el area.** El final (9,860.3 km2) es mas grande que el buffer (7,836.7 km2): 2,080.8 km2 del final quedan fuera del buffer, porque los radios entran enteros y los de los anillos y sus vecinos estan, por definicion, mas alla. Los 48 vecinos de los anillos (violeta) suman solo 5,916 personas pero 1,330.2 km2: son radios rurales grandes.

