# Página del rediseño

HTML, CSS y JavaScript sin compilación. Se abre con cualquier servidor estático desde esta carpeta.

| Archivo | Qué contiene |
|---|---|
| `dulces.js` | **Toda la oferta**: nombre, descripción, precio, datos, color, figura y dibujo de cada dulce. De aquí salen las hojas, las pestañas y el formulario |
| `figuras.js` | Las formas de detrás de las fotos |
| `index.html` | El resto de textos: menú, Esther, pasos, formulario y pie |
| `pagina.css` | Composición y movimiento. Botones, fichas, etiquetas y campos vienen de `sistema/` |
| `pagina.js` | Paso de dulce en dulce con el scroll, dibujos, sello y encargo |
| `config.js` | Contacto de Esther |
| `hero/` | El roscón 3D. Textos y vistas en `hero/datos.js` |
| `sistema/` | Tokens y componentes. No se edita aquí |

## Añadir un dulce

1. Foto recortada en `img/<id>.webp`.
2. Una entrada en `dulces.js`, con su momento, un acento del sistema y una figura. La pestaña, la ficha y el formulario aparecen solos.

## Cómo se mueve

- Cada sección es una hoja de color que sube y tapa a la anterior. En la merienda los dulces ruedan; en cumpleaños las tartas bajan y suben.
- En móvil y en ventanas bajas cada dulce es una hoja de altura natural, con el mismo gesto.
- Con hojas apiladas, al tabular la página coloca el dulce donde la hoja siguiente no lo tapa. Las flechas de las pestañas solo cambian la opción; Intro o Espacio llevan al dulce.
- Con movimiento reducido, las escenas cambian sin animación. Sin WebGL, el roscón es una imagen fija.
- `img/dibujos/` viene de la marca, con grupos `data-p`. Solo se animan a la vista, a saltos, como un dibujo animado.

Los precios son los de la web actual. La crema y la trufa no tienen precio todavía.
