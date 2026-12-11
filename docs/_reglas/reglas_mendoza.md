---
title: "Gran Mendoza"
parent: "Agglomerations"
permalink: /reglas/mendoza/
---


# Gran Mendoza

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
| GISD30 | 126.3 | 158.0 | 210.2 | 300.8 |
| corrected | 176.5 | 207.6 | 251.1 | 335.3 |
| difference | +50.2 | +49.6 | +40.9 | +34.6 |
| urban extent of the corrected layer | 179.4 | 214.3 | 273.4 | 398.5 |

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
| start (GISD30) | 125.8 | 157.5 | 209.5 | 299.9 |
| after rule 0 | 128.5 <small>(+5.1 / −2.5)</small> | 158.3 <small>(+5.1 / −4.3)</small> | 207.6 <small>(+5.0 / −7.0)</small> | 298.7 <small>(+15.3 / −16.5)</small> |
| after rule 1 | 128.4 <small>(+0.0 / −0.0)</small> | 158.3 <small>(+0.0 / −0.0)</small> | 207.5 <small>(+0.0 / −0.0)</small> | 298.7 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 159.3 <small>(+30.8 / −0.0)</small> | 191.4 <small>(+33.1 / −0.0)</small> | 241.8 <small>(+34.3 / −0.0)</small> | 336.5 <small>(+37.9 / −0.0)</small> |
| after rule 3 | 175.9 <small>(+0.0 / −0.9)</small> | 206.9 <small>(+0.0 / −1.2)</small> | 250.3 <small>(+0.0 / −3.7)</small> | 334.4 <small>(+0.0 / −8.1)</small> |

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
| 1990–2000 | 11.8 (38 %) | 5.6 (18 %) | 13.7 (44 %) | 31.0 | 3.1 | 0.0 |
| 2000–2010 | 15.1 (35 %) | 6.5 (15 %) | 21.7 (50 %) | 43.3 | 4.3 | 0.0 |
| 2010–2020 | 29.4 (35 %) | 21.6 (26 %) | 33.0 (39 %) | 84.1 | 8.4 | 0.0 |
| 1990–2020 | 28.9 (18 %) | 62.1 (39 %) | 67.4 (43 %) | 158.4 | 5.3 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/mendoza/","bounds":[[-33.334946,-69.370521],[-32.239675,-68.193253]],"anios":[1990,2000,2010,2020],"gisd":{"1990":126.291187,"2000":158.032387,"2010":210.158399,"2020":300.771592},"corr":{"1990":176.515785,"2000":207.637206,"2010":251.050836,"2020":335.332622},"flujos":{"1990":{"bb":114.346795,"road":8.597948,"rem":{"oc":0.237248,"on":2.237466,"ow":0.006297,"re":0.014391,"rx":0.851042},"add":{"cd":17.446509,"fa":5.166682,"rf":30.957852},"gisd":126.291187,"corr":176.515785},"2000":{"bb":141.911511,"road":11.016946,"rem":{"oc":0.512163,"on":3.595254,"ow":0.009896,"re":0.008989,"rx":0.977629},"add":{"cd":14.72007,"fa":5.098125,"ma":1.684514,"rf":33.20604},"gisd":158.032387,"corr":207.637206},"2010":{"bb":185.965731,"road":15.014487,"rem":{"oc":0.843605,"on":5.830621,"ow":0.021608,"re":0.019817,"rx":2.46253},"add":{"cd":8.14477,"fa":4.994469,"ma":2.487495,"rf":34.443884},"gisd":210.158399,"corr":251.050836},"2020":{"bb":257.180754,"road":21.971393,"rem":{"oc":3.58679,"on":12.348835,"ow":0.046823,"re":0.017096,"rx":5.619901},"add":{"fa":4.821485,"ma":2.904972,"of":10.491197,"rf":37.96282},"gisd":300.771592,"corr":335.332622}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":11.757585,"ext":5.59943,"sal":13.678972,"amb":176.030625,"sac":0},"2000_2010":{"inf":15.120248,"ext":6.451573,"sal":21.722639,"amb":207.066612,"sac":0},"2010_2020":{"inf":29.441854,"ext":21.584464,"sal":33.024235,"amb":250.361073,"sac":0},"1990_2020":{"inf":28.88397,"ext":62.056324,"sal":67.440707,"amb":176.030625,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","x":"other"},"orden_rem":["ow","oc","on","re","rx","x"],"orden_add":["fa","of","rf","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

