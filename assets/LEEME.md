# Biblioteca de assets de Esther & Coco

Un archivo por asset. `catalogo.json` los lista todos con medidas y uso; `index.html` los enseña y deja buscar.

## Nombres
`familia/nombre--acabado.svg`, en minúsculas y sin tildes. El acabado solo aparece cuando hay varios:
- Formas: `--plana`, `--desfase` (relleno con la línea movida), `--vichy`.
- Sellos: `--rojo`, `--tinta`, `--blanco`.
- Esther, Coco, juntos y escenas: `--oscuro` lleva un contorno #FFF1EC para fondos cacao o rojo.

## Familias
| Carpeta | Para qué |
| --- | --- |
| escenas | Las diez escenas de la página. `web` en el catálogo dice su nombre en `img/dibujos/` |
| esther, coco, juntos | Personajes sueltos para componer |
| ingredientes, utensilios, celebracion, dulces | Objetos a línea |
| fotos | Dulces reales recortados |
| blandas | Formas gorditas con volumen y brillo: nubes, corazón, flor, corona, fresa, números. Van con la letra de nube y con el dibujo de línea |
| letra-nube | Nata, Crema, Trufa, Solo y Roscón, cada una en su color |
| sabores | Las mismas piezas en los nueve juegos de color |
| formas | Lo que va detrás de una foto. `sombra` y `peana` la apoyan |
| patrones | Baldosas que se repiten: vichy, rayas, fruta, Coco |
| marcos, separadores | Cajas de texto, cintas, bordes de sección (`borde-*`) |
| sellos, pictogramas | Pegatinas y datos del dulce. `_todos.svg` junta los pictogramas |
| tramas, texturas | Migas, azúcar, medio tono; grano, papel, tela, harina |

## Color
- Formas, patrones geométricos, separadores, sellos, pictogramas y tramas pintan con `currentColor`. En línea, `color: …` los cambia enteros. Con `<img>` salen con su color de serie.
- Formas: el tono `figura` del acento de cada dulce (`design-system/esquemas/accent.json`).
- **Por sabor**: `sabores/<sabor>/<familia>/` trae formas blandas, formas, patrones, marcos, separadores, letra de nube y dibujos (cambia el vichy del delantal) ya coloreados. Sabores: fresa, crema, lima, mora, nata, avellana, naranja, menta y cacao. Roscón de nata usa nata; de crema, crema; de trufa, cacao; solo, letra naranja sobre fondo lima. `sabores/indice.json` dice qué hay y a qué dulce va cada uno.
- No cambian de color: el sello (rojo, tinta o blanco), la lengua de Coco, la fruta y el resto de ingredientes.
- Los colores se leen de `design-system/esquemas/accent.json`. Si cambian allí, se vuelve a exportar y ya está.
- Dulce nuevo: elegir acento, una forma y dos ingredientes. No hace falta dibujar nada.

## Combinar
1. Una foto, una forma, un dibujo. Nunca dos formas grandes juntas.
2. La forma mide entre un 10 y un 20 % más que la foto, y la foto la tapa en parte.
3. Orden, de atrás adelante: color, forma, sombra, foto, dibujo, sello o etiqueta.
4. El vichy va una vez por pantalla: o el delantal y nada más, o la forma, o el fondo.
5. Un solo sello por pieza, pisando el borde de la foto y girado entre 6 y 12 grados.
6. La línea se ve igual de gruesa en todo lo que va junto: dibujos grandes y pequeños no se mezclan a escalas muy distintas.
7. Sobre cacao o rojo, siempre la versión `--oscuro`.

## Formas blandas: qué archivo usar
- Web: el SVG, que lleva el volumen en un filtro, o el `.webp` de al lado si hay muchas en pantalla.
- Impresión, newsletter y redes: el `.png` de `blandas/` y `letra-nube/`, con fondo transparente. En `sabores/` están en `.webp` (en el repositorio no se guardan, para no cargarlo); `taller/png.js` los saca en PNG.
- No pasar el SVG a un programa de maquetación: casi ninguno lee ese filtro.

## Mover
Los grupos llevan `data-p`: `cabeza`, `brazo-delante`, `brazo-atras`, `coco-cabeza`, `coco-cola`, `coco-patas-delante`, `soplo`, `humo`, `masa`, `polvo`. Movimiento a saltos, de 8 a 12 por segundo, y parado con `prefers-reduced-motion`.

## Añadir o cambiar
Todo sale de código en `taller/`: `objetos.py` (objetos), `poses.py` (personajes), `e1` a `e4` (escenas), `sistema.py` (formas, patrones, marcos, sellos), `blandas.py` (formas blandas), `sabores.py` (colores). Después, `python3 taller/exporta.py` vuelve a generar la biblioteca y `python3 taller/indice.py`, la página. Necesita `fonttools`, `brotli` y `shapely`. Las imágenes de las blandas: `node taller/png.js <biblioteca> <destino>`, con Playwright. No edites los SVG a mano: se sobrescriben.

Dibujos propios. Letras convertidas a trazado: Caprasimo y Kiwi Maru, las dos con licencia OFL.
