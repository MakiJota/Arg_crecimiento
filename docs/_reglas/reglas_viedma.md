---
title: "Viedma - Carmen de Patagones"
parent: "Agglomerations"
permalink: /reglas/viedma/
---


# Viedma - Carmen de Patagones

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
| GISD30 | 10.0 | 14.7 | 16.8 | 21.8 |
| corrected | 12.1 | 17.2 | 18.8 | 23.4 |
| difference | +2.2 | +2.4 | +2.0 | +1.6 |
| urban extent of the corrected layer | 15.4 | 21.2 | 22.6 | 28.2 |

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
| start (GISD30) | 10.0 | 14.8 | 16.9 | 21.9 |
| after rule 0 | 9.9 <small>(+0.0 / −0.1)</small> | 15.7 <small>(+1.3 / −0.5)</small> | 17.5 <small>(+1.3 / −0.7)</small> | 22.9 <small>(+2.2 / −1.2)</small> |
| after rule 1 | 9.9 <small>(+0.0 / −0.0)</small> | 15.7 <small>(+0.0 / −0.0)</small> | 17.5 <small>(+0.0 / −0.0)</small> | 22.9 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 12.2 <small>(+2.3 / −0.0)</small> | 17.3 <small>(+1.7 / −0.0)</small> | 19.0 <small>(+1.5 / −0.0)</small> | 23.8 <small>(+1.0 / −0.0)</small> |
| after rule 3 | 12.2 <small>(+0.0 / −0.0)</small> | 17.2 <small>(+0.0 / −0.1)</small> | 18.9 <small>(+0.0 / −0.1)</small> | 23.4 <small>(+0.0 / −0.4)</small> |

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
| 1990–2000 | 2.0 (40 %) | 2.5 (48 %) | 0.6 (12 %) | 5.1 | 0.5 | 0.1 |
| 2000–2010 | 1.3 (72 %) | 0.2 (9 %) | 0.3 (19 %) | 1.9 | 0.2 | 0.2 |
| 2010–2020 | 2.2 (47 %) | 1.6 (34 %) | 0.9 (19 %) | 4.8 | 0.5 | 0.2 |
| 1990–2020 | 3.2 (28 %) | 6.5 (58 %) | 1.6 (14 %) | 11.3 | 0.4 | 0.1 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/viedma/","bounds":[[-41.071083,-63.365724],[-40.577385,-62.76642]],"anios":[1990,2000,2010,2020],"gisd":{"1990":9.963531,"2000":14.72714,"2010":16.809489,"2020":21.810609},"corr":{"1990":12.129943,"2000":17.17096,"2010":18.824855,"2020":23.376463},"flujos":{"1990":{"bb":9.349325,"road":0.451008,"rem":{"on":0.107319,"ow":0.002688,"re":0.00722,"rx":0.045971},"add":{"fa":0.001802,"rf":2.327807},"gisd":9.963531,"corr":12.129943},"2000":{"bb":13.126778,"road":1.038375,"rem":{"oc":0.038817,"on":0.415921,"ow":0.00448,"rx":0.102769},"add":{"fa":1.342119,"rf":1.663688},"gisd":14.72714,"corr":17.17096},"2010":{"bb":14.805937,"road":1.166418,"rem":{"oc":0.063187,"on":0.634277,"ow":0.00448,"re":0.002709,"rx":0.13248},"add":{"fa":1.340313,"rf":1.512187},"gisd":16.809489,"corr":18.824855},"2020":{"bb":18.73763,"road":1.492169,"rem":{"oc":0.115514,"on":1.042156,"ow":0.005382,"rx":0.417758},"add":{"fa":1.308706,"of":0.882449,"rf":0.955509},"gisd":21.810609,"corr":23.376463}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":2.0478,"ext":2.456466,"sal":0.638128,"amb":12.011569,"sac":0.10637},"2000_2010":{"inf":1.342161,"ext":0.165905,"sal":0.344221,"amb":16.953935,"sac":0.200028},"2010_2020":{"inf":2.24086,"ext":1.611634,"sal":0.913675,"amb":18.587162,"sac":0.21906},"1990_2020":{"inf":3.177325,"ext":6.497461,"sal":1.615608,"amb":12.062936,"sac":0.055003}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

