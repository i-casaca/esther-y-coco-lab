import { MOMENTOS, MEDIDAS } from './datos.js';
import { NUBE } from './nube.js';
import { prepareTabs } from '../sistema/sistema.js';
const $ = id => document.getElementById(id), hero = $('hero'), caja = $('rellenos'), lienzo = $('lienzo');
const calma = matchMedia('(prefers-reduced-motion: reduce)');
const vistas = { nata: 'entero', pastelera: 'con un trozo cortado', trufa: 'abierto', solo: 'visto desde arriba' };
let roscon = null, actual = 0;

// Selector: un grupo de radios, así las flechas del teclado pasan de un relleno a otro
caja.innerHTML = '<legend class="ec-hidden">Elige el relleno</legend>' + MOMENTOS.map((m, i) => `<label><input type="radio" name="relleno" id="r-${m.id}" value="${i}"${i ? '' : ' checked'}>${m.nombre}</label>`).join(''); prepareTabs(caja);
const etiquetas = [...caja.querySelectorAll('label')];
etiquetas.forEach((l, i) => { l.onpointerenter = e => { if (e.pointerType === 'mouse') roscon?.asoma(i !== actual); }; l.onpointerleave = () => roscon?.asoma(false); });

function pinta() {
  const m = MOMENTOS[actual];
  hero.dataset.accent = m.acento; document.querySelector('.muestra')?.setAttribute('data-accent', m.acento); hero.dataset.relleno = m.id;
  const n = NUBE[m.id]; $('palabra').style.setProperty('--n', n.w);
  $('palabra').innerHTML = n.l.map(([x, d], k) => `<svg viewBox="0 0 1 1" style="--l:${x};--k:${k}"><path d="${d}" filter="url(#nube)"/></svg>`).join('');
  $('nombre').innerHTML = `<i>${m.titulo}</i>`; $('detalle').innerHTML = `<i>${m.texto}</i>`; 
  const [con, ...medidas] = MEDIDAS[m.id] || MEDIDAS.nata; $('con').textContent = MEDIDAS[m.id] ? con : 'Precios con nata';
  $('medidas').innerHTML = medidas.map(([n, g, e]) => `<div><dt>${n}</dt><dd>${g}</dd><dd><span class="ec-price">${e}</span></dd></div>`).join('');
  const p = $('precio'); p.hidden = !m.precio; if (m.precio) { p.firstElementChild.nextSibling.data = m.precio; p.classList.remove('ec-price--swing'); p.offsetWidth; p.classList.add('ec-price--swing'); }
  lienzo.setAttribute('aria-label', `Roscón de Reyes ${vistas[m.id]}, ${m.relleno ? 'relleno de ' + m.titulo.slice(3) : 'sin relleno'}, con almendra laminada, azúcar y fruta escarchada. Con las flechas izquierda y derecha se gira.`);
  if (roscon) roscon.momento(actual); else if ($('fija')) { $('fija').src = `hero/img/${m.id}.webp`; $('fija').alt = lienzo.getAttribute('aria-label').replace(/ Con las.*/, ''); }
}
caja.addEventListener('change', e => { actual = +e.target.value; pinta(); });
lienzo.addEventListener('keydown', e => { const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (d) { e.preventDefault(); roscon?.gira(d * Math.PI / 6); } });
pinta();

// Al bajar, la pieza se ve desde arriba y deja sitio a los tamaños (--p); después la hoja siguiente le pasa por encima (--q)
const tope = v => Math.min(1, Math.max(0, v));
const baja = () => { const alto = lienzo.closest('.escena').clientHeight, resto = Math.max(0, alto - innerHeight), t = (-hero.getBoundingClientRect().top - resto) / alto, p = tope(t); hero.style.setProperty('--p', p); hero.dataset.paso = +(p > 0.5); hero.style.setProperty('--q', tope(t - (hero.offsetHeight - 2 * innerHeight - resto) / alto)); roscon?.scroll(p); };
addEventListener('scroll', baja, { passive: true }); addEventListener('resize', baja);

try {
  const { creaRoscon } = await import('./roscon.js');
  roscon = await creaRoscon(lienzo, { quieto: calma.matches });
  window.roscon = roscon; roscon.momento(actual); baja();
  await new Promise(r => setTimeout(r, calma.matches ? 0 : 450));   // que el aro llegue a verse
  hero.classList.add('lista'); roscon.entra();
  setTimeout(() => hero.classList.remove('cargando'), calma.matches ? 0 : 2000);
  calma.addEventListener('change', () => roscon.quieto(calma.matches));
} catch (e) {
  // Sin WebGL: una imagen fija por relleno, con los mismos textos y las mismas pestañas
  console.warn('Sin 3D:', e); roscon = null; lienzo.hidden = true;
  const f = new Image(); f.id = 'fija'; lienzo.after(f); pinta();
  hero.classList.add('lista'); hero.classList.remove('cargando');
}
