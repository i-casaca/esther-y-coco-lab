const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const quieto = matchMedia('(prefers-reduced-motion: reduce)'), entre = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), blando = x => x * x * (3 - 2 * x);

// Nota de encargo: los nombres salen de los propios botones de la página
const LISTA = ['Roscón de Reyes', ...new Set($$('[data-pedir]').map(a => a.dataset.pedir))], sel = $('#producto'), f = $('#nota');
sel.innerHTML = LISTA.map(n => `<option>${n}</option>`).join('');
// El dulce elegido acompaña a la nota
const IDS = ['roscon', ...$$('[data-pedir]').map(a => $('[data-pieza]', a.closest('article,.marco')).dataset.pieza)];
$('.regalo').insertAdjacentHTML('beforeend', IDS.map((id, i) => `<figure class="pieza" data-pieza="${id}" ${i ? 'hidden' : ''}><img src="img/${id}.webp" alt="" loading="lazy" width="${$(`[data-pieza=${id}] img`)?.width || 1264}" height="${$(`[data-pieza=${id}] img`)?.height || 779}"></figure>`).join(''));

// Tono de fondo por dulce: [borde, centro]
const NEUTRO = ['#FFFFFF', '#FFFFFF'], fresa = ['#F6C3C4', '#FBDEDD'], crema = ['#F9DC9C', '#FDEFCB'], pistacho = ['#CFE0B4', '#E6F0D6'], mora = ['#DCC6DE', '#EFE3F0'];
const TONOS = { neutro: NEUTRO, tartaleta: fresa, corona: crema, hojaldre: pistacho, lima: pistacho, ferrero: crema, huesitos: fresa, bosque: mora };
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), raiz = document.documentElement.style; let tono = NEUTRO.map(hex), toneta = tono;
// La línea de las pestañas se coloca bajo la activa
const linea = (caja, b) => caja.style.cssText = `--x:${b.offsetLeft}px;--w:${b.offsetWidth}px`;


