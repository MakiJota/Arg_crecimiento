---
title: "Gran Paraná"
parent: "Aglomerados"
permalink: /extension/limite_final_metodo_gran_parana/
---

# Metodo del limite final, paso a paso: Gran Paraná

Corrida `limite_final_v16` (paso 35). Cada paso tiene su mapa, todos con la misma ventana; la linea negra gruesa es el limite que resulta de ese paso. Los numeros salen de los archivos de la corrida (`resumen.csv`, `gran_parana/limite.gpkg`) y del censo 2022 (radios de INDEC, paso 09); ninguno esta escrito a mano. Exploratorio: no son cifras del proyecto.

Comando de la corrida:

```
Rscript Rpipe/scripts/35_limite_final.R --buffer 5000 --capas --parte-buffer 0.9 --buffer-perc 2000 --anillo 10000 --densidad 100 --corte-provincia --mas-cercano --secuencial --cobertura 0.9 --vecinos-anillo --rellenar-huecos --cerrar-huecos --sin-pixeles --union-entra --vecinos-buffer 0 --anillo-iter 5000 --salida limite_final_v16
```

![Evolucion del limite]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/evolucion.webp)

| paso | radios | personas | km2 |
|---|---:|---:|---:|
| 1 · perimetro EPH | - | 301,776 | 143.0 |
| 4 · union | - | 303,424 | 246.9 |
| 5 · buffer (poligono) | - | 305,603 | 581.9 |
| 6 · radios >= 90% en el buffer | 546 | 306,700 | 749.5 |
| 7a · + anillos urbanos | 593 | 332,818 | 768.1 |
| 7b · + vecinos de los anillos | 606 | 334,807 | 973.8 |
| 8 · + huecos = final | 609 | 334,837 | 974.7 |

En los pasos 1, 4 y 5 el limite es un poligono y las personas son las de los radios cuyo punto interior cae adentro; desde el paso 6 el limite es la disolucion de radios censales completos.

## 1 · Perimetro EPH

**Que es.** El perimetro de analisis del aglomerado EPH (aglomerado EPH mas la ciudad continua 2022, paso 07). Es el punto de partida y entra entero al resultado. **Resultado:** 143.0 km2; 301,776 personas en radios con punto interior adentro. De fondo, el suelo urbano de MapBiomas 2024 (clase 24) en el cuadrado de 70 km: 305.8 km2, de los cuales 82.0 km2 caen dentro del perimetro.

![Paso 1]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso1_eph.webp)

## 2 · Ciudad de calles (percolacion de intersecciones)

**Como.** Intersecciones de la red de calles de Overture (nodos de grado 3 o mas). Dos intersecciones quedan en el mismo grupo si estan a menos de *d* metros, y se encadena (percolacion, Arcaute et al. 2015). Se prueba *d* de 20 a 2000 m; la ciudad a cada *d* es el grupo con mas intersecciones dentro del perimetro EPH. **Que d.** El primero que cubre el **90%** del perimetro EPH es 250 m; se usa la menor capa guardada con *d* igual o mayor: **d = 500 m** (cubre el 95.4%). **Suavizado.** La ciudad se agranda 2 km para que la union no tenga dientes. **Resultado:** ciudad 113.8 km2; con el suavizado, 276.2 km2.

![Paso 2]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso2_calles.webp)

## 3 · Sin ciudad de pixeles

Esta corrida no usa la percolacion de pixeles de MapBiomas (`--sin-pixeles`): la union del paso 4 es perimetro EPH U ciudad de calles. MapBiomas queda solo de fondo en los mapas.

## 4 · Union y cortes duros

**Como.** Perimetro EPH U ciudad de calles suavizada (linea roja continua). Despues, tres cortes que valen para todo lo que sigue: (1) solo las provincias del perimetro EPH (las que tienen al menos 1% de sus personas; aca, codigo INDEC 30), con los limites que salen de disolver los radios del censo; (2) cada radio va al aglomerado cuyo perimetro EPH esta mas cerca de su punto interior; (3) los aglomerados se procesan del perimetro mas chico al mas grande y cada uno descuenta lo que ya tomaron los anteriores. **Resultado:** union 283.2 km2 antes de los cortes, 246.9 km2 despues. En Gran Paraná: radios excluidos por provincia 0, por estar mas cerca de otro perimetro 0, tomados antes por otro aglomerado 0.

![Paso 4]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso4_union.webp)

