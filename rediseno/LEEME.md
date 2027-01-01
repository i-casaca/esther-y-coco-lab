# Página del rediseño

HTML, CSS y JavaScript sin compilación. Se abre con cualquier servidor estático desde esta carpeta.

| Archivo | Qué contiene |
|---|---|
| `index.html` | Todos los textos, precios y dulces, en el orden de la página |
| `pagina.css` | Color, tipografía y espacio en `:root`; después, un bloque por sección |
| `pagina.js` | Paso de dulce en dulce con el scroll, pestañas, tono de fondo, menú móvil y nota de encargo |
| `config.js` | Contacto de Esther (WhatsApp y correo) |
| `hero/` | El roscón 3D con su carga y sus rellenos. Textos, tonos y vistas en `hero/datos.js` |
| `img/` | Fotos recortadas de Esther, Coco y las piezas de marca |

- El 3D es solo del roscón y de Coco. El resto son fotos reales, sin efectos.
- El color de fondo de cada dulce está en `TONOS`, al principio de `pagina.js`.
- Los precios son los de la web actual. Crema y trufa no tienen precio todavía.
- Con movimiento reducido, las escenas cambian sin animación. Sin WebGL, el roscón es una imagen fija.
