import { enciende } from './luz.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

// Tartas de celebración: una entrada por tarta
const TARTAS = [
  { id: 'lima', nombre: 'Chocolate y lima', corto: 'Lima', w: 1264, h: 1055, hondo: .1, alt: 'Tarta cubierta de ganache brillante con rodajas de limón y lima y borde de almendra', texto: 'Bizcocho de cacao puro con mermelada de lima hecha en casa, ganache de chocolate negro y almendra.', dato: 12 },
  { id: 'ferrero', nombre: 'La Dorada de Ferrero', corto: 'Ferrero', w: 1264, h: 1071, hondo: .08, alt: 'Tarta dorada rodeada de bombones Ferrero Rocher y Raffaello', texto: 'Bizcocho jugoso con crema de avellana y cacao, acabado dorado y una ronda de bombones.', dato: 10 },
  { id: 'huesitos', nombre: 'Huesitos y fresas', corto: 'Huesitos', w: 1095, h: 1264, hondo: .12, alt: 'Tarta con borde de barritas Huesitos, lazo rojo, fresas y un cartel de feliz cumpleaños', texto: 'Nata montada y chocolate fondant, fresas frescas y una valla de Huesitos atada con lazo.', dato: 14 },
  { id: 'bosque', nombre: 'Bosque rojo y nubes', corto: 'Bosque rojo', w: 940, h: 760, hondo: .12, alt: 'Tarta con frambuesas, fresas, nubes y borde de Huesitos blancos y negros', texto: 'Mucha nata, fresas, frambuesas y nubes, con borde de Huesitos clásicos y blancos.', dato: 15 },
];
const velas = $('.s-velas');
$('.piezas').innerHTML = TARTAS.map((t, i) => `<figure class="pieza" data-pieza="${t.id}" data-hondo="${t.hondo}" data-largo=".5" ${i ? 'hidden' : ''}><img src="img/${t.id}.webp" width="${t.w}" height="${t.h}" alt="${t.alt}" draggable="false"></figure>`).join('');
$('.fichas').innerHTML = TARTAS.map((t, i) => `<div class="ficha" ${i ? 'hidden' : ''}><h3>${t.nombre}</h3><p>${t.texto}</p><div class="lado"><dl class="dato"><div><dt>Raciones</dt><dd>${t.dato}</dd></div></dl><a class="pedir" href="#encargo" data-pedir="${t.nombre}">Encargar</a></div></div>`).join('');
$('.capsula').insertAdjacentHTML('beforeend', '<i></i>' + TARTAS.map((t, i) => `<label><input type="radio" name="tarta" value="${i}" ${i ? '' : 'checked'}><img src="img/${t.id}-mini.webp" width="44" height="44" alt=""><span>${t.corto}</span></label>`).join(''));

for (const s of $$('[data-luz]')) s.style.setProperty('--pared', s.dataset.luz);
let luz = null; try { luz = enciende(); } catch (e) { console.error(e); }

let actual = 0;
// La pieza oscura de la cápsula se desliza hasta la opción activa
const pulgar = () => { const b = $$('.capsula label')[actual]; $('.capsula').style.cssText = `--x:${b.offsetLeft}px;--w:${b.offsetWidth}px`; };
new ResizeObserver(pulgar).observe($('.capsula')); document.fonts?.ready.then(pulgar);
function ve(i, dir = i > actual ? 1 : -1) {
  i = (i + TARTAS.length) % TARTAS.length; if (i === actual) return; actual = i;
  $$('.piezas .pieza').forEach((f, k) => f.hidden = k !== i); $$('.ficha').forEach((f, k) => f.hidden = k !== i); $$('.capsula input')[i].checked = true;
  pulgar(); luz?.muestra(velas, TARTAS[i].id, dir);
}
$('.capsula').onchange = e => ve(+e.target.value);
{ let x0 = null; const z = $('.piezas'); z.onpointerdown = e => { x0 = e.clientX; z.setPointerCapture(e.pointerId); }; z.onpointerup = e => { const d = e.clientX - x0; if (x0 !== null && Math.abs(d) > 45) ve(actual + (d < 0 ? 1 : -1), d < 0 ? 1 : -1); x0 = null; }; z.onpointercancel = () => x0 = null; }

const salas = $$('.sala');
const cab = $('#cabecera'), tinta = () => { const y = scrollY; cab.classList.toggle('lejos', y > innerHeight * .6); if (Math.abs(y - (tinta.y || 0)) > 6) { cab.classList.toggle('fuera', y > (tinta.y || 0) && y > innerHeight * .5); tinta.y = y; }  cab.style.visibility = $('.s-encargo').getBoundingClientRect().top < 60 ? 'hidden' : ''; };
addEventListener('scroll', tinta, { passive: true }); tinta();

// Nota de encargo
const sel = $('#producto'), f = $('#nota'), LISTA = ['Roscón de Reyes', 'Tartaleta de fresa', 'Corona de la Almudena', 'Hojaldre de la huerta', ...TARTAS.map(t => t.nombre), 'La Gran Tarta de Esther'];
sel.innerHTML = LISTA.map(n => `<option>${n}</option>`).join('');
document.addEventListener('click', e => { const a = e.target.closest('[data-pedir]'); if (a) { sel.value = a.dataset.pedir; pon(); } });
const texto = () => { const d = f.fecha.value && new Date(f.fecha.value + 'T12:00').toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long' });
  return `Hola, Esther. Me gustaría encargar: ${sel.value}${d ? `, para el ${d}` : ''}. Seremos ${f.personas.value || '…'}${f.nombre.value ? ` y me llamo ${f.nombre.value.trim()}` : ''}.`; };
const pon = () => $('#correo').href = `mailto:${window.SITE.email}?subject=${encodeURIComponent('Encargo: ' + sel.value)}&body=${encodeURIComponent(texto())}`;
f.noValidate = true; f.addEventListener('input', e => { e.target.removeAttribute('aria-invalid'); $('#error').textContent = ''; pon(); }); pon();
f.onsubmit = e => { e.preventDefault(); const mal = [[f.fecha, 'la fecha'], [f.personas, 'cuántos seréis'], [f.nombre, 'tu nombre']].filter(([c]) => !c.checkValidity() || !c.value.trim());
  mal.forEach(([c]) => c.setAttribute('aria-invalid', 'true')); if (mal.length) { $('#error').textContent = 'Falta ' + mal.map(m => m[1]).join(' y ').replace(/ y (?=.* y )/g, ', ') + '.'; mal[0][0].focus(); return; }
  const a = document.createElement('a'); a.href = `https://wa.me/${window.SITE.whatsapp}?text=${encodeURIComponent(texto())}`; a.target = '_blank'; a.rel = 'noopener'; a.click(); };
