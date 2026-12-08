---
title: "Posadas"
parent: "Agglomerations"
permalink: /reglas/posadas/
---


# Posadas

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
| GISD30 | 27.6 | 37.1 | 57.2 | 87.5 |
| corrected | 38.1 | 50.0 | 71.0 | 93.1 |
| difference | +10.5 | +12.9 | +13.8 | +5.6 |
| urban extent of the corrected layer | 47.6 | 60.4 | 87.6 | 113.1 |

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
| start (GISD30) | 27.5 | 36.9 | 57.0 | 87.1 |
| after rule 0 | 28.9 <small>(+2.3 / −0.9)</small> | 38.0 <small>(+2.3 / −1.3)</small> | 57.0 <small>(+2.2 / −2.2)</small> | 85.6 <small>(+5.5 / −7.1)</small> |
| after rule 1 | 28.9 <small>(+0.0 / −0.0)</small> | 38.0 <small>(+0.0 / −0.0)</small> | 57.0 <small>(+0.0 / −0.0)</small> | 85.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 38.0 <small>(+9.1 / −0.0)</small> | 49.8 <small>(+11.9 / −0.0)</small> | 70.9 <small>(+13.8 / −0.0)</small> | 93.1 <small>(+7.5 / −0.0)</small> |
| after rule 3 | 38.0 <small>(+0.0 / −0.0)</small> | 49.8 <small>(+0.0 / −0.0)</small> | 70.7 <small>(+0.0 / −0.1)</small> | 92.7 <small>(+0.0 / −0.4)</small> |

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
| 1990–2000 | 6.0 (48 %) | 4.1 (33 %) | 2.3 (19 %) | 12.5 | 1.2 | 0.7 |
| 2000–2010 | 7.0 (32 %) | 12.3 (57 %) | 2.3 (11 %) | 21.6 | 2.2 | 0.6 |
| 2010–2020 | 9.7 (42 %) | 4.0 (17 %) | 9.4 (41 %) | 23.2 | 2.3 | 1.1 |
| 1990–2020 | 10.6 (19 %) | 34.0 (62 %) | 10.5 (19 %) | 55.0 | 1.8 | 0.3 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/posadas/","bounds":[[-27.76143,-56.084269],[-27.261872,-55.499701]],"anios":[1990,2000,2010,2020],"gisd":{"1990":27.588551,"2000":37.056271,"2010":57.214658,"2020":87.499641},"corr":{"1990":38.138469,"2000":49.967374,"2010":71.028964,"2020":93.132004},"flujos":{"1990":{"bb":23.788793,"road":2.818566,"rem":{"oc":0.079594,"on":0.700645,"ow":0.167476,"re":0.000905,"rx":0.032573},"add":{"fa":2.343985,"rf":9.187126},"gisd":27.588551,"corr":38.138469},"2000":{"bb":32.39521,"road":3.361231,"rem":{"oc":0.09045,"on":0.929621,"ow":0.238114,"re":0.001811,"rx":0.039833},"add":{"fa":2.304133,"rf":11.906799},"gisd":37.056271,"corr":49.967374},"2010":{"bb":50.404816,"road":4.482932,"rem":{"oc":0.146535,"on":1.687886,"ow":0.372082,"re":0.004528,"rx":0.115879},"add":{"fa":2.256136,"rf":13.88508},"gisd":57.214658,"corr":71.028964},"2020":{"bb":71.785052,"road":8.216649,"rem":{"oc":0.500065,"on":5.44739,"ow":1.134142,"re":0.00905,"rx":0.407291},"add":{"fa":2.165578,"of":3.401512,"rf":7.563212},"gisd":87.499641,"corr":93.132004}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":6.040217,"ext":4.091317,"sal":2.337632,"amb":37.304749,"sac":0.686036},"2000_2010":{"inf":6.990646,"ext":12.263477,"sal":2.311105,"amb":49.188848,"sac":0.585066},"2010_2020":{"inf":9.696432,"ext":4.039676,"sal":9.425709,"amb":69.609867,"sac":1.144211},"1990_2020":{"inf":10.553435,"ext":33.953105,"sal":10.538568,"amb":37.726577,"sac":0.264208}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

