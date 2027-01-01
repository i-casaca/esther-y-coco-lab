// La nube blanca sigue a la opción elegida. Sin esto, el grupo de radio funciona igual.
export function prepareTabs(grupo) {
  const nube = document.createElement('span');
  nube.className = 'ec-tabs__cloud';
  grupo.prepend(nube);
  const coloca = () => {
    const l = grupo.querySelector('label:has(:checked)');
    if (!l) return;
    nube.style.setProperty('--l', `${l.offsetLeft}px`);
    nube.style.setProperty('--w', `${l.offsetWidth}px`);
  };
  grupo.addEventListener('change', coloca);
  new ResizeObserver(coloca).observe(grupo);
  document.fonts?.ready.then(coloca);
  coloca();
}

// Corona de nata. Decorativa: el texto que la acompaña dice qué se está cargando.
export const spinner = () => `<svg class="ec-spinner" viewBox="0 0 64 64" aria-hidden="true">${Array.from({ length: 10 }, (_, i) => {
  const a = i / 10 * Math.PI * 2 - Math.PI / 2;
  return `<circle style="--i:${i}" cx="${(32 + 23 * Math.cos(a)).toFixed(1)}" cy="${(32 + 23 * Math.sin(a)).toFixed(1)}" r="7"/>`;
}).join('')}</svg>`;

// true mientras se prepara el mensaje. Quien envía comprueba isBusy, para no enviar dos veces con el teclado.
export function setBusy(boton, si) {
  boton.setAttribute('aria-busy', si);
  const s = boton.querySelector('.ec-spinner');
  if (si && !s) boton.insertAdjacentHTML('afterbegin', spinner());
  if (!si) s?.remove();
}
export const isBusy = (boton) => boton.getAttribute('aria-busy') === 'true';

// Menú de móvil o lateral: abre el <dialog class="ec-menu">, y se cierra con Escape, fuera, en un enlace o en [data-close].
export function prepareMenu(menu, ...botones) {
  for (const b of botones) {
    b.setAttribute('aria-haspopup', 'dialog');
    b.addEventListener('click', () => menu.showModal());
  }
  menu.addEventListener('click', (e) => {
    if (e.target === menu || e.target.closest('a, [data-close]')) menu.close();
  });
}

// Error de un campo. El mensaje ocupa el sitio de la ayuda y el lector de pantalla lo lee al entrar.
// setFieldError(control, 'Elige un día.') lo pone; setFieldError(control, '') devuelve la ayuda.
export function setFieldError(control, mensaje) {
  const campo = control.closest('.ec-field');
  let p = campo.querySelector('.ec-field__help');
  if (!p) {
    p = document.createElement('p');
    p.className = 'ec-field__help';
    p.dataset.help = '';
    campo.append(p);
  }
  p.id ||= `${control.id}-help`;
  p.dataset.help ??= p.textContent;
  p.textContent = mensaje || p.dataset.help;
  p.hidden = !p.textContent;
  campo.toggleAttribute('data-error', !!mensaje);
  if (mensaje) control.setAttribute('aria-invalid', 'true');
  else control.removeAttribute('aria-invalid');
  control.setAttribute('aria-describedby', p.id);
}

// Revisa los campos, marca los que fallan y lleva el foco al primero. El texto va en data-message.
// El formulario necesita novalidate. Devuelve true si se puede enviar.
export function checkForm(form) {
  const controles = [...form.querySelectorAll('.ec-field :is(input, select, textarea)')];
  for (const c of controles) setFieldError(c, c.validity.valid ? '' : c.dataset.message || c.validationMessage);
  const primero = controles.find((c) => !c.validity.valid);
  primero?.focus();
  return !primero;
}
// Quita el error en cuanto el campo queda bien.
export function clearErrors(form) {
  form.addEventListener('input', (e) => {
    if (e.target.getAttribute('aria-invalid') && e.target.validity.valid) setFieldError(e.target, '');
  });
}

// Cabecera light arriba del todo; la cápsula blanca aparece al bajar.
export function prepareHeader(cabecera, limite = 24) {
  const mira = () => cabecera.classList.toggle('ec-header--light', scrollY < limite);
  addEventListener('scroll', mira, { passive: true });
  mira();
}
