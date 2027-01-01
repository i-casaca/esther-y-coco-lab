#!/usr/bin/env python3
"""Genera tokens.css a partir de tokens.json y comprueba el contraste WCAG 2.2 AA.

  python3 rediseno/sistema/genera-tokens.py           escribe tokens.css
  python3 rediseno/sistema/genera-tokens.py --check   falla si tokens.css no está al día
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).parent
T = json.loads((AQUI / "tokens.json").read_text("utf-8"))
P, S, O, B = T["primitive"], T["semantic"], T["other"], T["breakpoint"]
ANCHO = B["lg"]["width"]


def var(ruta):
    return "--" + ruta.replace("/", "-")


def num(x):
    return f"{x:.4f}".rstrip("0").rstrip(".")


def rem(px):
    return f"{num(px / 16)}rem"


def fluido(sm, lg, unidad):
    """De sm a lg sin saltos; llega a lg en el ancho de diseño de escritorio."""
    return f"clamp({unidad(sm)}, {num(lg / ANCHO * 100)}vw, {unidad(lg)})"


def bloque(selector, lineas, sangria=""):
    cuerpo = "\n".join(f"{sangria}  {a}: {b};" for a, b in lineas)
    return f"{sangria}{selector} {{\n{cuerpo}\n{sangria}}}"


def genera():
    base = [(var(k), v) for k, v in P.items()]
    base += [(var(f"space/{n}"), f"{n}px" if n else "0") for n in O["space"]]
    for grupo in ("border/radius", "border/width"):
        base += [(var(f"{grupo}/{k}"), f"{v}px" if v else "0") for k, v in O[grupo].items()]
    base += [(var(k), v) for k, v in T["provisional"].items() if not k.startswith("_")]
    base.append((var("opacity/pattern"), O["opacity/pattern"]))
    f = O["font/family"]
    base.append((var("font/family/heading"), f'"{f["heading"]}", "Cooper Black", serif'))
    base.append((var("font/family/body"), f'"{f["body"]}", system-ui, sans-serif'))
    base += [(var(f"motion/duration/{k}"), f"{v}ms") for k, v in O["motion/duration"].items()]
    base += [(var(f"motion/easing/{k}"), v) for k, v in O["motion/easing"].items()]

    sm, lg = B["sm"], B["lg"]
    px = lambda x: f"{x}px"
    for k in ("margin", "gutter", "section"):
        base.append((var(f"layout/{k}"), fluido(sm[k], lg[k], px)))
    base.append((var("layout/columns"), sm["columns"]))

    escritorio = [(var("layout/columns"), lg["columns"])]
    for k, t in T["type"].items():
        v = var(f"type/{k}")
        (a, la), (b, lb) = t["sm"], t["lg"]
        base.append((f"{v}-weight", t["weight"]))
        if b - a > 4:  # titulares: fluidos, con interlínea proporcional
            base.append((f"{v}-size", fluido(a, b, rem)))
            base.append((f"{v}-line-height", num(lb / b)))
        else:
            base.append((f"{v}-size", rem(a)))
            base.append((f"{v}-line-height", rem(la)))
            if (a, la) != (b, lb):
                escritorio += [(f"{v}-size", rem(b)), (f"{v}-line-height", rem(lb))]

    modo = lambda i: [(var(k), f"var({var(v[i])})") for k, v in S.items()]
    return "\n\n".join([
        "/* Generado por genera-tokens.py desde tokens.json. No editar a mano. */",
        bloque(":root", base),
        "@media (min-width: 768px) {\n" + bloque(":root", escritorio, "  ") + "\n}",
        bloque(':root,\n[data-mode="default"]', modo(0)),
        "/* Zona sobre fresa: poner data-mode en el contenedor */\n"
        + bloque('[data-mode="on-brand"]', modo(1)),
    ]) + "\n"


def luz(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contraste():
    fallos = 0
    for fg, bg, modo, minimo in T["pairs"]:
        i = 0 if modo == "default" else 1
        b, a = sorted((luz(P[S[fg][i]]), luz(P[S[bg][i]])))
        r = (a + .05) / (b + .05)
        if r < minimo:
            fallos += 1
            print(f"NO {r:.2f} < {minimo}  {modo}  {fg} / {bg}")
    print(f"Contraste: {len(T['pairs'])} pares, {fallos} fallos")
    return fallos


css, destino = genera(), AQUI / "tokens.css"
if "--check" in sys.argv:
    viejo = not destino.exists() or destino.read_text("utf-8") != css
    if viejo:
        print("tokens.css no está al día: ejecuta python3 rediseno/sistema/genera-tokens.py")
else:
    destino.write_text(css, "utf-8")
    viejo = False
sys.exit(bool(contraste()) or viejo)
