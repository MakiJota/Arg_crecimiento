---
title: "Gran Rosario"
parent: "Agglomerations"
permalink: /reglas/rosario/
---


# Gran Rosario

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
| GISD30 | 152.9 | 176.5 | 232.9 | 300.3 |
| corrected | 173.7 | 197.8 | 238.8 | 301.0 |
| difference | +20.9 | +21.4 | +5.9 | +0.7 |
| urban extent of the corrected layer | 189.6 | 215.3 | 277.0 | 367.2 |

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
| start (GISD30) | 152.5 | 176.1 | 232.4 | 299.6 |
| after rule 0 | 150.2 <small>(+0.5 / −2.8)</small> | 172.4 <small>(+0.5 / −4.2)</small> | 223.9 <small>(+0.4 / −8.9)</small> | 290.1 <small>(+8.5 / −17.9)</small> |
| after rule 1 | 150.2 <small>(+0.0 / −0.0)</small> | 172.4 <small>(+0.0 / −0.0)</small> | 223.9 <small>(+0.0 / −0.0)</small> | 290.1 <small>(+0.0 / −0.0)</small> |
| after rule 2 | 162.4 <small>(+12.2 / −0.0)</small> | 184.0 <small>(+11.6 / −0.0)</small> | 233.3 <small>(+9.4 / −0.0)</small> | 301.0 <small>(+10.9 / −0.0)</small> |
| after rule 3 | 173.4 <small>(+0.0 / −1.4)</small> | 197.4 <small>(+0.0 / −2.0)</small> | 238.3 <small>(+0.0 / −5.3)</small> | 300.3 <small>(+0.0 / −8.6)</small> |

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
| 1990–2000 | 9.0 (37 %) | 6.3 (26 %) | 8.7 (36 %) | 24.0 | 2.4 | 0.0 |
| 2000–2010 | 12.7 (31 %) | 8.9 (22 %) | 19.3 (47 %) | 40.9 | 4.1 | 0.0 |
| 2010–2020 | 23.2 (37 %) | 16.2 (26 %) | 22.6 (36 %) | 62.0 | 6.2 | 0.0 |
| 1990–2020 | 23.1 (18 %) | 53.5 (42 %) | 50.3 (40 %) | 126.9 | 4.2 | 0.0 |

<script>window.RG = {"url":"{{ site.baseurl }}/assets/reglas/rosario/","bounds":[[-33.331302,-61.145892],[-32.40349,-60.370126]],"anios":[1990,2000,2010,2020],"gisd":{"1990":152.857974,"2000":176.465026,"2010":232.916529,"2020":300.255425},"corr":{"1990":173.716986,"2000":197.826188,"2010":238.809508,"2020":300.952607},"flujos":{"1990":{"bb":134.054195,"road":14.658099,"rem":{"oc":0.454933,"on":2.142236,"ow":0.120136,"re":0.001805,"rx":1.42657},"add":{"cd":12.2625,"nc":0.549327,"rf":12.192866},"gisd":152.857974,"corr":173.716986},"2000":{"bb":151.230852,"road":19.450213,"rem":{"oc":0.521705,"on":3.278491,"ow":0.139049,"re":0.005419,"rx":1.839298},"add":{"cd":14.399531,"ma":0.546698,"nc":0.524122,"rf":11.674772},"gisd":176.465026,"corr":197.826188},"2010":{"bb":188.895941,"road":31.541014,"rem":{"oc":1.913878,"on":6.060875,"ow":0.258247,"re":0.009933,"rx":4.23664},"add":{"cd":7.748011,"ma":0.783279,"nc":0.383742,"rf":9.457521},"gisd":232.916529,"corr":238.809508},"2020":{"bb":232.434807,"road":43.665358,"rem":{"oc":5.025089,"on":11.71554,"ow":0.37035,"re":0.012611,"rx":7.03167},"add":{"cd":4.247961,"ma":1.158954,"of":8.501543,"rf":10.943984},"gisd":300.255425,"corr":300.952607}},"periodos":["1990_2000","2000_2010","2010_2020","1990_2020"],"tip":{"1990_2000":{"inf":8.978723,"ext":6.341512,"sal":8.7226,"amb":173.238835,"sac":0},"2000_2010":{"inf":12.680425,"ext":8.863289,"sal":19.326656,"amb":197.281671,"sac":0},"2010_2020":{"inf":23.213912,"ext":16.157693,"sal":22.600209,"amb":238.152041,"sac":0},"1990_2020":{"inf":23.095439,"ext":53.506863,"sal":50.282717,"amb":173.238835,"sac":0}},"tipos":[{"k":"inf","t":"infill","c":"#1b9e77"},{"k":"ext","t":"extension","c":"#d95f02"},{"k":"sal","t":"leapfrog","c":"#7570b3"},{"k":"amb","t":"built in both years","c":"#969696"},{"k":"sac","t":"removed by a rule","c":"#000000"}],"colores":{"gisd":"#d7301f","corr":"#2166ac","bb":"#2166ac","od":"#737373","ow":"#8c510a","oc":"#dfc27d","on":"#e7298a","re":"#b2abd2","rx":"#f08a24","fa":"#6a3d9a","of":"#74c476","rf":"#2a9d8f","nc":"#8c2d04","cd":"#b8860b","ma":"#5e3c99","mo":"#4d4d4d","x":"#bdbdbd"},"nombres":{"bb":"kept as built-up","od":"road (still built-up, rule 0)","ow":"water or protected area (rule 0)","oc":"farmland, no building (rule 0)","on":"no building nearby (rule 0)","re":"edge discount (rule 1)","rx":"trimmed (rule 3)","fa":"airport (rule 0)","nc":"core: densest census tracts","of":"public space, buildings today (rule 0)","rf":"open land filled (rule 2)","cd":"dense census tract (step 53)","ma":"built the decade before, kept (step 51, no demolitions)","mo":"gone in the next decade (step 51)","x":"other"},"orden_rem":["ow","oc","on","re","rx","mo","x"],"orden_add":["nc","fa","of","rf","cd","ma","x"]};</script>
<script src="{{ site.baseurl }}/assets/reglas/reglas.js"></script>

