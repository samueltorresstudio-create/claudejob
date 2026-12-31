# genera_tex110.py — TEXTURAS DEL ACABADO del 109, hechas aquí con numpy (nada descargado): python3 genera_tex110.py [nombre,nombre] → tex/*.webp y tex110.js (las lleva dentro en base64, para que sync.sh las copie)
# Todas las de suelo y materiales repiten sin costura. *_n = relieve (mapa de normales). nube* = cúmulos de verdad, marchando rayos por un volumen.
import numpy as np, os, sys, io, base64, math
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
A = os.path.dirname(os.path.abspath(__file__)); T = A + '/tex'; os.makedirs(T, exist_ok=True); solo = sys.argv[1].split(',') if len(sys.argv) > 1 and sys.argv[1] else None
R = np.random.default_rng(109)
def hexa(c): return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float) / 255
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def norm(x): lo, hi = np.percentile(x, .5), np.percentile(x, 99.5); return np.clip((x - lo) / (hi - lo), 0, 1)
def ruido(h, w, f, be=1.0, sx=1., sy=1., s=None):      # ruido repetible con espectro: f = frecuencia principal (ciclos por baldosa), be = caída
    r = s or R; n = np.fft.fft2(r.normal(size=(h, w))); fy = np.fft.fftfreq(h)[:, None] * h * sy; fx = np.fft.fftfreq(w)[None] * w * sx; q = np.hypot(fx, fy); m = 1 / (1 + (q / f) ** 2) ** (be + .5); m[0, 0] = 0; return norm(np.fft.ifft2(n * m).real)
