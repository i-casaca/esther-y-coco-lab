import { MOMENTOS } from './datos.js';
import { NUBE } from './nube.js';
const $ = id => document.getElementById(id), hero = $('hero'), caja = $('rellenos'), lienzo = $('lienzo');
const calma = matchMedia('(prefers-reduced-motion: reduce)');
const vistas = { nata: 'entero', pastelera: 'con un trozo cortado', trufa: 'abierto', solo: 'visto desde arriba' };
let roscon = null, actual = 0;

// Pestañas: un grupo de radios, así las flechas del teclado pasan de un relleno a otro
caja.insertAdjacentHTML('beforeend', MOMENTOS.map((m, i) => `<input type="radio" name="relleno" id="r-${m.id}" value="${i}"${i ? '' : ' checked'}><label for="r-${m.id}">${m.nombre}</label>`).join(''));
const etiquetas = [...caja.querySelectorAll('label')];
const mide = () => { const l = etiquetas[actual]; caja.style.setProperty('--x', l.offsetLeft + 'px'); caja.style.setProperty('--w', l.offsetWidth + 'px'); };
etiquetas.forEach((l, i) => { l.onpointerenter = e => { if (e.pointerType === 'mouse') roscon?.asoma(i !== actual); }; l.onpointerleave = () => roscon?.asoma(false); });

function pinta() {
  const m = MOMENTOS[actual];
  hero.style.setProperty('--tono', m.tono); mide();
  const n = NUBE[m.id]; $('palabra').style.setProperty('--n', n.w);
  $('palabra').innerHTML = n.l.map(([x, d], k) => `<svg viewBox="0 0 1 1" style="--l:${x};--k:${k}"><path d="${d}" filter="url(#nube)"/></svg>`).join('');
  $('nombre').innerHTML = `<i>${m.titulo}</i>`; $('detalle').innerHTML = `<i>${m.texto}</i>`; $('precio').innerHTML = m.precio ? `<i>${m.precio}</i>` : ''; $('precio').hidden = !m.precio;
  lienzo.setAttribute('aria-label', `Roscón de Reyes ${vistas[m.id]}, ${m.relleno ? 'relleno de ' + m.titulo.slice(3) : 'sin relleno'}, con almendra laminada, azúcar y fruta escarchada. Con las flechas izquierda y derecha se gira.`);
  if (roscon) roscon.momento(actual); else if ($('fija')) { $('fija').src = `hero/img/${m.id}.webp`; $('fija').alt = lienzo.getAttribute('aria-label').replace(/ Con las.*/, ''); }
}
caja.addEventListener('change', e => { actual = +e.target.value; pinta(); });
lienzo.addEventListener('keydown', e => { const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (d) { e.preventDefault(); roscon?.gira(d * Math.PI / 6); } });
new ResizeObserver(mide).observe(caja); document.fonts?.ready.then(mide); pinta();

// Al bajar, la pieza se ve desde arriba y deja sitio a los tamaños
const baja = () => { const r = hero.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / innerHeight)); hero.style.setProperty('--p', p); roscon?.scroll(p); };
addEventListener('scroll', baja, { passive: true }); addEventListener('resize', baja);

const avance = p => $('carga').style.setProperty('--c', p);
avance(0.06);
try {
  const { creaRoscon } = await import('./roscon.js');
  avance(0.15);
  roscon = await creaRoscon(lienzo, { quieto: calma.matches, avance });
  window.roscon = roscon; roscon.momento(actual); baja();
  await new Promise(r => setTimeout(r, calma.matches ? 0 : 450));   // la línea termina de cerrarse
  hero.classList.add('lista'); roscon.entra();
  setTimeout(() => hero.classList.remove('cargando'), calma.matches ? 0 : 2000);
  calma.addEventListener('change', () => roscon.quieto(calma.matches));
} catch (e) {
  // Sin WebGL: una imagen fija por relleno, con los mismos textos y las mismas pestañas
  console.warn('Sin 3D:', e); roscon = null; lienzo.hidden = true;
  const f = new Image(); f.id = 'fija'; lienzo.after(f); pinta();
  hero.classList.add('lista'); hero.classList.remove('cargando');
}
