/* Error de un Field. El mensaje sustituye a la ayuda y el lector de pantalla lo lee al entrar.
   ponError(input, "Escribe tu nombre para saber quién eres.")   lo muestra
   ponError(input, "")                                           lo quita */
export function ponError(control, mensaje) {
  const campo = control.closest(".ec-field");
  const ayuda = campo.querySelector(".ec-field__help");
  let error = campo.querySelector(".ec-field__error");
  if (!error) {
    error = document.createElement("p");
    error.className = "ec-field__error";
    error.id = `${control.id}-error`;
    campo.append(error);
  }
  error.textContent = mensaje;
  error.hidden = !mensaje;
  if (ayuda) ayuda.hidden = !!mensaje;
  if (mensaje) control.setAttribute("aria-invalid", "true");
  else control.removeAttribute("aria-invalid");
  const describe = mensaje ? error.id : ayuda?.id;
  if (describe) control.setAttribute("aria-describedby", describe);
  else control.removeAttribute("aria-describedby");
}

/* Revisa los campos de un formulario, marca los que fallan y lleva el foco al primero.
   El texto de cada error va en data-error del control. Devuelve true si todo está bien.
   El formulario necesita novalidate, para que no salga el globo del navegador. */
export function revisa(form) {
  const controles = [...form.querySelectorAll(".ec-field__control")];
  for (const c of controles) ponError(c, c.validity.valid ? "" : c.dataset.error || c.validationMessage);
  const primero = controles.find((c) => !c.validity.valid);
  primero?.focus();
  return !primero;
}
