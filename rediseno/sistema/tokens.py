#!/usr/bin/env python3
"""Genera tokens.css a partir de tokens.json y comprueba el contraste WCAG 2.2 AA.

  python3 rediseno/sistema/tokens.py           escribe tokens.css
  python3 rediseno/sistema/tokens.py --check   falla si tokens.css no está al día

Un dulce nuevo es una línea en "accent" de tokens.json: matiz, claridad y croma (OKLCH).
De ahí salen el fondo, las figuras, la tinta, la sombra, la masa de la nube y el botón.
Para afinarlo: "fondo", "masa", "accion" y "viva" fijan ese color, en hexadecimal o [L, C, H];
"canto" es la fuerza de la sombra interior de la letra de nube.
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
    "strong-low": ("color-mix(in srgb, color-mix(in srgb, var(--background-action-strong-pressed), #000 40%) 60%, transparent)", "rgb(181 32 46 / .5)"),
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


def tono(x):
    return x if isinstance(x, str) else oklch(*x)


def esquema(a, color, oscuro):
    """Material de la nube (letra y opción elegida) y botón principal, en el color del dulce."""
    H, blanco, tinta = a["matiz"], "#FFFFFF", P["berry/900"]
    m = a.get("masa", (.56, .085, H) if oscuro else (.70, .13, H))
    masa = tono(m)
    if isinstance(m, str):  # nata: blanca, con canto rosado
        claro, canto = blanco, oklch(.60, .10, 28)
    else:
        L, C, h = m
        claro = oklch(min(.97, L + .24), C * .55, h + 4)
        canto = oklch(.16 if oscuro else L - .30, C * .8, h - 8)
    color |= {"viva": tono(a.get("viva", (.64, .12, H))), "masa": masa, "masa-luz": claro, "masa-borde": canto,
              "masa-texto": tinta if ratio(tinta, masa) >= 4.5 else blanco}
    x = a.get("accion", "#F6DDCF" if oscuro else (.47, .11, H))
    if oscuro:  # sobre oscuro el botón es crema; en caja blanca, del color del fondo
        accion, pasar, pulsar, texto = x, P["cream/accent"], "#E3BFAB", color["fondo"]
        papel = (color["fondo"], color["figura"], color["sombra"], P["cream/accent"])
    else:
        if isinstance(x, str):
            accion, pasar, pulsar = x, P["berry/550"], P["berry/700"]
        else:
            L, C, h = x
            while ratio(oklch(L, C, h), blanco) < 4.8:
                L -= .005
            accion, pasar, pulsar = oklch(L, C, h), oklch(L - .035, C, h), oklch(L - .12, C * .9, h)
        texto = blanco
        papel = (accion, pasar, pulsar, texto)
    claves = ("accion", "accion-pasar", "accion-pulsar", "accion-texto")
    color |= dict(zip(claves, (accion, pasar, pulsar, texto)))
    color |= dict(zip((k.replace("accion", "papel") for k in claves), papel))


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
        "marca": tinta if oscuro else next(P[b] for b in ("berry/500", "berry/550", "berry/700") if ratio(P[b], fondo) >= 4.5),
        "sombra": oklch(.18, .05, H) if oscuro else oklch(.42, .09, H),
    }
    esquema(a, color, oscuro)
    texto = {
        "text/on-surface/default": tinta,
        "text/on-surface/subtle/default": suave,
        "text/link/default": enlace,
        "text/link/hover": P["milk/0"] if oscuro else tinta,
        "text/danger/default": enlace,
        "text/brand/default": color["marca"],
        "border/action/strong/focus": tinta,
    }
    return color, texto


A = {n: acento(a) for n, a in T["accent"].items()}


ACCION = [(k, x[0]) for k, x in S.items() if x[0].startswith("accent/")]


def valor(ruta, dulce="nata"):
    return A[dulce][0][ruta[7:]] if ruta.startswith("accent/") else P[ruta]


def var(ruta):
    return "--" + ruta.replace("/", "-")


def bloque(selector, pares, sangria=""):
    return f"{sangria}{selector} {{\n" + "".join(f"{sangria}  {k}: {v};\n" for k, v in pares) + sangria + "}"


def letra(t, tam):
    return f"{t['weight']} {t[tam] / 16:g}rem/{t['line-height']} {LETRAS[t['family']]}"


def genera():
    semantica = lambda i: [(var(k), f"var({var(x[i])})") for k, x in S.items()]
    nube = lambda i: [(f"--cloud-{k}", x[i]) for k, x in NUBE.items()]
    colores = lambda n: [(f"--accent-{k}", x.lower()) for k, x in A[n][0].items()] + [("--accent-canto", T["accent"][n].get("canto", .7))]
    accion = [(var(k), f"var({var(x)})") for k, x in ACCION]
    # En caja blanca el botón usa la versión para papel, que solo cambia en los dulces oscuros
    papel = [(k, v.replace("--accent-accion", "--accent-papel")) for k, v in semantica(0)]
    base = [(var(k), x.lower()) for k, x in P.items()]
    base += colores("nata")
    base += [(var(f"type/{k}"), letra(t, "lg")) for k, t in T["type"].items()]
    base += [(var(k), x) for k, x in T["dimension"].items()]
    movil = [(var(f"type/{k}"), letra(t, "sm")) for k, t in T["type"].items() if t["lg"] != t["sm"]]
    partes = [
        "/* Generado por tokens.py desde tokens.json. No editar a mano. */",
        bloque(":root", base + semantica(0) + nube(0)),
        "@media (max-width: 860px) {\n" + bloque(":root", movil, "  ") + "\n}",
        "/* Un color por dulce: data-accent en la sección */\n" + "\n".join(
            bloque(f'[data-accent="{n}"]', colores(n) + [(var(k), x.lower()) for k, x in texto.items()])
            for n, (_, texto) in A.items()),
        bloque("[data-accent]", accion + [("--cloud-strong-low", NUBE["strong-low"][0])]),
        '/* Franja fresa: data-theme="on-brand" en la sección. Gana al color del dulce */\n'
        + bloque('[data-theme="on-brand"]', semantica(1) + nube(1) + [c for c in colores("nata") if "-accion" in c[0] or "-papel" in c[0]] + [("--accent-sombra", "var(--berry-900)")]),
        "/* Cajas blancas: vuelven al tema claro y conservan el botón del dulce */\n"
        + bloque(PAPEL, papel + nube(0)),
    ]
    return "\n\n".join(partes) + "\n"


def contraste():
    pruebas = [(f"{m}  {a} / {b}", valor(S[a][m != "default"]), valor(S[b][m != "default"]), mn) for a, b, m, mn in T["pairs"]]
    for n, (c, t) in A.items():
        f = c["fondo"]
        pruebas += [(f"{n}  tinta", c["tinta"], f, 7), (f"{n}  tinta-suave", c["tinta-suave"], f, 4.5),
                    (f"{n}  tinta sobre figura", c["tinta"], c["figura"], 4.5)]
        pruebas += [(f"{n}  masa-texto / masa", c["masa-texto"], c["masa"], 4.5),
                    (f"{n}  canto de la nube", c["masa"] if T["accent"][n]["claridad"] < .5 else c["masa-borde"], f, 2 if T["accent"][n]["claridad"] < .5 else 3),
                    (f"{n}  botón / fondo", c["accion"], f, 3), (f"{n}  botón / caja blanca", c["papel"], "#FFFFFF", 4.5)]
        pruebas += [(f"{n}  texto / {v}{e}", c[v + "-texto"], c[v + e], 4.5) for v in ("accion", "papel") for e in ("", "-pasar", "-pulsar")]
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
