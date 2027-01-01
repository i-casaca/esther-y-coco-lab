/* Solo para la página de muestra. La web no carga este archivo. */
import { ponError, revisa } from "./campo.js";

const ESTADOS = { hover: ":hover", pressed: ":active", focus: ":focus-visible" };

/* Copia las reglas de estado a [data-demo] para poder dejarlo fijo, sin ensuciar componentes.css */
function fijaEstados(reglas, destino) {
  for (const r of reglas) {
    if (r.cssRules?.length && r.media) {
      if (matchMedia(r.media.mediaText).matches || r.media.mediaText.includes("hover")) fijaEstados(r.cssRules, destino);
    }
    if (!r.selectorText) continue;
    for (const [nombre, pseudo] of Object.entries(ESTADOS)) {
      if (r.selectorText.includes(pseudo)) destino.push(`${r.selectorText.replaceAll(pseudo, `[data-demo="${nombre}"]`)}{${r.style.cssText}}`);
    }
  }
}
const hoja = [...document.styleSheets].find((h) => h.href?.endsWith("componentes.css"));
const copia = [];
fijaEstados(hoja.cssRules, copia);
document.head.append(Object.assign(document.createElement("style"), { textContent: copia.join("\n") }));

let n = 0;
const demo = (e) => (ESTADOS[e] ? ` data-demo="${e}"` : "");
const boton = (kind) => (e) => `<button class="ec-button" type="button" data-kind="${kind}"${demo(e)}${e === "disabled" ? " disabled" : ""}>Ver el obrador</button>`;
const icono = (kind) => (e) => `<button class="ec-icon-button" type="button" data-kind="${kind}" aria-label="Abrir el menú"${demo(e)}${e === "disabled" ? " disabled" : ""}><span class="ec-icon" data-icon="menu"></span></button>`;
const enlace = (e) => `<a class="ec-link" href="#t-Link"${demo(e)}>Escríbenos por WhatsApp</a>`;
const etiqueta = (kind, texto) => () => `<span class="ec-tag" data-kind="${kind}">${texto}</span>`;
const aviso = (kind, titulo, texto) => () => `<div class="ec-notice" data-kind="${kind}"><p class="ec-notice__title">${titulo}</p><p class="ec-notice__text">${texto}</p></div>`;
const campo = (kind, label, ejemplo, help, error) => (e) => {
  const id = `demo-${++n}`;
  const lleno = e === "filled" || e === "error";
  const at = `class="ec-field__control" id="${id}" placeholder="${ejemplo}" aria-describedby="${id}-ayuda"${demo(e)}${e === "disabled" ? " disabled" : ""}${e === "error" ? ` data-falla="${error}"` : ""}`;
  const control = kind === "select" ? `<select ${at}><option value="">${ejemplo}</option><option${e === "filled" ? " selected" : ""}>Roscón de nata</option></select>`
    : kind === "date" || kind === "number" ? `<input type="${kind}" ${at}${e === "filled" ? ` value="${kind === "date" ? "2027-01-06" : 8}"` : ""}>`
    : kind === "textarea" ? `<textarea ${at}>${lleno ? ejemplo : ""}</textarea>` : `<input ${at}${lleno ? ` value="${ejemplo}"` : ""}>`;
  return `<div class="ec-field"><label class="ec-field__label" for="${id}">${label}</label>${control}<p class="ec-field__help" id="${id}-ayuda">${help}</p></div>`;
};

const ACCION = ["default", "hover", "pressed", "focus", "disabled"];
const CAMPO = ["default", "focus", "filled", "error", "disabled"];
const PIEZAS = [
  ["Button", [["primary", boton("primary"), ACCION], ["secondary", boton("secondary"), ACCION], ["text", boton("text"), ACCION]]],
  ["IconButton", [["plain", icono("plain"), ACCION], ["solid", icono("solid"), ACCION]]],
  ["Link", [["", enlace, ["default", "hover", "focus"]]]],
  ["Tag", [["season", etiqueta("season", "De temporada"), ["default"]], ["neutral", etiqueta("neutral", "Para 8 personas"), ["default"]]]],
  ["Notice", [["success", aviso("success", "Mensaje enviado", "Te contestamos por WhatsApp."), ["default"]], ["danger", aviso("danger", "No se ha enviado", "Revisa los campos marcados y prueba otra vez."), ["default"]], ["info", aviso("info", "Vuelve en temporada", "Este producto solo se hace en Navidad."), ["default"]]]],
  ["Field", [["text", campo("text", "Nombre", "Cómo te llamas", "Para saber cómo llamarte.", "Escribe tu nombre para saber quién eres."), CAMPO], ["textarea", campo("textarea", "Mensaje", "Cuéntanos qué celebras", "Con una frase basta.", "Escribe un mensaje para poder ayudarte."), CAMPO], ["select", campo("select", "Roscón", "Elige uno", "Puedes cambiarlo después.", "Elige un producto para seguir."), CAMPO], ["date", campo("date", "Para cuándo", "", "Te confirmamos el día por mensaje.", "Elige un día para seguir."), CAMPO], ["number", campo("number", "Personas", "", "Contando a los niños.", "Escribe cuántos seréis."), CAMPO]]],
];
const tabla = (kinds) => `<div class="m-tabla">${kinds.map(([kind, pinta, estados]) => `<div>${kind ? `<h3>${kind}</h3>` : ""}<ul class="m-estados">${estados.map((e) => `<li>${pinta(e)}${estados.length > 1 ? `<small>${e}</small>` : ""}</li>`).join("")}</ul></div>`).join("")}</div>`;
document.querySelector("#muestra").innerHTML = PIEZAS.map(([nombre, kinds]) => `<section class="m-pieza" aria-labelledby="t-${nombre}"><h2 id="t-${nombre}">${nombre}</h2>${tabla(kinds)}<div class="m-marca" data-mode="on-brand">${tabla(kinds)}</div></section>`).join("");
document.querySelectorAll("[data-falla]").forEach((c) => ponError(c, c.dataset.falla));

const form = document.querySelector("#prueba");
const resultado = document.querySelector("#resultado");
form.addEventListener("submit", (ev) => {
  ev.preventDefault();
  resultado.innerHTML = revisa(form) ? aviso("success", "Mensaje listo", "Es una prueba: no se ha enviado nada.")() : "";
});
form.addEventListener("input", (ev) => {
  if (ev.target.getAttribute("aria-invalid") && ev.target.validity.valid) ponError(ev.target, "");
});
form.addEventListener("reset", () => {
  resultado.innerHTML = "";
  form.querySelectorAll(".ec-field__control").forEach((c) => ponError(c, ""));
});