// Escaparate: el scroll pasa de dulce en dulce, con parada en cada uno
const esc = $('.escaparate'), marco = $('.marco', esc), escenas = $$('.escena', esc), botones = $$('.pestanas button', esc), n = escenas.length;
let s = 0, activa = -1;
const meta = () => { const r = esc.getBoundingClientRect(), t = entre(-r.top / (r.height - innerHeight)) * (n - 1), i = Math.min(n - 2, Math.floor(t)), x = entre((t - i - .24) / .52); return i + (quieto.matches ? Math.round(x) : x); };
function coloca() {
  const i = Math.min(n - 2, Math.floor(s)), x = s - i, e = i + blando(x);
  escenas.forEach((el, k) => { const d = e - k, a = Math.min(1, Math.abs(d)); el.style.setProperty('--d', d.toFixed(4)); el.style.setProperty('--a', a.toFixed(4)); el.classList.toggle('lejos', a > .3); });
  const k = Math.round(e); if (k !== activa) { activa = k; linea($('.pestanas', esc), botones[k]); botones.forEach((b, j) => j === k ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current')); }
}
const ve = k => { const r = esc.getBoundingClientRect(); scrollTo({ top: scrollY + r.top + (r.height - innerHeight) * k / (n - 1), behavior: quieto.matches ? 'auto' : 'smooth' }); };
botones.forEach((b, k) => b.onclick = () => ve(k));
escenas.forEach((el, k) => el.addEventListener('focusin', () => { if (Math.abs(s - k) > .4) ve(k); }));

// Dibujos de línea: se cargan aparte y solo se mueven a la vista
for (const d of $$('[data-dibujo]')) fetch(`img/dibujos/${d.dataset.dibujo}.svg`).then(r => r.ok ? r.text() : '').then(t => { d.innerHTML = t; });
const mira = new IntersectionObserver(v => v.forEach(e => e.target.classList.toggle('vivo', e.isIntersecting)), { threshold: .2 });
$$('[data-dibujo]').forEach(d => mira.observe(d));

// Manifiesto
const man = $('.manifiesto'); man.innerHTML = man.textContent.split(/ /).map(w => `<span>${w}</span>`).join(' '); const pal = $$('span', man);

const velas = $('.celebrar .marco'), tartas = $$('.tarta'), radios = $$('.celebrar input'); let actual = 0;
const gran = $('.gran'), cab = $('#cabecera'), hojas = $$('.hoja');
const par = $$('[data-par]'), menu = $$('#cabecera nav a'), anclas = menu.map(a => $(a.hash)); let y0 = 0, pedido = 0, antes = 0, cap = -1;
function cuadro(t) {
  pedido = 0; const dt = Math.min(.05, (t - antes) / 1000); antes = t; const vh = innerHeight, y = scrollY;
  const m = meta(); s = quieto.matches || Math.abs(m - s) < .0008 || Math.abs(m - s) > 1.2 ? m : s + (m - s) * (1 - Math.exp(-dt * 11)); coloca();
  const g = gran.getBoundingClientRect(); if (g.top < vh && g.bottom > 0) gran.style.setProperty('--e', quieto.matches ? 1 : (1 - (1 - entre((vh * .75 - g.top) / (vh * 1.35))) ** 3).toFixed(4));
  const c = man.getBoundingClientRect(), q = quieto.matches ? 1 : entre((vh * .82 - c.top) / (c.height + vh * .22)); pal.forEach((w, i) => w.classList.toggle('si', q * pal.length > i));
  // Parallax: titulares y piezas se mueven a distinta velocidad que la página
  if (!quieto.matches) for (const el of par) { const b = el.parentElement.getBoundingClientRect(); if (b.top < vh && b.bottom > 0) el.style.setProperty('--p', (entre((b.top + Math.min(b.height, vh) / 2 - vh / 2) / vh, -1, 1) * el.dataset.par).toFixed(1)); }
  // El fondo toma el tono del dulce que ocupa el centro de la pantalla
  const centro = hojas.find(x => { const b = x.getBoundingClientRect(); return b.top <= vh * .5 && b.bottom > vh * .5; });
  const id = centro === esc ? $('.pieza', escenas[Math.round(s)]).dataset.pieza : centro?.matches('.celebrar') ? $('.pieza', tartas[actual]).dataset.pieza : 'neutro';
  toneta = TONOS[id].map(hex); let cambia = false; const kt = quieto.matches ? 1 : 1 - Math.exp(-dt * 5);
  tono = tono.map((c, i) => c.map((v, q) => { const d = toneta[i][q] - v; if (Math.abs(d) > .6) { cambia = true; return v + d * kt; } return toneta[i][q]; }));
  ['--tono', '--claro'].forEach((v, i) => raiz.setProperty(v, `rgb(${tono[i].map(Math.round)})`));
  // La cabecera se aclara sobre el rojo y se aparta al bajar, salvo en las escenas fijas
  const baja = hojas.findLast(x => x.getBoundingClientRect().top < 36), fija = baja === esc || baja === gran && g.bottom > vh || baja?.matches('.celebrar');
  cab.classList.toggle('sobre-rojo', baja === gran || !!baja?.matches('.encargo,footer'));
  $('.sello').style.setProperty('--giro', (y * .12).toFixed(1));
  const nuevo = anclas.findLastIndex(a => a.getBoundingClientRect().top < vh * .4); if (nuevo !== cap) { cap = nuevo; menu.forEach((a, i) => i === cap ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')); }
  if (Math.abs(y - y0) > 5) { cab.classList.toggle('fuera', y > y0 && y > vh * .4 && !fija); y0 = y; }
  if (s !== m || cambia) pide();
}
const pide = () => { if (!pedido) pedido = requestAnimationFrame(cuadro); };
addEventListener('scroll', pide, { passive: true }); addEventListener('resize', pide); pide();

// Tartas de celebración: cambian a la vez el dulce, el nombre y la frase
function pon_tarta(i, dir = i > actual ? 1 : -1) { i = (i + tartas.length) % tartas.length; if (i === actual) return; actual = i; radios[i].checked = true; linea($('.celebrar .pestanas'), radios[i].parentElement); pide();
  tartas.forEach((t, k) => { t.hidden = k !== i; }); velas.style.setProperty('--dir', dir); }
$('.celebrar .pestanas').onchange = e => pon_tarta(+e.target.value);
{ let x0 = null; velas.style.touchAction = 'pan-y'; velas.ondragstart = e => e.preventDefault(); velas.onpointerdown = e => { x0 = e.target.closest('a,label') ? null : e.clientX; }; velas.onpointerup = e => { const d = e.clientX - x0; if (x0 !== null && Math.abs(d) > 45) pon_tarta(actual + (d < 0 ? 1 : -1), d < 0 ? 1 : -1); x0 = null; }; velas.onpointercancel = () => x0 = null; }

const lineas = () => { linea($('.pestanas', esc), botones[Math.max(0, activa)]); linea($('.celebrar .pestanas'), radios[actual].parentElement); };
addEventListener('resize', lineas); document.fonts.ready.then(lineas); lineas();

// Menú en móvil
const menuM = $('#menu'); $('.abre-menu').onclick = () => menuM.showModal(); $('.cierra-menu').onclick = () => menuM.close(); menuM.onclick = e => { if (e.target.closest('a')) menuM.close(); };

const regalo = () => { pide(); const i = LISTA.indexOf(sel.value); $$('.regalo .pieza').forEach((g, k) => g.hidden = k !== i); };
document.addEventListener('click', e => { const a = e.target.closest('[data-pedir],#hero a'); if (a) { sel.value = a.dataset.pedir || LISTA[0]; regalo(); pon(); } });
sel.addEventListener('change', regalo);
const texto = () => { const d = f.fecha.value && new Date(f.fecha.value + 'T12:00').toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long' });
  return `Hola, Esther. Me gustaría encargar: ${sel.value}${d ? `, para el ${d}` : ''}. Seremos ${f.personas.value || '…'}${f.nombre.value ? ` y me llamo ${f.nombre.value.trim()}` : ''}.`; };
const pon = () => $('#correo').href = `mailto:${window.SITE.email}?subject=${encodeURIComponent('Encargo: ' + sel.value)}&body=${encodeURIComponent(texto())}`;
f.noValidate = true; f.addEventListener('input', e => { e.target.removeAttribute('aria-invalid'); $('#error').textContent = ''; pon(); }); pon();
f.onsubmit = e => { e.preventDefault(); const mal = [[f.fecha, 'la fecha'], [f.personas, 'cuántos seréis'], [f.nombre, 'tu nombre']].filter(([c]) => !c.checkValidity() || !c.value.trim());
  mal.forEach(([c]) => c.setAttribute('aria-invalid', 'true')); if (mal.length) { $('#error').textContent = 'Falta ' + mal.map(m => m[1]).join(' y ').replace(/ y (?=.* y )/g, ', ') + '.'; mal[0][0].focus(); return; }
  const a = document.createElement('a'); a.href = `https://wa.me/${window.SITE.whatsapp}?text=${encodeURIComponent(texto())}`; a.target = '_blank'; a.rel = 'noopener'; a.click(); };
