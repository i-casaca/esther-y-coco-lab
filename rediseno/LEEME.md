# Rediseño de la página

Web estática, sin compilación. Para verla en local: `python3 -m http.server` dentro de esta carpeta.

| Archivo | Qué cambia ahí |
|---|---|
| `index.html` | Textos, orden de las secciones, tamaños y raciones |
| `pagina.js` | Las cuatro tartas de celebración (`TARTAS`) y la nota de encargo |
| `pagina.css` | Color, tipografía y composición. Los colores están en `:root` |
| `luz.js` | Relieve, luz y sombra de las fotos (WebGL2). Sin WebGL quedan las fotos con sombra CSS |
| `img/x.webp`, `img/x-n.webp` | Foto recortada y su mapa de relieve. Van siempre en pareja |
| `config.js` | Correo y WhatsApp |

El hero lleva una foto provisional hasta que entre el roscón 3D sobre blanco.
