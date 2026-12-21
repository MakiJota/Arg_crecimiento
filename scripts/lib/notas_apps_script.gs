// Notes from the GISD30 viewer (final_h_v7.html / final_h_v4.html) into this Google Sheet.
//
// Setup, once (Jonathan):
//   1. In the workbook: Extensions > Apps Script. Delete what is there and paste this whole file. Save.
//   2. Deploy > New deployment > type "Web app". Execute as: Me. Who has access: Anyone. Deploy, and authorise.
//   3. Copy the Web app URL (ends in /exec) and put it in Rpipe/docs/visor/notas_config.json as {"url": "<that URL>"},
//      then push. The viewer reads it at load; no rebuild needed.
// Rows land in the tab "Commentarios" (made if missing; header written if empty). The sheet only grows:
//   type "nota"       a case: agglomeration and year being viewed when it was written, author, text, map spot
//   type "respuesta"  a reply; reply_to = id of the case
//   type "resuelto" / "reabierto"  marks the case done / open again; the latest one counts
// Deleting a case row deletes the case (its replies no longer show).
// If you change this code later: Deploy > Manage deployments > edit > Version: New version (the URL stays the same).

const HOJA = "Commentarios";
const CAB = ["when", "id", "type", "reply_to", "agglomeration", "year", "author", "note", "lat", "lon", "zoom", "point marked", "viewer"];
const TIPOS = ["nota", "respuesta", "resuelto", "reabierto"];

function hoja_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let h = ss.getSheetByName(HOJA);
  if (!h) h = ss.insertSheet(HOJA);
  if (h.getLastRow() === 0) { h.appendRow(CAB); h.setFrozenRows(1); }   // tab new or empty: header first
  return h;
}

function salida_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

// a cell that starts with = + - @ would be read as a formula: keep it as text
function texto_(v, n) {
  const s = String(v == null ? "" : v).slice(0, n);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function doGet(e) {
  const v = hoja_().getDataRange().getValues(); v.shift();
  const notas = v.filter(r => r[1]).map(r => ({
    cuando: r[0], id: r[1], tipo: r[2], ref: r[3], aglomerado: r[4], anio: r[5], autor: r[6], nota: r[7],
    lat: r[8], lon: r[9], zoom: r[10], punto: r[11] }));
  return salida_({ ok: true, notas: notas });
}

function doPost(e) {
  const d = JSON.parse(e.postData.contents);
  const tipo = TIPOS.indexOf(d.tipo) >= 0 ? d.tipo : "nota";
  if ((tipo === "nota" || tipo === "respuesta") && !String(d.nota || "").trim()) return salida_({ ok: false, error: "empty note" });
  if (tipo !== "nota" && !d.ref) return salida_({ ok: false, error: "missing reply_to" });
  const lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    hoja_().appendRow([new Date(), texto_(d.id, 60), tipo, texto_(d.ref, 60), texto_(d.aglomerado, 60), Number(d.anio) || "",
                       texto_(d.autor, 60), texto_(d.nota, 5000), Number(d.lat) || "", Number(d.lon) || "", Number(d.zoom) || "",
                       d.punto === "si" ? "si" : "no", texto_(d.visor, 40)]);
  } finally { lock.releaseLock(); }
  return salida_({ ok: true });
}
