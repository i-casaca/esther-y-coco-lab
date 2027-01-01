# Sistema Esther & Coco v0.5

Tokens y componentes de la web, con los nombres y valores de Main Library en Figma. HTML, CSS y JS, sin compilación.
Para ver la muestra con todos los estados: `python3 -m http.server` en la raíz del repositorio y abrir `/rediseno/sistema/`.

| Archivo | Qué es | Lo carga la web |
|---|---|---|
| `tokens.json` | **Fuente única** de los valores. Se edita aquí | No |
| `tokens.py` | Escribe `tokens.css` y comprueba el contraste AA. Con `--check` solo avisa | No |
| `tokens.css` | Generado. No se edita | Sí, primero |
| `sistema.css` | Los componentes | Sí, después |
| `sistema.js` | Módulo: `prepareTabs`, `prepareMenu`, `spinner`, `setBusy`, `setFieldError`, `checkForm`, `clearErrors`, `prepareHeader` | Lo que haga falta |
| `letra-nube.js` | Módulo: `cloudWord('Nata')`, para nata, crema, trufa y solo | Donde salga la letra de nube |
| `etiqueta.svg` | Silueta de la etiqueta para imprenta. Se estira entre x=46 y x=144 | No |
| `index.html`, `muestra.js`, `img/` | La muestra | No |

La web carga también las letras: Caprasimo, Kiwi Maru 300, 400 y 500, y Playwrite ES 300.

## Reglas

- **Nube:** el botón principal lleva el color del dulce de su sección; sobre la franja fresa es blanco. Un solo primario por bloque.
- **Marca:** el logo, el sello, la etiqueta de precio y la franja no cambian con el dulce.
- **Link** siempre subrayado y nunca con forma de botón. **Button** nunca subrayado.
- **PriceTag:** el precio solo va en la etiqueta, una por producto.
- **Card:** solo cuando detrás hay foto, mantel o textura. Sobre el color liso, el texto va suelto en `ec-product__info`. Los formularios van siempre en caja.
- **ec-gingham:** fondo de sección plano, nunca detrás de texto sin caja.

## Color

- Un token se llama igual que en Figma, con guiones: `text/link/default` es `--text-link-default`.
- `data-accent="lima"` en la sección pone el color de un dulce. `data-theme="on-brand"`, la franja fresa.
- Dentro de una caja blanca (Card, Header, Menu, Sidebar, Choice y Field) los tokens vuelven solos al tema claro.
- El botón de una caja blanca también sigue al dulce. En los oscuros, donde la nube crema no se vería, toma el color del fondo.

| Tokens del dulce | Para qué |
|---|---|
| `accent/fondo`, `figura`, `figura-clara`, `sombra` | Fondo de la sección, dibujos y sombras |
| `accent/tinta`, `tinta-suave`, `marca` | Texto y logo sobre el fondo |
| `accent/masa`, `masa-luz`, `masa-borde`, `masa-texto`, `canto` | Letra de nube y opción elegida |
| `accent/accion`, `accion-pasar`, `accion-pulsar`, `accion-texto` | Botón principal sobre el color |
| `accent/papel`, `papel-pasar`, `papel-pulsar`, `papel-texto` | El mismo botón en caja blanca |
| `accent/viva` | Vichy del delantal y patrones |

**Dulce nuevo:** una línea en `accent` de `tokens.json` con matiz, claridad y croma, y ejecutar `python3 rediseno/sistema/tokens.py`. De ahí sale todo lo anterior y se comprueba el contraste. Para afinar un color a mano están `fondo`, `masa`, `accion`, `viva` y `canto`. No hay que tocar `sistema.css`.

## Clases

| Componente | Clase | Variantes |
|---|---|---|
| Button | `ec-button` | `--secondary`, `--quiet`, `--sm`, `--block` |
| IconButton | `ec-icon-button` | |
| Link | `ec-link` | |
| PriceTag | `ec-price` | `--sm`, `--lg`, `--hang`, `--swing` |
| Tag | `ec-tag`, lista `ec-tags` | |
| Card | `ec-card`, datos `ec-facts` | `--flat`, `--accent` (del color del dulce) |
| Tabs | `ec-tabs`, es un `<fieldset>` con radios | `--light`, sin bandeja, directa sobre el color |
| Choice | `ec-choice`, dentro de `ec-fieldset` y `ec-choices` | |
| Field | `ec-field`, caja `ec-field__box`, ayuda `ec-field__help` | |
| Notice | `ec-notice` | `--success`, `--danger` |
| Header, Menu, Sidebar, Footer | `ec-header`, `ec-nav`, `ec-menu`, `ec-sidebar`, `ec-footer` | `ec-header--light`, sin cápsula. `ec-header--quiet` esconde su botón cuando la pantalla ya tiene otro primario. Lleva su `data-accent`, y `prepareHeader` pone la cápsula al bajar |
| Product | `ec-product`, foto `ec-product__stage`, datos `ec-product__info`, acciones `ec-actions` | Con foto, mantel o textura detrás, `ec-card` en lugar de `ec-product__info` |
| CloudWord | `ec-cloud-word`, lo crea `cloudWord` | `decorativa: true` si la palabra ya se lee al lado |
| Spinner | `ec-spinner` | |
| Texto | `ec-display`, `ec-h1`, `ec-h2`, `ec-h3`, `ec-lead`, `ec-body`, `ec-caption`, `ec-note` | |

## Accesibilidad

- IconButton lleva siempre `aria-label`. Zonas de toque de 44 px o más.
- El error de un campo se pone con `setFieldError` o `checkForm`: cambia la ayuda por el mensaje, marca `aria-invalid` y lleva el foco al primer fallo. El formulario lleva `novalidate` y cada control su `data-message`.
- Un Notice que aparece después de cargar va dentro de un contenedor con `role="status"` que ya existía.
- Menu es un `<dialog>` preparado con `prepareMenu`: se cierra con Escape y devuelve el foco.
- Con movimiento reducido no hay transiciones. En contraste alto del sistema se dibujan los bordes.
