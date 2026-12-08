---
title: "Gran Catamarca"
parent: "Agglomerations"
permalink: /reglas/catamarca/
---


# Gran Catamarca

Everything inside the final boundary (white dashed line). Method and rule values: [Method]({{ site.baseurl }}/reglas/metodo/).

<style>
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
</style>

<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

## 1 · Built-up: GISD30 and the corrected layer

Drag the white handle: to its left, GISD30 as it comes (red); to its right, the layer corrected by the rules (blue).

<div class="rg-bar"><span><b>Year</b> <span class="rg-btns" id="rg-anios"></span></span><span><b>Transparency</b> <input type="range" id="rg-op1" min="0" max="100" value="15" style="vertical-align:middle"></span></div>
<div class="rg-swipe"><div id="rg-m1"></div><div class="rg-linea" id="rg-linea"></div><input type="range" id="rg-sw" min="0" max="1" step="0.001" value="0.5" aria-label="Swipe between GISD30 and the corrected layer"><span class="rg-et izq" id="rg-et-izq"></span><span class="rg-et der" id="rg-et-der"></span></div>

### How much built-up

<div id="rg-g1"></div>

| km² | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| GISD30 | 21.8 | 29.1 | 42.6 | 61.3 |
| corrected | 26.0 | 34.3 | 47.5 | 64.7 |
| difference | +4.2 | +5.2 | +4.9 | +3.4 |
| urban extent of the corrected layer | 30.1 | 39.4 | 57.1 | 78.2 |

### What the rules removed and added

By cause and year: what GISD30 marks as built that the rules took out (below the line), and what they added (above).

<div id="rg-g2"></div>

### From GISD30 to the corrected layer

The year chosen on the map. Hover a band for its numbers.

<div id="rg-sankey"></div>

### Rule by rule

Built-up in km² after each rule, with what that rule added and removed (from the rules engine, with its own km² per pixel, so the last decimal can differ from the tables above).

| layer | 1990 | 2000 | 2010 | 2020 |
|---|---:|---:|---:|---:|
| start (GISD30) | 21.7 | 29.1 | 42.5 | 61.2 |
| after rule 0 | 22.5 <small>(+1.5 / −0.7)</small> | 29.4 <small>(+1.5 / −1.2)</small> | 41.4 <small>(+1.5 / −2.5)</small> | 59.7 <small>(+3.0 / −4.5)</small> |
| after rule 1 | 22.4 <small>(+0.0 / −0.0)</small> | 29.3 <small>(+0.0 / −0.0)</small> | 41.4 <small>(+0.0 / −0.0)</small> | 59.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 26.2 <small>(+3.7 / −0.0)</small> | 34.5 <small>(+5.2 / −0.0)</small> | 47.9 <small>(+6.4 / −0.0)</small> | 65.5 <small>(+5.8 / −0.0)</small> |
| after rule 3 | 25.9 <small>(+0.0 / −0.2)</small> | 34.2 <small>(+0.0 / −0.3)</small> | 47.3 <small>(+0.0 / −0.5)</small> | 64.6 <small>(+0.0 / −0.9)</small> |

## 2 · Growth: what is new, and where

New built-up of each period in the corrected layer, by type: **infill** inside the urban extent of the first year, **extension** in patches that touch it, **leapfrog** in patches that do not.

<div class="rg-bar"><span><b>Period</b> <span class="rg-btns" id="rg-periodos"></span></span><span><b>Transparency</b> <input type="range" id="rg-op2" min="0" max="100" value="10" style="vertical-align:middle"></span></div>
<div id="rg-m2"></div>
<div class="rg-ley" id="rg-ley2"></div>

### How much is new, by type

<div id="rg-g3"></div>

### Pace

<div id="rg-g4"></div>

| period | infill | extension | leapfrog | new, total | km² a year | removed by a rule |
|---|---:|---:|---:|---:|---:|---:|
| 1990–2000 | 4.1 (47 %) | 3.1 (36 %) | 1.5 (17 %) | 8.7 | 0.9 | 0.4 |
| 2000–2010 | 5.4 (39 %) | 3.8 (27 %) | 4.7 (34 %) | 14.0 | 1.4 | 0.9 |
| 2010–2020 | 7.3 (41 %) | 5.7 (32 %) | 4.9 (27 %) | 18.0 | 1.8 | 0.8 |
| 1990–2020 | 6.9 (18 %) | 20.4 (53 %) | 11.5 (30 %) | 38.8 | 1.3 | 0.2 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/catamarca/","bounds":[[-28.73749,-66.108047],[-28.049086,-65.50878]],"anios":[1990,2000,2010,2020],"gisd":{"1990":21.75481,"2000":29.127635,"2010":42.616428,"2020":61.32961},"corr":{"1990":26.002807,"2000":34.307729,"2010":47.471726,"2020":64.724615},"flujos":{"1990":{"bb":18.930806,"road":1.866743,"rem":{"oc":0.021651,"on":0.557593,"ow":0.143458,"re":0.002708,"rx":0.231851},"add":{"fa":1.482132,"rf":3.723126},"gisd":21.75481,"corr":26.002807},"2000":{"bb":25.205482,"road":2.416326,"rem":{"oc":0.020748,"on":0.939242,"ow":0.212949,"re":0.011733,"rx":0.321154},"add":{"fa":1.472227,"rf":5.213694},"gisd":29.127635,"corr":34.307729},"2010":{"bb":35.965032,"road":3.583573,"rem":{"oc":0.104712,"on":2.032063,"ow":0.417875,"re":0.002708,"rx":0.510463},"add":{"fa":1.466824,"rf":6.456296},"gisd":42.616428,"corr":47.471726},"2020":{"bb":49.999363,"road":5.922337,"rem":{"oc":0.278011,"on":3.54458,"ow":0.641649,"re":0.006319,"rx":0.937351},"add":{"fa":1.465924,"of":1.548299,"rf":5.788693},"gisd":61.32961,"corr":64.724615}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":4.062353,"ext":3.119203,"sal":1.515615,"amb":25.484804,"sac":0.422705},"2000_2010":{"inf":5.428522,"ext":3.804502,"sal":4.733453,"amb":33.331203,"sac":0.850772},"2010_2020":{"inf":7.330139,"ext":5.743534,"sal":4.919239,"amb":46.494374,"sac":0.803306},"1990_2020":{"inf":6.880983,"ext":20.424616,"sal":11.506207,"amb":25.675479,"sac":0.23203}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

