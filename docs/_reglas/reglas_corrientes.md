---
title: "Corrientes"
parent: "Agglomerations"
permalink: /reglas/corrientes/
---


# Corrientes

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
| GISD30 | 36.3 | 43.4 | 52.1 | 67.7 |
| corrected | 39.8 | 47.6 | 54.6 | 66.3 |
| difference | +3.5 | +4.2 | +2.5 | −1.4 |
| urban extent of the corrected layer | 46.1 | 54.0 | 60.2 | 76.3 |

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
| start (GISD30) | 36.2 | 43.2 | 51.9 | 67.4 |
| after rule 0 | 36.5 <small>(+1.5 / −1.2)</small> | 43.2 <small>(+1.5 / −1.5)</small> | 50.9 <small>(+1.6 / −2.6)</small> | 64.6 <small>(+2.3 / −5.1)</small> |
| after rule 1 | 36.5 <small>(+0.0 / −0.0)</small> | 43.2 <small>(+0.0 / −0.0)</small> | 50.8 <small>(+0.0 / −0.0)</small> | 64.6 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 39.9 <small>(+3.4 / −0.0)</small> | 47.5 <small>(+4.3 / −0.0)</small> | 54.6 <small>(+3.7 / −0.0)</small> | 66.7 <small>(+2.0 / −0.0)</small> |
| after rule 3 | 39.6 <small>(+0.0 / −0.3)</small> | 47.4 <small>(+0.0 / −0.1)</small> | 54.3 <small>(+0.0 / −0.3)</small> | 66.0 <small>(+0.0 / −0.7)</small> |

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
| 1990–2000 | 4.1 (50 %) | 1.8 (22 %) | 2.3 (28 %) | 8.1 | 0.8 | 0.4 |
| 2000–2010 | 3.4 (47 %) | 1.4 (19 %) | 2.5 (34 %) | 7.3 | 0.7 | 0.3 |
| 2010–2020 | 3.8 (32 %) | 2.1 (17 %) | 6.1 (51 %) | 12.0 | 1.2 | 0.3 |
| 1990–2020 | 7.3 (27 %) | 8.9 (34 %) | 10.3 (39 %) | 26.5 | 0.9 | 0.1 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/corrientes/","bounds":[[-27.701753,-58.911426],[-27.338752,-58.526777]],"anios":[1990,2000,2010,2020],"gisd":{"1990":36.307192,"2000":43.402719,"2010":52.092156,"2020":67.706891},"corr":{"1990":39.792754,"2000":47.591347,"2010":54.553854,"2020":66.265129},"flujos":{"1990":{"bb":31.861804,"road":2.996983,"rem":{"oc":0.003616,"on":1.150741,"ow":0.028923,"re":0.000904,"rx":0.26422},"add":{"fa":1.494557,"rf":3.43941},"gisd":36.307192,"corr":39.792754},"2000":{"bb":38.080737,"road":3.68002,"rem":{"oc":0.007232,"on":1.48729,"ow":0.051511,"re":0.000905,"rx":0.095024},"add":{"fa":1.491841,"rf":4.338749},"gisd":43.402719,"corr":47.591347},"2010":{"bb":44.414293,"road":4.803293,"rem":{"oc":0.007232,"on":2.398899,"ow":0.200676,"re":0.002716,"rx":0.265048},"add":{"fa":1.57308,"rf":3.763187},"gisd":52.092156,"corr":54.553854},"2020":{"bb":55.142035,"road":6.774588,"rem":{"oc":0.075923,"on":4.238887,"ow":0.79896,"re":0.008145,"rx":0.668353},"add":{"fa":1.682323,"of":0.610447,"rf":2.055736},"gisd":67.706891,"corr":66.265129}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":4.083407,"ext":1.768288,"sal":2.270975,"amb":39.28516,"sac":0.35413},"2000_2010":{"inf":3.415597,"ext":1.413387,"sal":2.45275,"amb":47.061777,"sac":0.346054},"2010_2020":{"inf":3.845676,"ext":2.057173,"sal":6.077772,"amb":54.029051,"sac":0.31446},"1990_2020":{"inf":7.268779,"ext":8.891327,"sal":10.318414,"amb":39.531152,"sac":0.108138}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

