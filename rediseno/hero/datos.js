// Lo que se cambia sin tocar el 3D. Cada momento es un relleno, y la forma de enseñarlo.
//   nombre: en las pestañas y en grande detrás · titulo: junto a «Roscón» · precio: solo si la web actual lo da · tono: color de la escena
//   relleno: 'nata' | 'pastelera' | 'trufa' | null
//   alto: elevación de la cámara en grados · zoom: cercanía · giro: ángulo de reposo (null = gira despacio)
//   abrir: cuánto sube la tapa · porcion: cuánto sale el trozo · x, y: desplazamiento en pantalla (fracción)
export const MOMENTOS = [
  { id: 'nata', nombre: 'Nata', titulo: 'de nata', precio: 'Desde 35 €', tono: '#f4ebe3', texto: 'Montada a mano y puesta a manga.', relleno: 'nata', alto: 26, zoom: 0.79, giro: null, abrir: 0, porcion: 0, x: 0, y: -0.06 },
  { id: 'pastelera', nombre: 'Crema', titulo: 'de crema pastelera', tono: '#f9ebc6', texto: 'Espesa, con vainilla, hasta el último trozo.', relleno: 'pastelera', alto: 25, zoom: 0.72, giro: 0.5, abrir: 0, porcion: 0.72, x: 0, y: -0.04 },
  { id: 'trufa', nombre: 'Trufa', titulo: 'de trufa', tono: '#ecddd4', texto: 'Nata y chocolate, montados juntos.', relleno: 'trufa', alto: 17, zoom: 0.77, giro: null, abrir: 0.5, porcion: 0, x: 0, y: -0.06 },
  { id: 'solo', nombre: 'Solo', titulo: 'sin relleno', precio: 'Desde 25 €', tono: '#f8e1da', texto: 'Almendra, azúcar y fruta escarchada.', relleno: null, alto: 34, zoom: 0.77, giro: null, abrir: 0, porcion: 0, x: 0, y: -0.06 },
];
// Color de cada crema y su sombra en los surcos
export const CREMAS = {
  nata: { forma: 'manga', color: '#fff6e6', surco: '#dcae82' },
  pastelera: { forma: 'lisa', color: '#ffcf74', surco: '#d9861f' },
  trufa: { forma: 'manga', color: '#5b2e1a', surco: '#2a1008' },
};
export const ESCENA = { cuadro: '#b5202e', hilo: '#7a111d', fondo: '#3a0f16', luz: '#ffd9a8', relleno: '#c9aea6' };
