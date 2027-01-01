#!/usr/bin/env python3
"""Genera tokens.css a partir de tokens.json y comprueba el contraste WCAG 2.2 AA.

  python3 rediseno/sistema/tokens.py           escribe tokens.css
  python3 rediseno/sistema/tokens.py --check   falla si tokens.css no está al día

Un dulce nuevo es una línea en "accent" de tokens.json: matiz, claridad y croma (OKLCH).
De ahí salen el fondo, las figuras, la tinta y la sombra. "fondo" fija un color ya aprobado.
"""
import json
import math
import sys
from pathlib import Path

AQUI = Path(__file__).parent
T = json.loads((AQUI / "tokens.json").read_text("utf-8"))
P, S = T["primitive"], T["semantic"]

# Cajas blancas: dentro, los tokens vuelven al tema claro aunque estén sobre fresa o sobre un color
PAPEL = ".ec-card, .ec-header, .ec-menu, .ec-sidebar, .ec-choice, .ec-field__box"
LETRAS = {
    "Caprasimo": "Caprasimo, 'Cooper Black', serif",
    "Kiwi Maru": "'Kiwi Maru', Georgia, serif",
    "Playwrite ES": "'Playwrite ES', cursive",
}
# Volumen de la nube. "initial" deja que el botón use la sombra del color de la sección
NUBE = {
    "strong-low": ("rgb(88 10 22 / .5)", "rgb(181 32 46 / .5)"),
    "strong-high": ("rgb(255 255 255 / .42)", "#fff"),
    "soft-low": ("initial", "rgb(40 5 10 / .5)"),
    "soft-high": ("#fff", "rgb(255 255 255 / .18)"),
}


def luz(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def ratio(a, b):
    b, a = sorted((luz(a), luz(b)))
    return (a + .05) / (b + .05)


def oklch(L, C, H):
    """A hexadecimal, bajando el croma hasta que el color quepa en sRGB."""
    while True:
        a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
        l = (L + .3963377774 * a + .2158037573 * b) ** 3
        m = (L - .1055613458 * a - .0638541728 * b) ** 3
        s = (L - .0894841775 * a - 1.291485548 * b) ** 3
        c = (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s,
             -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
             -.0041960863 * l - .7034186147 * m + 1.707614701 * s)
        if all(-.001 <= x <= 1.001 for x in c):
            gamma = (12.92 * max(x, 0) if x <= .0031308 else 1.055 * x ** (1 / 2.4) - .055 for x in c)
            return "#" + "".join(f"{round(255 * min(1, max(0, x))):02X}" for x in gamma)
        C -= .004


def acento(a):
    """Colores de un dulce, y los tokens de texto que cambian sobre su fondo."""
    H, L, C = a["matiz"], a["claridad"], a["croma"]
    fondo = a.get("fondo") or oklch(L, C, H)
    oscuro = L < .5
    tinta = P["cream/accent"] if oscuro else P["berry/900"]
    suave = P["berry/200"] if oscuro else P["rose/ink"]
    enlace = tinta if oscuro else P["berry/700"]
    color = {
        "fondo": fondo,
        "figura": oklch(.42, .085, H) if oscuro else oklch(L - .085, C * 1.45, H),
        "figura-clara": oklch(.52, .09, H) if oscuro else oklch(min(.965, L + .062), C * .5, H),
        "tinta": tinta,
        "tinta-suave": suave,
        "sombra": oklch(.18, .05, H) if oscuro else oklch(.42, .09, H),
    }
    texto = {
        "text/on-surface/default": tinta,
        "text/on-surface/subtle/default": suave,
        "text/link/default": enlace,
        "text/link/hover": P["milk/0"] if oscuro else tinta,
        "text/danger/default": enlace,
        "border/action/strong/focus": tinta,
    }
    return color, texto


A = {n: acento(a) for n, a in T["accent"].items()}


def var(ruta):
    return "--" + ruta.replace("/", "-")


def bloque(selector, pares, sangria=""):
    return f"{sangria}{selector} {{\n" + "".join(f"{sangria}  {k}: {v};\n" for k, v in pares) + sangria + "}"


def letra(t, tam):
    return f"{t['weight']} {t[tam] / 16:g}rem/{t['line-height']} {LETRAS[t['family']]}"


def genera():
    semantica = lambda i: [(var(k), f"var({var(x[i])})") for k, x in S.items()]
    nube = lambda i: [(f"--cloud-{k}", x[i]) for k, x in NUBE.items()]
    base = [(var(k), x.lower()) for k, x in P.items()]
    base += [(f"--accent-{k}", x.lower()) for k, x in A["nata"][0].items()]
    base += [(var(f"type/{k}"), letra(t, "lg")) for k, t in T["type"].items()]
    base += [(var(k), x) for k, x in T["dimension"].items()]
    movil = [(var(f"type/{k}"), letra(t, "sm")) for k, t in T["type"].items() if t["lg"] != t["sm"]]
    partes = [
        "/* Generado por tokens.py desde tokens.json. No editar a mano. */",
        bloque(":root", base),
        "@media (max-width: 860px) {\n" + bloque(":root", movil, "  ") + "\n}",
        '/* Franja fresa: data-theme="on-brand" en la sección */\n'
        + bloque('[data-theme="on-brand"]', semantica(1) + nube(1) + [("--accent-sombra", "var(--berry-900)")]),
        "/* Tema claro: la página y todas las cajas blancas */\n"
        + bloque(f":root, {PAPEL}", semantica(0) + nube(0)),
        "/* Un color por dulce: data-accent en la sección */\n" + "\n".join(
            bloque(f'[data-accent="{n}"]', [(f"--accent-{k}", x.lower()) for k, x in color.items()]
                   + [(var(k), x.lower()) for k, x in texto.items()])
            for n, (color, texto) in A.items()),
    ]
    return "\n\n".join(partes) + "\n"


def contraste():
    pruebas = [(f"{m}  {a} / {b}", P[S[a][m != "default"]], P[S[b][m != "default"]], mn) for a, b, m, mn in T["pairs"]]
    for n, (c, t) in A.items():
        f = c["fondo"]
        pruebas += [(f"{n}  tinta", c["tinta"], f, 7), (f"{n}  tinta-suave", c["tinta-suave"], f, 4.5),
                    (f"{n}  tinta sobre figura", c["tinta"], c["figura"], 4.5)]
        pruebas += [(f"{n}  {k}", x, f, 3 if k.startswith("border") else 4.5) for k, x in t.items()]
    fallos = [(q, ratio(a, b), mn) for q, a, b, mn in pruebas if ratio(a, b) < mn]
    for q, r, mn in fallos:
        print(f"NO {r:.2f} < {mn}  {q}")
    print(f"Contraste: {len(pruebas)} pares, {len(fallos)} fallos")
    return bool(fallos)


css, destino = genera(), AQUI / "tokens.css"
viejo = "--check" in sys.argv and (not destino.exists() or destino.read_text("utf-8") != css)
if viejo:
    print("tokens.css no está al día: ejecuta python3 rediseno/sistema/tokens.py")
elif "--check" not in sys.argv:
    destino.write_text(css, "utf-8")
sys.exit(contraste() or viejo)
