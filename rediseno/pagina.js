import { MOMENTOS, DULCES, ROSCON } from './dulces.js';
import { figura } from './figuras.js';
import { prepareTabs, prepareMenu, setBusy, isBusy, checkForm, clearErrors } from './sistema/sistema.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const quieto = matchMedia('(prefers-reduced-motion: reduce)'), fijo = matchMedia('(min-width: 861px) and (min-height: 680px)');
const entre = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), blando = x => x * x * (3 - 2 * x), frena = x => 1 - (1 - x) ** 3;
const wa = t => `https://wa.me/${window.SITE.whatsapp}?text=${encodeURIComponent(t)}`, etiqueta = (p, c = '') => `<p class="ec-price ${c}"><span class="ec-hidden">Precio: </span>${p}&nbsp;€</p>`;

/* ---------- Hojas de dulces ---------- */
const escena = m => (d, k) => `<i class="ancla" id="${d.id}"></i>
<article class="escena ${m.mantel ? 'ec-gingham' : ''}" data-accent="${d.acento}" data-dulce="${d.id}" style="--k:${k}">
  <div class="${m.mantel ? 'ec-card' : 'ec-product__info'} ficha"><h3 class="ec-h1" tabindex="-1">${d.nombre}</h3><p class="ec-lead">${d.frase}</p><p class="ec-body">${d.texto}</p>
    <dl class="ec-facts">${d.datos.map(([a, b]) => `<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>
    <div class="ec-actions"><a class="ec-button" href="#encargo" data-pedir="${d.id}">${d.boton}</a><a class="ec-link" href="${wa(`Hola, Esther. Tengo una duda sobre: ${d.nombre}.`)}" target="_blank" rel="noopener">Preguntar a Esther</a></div></div>
  <figure class="pieza">${figura(d.figura)}<img src="img/${d.id}.webp" width="${d.foto[0]}" height="${d.foto[1]}" alt="${d.alt}" style="width:${d.ancho}%" ${k ? 'loading="lazy"' : ''}>${etiqueta(d.precio, 'ec-price--lg ec-price--hang')}<div class="dibujo d-${d.dibujo.split('-')[0]}" data-dibujo="${d.dibujo}" aria-hidden="true"></div></figure>
