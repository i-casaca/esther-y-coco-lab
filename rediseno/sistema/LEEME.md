# Sistema Esther & Coco v0.4

Tokens y componentes de la web, con los nombres y valores de Main Library en Figma. HTML, CSS y JS, sin compilación.
Para ver la muestra con todos los estados: `python3 -m http.server` en la raíz del repositorio y abrir `/rediseno/sistema/`.

| Archivo | Qué es | Lo carga la web |
|---|---|---|
| `tokens.json` | **Fuente única** de los valores. Se edita aquí | No |
| `tokens.py` | Escribe `tokens.css` y comprueba el contraste AA. Con `--check` solo avisa | No |
| `tokens.css` | Generado. No se edita | Sí, primero |
| `sistema.css` | Los componentes | Sí, después |
| `sistema.js` | Módulo: `prepareTabs`, `prepareMenu`, `spinner`, `setBusy`, `setFieldError`, `checkForm`, `clearErrors` | Lo que haga falta |
| `etiqueta.svg` | Silueta de la etiqueta para imprenta. Se estira entre x=46 y x=144 | No |
| `index.html`, `muestra.js`, `img/` | La muestra | No |

La web carga también las letras: Caprasimo, Kiwi Maru 300, 400 y 500, y Playwrite ES 300.

## Reglas

- **Nube:** nube fresa, letra blanca; nube blanca, letra de tinta. Un solo primario por bloque.
- **Link** siempre subrayado y nunca con forma de botón. **Button** nunca subrayado.
- **PriceTag:** el precio solo va en la etiqueta, una por producto.
- **Card:** todo texto sobre foto, color fuerte o cuadros va en caja. Los formularios, siempre.
- **ec-gingham:** fondo de sección plano, nunca detrás de texto sin caja.

## Color

- Un token se llama igual que en Figma, con guiones: `text/link/default` es `--text-link-default`.
- `data-accent="lima"` en la sección pone el color de un dulce. `data-theme="on-brand"`, la franja fresa.
- Dentro de una caja blanca (Card, Header, Menu, Sidebar, Choice y Field) los tokens vuelven solos al tema claro.
- **Dulce nuevo:** una línea en `accent` de `tokens.json` con matiz, claridad y croma, y ejecutar `python3 rediseno/sistema/tokens.py`. De ahí salen fondo, figuras, tinta y sombra, y se comprueba el contraste. No hay que tocar `sistema.css`.

## Clases

| Componente | Clase | Variantes |
|---|---|---|
| Button | `ec-button` | `--secondary`, `--quiet`, `--sm`, `--block` |
| IconButton | `ec-icon-button` | |
| Link | `ec-link` | |
| PriceTag | `ec-price` | `--sm`, `--lg`, `--hang`, `--swing` |
| Tag | `ec-tag`, lista `ec-tags` | |
| Card | `ec-card`, datos `ec-facts` | `--flat`, `--accent` |
| Tabs | `ec-tabs`, es un `<fieldset>` con radios | |
| Choice | `ec-choice`, dentro de `ec-fieldset` y `ec-choices` | |
| Field | `ec-field`, caja `ec-field__box`, ayuda `ec-field__help` | |
| Notice | `ec-notice` | `--success`, `--danger` |
| Header, Menu, Sidebar, Footer | `ec-header`, `ec-nav`, `ec-menu`, `ec-sidebar`, `ec-footer` | |
| Product | `ec-product`, foto `ec-product__stage`, acciones `ec-actions` | |
| Spinner | `ec-spinner` | |
| Texto | `ec-display`, `ec-h1`, `ec-h2`, `ec-h3`, `ec-lead`, `ec-body`, `ec-caption`, `ec-note` | |

## Accesibilidad

- IconButton lleva siempre `aria-label`. Zonas de toque de 44 px o más.
- El error de un campo se pone con `setFieldError` o `checkForm`: cambia la ayuda por el mensaje, marca `aria-invalid` y lleva el foco al primer fallo. El formulario lleva `novalidate` y cada control su `data-message`.
- Un Notice que aparece después de cargar va dentro de un contenedor con `role="status"` que ya existía.
- Menu es un `<dialog>` preparado con `prepareMenu`: se cierra con Escape y devuelve el foco.
- Con movimiento reducido no hay transiciones. En contraste alto del sistema se dibujan los bordes.