def banda(h, w, f0, f1): n = np.fft.fft2(R.normal(size=(h, w))); q = np.hypot(np.fft.fftfreq(h)[:, None] * h, np.fft.fftfreq(w)[None] * w); return norm(np.fft.ifft2(n * np.exp(-((np.log2(q + 1e-6) - math.log2((f0 * f1) ** .5)) / (math.log2(f1 / f0) / 2)) ** 2)).real)
def rampa(x, *cs): xs = [c[0] for c in cs]; C = np.array([hexa(c[1]) for c in cs]); return np.stack([np.interp(x, xs, C[:, k]) for k in range(3)], -1)
def mez(a, b, k): return a * (1 - k[..., None]) + b * k[..., None]
def normales(hh, f): gx = (np.roll(hh, -1, 1) - np.roll(hh, 1, 1)) * f; gy = (np.roll(hh, -1, 0) - np.roll(hh, 1, 0)) * f; n = np.stack([-gx, gy, np.ones_like(hh)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * .5 + .5
def guarda(n, a, q=86): Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')).save(f'{T}/{n}.webp', quality=q, method=4, alpha_quality=92); print(n, a.shape, os.path.getsize(f'{T}/{n}.webp') // 1024, 'KB', flush=True)
def cantos(h, w, n, r0, r1, irr=.25):      # piedrecitas: altura (0..1) y qué piedra es cada punto
    H = np.zeros((h, w)); ID = np.zeros((h, w), int)
    for i in range(n):
        r = r0 + (r1 - r0) * R.random() ** 2.2; cx, cy = R.random() * w, R.random() * h; m = int(r * 1.5) + 2; yy, xx = np.mgrid[-m:m + 1, -m:m + 1]; an = np.arctan2(yy, xx); f = R.random(3) * 6.3; rr = r * (1 + irr * (.6 * np.sin(2 * an + f[0]) + .4 * np.sin(3 * an + f[1]) + .3 * np.sin(5 * an + f[2]))); d = np.hypot(xx, yy * (1 + .35 * R.random())) / rr
        b = np.clip(1 - d ** 2.4, 0, 1) * (.4 + .6 * r / r1); I = (yy + int(cy)) % h, (xx + int(cx)) % w; g = b > H[I]; H[I] = np.where(g, b, H[I]); ID[I] = np.where(g, i + 1, ID[I])
    return H, ID
def tierra():
    n = 1024; a, b, c = ruido(n, n, 3, 1.1), ruido(n, n, 14, .8), banda(n, n, 60, 160); g, idg = cantos(n, n, 900, 2, 7); p, idp = cantos(n, n, 26, 5, 12); t = .5 * a + .3 * b + .2 * c
    col = rampa(t, (0, '#6f5231'), (.35, '#a07c4c'), (.6, '#c2a06a'), (1, '#e4cb9a')); col *= (.90 + .20 * c)[..., None]
    q = R.random(901)[idg]; col = mez(col, rampa(q, (0, '#7d5e3c'), (.5, '#ccaa78'), (1, '#efdcb6')), (g > .05) * .85); q = R.random(61)[idp]; col = mez(col, rampa(q, (0, '#b9a48c'), (.5, '#dccab0'), (1, '#f2e6d2')) * (.75 + .25 * p[..., None]), (p > .04) * 1.)
    s = np.clip(ndi.shift(np.maximum(g * .5, p), (5, -5), mode='wrap') - np.maximum(g * .5, p) - .05, 0, 1); col *= (1 - .45 * ss(0, .3, s))[..., None]
    h = .9 * a + .5 * b + .10 * c + .28 * g + 1.0 * p; guarda('tierra', col); guarda('tierra_n', normales(h * 7, 1.6), 84)
def hierba():
    n = 1024; a, b, c = ruido(n, n, 4, 1.), ruido(n, n, 22, .7), banda(n, n, 80, 220); t = .4 * a + .3 * b + .3 * c; col = rampa(t, (0, '#1f3f0c'), (.4, '#3f7216'), (.7, '#639a24'), (1, '#94bc3a')); im = Image.fromarray((col * 255).astype('uint8')); d = ImageDraw.Draw(im)
    for i in range(9000):
        x, y, l, an = R.random() * n, R.random() * n, 8 + R.random() * 20, -1.57 + R.normal() * .7; c1 = [(38, 78, 16), (92, 142, 34), (140, 178, 58), (62, 112, 24), (176, 178, 80)][int(R.random() * 4.25)]
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                if -30 < x + ox < n + 30 and -30 < y + oy < n + 30: d.line([x + ox, y + oy, x + ox + math.cos(an) * l, y + oy + math.sin(an) * l], fill=c1, width=2 if i % 3 else 3)
    e = np.asarray(im, float) / 255; guarda('hierba', e); guarda('hierba_n', normales(ndi.gaussian_filter(e.mean(-1), .8, mode='wrap') * 9, .8), 80)
def asfalto():
    n = 1024; a, b = ruido(n, n, 3, 1.2), banda(n, n, 100, 260); g, idg = cantos(n, n, 5200, 2, 5.5, .35); q = R.random(5201)[idg]; col = rampa(.55 * a + .45 * b, (0, '#5b5d6b'), (.5, '#747786'), (1, '#8f92a0')); col = mez(col, rampa(q, (0, '#50525f'), (.45, '#8d8f9b'), (.85, '#b9b8ba'), (1, '#d8d0c4')), (g > .1) * .75); s = np.clip(ndi.shift(g, (2, -2), mode='wrap') - g, 0, 1); col *= (1 - .40 * s)[..., None]
    guarda('asfalto', col); guarda('asfalto_n', normales(g * 2.2 + .5 * b + a, 1.1), 82)
def madera():      # 4 tablas de una tirada (cada cuarto de alto, una tabla): veta larga, nudos, grietas de testa
    w, h = 2048, 1024; O = np.zeros((h, w, 3)); HH = np.zeros((h, w)); q = h // 4; y, x = np.mgrid[0:q, 0:w].astype(float); PAL = [('#7c4218', '#b8702f', '#dd9a50'), ('#8a4e20', '#c98440', '#eeb46a'), ('#6b3713', '#a35f28', '#cc8843'), ('#83481c', '#bf7a38', '#e6a75c')]
    for k in range(4):
        d = 26 * ruido(q, w, 2, 1.3, 1., .15) + 9 * ruido(q, w, 7, 1., 1., .3); nu = np.zeros_like(x)
        for _ in range(3):
            cx, cy = R.random() * w, q * (.2 + .6 * R.random()); dx = (x - cx + w / 2) % w - w / 2; r = np.hypot(dx / 2.6, y - cy); d += 34 * np.exp(-(r / 26) ** 2) * np.sign(y - cy + .01); nu = np.maximum(nu, np.exp(-(r / 8) ** 2))
        v = .5 + .5 * np.sin((y + d) * .30 + 5 * ruido(q, w, 3, 1.)); fi = ruido(q, w, 90, .6, .06, 1.); t = np.clip(.45 * v + .55 * fi, 0, 1); col = rampa(t, (0, PAL[k][0]), (.45, PAL[k][1]), (1, PAL[k][2])); col = mez(col, np.broadcast_to(hexa('#4a2610'), col.shape), nu * .8)
        gr = (ruido(q, w, 60, .5, .03, 1.) > .90) * ruido(q, w, 5, 1.); col *= (1 - .45 * np.clip(gr * 1.6, 0, 1))[..., None]; e = np.minimum(y, q - 1 - y); col *= (.55 + .45 * ss(0, 9, e))[..., None]; col = mez(col, np.broadcast_to(hexa('#f0c890'), col.shape), .35 * np.exp(-((e - 11) / 4) ** 2) * ruido(q, w, 30, .8, .2, 1.))
        O[k * q:(k + 1) * q] = col; HH[k * q:(k + 1) * q] = .55 * t - .8 * np.clip(gr * 1.5, 0, 1) - .4 * nu + 1.8 * ss(0, 14, e)
    guarda('madera', O); guarda('madera_n', normales(HH * 4, .8), 82)
def desgaste():      # R = óxido y desconchones (manchas de borde vivo) · G = polvo y mugre suave · B = arañazos y grano
    n = 1024; a, b, c = ruido(n, n, 5, .9), ruido(n, n, 26, .6), banda(n, n, 60, 200); ox = np.clip(.62 * a + .26 * b + .12 * c, 0, 1); im = Image.new('L', (n, n)); d = ImageDraw.Draw(im)
    for i in range(260): x, y, an, l = R.random() * n, R.random() * n, R.normal() * .35, 20 + 120 * R.random() ** 2; d.line([x, y, x + math.cos(an) * l, y + math.sin(an) * l], fill=int(80 + 175 * R.random()), width=1 + (i % 4 == 0))
    guarda('desgaste', np.stack([norm(ox), ruido(n, n, 7, 1.), np.clip(np.asarray(im) / 255. * .6 + .4 * c, 0, 1)], -1), 90)
def patata():      # piel dorada: moteado, redecilla, ojos con su ceja, tierra pegada. Se envuelve a lo largo (u = vuelta, v = de punta a punta)
    w, h = 1024, 512; a, b, c, f = ruido(h, w, 3, 1.1), ruido(h, w, 16, .7), banda(h, w, 50, 150), banda(h, w, 18, 60); col = rampa(.5 * a + .3 * b + .2 * c, (0, '#b98a4c'), (.35, '#d8ae6a'), (.65, '#eaca8c'), (1, '#f8e4b4')); red = np.abs(f - .5) * 2; col *= (1 - .20 * (1 - ss(0, .16, red)) * ss(.35, .7, b))[..., None]; HH = .5 * a + .22 * b + .05 * c
    yy, xx = np.mgrid[0:h, 0:w].astype(float); X0 = []
    for i in range(15):
        for _ in range(60):
            cx, cy = R.random() * w, h * (.14 + .72 * R.random())
            if all(math.hypot((cx - u + w / 2) % w - w / 2, cy - v) > 95 for u, v in X0): break
        X0.append((cx, cy)); s = 15 + 9 * R.random(); an = R.normal() * .5; dx = (xx - cx + w / 2) % w - w / 2; dy = yy - cy; u = dx * math.cos(an) + dy * math.sin(an); v = -dx * math.sin(an) + dy * math.cos(an); r = np.hypot(u / 1.5, v) / s; HH -= .55 * np.exp(-(r / .8) ** 2); arc = np.exp(-((v + .22 * s - .010 * u * u / s * 2) / (s * .13)) ** 2) * np.exp(-(u / (s * .95)) ** 2); col = mez(col, np.broadcast_to(hexa('#6b3d14'), col.shape), np.clip(arc * .95, 0, 1)); col = mez(col, np.broadcast_to(hexa('#a8763c'), col.shape), .45 * np.exp(-(r / .75) ** 2)); col = mez(col, np.broadcast_to(hexa('#ffe6a6'), col.shape), .35 * np.exp(-((r - 1.25) / .3) ** 2) * (v > 0)); HH -= .35 * arc
    for i in range(380): cx, cy, s = R.random() * w, R.random() * h, 1.2 + 1.8 * R.random(); m = 6; ys, xs = np.mgrid[-m:m + 1, -m:m + 1]; I = np.clip(ys + int(cy), 0, h - 1), (xs + int(cx)) % w; k = np.exp(-(np.hypot(xs, ys) / s) ** 2) * .7; col[I] = mez(col[I], np.broadcast_to(hexa('#8a531c'), k.shape + (3,)), k); HH[I] -= .10 * k
    ti = ss(.63, .76, .55 * ruido(h, w, 4, .9) + .45 * ruido(h, w, 30, .6)); col = mez(col, rampa(c, (0, '#4d2f18'), (1, '#8a5a30')), ti * .85); HH += .16 * ti * (.5 + c); guarda('patata', col, 90); guarda('patata_n', normales(HH * 9, 1.), 86)
def hojas(n, cols, N, lg, an, rmax, sep=1.):      # racimo de hojas con su nervio y su lado claro, sobre transparente
    S = 1536; im = Image.new('RGBA', (S, S), tuple(int(v * 255) for v in hexa(cols[0])) + (0,)); L = sorted([(R.random() ** .55 * rmax, R.random() * 6.283) for _ in range(N)], key=lambda q: -q[0])
    for i, (r, a) in enumerate(L):
        x, y = S / 2 + r * S * math.cos(a), S / 2 + r * S * math.sin(a); t = a + R.normal() * .75; l = lg * S * (.7 + .6 * R.random()); w = l * an * (.7 + .5 * R.random()); k = i / N; c = hexa(cols[min(len(cols) - 1, int(k * len(cols) * .8 + R.random() * 1.6))]) * (.62 + .45 * k); ct, st = math.cos(t), math.sin(t); f = lambda u, v: (x + u * ct - v * st, y + u * st + v * ct)
        P = [f(l * (j / 10), w * .5 * math.sin(math.pi * (j / 10) ** .8)) for j in range(11)]; Q = [f(l * (j / 10), -w * .5 * math.sin(math.pi * (j / 10) ** .8)) for j in range(10, -1, -1)]; d = ImageDraw.Draw(im); C = lambda k: tuple(int(max(0, min(1, v * k)) * 255) for v in c) + (255,)
        d.polygon(P + Q, fill=C(.86)); d.polygon(P + [f(0, 0)], fill=C(1.14)); d.line([f(0, 0), f(l * .95, 0)], fill=C(1.35), width=max(2, int(S / 400)))
    b = np.asarray(im.resize((512, 512), Image.LANCZOS), float) / 255; al = b[..., 3]; rgb = b[..., :3]; m = al > .4; ix = ndi.distance_transform_edt(~m, return_distances=False, return_indices=True); rgb = rgb[ix[0], ix[1]]; guarda(n, np.dstack([rgb, al]), 88)
def olivo(): hojas('olivo', ['#4d6b3a', '#6f8f4c', '#90ad68', '#b6c98e', '#d3dcb4'], 620, .085, .27, .41)
def encina(): hojas('encina', ['#1f4a18', '#2f6a1e', '#478a24', '#69a830', '#97c64a'], 400, .098, .60, .40)
def vid():      # hoja de parra: cinco lóbulos con dientes y sus nervios
    S = 1536; im = Image.new('RGBA', (S, S), (43, 92, 24, 0)); cols = ['#255516', '#387a1e', '#579c2a', '#7fbb3c']; L = sorted([(R.random() ** .6 * .36, R.random() * 6.283) for _ in range(46)], key=lambda q: -q[0]); LO = [(0, 1.), (1.0, .86), (-1.0, .86), (2.05, .62), (-2.05, .62)]
    for i, (r, a) in enumerate(L):
        x, y = S / 2 + r * S * math.cos(a), S / 2 + r * S * math.sin(a); t = a + R.normal() * .7; l = S * (.095 + .055 * R.random()); k = i / len(L); c = hexa(cols[min(3, int(k * 3.2 + R.random()))]) * (.66 + .42 * k); C = lambda q: tuple(int(max(0, min(1, v * q)) * 255) for v in c) + (255,); d = ImageDraw.Draw(im); P = []
        for j in range(91):
            f = -math.pi + j / 90 * 2 * math.pi; q = max(h * math.exp(-((f - g) / .40) ** 2) for g, h in LO); q = .40 + .62 * q; q *= 1 + .06 * (1 if j % 4 < 2 else -1); q *= .35 + .65 * min(1, (math.pi - abs(f)) / .5); P.append((x + l * q * math.cos(f + t), y + l * q * math.sin(f + t)))
        d.polygon([(u + l * .07, v + l * .09) for u, v in P], fill=tuple(int(v * 255 * .42) for v in c) + (255,)); d.polygon(P[45:] + [P[0], (x, y)], fill=C(.90)); d.polygon(P[:46] + [(x, y)], fill=C(1.12))
        for g, h in LO: d.line([(x, y), (x + l * h * .9 * math.cos(g + t), y + l * h * .9 * math.sin(g + t))], fill=C(1.42), width=5)
    b = np.asarray(im.resize((512, 512), Image.LANCZOS), float) / 255; al = b[..., 3]; rgb = b[..., :3]; ix = ndi.distance_transform_edt(al <= .4, return_distances=False, return_indices=True); guarda('vid', np.dstack([rgb[ix[0], ix[1]], al]), 88)
def girasol():
    S = 1024; im = Image.new('RGBA', (S, S), (240, 170, 10, 0)); d = ImageDraw.Draw(im); c = S / 2
    for ca, (n, l, w, cs) in enumerate([(26, .47, .085, ['#e08a08', '#f0a010']), (24, .43, .080, ['#ffb812', '#ffc928']), (20, .36, .070, ['#ffd23a', '#ffc21c'])]):
        for i in range(n):
            a = 6.283 * (i + .5 * ca + .3 * R.random()) / n; L = l * S * (.92 + .12 * R.random()); W = w * S; f = lambda u, v: (c + u * math.cos(a) - v * math.sin(a), c + u * math.sin(a) + v * math.cos(a)); P = [f(L * (.3 + .7 * j / 9), W * .5 * math.sin(math.pi * (.18 + .82 * j / 9) ** 1.1)) for j in range(10)]; Q = [f(L * (.3 + .7 * j / 9), -W * .5 * math.sin(math.pi * (.18 + .82 * j / 9) ** 1.1)) for j in range(9, -1, -1)]; k = tuple(int(v * 255) for v in hexa(cs[i % 2])); d.polygon(P + Q, fill=k + (255,)); d.line([f(L * .3, 0), f(L * .9, 0)], fill=tuple(int(v * .82) for v in k) + (255,), width=4)
    for r, k in ((.215, '#4a2408'), (.20, '#6e3a10'), (.13, '#3a1c08'), (.09, '#57300f')): d.ellipse([c - r * S, c - r * S, c + r * S, c + r * S], fill=tuple(int(v * 255) for v in hexa(k)) + (255,))
    for i in range(420): q = i * 2.39996; r = .205 * S * (i / 420) ** .5; x, y = c + r * math.cos(q), c + r * math.sin(q); d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=[(150, 84, 24, 255), (52, 24, 8, 255), (190, 116, 34, 255)][i % 3])
    b = np.asarray(im.resize((256, 256), Image.LANCZOS), float) / 255; guarda('girasol', b, 90)
def grano(): n = 512; guarda('grano', np.stack([ruido(n, n, 4, 1.), ruido(n, n, 24, .7), banda(n, n, 40, 130)], -1), 92)
def nubes(cu=(0, 1, 2, 3)):
    from numba import njit, prange, set_num_threads; set_num_threads(2)
    @njit(parallel=True, fastmath=True, cache=True)
    def marcha(D, TR, AO, W, H):
        nz, ny, nx = D.shape; O = np.zeros((H, W, 4), np.float32)
        for j in prange(H):
            for i in range(W):
                x = i / W * (nx - 2); y = (1 - j / H) * (ny - 2); ix, iy = int(x), int(y); fx, fy = x - ix, y - iy; T = 1.; r = g = 0.
                for z in range(nz - 1, -1, -1):
                    d = (D[z, iy, ix] * (1 - fx) + D[z, iy, ix + 1] * fx) * (1 - fy) + (D[z, iy + 1, ix] * (1 - fx) + D[z, iy + 1, ix + 1] * fx) * fy
                    if d < .004: continue
                    a = 1 - math.exp(-d * .42); l = (TR[z, iy, ix] * (1 - fx) + TR[z, iy, ix + 1] * fx) * (1 - fy) + (TR[z, iy + 1, ix] * (1 - fx) + TR[z, iy + 1, ix + 1] * fx) * fy; o = (AO[z, iy, ix] * (1 - fx) + AO[z, iy, ix + 1] * fx) * (1 - fy) + (AO[z, iy + 1, ix] * (1 - fx) + AO[z, iy + 1, ix + 1] * fx) * fy; r += T * a * l; g += T * a * o; T *= 1 - a
                    if T < .01: break
                O[j, i, 0] = r; O[j, i, 1] = g; O[j, i, 2] = 1 - T
        return O
    for k in cu:
        r = np.random.default_rng(40 + k); nx, ny, nz = 340, 200, 150; Z, Y, X = np.mgrid[0:nz, 0:ny, 0:nx].astype(np.float32); D = np.full((nz, ny, nx), 9., np.float32); base = 26
        FO = [[(.5, .42, .40), (.30, .30, .27), (.70, .32, .29), (.16, .20, .16), (.86, .20, .15), (.42, .62, .24), (.60, .60, .22)], [(.38, .46, .40), (.62, .34, .30), (.80, .24, .20), (.18, .26, .22), (.34, .70, .22), (.52, .56, .22)], [(.62, .44, .38), (.38, .30, .28), (.18, .22, .18), (.84, .28, .20), (.66, .70, .22), (.50, .52, .24)], [(.5, .24, .22), (.28, .20, .18), (.72, .22, .20), (.12, .15, .11), (.89, .15, .11), (.42, .34, .18), (.62, .33, .17)]][k]
        B = []
        for x, y, q in FO:
            B.append((x * nx, base + y * (ny - base) * .82, nz / 2 + r.normal() * 8, q * 122));
            for _ in range(int(16 + q * 50)): a, e = r.random() * 6.283, r.random() * 1.45 - .22; s = q * 122 * (.26 + .30 * r.random()); R0 = q * 122 * .92; B.append((x * nx + R0 * math.cos(a) * math.cos(e), base + y * (ny - base) * .82 + R0 * math.sin(e), nz / 2 + R0 * math.sin(a) * math.cos(e) * .8, s))
        for x, y, z, s in B:
            x = min(nx - s - 12, max(s + 12, x)); y = min(ny - s - 8, y); z = min(nz - s * .9 - 3, max(s * .9 + 3, z)); m = int(s + 30); a = [slice(max(0, int(c) - m), int(c) + m) for c in (z, y, x)]; D[tuple(a)] = np.minimum(D[tuple(a)], (np.sqrt(((Z[tuple(a)] - z) / .9) ** 2 + (Y[tuple(a)] - y) ** 2 + (X[tuple(a)] - x) ** 2) - s) / 22)
        N = np.zeros_like(D)
        for f, am in ((9, .50), (19, .30), (40, .22), (80, .15)): c = r.random((max(2, nz * f // 300 + 2), max(2, ny * f // 300 + 2), max(2, nx * f // 300 + 2))).astype(np.float32); q = ndi.zoom(c, (nz / c.shape[0], ny / c.shape[1], nx / c.shape[2]), order=1 if f > 50 else 2)[:nz, :ny, :nx]; N += am * (1 - np.abs(q - .5) * 2.4)
        D = ss(.10, -.34, D - (N - .62) * .95).astype(np.float32); D *= ss(base - 9, base + 9, Y + 9 * (N - .6)); 
        L = np.array([-.74, .64, .16]); L /= np.linalg.norm(L); TA = np.zeros_like(D); P = D.copy()
        for q in range(1, 34): s = q * 3.0; TA += ndi.shift(D, (-L[2] * s, -L[1] * s, -L[0] * s), order=0 if q % 2 else 1) * 3.0 if q < 34 else 0
        TR = np.exp(-TA * .050) * .74 + .26 * np.exp(-TA * .010); AO = 1 - np.clip(ndi.gaussian_filter(D, 11) * 1.05, 0, 1) * .8; AO *= .72 + .28 * (Y - base) / (ny - base); TR = ndi.gaussian_filter(TR, .7)
        W, H = 1120, 660; O = marcha(D, TR.astype(np.float32), AO.astype(np.float32), W, H); al = O[..., 2]; q = np.maximum(al, 1e-3); l, o = O[..., 0] / q, O[..., 1] / q; l = norm(l * 1.0); som = rampa(np.clip(o, 0, 1), (0, '#7f8cc6'), (.5, '#a9b4e2'), (1, '#d3dcf4')); col = mez(som, np.broadcast_to(np.array([1., .965, .89]), som.shape), np.clip(ss(.10, 1.0, l) * (.55 + .55 * np.clip(o * 1.5, 0, 1)), 0, 1)); guarda(f'nube{k}', np.dstack([col, ss(.02, .97, al)]), 88)
TODO = dict(tierra=tierra, hierba=hierba, asfalto=asfalto, madera=madera, desgaste=desgaste, patata=patata, olivo=olivo, encina=encina, vid=vid, girasol=girasol, grano=grano, nubes=nubes)
for k, f in TODO.items():
    if not solo or k in solo: R = np.random.default_rng(109 + sum(map(ord, k))); f()
o = {f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(f'{T}/{f}', 'rb').read()).decode() for f in sorted(os.listdir(T)) if f.endswith('.webp')}
import json; open(A + '/tex110.js', 'w').write('export default ' + json.dumps(o, separators=(',', ':')) + ';\n'); print('tex110.js', os.path.getsize(A + '/tex110.js') // 1024, 'KB')
