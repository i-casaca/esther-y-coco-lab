# Texturas de la masa: color y relieve de la corteza (u: vuelta al aro, v: vuelta a la sección).
# Uso: python corteza.py CARPETA_SALIDA   (numpy, scipy, pillow)
import numpy as np, sys
from PIL import Image
from scipy.ndimage import gaussian_filter
out = sys.argv[1]; W, H = 3072, 1024; T = 2 * np.pi
rng = np.random.default_rng(6)
G = rng.normal(size=(4096, 3)); G /= np.linalg.norm(G, axis=1, keepdims=True); P = rng.permutation(4096)
def ruido(p):
    i = np.floor(p).astype(int); f = p - i; s = f * f * f * (f * (f * 6 - 15) + 10); r = 0
    for c in range(8):
        o = np.array([c & 1, c >> 1 & 1, c >> 2 & 1]); q = i + o
        g = G[P[(P[(P[q[..., 0] & 4095] + q[..., 1]) & 4095] + q[..., 2]) & 4095]]
        w = np.prod(np.where(o, s, 1 - s), -1); r = r + w * np.sum(g * (f - o), -1)
    return r.astype('f4')
def fbm(p, n): return sum(ruido(p * 2 ** k + k * 7.3) * .5 ** k for k in range(n))
u, v = np.meshgrid((np.arange(W) + .5) / W * T, (np.arange(H) + .5) / H * T)
c, s = np.cos(v), np.sin(v)
pos = np.stack([(1.5 + .72 * c) * np.cos(u), .62 * s, (1.5 + .72 * c) * np.sin(u)], -1)
aro = np.stack([np.cos(u) * 1.5, np.sin(u) * 1.5, c * .18 + s * .1], -1)          # estirado a lo largo de la sección
paso = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
grande, medio, fino = fbm(pos * 1.7 + 3, 4), fbm(pos * 6 + 9, 4), fbm(pos * 26, 3)
estrias = fbm(aro * 15 + 5, 3)                                                      # tirantez de la masa en los lados
lado = paso(.95, .25, np.abs(s))
poros = np.clip(ruido(pos * 46) - .33, 0, 1) * paso(.1, .5, ruido(pos * 5 + 2) + .35)
arruga = 1 - np.abs(ruido(pos * np.array([9, 9, 9]) + medio[..., None] * .9)) * 7
arruga = np.clip(arruga, 0, 1) ** 2 * paso(0, .35, medio + .1)
bulto = fbm(pos * 3.4 + 21, 3)                                                       # abolladuras amplias de la fermentación
ampolla = paso(.24, .52, ruido(pos * 19 + 4)) * paso(-.1, .3, ruido(pos * 3 + 8) + s * .25)   # ampollas de la pintura de huevo
grieta = np.clip(1 - np.abs(ruido(pos * np.array([5, 13, 5]) + medio[..., None] * 1.3)) * 11, 0, 1) ** 1.6 * paso(.02, .4, bulto + lado * .25)
alt = .034 * bulto + .019 * medio + .0052 * fino + .006 * estrias * lado + .012 * ampolla - .05 * poros - .008 * arruga - .013 * grieta
# Color: horno de arriba abajo, más claro por dentro y en la franja del corte
dentro = np.clip(-c, 0, 1)
tono = s + grande * .7 + bulto * .3 + medio * .12 - dentro * .30 + estrias * .06 * lado
lin = lambda h: (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255.) ** 2.2
K = [lin(h) for h in ('#efbf6a', '#d48a33', '#a9571b', '#74300f', '#4c1b0a')]
col = K[0] * np.ones((H, W, 1))
for k, (a, b, m) in enumerate([(-.25, .3, 1), (.15, .75, 1), (.6, 1.15, .95), (1.05, 1.55, .8)]): t = (paso(a, b, tono) * m)[..., None]; col = col * (1 - t) + K[k + 1] * t
abajo = (paso(-.25, -.9, s) * .8)[..., None]; col = col * (1 - abajo) + K[2] * abajo
hueco = alt - gaussian_filter(alt, (9, 14), mode='wrap')                              # los hondos se tuestan, los altos brillan
col *= (1 + .10 * fino - .30 * arruga - .42 * grieta - 1.9 * poros + .10 * ampolla + np.clip(hueco * 22, -.3, .16))[..., None]
col = np.clip(col, 0, 1) ** 1.12
Image.fromarray((col ** (1 / 2.2) * 255).astype('uint8')).resize((2048, 683), 3).save(out + '/corteza-color.webp', quality=86)
# Relieve a normales, con la escala real de cada eje
du = (np.roll(alt, -1, 1) - np.roll(alt, 1, 1)) / (2 * T / W * (1.5 + .72 * c)); dv = (np.roll(alt, -1, 0) - np.roll(alt, 1, 0)) / (2 * T / H * .68)
n = np.stack([-du, -dv, np.ones_like(du)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
Image.fromarray(((n * .5 + .5) * 255).round().astype('uint8')).save(out + '/corteza-normal.webp', quality=88)
# Miga: alveolos de varios tamaños
S = 768; x, y = np.meshgrid(np.arange(S) / S, np.arange(S) / S); h = np.zeros((S, S), 'f4')
for r0, m in ((.030, 60), (.015, 420), (.007, 1900)):
    for _ in range(m):
        cx, cy, r, e, a = rng.random(), rng.random(), r0 * rng.uniform(.5, 1.3), rng.uniform(.45, .9), rng.normal() * .5
        dx = (x - cx + .5) % 1 - .5; dy = (y - cy + .5) % 1 - .5; b = (np.abs(dx) < r * 1.5) & (np.abs(dy) < r * 1.5)
        X, Y = dx[b] * np.cos(a) + dy[b] * np.sin(a), -dx[b] * np.sin(a) + dy[b] * np.cos(a); d = np.sqrt(X ** 2 + (Y / e) ** 2) / r
        h[b] = np.minimum(h[b], -np.sqrt(np.clip(1 - d * d, 0, 1)) * (r / .03) ** .6)
h += rng.normal(size=(S, S)) * .03
m = np.clip(-h, 0, 1)[..., None]; col = lin('#f4d795') * (1 - m) + lin('#b9792f') * m; col *= 1 + rng.normal(size=(S, S, 1)) * .04
Image.fromarray((np.clip(col, 0, 1) ** (1 / 2.2) * 255).astype('uint8')).save(out + '/miga-color.webp', quality=80)
dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 2.2; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 2.2
n = np.stack([-dx, dy, np.ones_like(dx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True)
Image.fromarray(((n * .5 + .5) * 255).astype('uint8')).save(out + '/miga-normal.webp', quality=82)