</article>`;
$('#oferta').innerHTML = MOMENTOS.map(m => { const L = DULCES.filter(d => d.momento === m.id);
  return `<i class="ancla sube" id="${m.id}"></i><section class="hoja serie serie--${m.id} ${m.mantel ? 'ec-gingham' : ''}" data-accent="${L[0].acento}" style="--n:${L.length}" aria-labelledby="t-${m.id}"><div class="marco ${m.mantel ? 'ec-gingham' : ''}">
  <div class="titular ${m.mantel ? 'ec-gingham' : ''}"><h2 class="ec-h2" id="t-${m.id}">${m.titulo}</h2>${L.length > 1 ? `<fieldset class="ec-tabs ec-tabs--light"><legend class="ec-hidden">Ir a un dulce</legend>${L.map((d, i) => `<label><input type="radio" name="p-${m.id}" value="${i}" ${i ? '' : 'checked'}>${d.corto}</label>`).join('')}</fieldset>` : ''}</div>
  ${L.map(escena(m)).join('')}</div></section>`; }).join('');

const rgb = el => getComputedStyle(el).getPropertyValue('--accent-fondo').trim().match(/[\da-f]{2}/gi).map(h => parseInt(h, 16));
const series = $$('.serie').map(el => { const escenas = $$('.escena', el), tabs = $('.ec-tabs', el); if (tabs) prepareTabs(tabs);
  return { el, escenas, tabs, radios: $$('.ec-tabs input', el), tonos: escenas.map(rgb), n: escenas.length, s: 0, activa: 0 }; });
const suave = () => quieto.matches ? 'auto' : 'smooth';
// Cada serie mide: su pantalla, el recorrido entre dulces y una pantalla más mientras la tapa la hoja siguiente
function lleva(S, k, behavior = suave()) {
  if (!fijo.matches) return S.escenas[k].previousElementSibling.scrollIntoView({ behavior });
  const r = S.el.getBoundingClientRect(); scrollTo({ top: scrollY + r.top + (r.height - 2 * innerHeight) * (S.n > 1 ? k / (S.n - 1) : 0), behavior });
}
// Con hojas apiladas la hoja es sticky: se calcula desde su ancla dónde se ve su final sin que la tape la siguiente
const destapa = el => { const c = getComputedStyle(el); scrollTo({ top: scrollY + el.previousElementSibling.getBoundingClientRect().top + parseFloat(c.marginTop) - parseFloat(c.top), behavior: 'instant' }); };
// Si se deja de bajar a medio cambio, el dulce más cercano termina de entrar
let reposo = false, espera = 0;
function coloca(S, top, alto, vh, dt) {
  const t = entre(-top / (alto - 2 * vh)) * (S.n - 1), i = Math.max(0, Math.min(S.n - 2, Math.floor(t))), x = S.n > 1 ? entre((t - i - .24) / .52) : 0, m = i + (quieto.matches || reposo ? Math.round(x) : x);
  S.s = quieto.matches || Math.abs(m - S.s) < .0008 || Math.abs(m - S.s) > 1.2 ? m : S.s + (m - S.s) * (1 - Math.exp(-dt * 11));
  const b = Math.floor(S.s), f = blando(S.s - b), e = b + f; S.escenas.forEach((el, k) => el.style.setProperty('--d', (e - k).toFixed(4)));
  S.el.style.setProperty('--e', quieto.matches ? 1 : frena(entre((vh * .9 - top) / (vh * 1.05))).toFixed(4));
  const A = S.tonos[b], B = S.tonos[Math.min(S.n - 1, b + 1)]; S.el.style.setProperty('--hoja', `rgb(${A.map((v, q) => Math.round(v + (B[q] - v) * f))})`);
  const k = Math.round(e); if (k !== S.activa) { S.activa = k; S.el.dataset.accent = S.escenas[k].dataset.accent; if (S.radios[k]) { S.radios[k].checked = true; S.tabs.dispatchEvent(new Event('change')); } }
  return m !== S.s;
}
for (const S of series) {
  // Con hojas apiladas, las flechas solo cambian la opción; Intro o Espacio llevan al dulce y el foco va con ellas
  let flecha = false;
  S.tabs?.addEventListener('keydown', e => { flecha = e.key.startsWith('Arrow'); if (fijo.matches || e.target.type !== 'radio' || (e.key !== 'Enter' && e.key !== ' ')) return;
    e.preventDefault(); lleva(S, +e.target.value, 'instant'); $('h3', S.escenas[e.target.value]).focus({ preventScroll: true }); });
  S.tabs?.addEventListener('pointerdown', () => { flecha = false; });
  S.tabs?.addEventListener('change', e => { if (e.target.value && (fijo.matches || !flecha)) lleva(S, +e.target.value); });
  S.escenas.forEach((el, k) => el.addEventListener('focusin', e => { if (fijo.matches) { if (Math.abs(S.s - k) > .3) lleva(S, k, 'auto'); } else if (e.target.matches('.ec-actions :focus-visible')) requestAnimationFrame(() => destapa(el)); }));
}
// Sin escena fija, cada hoja se queda quieta al llegar a su final y la siguiente sube por encima
const mide = new ResizeObserver(v => v.forEach(e => e.target.style.setProperty('--h', e.target.offsetHeight + 'px'))); $$('.escena').forEach(e => mide.observe(e));

/* ---------- Dibujos: se cargan aparte y solo se mueven a la vista ---------- */
const mira = new IntersectionObserver(v => v.forEach(e => e.target.classList.toggle('vivo', e.isIntersecting)), { threshold: .2 });
for (const d of $$('[data-dibujo]')) fetch(`img/dibujos/${d.dataset.dibujo}.svg`).then(r => r.ok ? r.text() : '').then(t => { d.innerHTML = t.replace(/<pattern.*?<\/pattern>/gs, p => p.replace(/#B5202E/gi, 'var(--accent-viva)')); mira.observe(d); });

/* ---------- Scroll ---------- */
const cab = $('#cabecera'), nav = $$('.ec-nav a'), anclas = [...nav.map(a => $(a.hash)), $('#encargo')], sello = $('.sello'); let pedido = 0, antes = 0, y0 = 0, cap = -1;
function cuadro(t) {
  pedido = 0; const dt = Math.min(.05, (t - antes) / 1000), vh = innerHeight, y = scrollY; antes = t; let sigue = false;
  if (fijo.matches) for (const S of series) { const r = S.el.getBoundingClientRect(); if (r.top < vh && r.bottom > 0) sigue = coloca(S, r.top, r.height, vh, dt) || sigue; }
  // El sello rueda con la página y termina recto justo al llegar al final
  sello.style.rotate = quieto.matches ? '' : `${(Math.max(0, document.documentElement.scrollHeight - vh - y) * .12).toFixed(2)}deg`;
  const k = anclas.findLastIndex(a => a.getBoundingClientRect().top < vh * .4); if (k !== cap) { cap = k; nav.forEach((a, i) => i === k ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')); }
  if (Math.abs(y - y0) > 5) { cab.classList.toggle('fuera', y > y0 && y > vh * .25 && !quietas()); y0 = y; }
  // Sin fondo donde nada pasa por debajo (portada y escenas fijas); con fondo en el resto
  const enHero = y < vh * .25, S = !enHero && quietas(true); cab.classList.toggle('ec-header--light', enHero || !!S); cab.classList.toggle('ec-header--quiet', !enHero && !!S); cab.dataset.accent = enHero ? hero.dataset.accent : S ? S.el.dataset.accent : 'nata';
  if (sigue) pide();
}
const hero = $('#hero'), quietas = liso => fijo.matches && series.find(S => { const r = S.el.getBoundingClientRect(); return r.top < 60 && r.bottom > innerHeight + (liso ? 90 : 0) && !(liso && S.el.matches('.ec-gingham')); });
const pide = () => { if (!pedido) pedido = requestAnimationFrame(cuadro); };
addEventListener('scroll', () => { reposo = false; clearTimeout(espera); espera = setTimeout(() => { reposo = true; pide(); }, 180); pide(); }, { passive: true }); addEventListener('resize', pide); fijo.addEventListener('change', pide); pide();
new MutationObserver(pide).observe(hero, { attributeFilter: ['data-accent'] });

prepareMenu($('#menu'), $('.ec-menu-open'));

$('[data-contacto=whatsapp]').href = wa(window.SITE.whatsappText); $('[data-contacto=correo]').href = `mailto:${window.SITE.email}`;

/* ---------- Encargo ---------- */
const f = $('#nota'), sel = f.producto, E = { relleno: 'nata', tamano: 'mediano' };
sel.innerHTML = `<option value="roscon">${ROSCON.nombre}</option>` + MOMENTOS.map(m => `<optgroup label="${m.titulo}">${DULCES.filter(d => d.momento === m.id).map(d => `<option value="${d.id}">${d.nombre}</option>`).join('')}</optgroup>`).join('');
const opcion = (n, v, t, s = '') => `<label class="ec-choice"><input type="radio" name="${n}" value="${v}" ${E[n] === v ? 'checked' : ''}>${t}<small data-de="${v}">${s}</small></label>`;
$('#opciones').innerHTML = `<fieldset class="ec-fieldset"><legend>Relleno</legend><div class="ec-choices">${ROSCON.rellenos.map(([v, t]) => opcion('relleno', v, t)).join('')}</div></fieldset><fieldset class="ec-fieldset"><legend>Tamaño</legend><div class="ec-choices">${ROSCON.tamanos.map(([v, t]) => opcion('tamano', v, t)).join('')}</div></fieldset>`;
$$('#opciones small[data-de]').forEach(s => { if (!ROSCON.peso[s.dataset.de]) s.remove(); });
const todo = [ROSCON, ...DULCES]; $('#foto').innerHTML = [...todo, { ...ROSCON, ...ROSCON.solo }].map(d => `<figure class="pieza" data-accent="${d.acento}" data-id="${d.id}" hidden>${figura(d.figura).replaceAll('f-mantel', 'f-mantel-2')}<img src="img/${d.id}.webp" width="${d.foto[0]}" height="${d.foto[1]}" alt="" loading="lazy" style="width:${d.ancho}%"></figure>`).join('');
let visto = '';
function pinta() {
  const d = todo.find(x => x.id === sel.value), R = d === ROSCON; $('#opciones').hidden = !R; E.relleno = f.relleno.value; E.tamano = f.tamano.value;
  const con = E.relleno !== 'solo', p = R ? ROSCON.precio[E.relleno]?.[E.tamano] : d.precio;
  ROSCON.tamanos.forEach(([v]) => $(`[data-de=${v}]`).textContent = ROSCON.peso[v][+con]);
  E.que = R ? `${ROSCON.nombre} ${ROSCON.rellenos.find(r => r[0] === E.relleno)[2]}, ${E.tamano}` : d.nombre;
  E.dia = f.fecha.value ? new Date(f.fecha.value + 'T12:00').toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long' }) : '';
  $('#resumen').textContent = `${E.que}${E.dia ? `, para el ${E.dia}` : ''}.${p ? '' : ' El precio de este relleno te lo confirma Esther.'}`;
  $$('#foto figure').forEach(g => g.hidden = g.dataset.id !== (R && !con ? ROSCON.solo.id : d.id));
  const c = $('#total'); c.hidden = !p; if (p && visto !== p) { visto = p; c.innerHTML = `<span class="ec-hidden">Precio: </span>${p}&nbsp;€`; c.classList.remove('ec-price--swing'); void c.offsetWidth; c.classList.add('ec-price--swing'); }
  E.texto = `Hola, Esther. Me gustaría encargar: ${E.que}${E.dia ? `, para el ${E.dia}` : ''}.${f.detalle.value.trim() ? ` ${f.detalle.value.trim().replace(/([^.!?])$/, '$1.')}` : ''}${f.nombre.value.trim() ? ` Soy ${f.nombre.value.trim()}.` : ''}`;
  $('#correo').href = `mailto:${window.SITE.email}?subject=${encodeURIComponent('Encargo: ' + E.que)}&body=${encodeURIComponent(E.texto)}`;
}
{ const h = new Date(), iso = new Date(h - h.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); f.fecha.min = iso; }
clearErrors(f); f.addEventListener('input', pinta); f.addEventListener('change', pinta); pinta();
// Encargar lleva al formulario con lo que se estaba viendo ya elegido
document.addEventListener('click', e => { const a = e.target.closest('[data-pedir], a[href="#encargo"]'); if (!a) return; const enHero = hero.getBoundingClientRect().bottom > innerHeight * 1.5;
  const S = fijo.matches && series.find(S => { const r = S.el.getBoundingClientRect(); return r.top < innerHeight / 2 && r.bottom > innerHeight * 1.5; });
  const id = a.dataset.pedir || (enHero ? 'roscon' : S ? S.escenas[S.activa].dataset.dulce : ''); if (!id) return;
  sel.value = id; if (id === 'roscon') f.relleno.value = hero.dataset.relleno || 'nata'; pinta(); });
f.onsubmit = e => { e.preventDefault(); const b = $('button[type=submit]', f); if (isBusy(b)) return;
  f.fecha.dataset.message = f.fecha.validity.rangeUnderflow ? 'Ese día ya ha pasado. Elige otro.' : 'Elige un día para poder prepararlo.'; if (!checkForm(f)) return;
  setBusy(b, true); setTimeout(() => setBusy(b, false), 1200);
  const a = document.createElement('a'); a.href = wa(E.texto); a.target = '_blank'; a.rel = 'noopener'; a.click(); };
