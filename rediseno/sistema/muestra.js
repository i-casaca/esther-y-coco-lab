// Solo para index.html. Copia las reglas de estado a .is-hover, .is-pressed y .is-focus,
// para dejarlas fijas en la muestra sin meterlas en sistema.css.
const ESTADOS = [['.is-hover', /:hover/g], ['.is-pressed', /:active/g], ['.is-focus', /:focus(-visible|-within)?/g]];
const copia = [];
(function recorre(reglas) {
  for (const r of reglas) {
    if (r.media?.mediaText.includes('hover')) recorre(r.cssRules);
    if (!r.selectorText) continue;
    for (const [clase, pseudo] of ESTADOS) {
      if (!pseudo.test(r.selectorText)) continue;
      // En un campo el estado va en el contenedor, no en el input
      const sel = r.selectorText.startsWith('.ec-field') ? r.selectorText.replace('.ec-field', `.ec-field${clase}`).replace(pseudo, '') : r.selectorText.replace(pseudo, clase);
      copia.push(`${sel}{${r.style.cssText}}`);
      pseudo.lastIndex = 0;
    }
  }
})([...document.styleSheets].find((h) => h.href?.includes('sistema.css')).cssRules);
document.head.append(Object.assign(document.createElement('style'), { textContent: copia.join('\n') }));
