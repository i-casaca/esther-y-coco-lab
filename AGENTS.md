# Trabajar en Esther & Coco

Web de una página para la repostería de casa de Esther: presenta los dulces y lleva el encargo a WhatsApp o correo. HTML, CSS y JavaScript sin compilación. Diseño y sistema: Isma.

Por confirmar: quién aprueba marca y contenido (Isma, Esther o los dos).

## Dónde vive cada cosa

| Qué | Dónde |
|---|---|
| Web nueva | `rediseno/`, explicada en `rediseno/LEEME.md` |
| Tokens y componentes | `rediseno/sistema/`, explicados en `rediseno/sistema/LEEME.md` |
| Roscón 3D | `rediseno/hero/` |
| Dibujos, sello y logotipo | `rediseno/img/` |
| Web publicada hoy | La raíz: `index.html`, `styles.css`, `app.js`, `images/` |
| Palabras del proyecto | `CONTEXT.md` |
| Decisiones y tareas | [Mapa en Notion](https://app.notion.com/p/44834d50c21781deaae2ccd4441b45d8) |
| Marca | Figma, [Branding](https://www.figma.com/design/ixBa31Ldmz6zxwFYlAF3rE) |
| Fundaciones y componentes | Figma, [Main Library](https://www.figma.com/design/kwSBFj5Wj52R1Th9Vl6kYM) |
| Piezas para documentar en Figma | Figma, [Resources](https://www.figma.com/design/bBPbiwWaKJG78s4NcWTSbE) |
| Diseño de la página | Figma, [Web Design](https://www.figma.com/design/c1ErEjyOU38wyVStCvkTn5) |

Mientras no se unan las ramas, la web nueva está en `claude/rediseno` (PR 1) y el sistema en la rama del PR 2.

## Reglas

Cada regla lleva su origen entre corchetes. «Isma» es una decisión suya, recogida en el mapa.

**Repositorios**
- Aquí se prueba. Al repositorio de Iván solo llega lo aprobado, por pull request. [Isma]
- Publicar la web la aprueba Isma cada vez. [Isma]

**Sistema**
- Los componentes se usan, no se copian ni se rehacen en la página. [`rediseno/sistema/LEEME.md`]
- Un componente se llama igual en Figma y en código. `kind` en Figma es `data-kind` en HTML. [`rediseno/sistema/LEEME.md`]
- Un token se llama igual en los dos sitios: `text/link/default` es `--text-link-default`. [`rediseno/sistema/LEEME.md`]
- Los valores manda Figma. En código se cambian en `tokens.json` y se genera `tokens.css`, que no se edita. [`rediseno/sistema/LEEME.md`]
- Los botones parecen botones, al estilo de la letra de nube. Al pasar por encima no se subrayan. [Isma]
- Una sola jerarquía en toda la web, también en el formulario: primario, secundario y discreto. [Isma]
- Los precios van en etiquetas de tienda clásica. [Isma]
- El color por dulce es un acento y tiene que admitir dulces nuevos. [Isma]
- Cada relleno del roscón cambia el esquema entero: fondo, letra de nube, controles y dibujos. [Isma]

**Imagen y letra**
- El roscón se ve siempre limpio: nada lo tapa, los controles ocupan poco y la información se reparte a su alrededor. [Isma]
- El roscón es el único objeto 3D. Ni Coco, ni mantel, ni letras, ni decorado. [Isma]
- Todo lo demás es dibujo de línea fina con foto real. [Isma]
- Detrás de una foto recortada van figuras de nuestro estilo de dibujo, para que no flote. [Isma]
- Coco es un bichón maltés todo blanco, orejas incluidas. Esther es rubia, con el pelo suelto y rizado. [Isma]
- Letra de nube solo en el hero. Caprasimo en logotipo y titulares de sección. Kiwi Maru en el resto. [Isma]
- Ningún texto flota sobre una foto o un fondo cargado sin algo que lo sostenga. [Isma]
- Movimiento con mesura, donde aporta. [Isma]

**Contenido**
- No se inventan precios. Crema y trufa no tienen todavía. [Isma]
- El tema legal queda fuera. [Isma]
- Los datos de contacto salen de `config.js`. [`README.md`]

**Sodexo**
- Es trabajo de cliente y solo se lee. Se reutiliza el método, nunca valores, textos ni archivos. [Isma]

## Accesibilidad

El objetivo es WCAG 2.2 AA. [`rediseno/sistema/genera-tokens.py`] Lo que garantiza cada componente está en `rediseno/sistema/LEEME.md`. La página responde de lo demás:

- El roscón 3D se maneja con teclado y tiene imagen fija si no hay WebGL. [`rediseno/LEEME.md`]
- Con movimiento reducido, las escenas cambian sin animación. [`rediseno/LEEME.md`]

## Comprobar el trabajo

```bash
python3 rediseno/sistema/genera-tokens.py --check   # tokens al día y contraste AA
python3 -m http.server                              # abrir /rediseno/ y /rediseno/sistema/
```

Mirar siempre a 1440 y a 390 px, con teclado y con movimiento reducido. No hay pruebas automáticas.

## Qué skill usar

| Momento | Skill |
|---|---|
| Diseñar o afinar una pantalla | `impeccable` |
| Cambiar tokens | `design-system-ops:token-audit`, `design-system-ops:figma-variable-audit` |
| Crear o cambiar un componente | `figma:figma-generate-library`, `design-system-ops:accessibility-per-component` |
| Comparar Figma y código | `design-system-ops:design-to-code-check` |
| Revisar la página entera | `wcag-accessibility` |
| Antes de publicar | `design-system-ops:release-check` |
| Añadir un trabajo grande al mapa | `matt-skills wayfinder` |

`library-curation` y `sodexo-folder-sync` son del cliente anterior: aquí no se usan. [Isma, solo lectura en Sodexo]

## Propuesto, aún no es norma

- Separar los dulces del HTML en un archivo de datos, para que cambiar un precio no obligue a tocar la página.
- Un token o componente nuevo se crea cuando hay un uso real, no para completar la tabla.
