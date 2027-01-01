# Componentes base

Button, IconButton, Link, Tag, Notice, Field e Icon, con los nombres y valores de Main Library en Figma. HTML y CSS, sin compilación.

Para ver la muestra: `python3 -m http.server` en la raíz del repositorio y abrir `/rediseno/sistema/`.

| Archivo | Qué es | Lo carga la web |
|---|---|---|
| `tokens.json` | Los valores. Copia de la propuesta de tokens; Figma manda | No |
| `genera-tokens.py` | Escribe `tokens.css` y comprueba el contraste AA. Con `--check` solo avisa | No |
| `tokens.css` | Generado. No se edita | Sí |
| `componentes.css` | Los componentes. El HTML de cada uno está en su comentario | Sí |
| `campo.js` | `ponError` y `revisa`, para los errores de un formulario | Si hay formulario |
| `index.html`, `muestra.css`, `muestra.js` | Página de muestra con todos los estados | No |

## Cómo se usan

- La propiedad `kind` de Figma es `data-kind` en HTML.
- Pasar, pulsar, foco y desactivado son estados de CSS. No se escriben.
- Sobre fondo fresa, el contenedor lleva `data-mode="on-brand"` y todo lo de dentro cambia de color.
- Un token se llama igual que en Figma, con guiones: `text/link/default` es `--text-link-default`.

## Cambiar el aspecto

Cada componente empieza con su bloque de variables (`--fill`, `--radius`, `--duration`…). Se cambia ahí, o en `tokens.json` si el cambio es de toda la web. Después: `python3 rediseno/sistema/genera-tokens.py`.

## Accesibilidad

- Botones y campos miden 52 px de alto; IconButton, 44, y siempre lleva `aria-label`. El foco es un anillo de 3 px con separación.
- El error de un campo se dice con texto, se enlaza con `aria-describedby` y marca `aria-invalid`. Al enviar, el foco va al primer fallo.
- Un Notice que aparece después de cargar la página va dentro de un contenedor con `role="status"` que ya existía.
- Con movimiento reducido no hay transiciones. En contraste alto del sistema, los bordes se dibujan.

## Diferencias con Figma, por decidir allí

| Qué | Aquí |
|---|---|
| Tag neutral sobre fresa usa `text/on-status` y queda en 1,98:1 | Usa `text/on-surface` |
| Field sobre fresa escribe en crema sobre blanco, 1,05:1 | Lo escrito y el ejemplo usan `text/on-status` |
| Alto de control, grosor de foco y borde de 1,5 px no tienen variable | Están en `provisional`, dentro de `tokens.json` |
