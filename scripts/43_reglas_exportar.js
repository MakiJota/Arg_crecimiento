// Paso 43, lado navegador: corre el motor de reglas de docs/visor/final_rules_cut.html con la configuracion
// guardada desde el visor y devuelve, por ciudad y anio, las capas finales como bytes crudos.
// Lo inyecta 43_reglas_exportar.py en la pagina; no se abre a mano.
//   E0  capa de partida (GISD30 recortado al limite final), bits: 1 construido, 2 ciudad (mancha de Angel)
//   E4  capa despues de la regla 3, bits: 1 construido, 2 ciudad, 4 franja del borde, 8 bloqueado por la regla 0
//   cls la regla que cambio cada pixel (codigos de KN, ver meta.json)
//   PM  el limite final rasterizado (1 adentro), una vez por ciudad
(async () => {
  const post = (ruta, cuerpo) => fetch(ruta, { method: "POST", body: cuerpo });
  const log = t => post("/log", String(t));
  try {
    while (typeof INDICE === "undefined" || !INDICE) await new Promise(r => setTimeout(r, 200));
    // la pagina arranca cargando una ciudad por su cuenta: se espera a que termine
    await new Promise(r => setTimeout(r, 2000));
    for (let k = 0; k < 600 && $("cargando").style.display !== "none"; k++) await new Promise(r => setTimeout(r, 200));
    const cfg = await (await fetch("/_config.json")).json();
    const slug = cfg.ciudad;
    if (!INDICE.ciudades.find(c => c.slug === slug)) throw new Error(`${slug} no esta en ${INDICE_URL}`);
    // la configuracion: los valores guardados reemplazan a los del visor, clave por clave
    for (const [k, v] of Object.entries(cfg.settings)) if (k in st.r || /^on[0-3]$/.test(k)) st.r[k] = v;
    const faltan = Object.keys(st.r).filter(k => !(k in cfg.settings));
    if (faltan.length) await log(`aviso: la configuracion no trae ${faltan.join(", ")}; quedan los valores del visor`);
    st.m = "reg"; st.slug = slug;
    await radios(slug); await ovDatos(slug);
    for (const a of ANIOS) { await clase(slug, a); await rdatos(slug, a); }
    const meta = { slug, settings: Object.assign({}, st.r), anios: {}, KN, bits: { EB, EC, EF, EL } };
    for (const a of ANIOS) {
      st.anio = a;   // con el anio actual el motor guarda las etapas y la clase de cada pixel
      const t0 = performance.now(), S = rcalc(slug, a), X = baseDe(slug, a);
      if (!S || !S.ET) throw new Error(`sin capas para ${slug} ${a}`);
      if (!meta.w) {
        Object.assign(meta, { w: X.w, h: X.h, mpx: X.mpx, limites: X.c.limites, nombre: X.c.nombre || slug });
        await post(`/capa?slug=${slug}&anio=0&tipo=PM`, X.PM);
      }
      await post(`/capa?slug=${slug}&anio=${a}&tipo=E0`, S.ET[0].E);
      await post(`/capa?slug=${slug}&anio=${a}&tipo=E4`, S.ET[4].E);
      await post(`/capa?slug=${slug}&anio=${a}&tipo=cls`, S.cls);
      meta.anios[a] = { f_km2_px: S.f, T: S.T, oAer: S.oAer, oFill: S.oFill, oRoad: S.oRoad, oRem: S.oRem, oRemOut: S.oRemOut,
                        fill: S.fill, drop: S.drop, edge: S.edge, seg: Math.round(performance.now() - t0) / 1000 };
      await log(`${slug} ${a}: construido ${(S.T[0].cb + S.T[0].ob).toFixed(1)} -> ${(S.T[4].cb + S.T[4].ob).toFixed(1)} km2 (${meta.anios[a].seg} s)`);
    }
    await post(`/meta?slug=${slug}`, JSON.stringify(meta));
    await post("/fin", "ok");
  } catch (e) { await post("/error", String(e) + "\n" + (e.stack || "")); }
})();
