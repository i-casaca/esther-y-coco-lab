// Lo que se cambia sin tocar el 3D. Cada momento es un relleno, y la forma de enseñarlo.
//   nombre: en las pestañas y en grande detrás · titulo: junto a «Roscón» · precio: solo si la web actual lo da · acento: color del sistema (data-accent)
//   relleno: 'nata' | 'pastelera' | 'trufa' | null
//   alto: elevación de la cámara en grados · zoom: cercanía · giro: ángulo de reposo (null = gira despacio)
//   abrir: cuánto sube la tapa · porcion: cuánto sale el trozo · x, y: desplazamiento en pantalla (fracción)
export const MOMENTOS = [
  { id: 'nata', nombre: 'Nata', titulo: 'de nata', precio: '35 €', acento: 'nata', texto: 'Brioche abierto y relleno de nata montada, puesta a manga. Encima, almendra laminada, azúcar y fruta escarchada.', relleno: 'nata', alto: 26, zoom: 0.79, giro: null, abrir: 0, porcion: 0, x: 0, y: -0.06 },
  { id: 'pastelera', nombre: 'Crema', titulo: 'de crema pastelera', acento: 'crema', texto: 'Crema pastelera con vainilla, espesa y en cantidad, para que llegue hasta el último trozo.', relleno: 'pastelera', alto: 25, zoom: 0.72, giro: 0.5, abrir: 0, porcion: 0.72, x: 0, y: -0.04 },
  { id: 'trufa', nombre: 'Trufa', titulo: 'de trufa', acento: 'cacao', texto: 'Nata y chocolate montados juntos hasta que queda una trufa suave, en vueltas gruesas de manga.', relleno: 'trufa', alto: 17, zoom: 0.77, giro: null, abrir: 0.5, porcion: 0, x: 0, y: -0.06 },
  { id: 'solo', nombre: 'Solo', titulo: 'sin relleno', precio: '25 €', acento: 'lima', texto: 'Sin nada dentro: solo la masa de brioche, con su almendra, su azúcar y su fruta escarchada.', relleno: null, alto: 34, zoom: 0.77, giro: null, abrir: 0, porcion: 0, x: 0, y: -0.06 },
];
// Color de cada crema y su sombra en los surcos
export const CREMAS = {
  nata: { forma: 'manga', color: '#fff6e6', surco: '#dcae82' },
  pastelera: { forma: 'lisa', color: '#ffcf74', surco: '#d9861f' },
  trufa: { forma: 'manga', color: '#5b2e1a', surco: '#2a1008' },
};
export const ESCENA = { cuadro: '#b5202e', hilo: '#7a111d', fondo: '#3a0f16', luz: '#ffd9a8', relleno: '#c9aea6' };
// Tamaños y precios de la web actual: [nombre, peso, precio]. De crema y trufa no hay precio, así que se enseñan los de nata
export const MEDIDAS = {
  nata: ['Con nata', ['Mediano', '800 g', '35 €'], ['Grande', '1,6 kg', '55 €']],
  solo: ['Sin relleno', ['Mediano', '500 g', '25 €'], ['Grande', '1 kg', '40 €']],
};
