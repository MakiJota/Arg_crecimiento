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
| corrected | 172.3 | 204.8 | 248.8 | 336.7 |
| difference | +46.0 | +46.7 | +38.7 | +35.9 |
| urban extent of the corrected layer | 172.5 | 206.7 | 266.1 | 392.6 |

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
| after rule 0 | 125.3 <small>(+2.0 / −2.5)</small> | 155.0 <small>(+1.7 / −4.3)</small> | 203.2 <small>(+0.6 / −7.0)</small> | 294.1 <small>(+10.7 / −16.5)</small> |
| after rule 1 | 125.3 <small>(+0.0 / −0.0)</small> | 154.9 <small>(+0.0 / −0.0)</small> | 203.2 <small>(+0.0 / −0.0)</small> | 294.1 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 155.7 <small>(+30.4 / −0.0)</small> | 186.3 <small>(+31.4 / −0.0)</small> | 236.2 <small>(+33.1 / −0.0)</small> | 331.4 <small>(+37.3 / −0.0)</small> |
| after rule 3 | 171.7 <small>(+0.0 / −0.9)</small> | 204.1 <small>(+0.0 / −1.2)</small> | 248.1 <small>(+0.0 / −3.5)</small> | 335.8 <small>(+0.0 / −8.3)</small> |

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
| 1990–2000 | 12.0 (37 %) | 5.9 (18 %) | 14.5 (45 %) | 32.4 | 3.2 | 0.0 |
| 2000–2010 | 15.0 (34 %) | 6.4 (15 %) | 22.5 (51 %) | 44.0 | 4.4 | 0.0 |
| 2010–2020 | 29.2 (33 %) | 24.1 (27 %) | 34.4 (39 %) | 87.6 | 8.8 | 0.0 |
| 1990–2020 | 28.6 (17 %) | 64.6 (39 %) | 70.7 (43 %) | 164.0 | 5.5 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/mendoza/","bounds":[[-33.334946,-69.370521],[-32.239675,-68.193253]],"anios":[1990,2000,2010,2020],"gisd":{"1990":126.291187,"2000":158.032387,"2010":210.158399,"2020":300.771592},"corr":{"1990":172.304196,"2000":204.754546,"2010":248.826659,"2020":336.71451},"flujos":{"1990":{"bb":114.316077,"road":8.597948,"rem":{"oc":0.237248,"on":2.234762,"ow":0.005395,"re":0.014391,"rx":0.885366},"add":{"cd":16.812773,"nc":2.027118,"rf":30.550281},"gisd":126.291187,"corr":172.304196},"2000":{"bb":141.873499,"road":11.016946,"rem":{"oc":0.511261,"on":3.634041,"ow":0.008994,"re":0.00719,"rx":0.980456},"add":{"cd":16.923451,"ma":1.670819,"nc":1.745891,"rf":31.52394},"gisd":158.032387,"corr":204.754546},"2010":{"bb":185.964476,"road":15.014487,"rem":{"oc":0.842703,"on":5.907214,"ow":0.013491,"re":0.021622,"rx":2.394405},"add":{"cd":11.138791,"ma":2.915542,"nc":0.619284,"rf":33.174079},"gisd":210.158399,"corr":248.826659},"2020":{"bb":257.088753,"road":21.971393,"rem":{"oc":3.585895,"on":12.414544,"ow":0.033294,"re":0.016205,"rx":5.661508},"add":{"cd":6.363371,"ma":3.161557,"nc":0.212816,"of":10.500222,"rf":37.416397},"gisd":300.771592,"corr":336.71451}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":11.964169,"ext":5.910652,"sal":14.486435,"amb":171.830667,"sac":0},"2000_2010":{"inf":15.047022,"ext":6.384622,"sal":22.519512,"amb":204.191923,"sac":0},"2010_2020":{"inf":29.151222,"ext":24.093377,"sal":34.402142,"amb":248.143079,"sac":0},"1990_2020":{"inf":28.647441,"ext":64.629901,"sal":70.68181,"amb":171.830667,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