## 5 · Buffer de 5 km

**Como.** La union se agranda 5 km (linea roja punteada) y se le aplican los mismos cortes. Es una zona de busqueda, no el limite: el limite se arma con radios censales en el paso 6. **Resultado:** 760.0 km2 antes de los cortes, 581.9 km2 despues.

![Paso 5]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso5_buffer.webp)

## 6 · Radios censales con al menos 90% en el buffer

**Como.** Entran los radios 2022 con al menos **90% de su area** dentro del buffer (el area se mide en una grilla de 20 m). Los colores solo describen la relacion con la union: gris, radios en la union (al menos 10% de su area o algun pixel urbano adentro); azul, sus vecinos de primer grado; verde, el resto. Un vecino azul que no toca el buffer (ninguna parte adentro) no entra (contorno azul). **Resultado:** 546 radios, 306,700 personas, 749.5 km2: 525 grises, 4 azules y 1 verdes. Quedan afuera 9 vecinos (1,275 personas).

**Azules que tocan el buffer (`--vecinos-buffer 0`).** Un vecino de primer grado de la union entra si tiene mas del 0% de su area en el buffer (linea roja punteada): 11 radios, 1,718 personas, 201.1 km2 ademas de los que ya estaban 90% adentro (azul fuerte).

**Grises fuera del buffer (`--union-entra`).** Todo radio de la union (gris) entra, aunque no este 90% en el buffer: 5 radios, 536 personas.

![Paso 6]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso6_radios_buffer.webp)

## 7 · Anillos urbanos iterativos y sus vecinos

**Como.** Lo que el buffer no alcanza pero sigue siendo ciudad. Ronda 1: en los 10 km siguientes al buffer (union + 15 km), entran los radios con al menos 10% de su area en esa zona y mas de **100 hab/km2**, y sus vecinos de primer grado tambien de mas de 100 hab/km2. Rondas siguientes: alrededor de cada radio urbano recien agregado se abre otro anillo de 5 km, con la misma regla, hasta que no aparece ninguno nuevo; siempre con los cortes del paso 4 (lineas naranjas punteadas: la zona de cada ronda). Al final, los vecinos de primer grado de los radios agregados entran sin mirar su densidad, una sola vez (violeta). **Resultado:** 5 rondas, 47 radios urbanos (26,118 personas; por ronda: 1: 6; 2: 7; 3: 2; 4: 4; 5: 28) y 13 vecinos (1,989 personas). El limite pasa a 606 radios, 334,807 personas, 973.8 km2. En gris claro, los radios de mas de 100 hab/km2 de la ventana que no entran: estan fuera del alcance de los anillos o en otro aglomerado.

![Paso 7]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso7_anillos.webp)

## 8 · Relleno de huecos

**Como.** Puede quedar un radio rodeado por el resultado sin cumplir ninguna regla (un radio rural grande entre dos barrios, o uno que el 90% del buffer dejo afuera). Se cierran los pedazos 50 m (se agrandan y despues se achican) para que el hueco entre dos pedazos que se tocan en una esquina tambien cuente, se toman solo los anillos exteriores (sin agujeros) y entran los radios con al menos 90% de su area en ese poligono lleno. Las islas (pedazos separados) quedan como estan. **Resultado:** 3 radios (30 personas) en 2 hueco(s).

![Paso 8]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso8_huecos.webp)

## 9 · Limite final

**Resultado.** La disolucion de todos los radios que entraron: **609 radios, 334,837 personas, 974.7 km2** (capa `final` de `gran_parana/limite.gpkg` y capa `gran_parana` de `limites_finales.gpkg`). Por conjunto: anillo 46, anillo_vecino 1, buffer 1, hueco 3, union 530, vecino 15, vecino_anillo 13. Los nombres son las sedes de gobierno local (BAHRA) que caen dentro (16; 1 sin rotulo porque su nombre llega roto en el archivo de origen).

![Paso 9]({{ site.baseurl }}/assets/extension/metodo_limite/gran_parana/paso9_final.webp)

**Nota sobre el area.** El final (974.7 km2) es mas grande que el buffer (581.9 km2): 400.8 km2 del final quedan fuera del buffer, porque los radios entran enteros y los de los anillos y sus vecinos estan, por definicion, mas alla. Los 13 vecinos de los anillos (violeta) suman solo 1,989 personas pero 205.6 km2: son radios rurales grandes.

