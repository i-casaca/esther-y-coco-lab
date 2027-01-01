// Toda la oferta sale de aquí. Un dulce nuevo es una entrada más en «dulces»:
//   momento: en qué hoja aparece · acento: uno de los colores del sistema · figura: la forma de detrás (figuras.js)
//   Un momento con «mantel» lleva los cuadros de fondo
//   dibujo: archivo de img/dibujos · ancho: cuánto ocupa la foto dentro de la figura, en %
export const MOMENTOS = [
  { id: 'merienda', titulo: 'Para la merienda' },
  { id: 'velas', titulo: 'Para soplar las velas' },
  { id: 'gran-tarta', titulo: 'Para una mesa grande', mantel: true },
];
export const DULCES = [
  { id: 'tartaleta', momento: 'merienda', acento: 'fresa', figura: 'mantel', dibujo: '1-tartaleta', ancho: 94, foto: [1267, 939], corto: 'Tartaleta', nombre: 'Tartaleta de fresa y crema', precio: 45,
    frase: 'Fresa, crema y un hojaldre que cruje.', texto: 'Hojaldre de mantequilla relleno de crema pastelera artesanal y mermelada de fresa casera, hecha a fuego lento. Encima, fresas frescas laminadas al momento.',
    datos: [['Para', '10 raciones'], ['Tamaño', '28 cm']], boton: 'Encargar la tartaleta', alt: 'Tartaleta redonda de hojaldre cubierta de fresas laminadas y brillantes' },
  { id: 'corona', momento: 'merienda', acento: 'crema', figura: 'sol', dibujo: '2-corona', ancho: 84, foto: [884, 770], corto: 'Corona', nombre: 'Corona de La Almudena', precio: 45,
    frase: 'La clásica madrileña, abierta y llena de nata.', texto: 'Masa brioche tierna hecha desde cero, horneada con almendra laminada tostada y azúcar glas. Se abre y se rellena con abundante nata montada 100 % artesanal.',
    datos: [['Para', '10 a 12 raciones'], ['Tamaño', '32 cm'], ['Peso', '1,2 kg']], boton: 'Encargar la corona', alt: 'Corona de brioche rellena de nata, con almendra tostada y azúcar glas' },
  { id: 'hojaldre', momento: 'merienda', acento: 'lima', figura: 'arcos', dibujo: '3-hojaldre', ancho: 70, foto: [1174, 1310], corto: 'Hojaldre', nombre: 'Hojaldre de la huerta', precio: 50,
    frase: 'Tú eliges la fruta.', texto: 'Plancha crujiente de hojaldre de mantequilla con crema pastelera artesanal y fruta fresca de temporada, cortada al momento. En la foto lleva mango, kiwi, piña natural y frambuesas.',
    datos: [['Para', '10 raciones'], ['Fruta', 'De temporada']], boton: 'Encargar el hojaldre', alt: 'Plancha de hojaldre con filas de mango, kiwi, piña y frambuesas' },
  { id: 'huesitos', momento: 'velas', acento: 'cacao', figura: 'blonda', dibujo: '4-soplan', ancho: 84, foto: [958, 771], corto: 'Huesitos', nombre: 'La Clásica de Huesitos y fresas', precio: 75,
    frase: 'Chocolate, nata y fresas. La de siempre.', texto: 'Bizcocho casero hecho desde cero, relleno de nata montada 100 % artesanal y cubierto de chocolate fondant. La rodean barritas Huesitos y la coronan fresas frescas.',
    datos: [['Para', '14 raciones'], ['Relleno', 'Nata montada']], boton: 'Encargar esta tarta', alt: 'Tarta con borde de barritas Huesitos, lazo rojo, fresas y flores' },
  { id: 'ferrero', momento: 'velas', acento: 'avellana', figura: 'puntos', dibujo: '7-ferrero', ancho: 86, foto: [1262, 1164], corto: 'Ferrero', nombre: 'La Dorada de Ferrero', precio: 70,
    frase: 'Para quien se queda con el último bombón.', texto: 'Bizcocho jugoso con relleno cremoso de avellana y cacao y borde de almendra crocanti. El acabado dorado es comestible, y encima lleva Ferrero Rocher y Raffaello.',
    datos: [['Para', '10 raciones'], ['Relleno', 'Avellana y cacao']], boton: 'Encargar esta tarta', alt: 'Tarta dorada rodeada de bombones Ferrero Rocher y Raffaello' },
  { id: 'lima', momento: 'velas', acento: 'lima', figura: 'citrico', dibujo: '8-lima', ancho: 84, foto: [1016, 854], corto: 'Lima', nombre: 'Chocolate intenso y lima', precio: 60,
    frase: 'Chocolate negro con un punto ácido.', texto: 'Bizcocho de cacao puro relleno de mermelada natural de lima, hecha en casa, y cubierto con ganache de chocolate negro. Termina con almendra laminada y cítricos frescos.',
    datos: [['Para', '12 raciones'], ['Relleno', 'Mermelada de lima']], boton: 'Encargar esta tarta', alt: 'Tarta cubierta de ganache brillante con rodajas de limón y lima y borde de almendra' },
  { id: 'bosque', momento: 'velas', acento: 'fresa', figura: 'nubes', dibujo: '9-bosque', ancho: 84, foto: [917, 709], corto: 'Bosque', nombre: 'Bosque rojo y nubes', precio: 85,
    frase: 'Fruta roja, nata y nubes.', texto: 'Bizcocho casero con mucha nata fresca artesanal y cobertura de chocolate. Encima, fresas y frambuesas naturales con nubes esponjosas, y alrededor un borde de Huesitos clásicos y blancos.',
    datos: [['Para', '15 raciones'], ['Relleno', 'Nata fresca']], boton: 'Encargar esta tarta', alt: 'Tarta con frambuesas, fresas, nubes y borde de Huesitos blancos y negros' },
  { id: 'gran', momento: 'gran-tarta', acento: 'fresa', figura: 'estallido', dibujo: '5-gran-tarta', ancho: 88, foto: [1067, 977], corto: 'Gran Tarta', nombre: 'La Gran Tarta de Esther', precio: 150,
    frase: 'Cinco kilos de tarta, y no sobra.', texto: 'Doble bizcocho casero, kilo y medio de nata fresca montada al momento, 1,7 kilos de fresas naturales y cobertura de chocolate. Todo dentro de una corona de Kit Kat.',
    datos: [['Para', '30 raciones'], ['Tamaño', '30 cm'], ['Peso', '5 kg']], boton: 'Encargar la Gran Tarta', alt: 'Tarta enorme con corona de Kit Kat, fresas, nubes y huevos de chocolate' },
];
// El roscón se elige por relleno y tamaño. Sin precio publicado para la crema y la trufa.
export const ROSCON = {
  id: 'roscon', acento: 'crema', figura: 'sol', ancho: 96, foto: [1264, 779], nombre: 'Roscón de Reyes',
  solo: { id: 'roscon-solo', ancho: 82, foto: [1212, 1022] },
  rellenos: [['nata', 'Nata', 'de nata'], ['pastelera', 'Crema pastelera', 'de crema pastelera'], ['trufa', 'Trufa', 'de trufa'], ['solo', 'Sin relleno', 'sin relleno']],
  tamanos: [['mediano', 'Mediano'], ['grande', 'Grande']],
  peso: { mediano: ['500 g', '800 g'], grande: ['1 kg', '1,6 kg'] },
  precio: { nata: { mediano: 35, grande: 55 }, solo: { mediano: 25, grande: 40 } },
};
