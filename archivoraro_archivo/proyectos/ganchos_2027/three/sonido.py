#!/usr/bin/env python3
# sonido.py CLIP SALIDA.wav — sonido sintético de cada gancho (música ligera + efectos atados a los tiempos de ganchos.py). Sin viento de cámara ni voces.
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; c, out = sys.argv[1:3]; D = 3.9; N = int(D * SR); B = np.zeros((N + SR, 2)); EV = np.zeros((N + SR, 2)); rng = np.random.default_rng(sum(map(ord, c))); R = rng.uniform; pi = np.pi
tt = lambda d: np.arange(int(d * SR)) / SR; nor = lambda x: x / (np.abs(x).max() + 1e-9); env = lambda d, a, k: np.minimum(1, tt(d) / a) * np.exp(-np.maximum(0, tt(d) - a) / k)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def rui(d, lo, hi, a, k): return nor(bp(rng.standard_normal(int(d * SR)), lo, hi)) * env(d, a, k)
def A(x, t, g, pan=0, rv=.15):
    i = int(t * SR); x = nor(x)[:N + SR - i] * g; y = np.stack([x * np.sqrt((1 - pan) / 2), x * np.sqrt((1 + pan) / 2)], 1) * 1.41; B[i:i + len(x)] += y; EV[i:i + len(x)] += y * rv
def tono(f, d, k, arm=(1, .45, .2, .08)): x = tt(d); return sum(a * np.sin(2 * pi * f * (i + 1) * x) * np.exp(-x * (1 + i * .8) / k) for i, a in enumerate(arm)) * np.minimum(1, x / .002)
def cae(f0, f1, d, k): x = tt(d); f = f1 + (f0 - f1) * np.exp(-x * 14); return np.sin(2 * pi * np.cumsum(f) / SR) * env(d, .002, k)
def pum(t, g=.8, gr=48): A(cae(190, gr, .9, .22), t, g); A(rui(.5, 90, 1400, .002, .09), t, g * .55); A(rui(.9, 1500, 7000, .01, .16), t + .01, g * .13)
def brocha(t, d, g=.16, pan=-.15): n = int(d * SR); x = tt(d); e = np.sin(pi * np.clip(x / d, 0, 1)) ** .7 * (.75 + .25 * np.sin(2 * pi * R(17, 26) * x + R(0, 6))); A(bp(rng.standard_normal(n), 700, 3800) * e + .5 * bp(rng.standard_normal(n), 250, 900) * e, t, g, pan, .05)
def gota(t, g=.10): x = tt(.10); A(np.sin(2 * pi * np.cumsum(R(700, 1000) + 900 * x / .1) / SR) * env(.10, .003, .03), t, g, R(-.4, .4))
def ding(t, f, g=.14): A(tono(f, 1.1, .35, (1, .0, .35, .0, .2)), t, g, .2, .5)
def sirena(t, d, g, p0, p1):      # bitonal europea que pasa
    x = tt(d); f = np.where((x * 2.2) % 1 < .5, 435, 580.); s = np.sin(2 * pi * np.cumsum(f) / SR); s = np.tanh(2.2 * (s + .35 * np.sin(4 * pi * np.cumsum(f) / SR))); s = bp(s, 350, 2600) * np.minimum(1, x / .25) * np.minimum(1, (d - x) / .2); A(s, t, g, (p0 + p1) / 2, .25)
def frenazo(t, d=.55, g=.2, pan=0): x = tt(d); f = 1150 - 380 * x / d + 30 * np.sin(2 * pi * 31 * x); s = np.sin(2 * pi * np.cumsum(f) / SR) + .6 * np.sin(2 * pi * np.cumsum(f * 1.51) / SR); A(bp(s * (1 + .8 * rng.standard_normal(len(x))), 700, 4200) * np.minimum(1, x / .05) * np.minimum(1, (d - x) / .15), t, g, pan)
def ronquido(t, g=.10): d = .62; x = tt(d); A(bp(np.sign(np.sin(2 * pi * np.cumsum(62 + 18 * x / d) / SR)) * np.sin(pi * x / d), 90, 900), t, g, -.3)
def martillo(t): A(tono(540, .25, .05, (1, .3, .6, .2)) , t, .22, -.2); A(rui(.12, 900, 5000, .001, .02), t, .26, -.2)
# música: bajo y pizzicato, 132 pulsos, misma base para todos; entra de lleno en el descubrimiento
def musica(t0, tono0):
    p = 60 / 132 / 2; esc = [0, 3, 7, 10, 12, 7, 3, 7]; i = 0; t = 0.
    while t < D - .1:
        ll = t >= t0 - .02; g = .085 if ll else .05; f = tono0 * 2 ** (esc[i % 8] / 12)
        if ll or i % 2 == 0: A(tono(f * 2, .35, .10), t, g, .25 * (-1) ** i, .25)
        if i % 4 == 0: A(tono(tono0 / 2 * (1 if i % 8 == 0 else 2 ** (-2 / 12)), .5, .22, (1, .6, .3)), t, .20 if ll else .10)
        if ll and i % 4 == 2: A(rui(.16, 1200, 7000, .001, .045), t, .08)
        t += p; i += 1
def golpazo(t): pum(t, .62, 42); [A(tono(f, 1.3, .5, (1, .5, .3)), t, .10, q, .5) for f, q in ((220, -.4), (277.2, 0), (329.6, .4), (440, .1))]
if c == 'noche':
    musica(1.5, 110); [brocha(t, d) for t, d in ((0, .30), (.33, .27), (.64, .30), (.98, .28), (1.35, .2), (2.2, .2), (2.66, .2), (3.1, .22))]; [gota(t) for t in (.42, .95)]; golpazo(1.62); [ding(t, f) for t, f in ((1.75, 1760), (2.0, 2093), (2.3, 2637), (2.62, 2349))]; ronquido(2.25); ronquido(3.15, .09)
if c == 'borra':
    musica(1.4, 98); [brocha(t, .34, .17) for t in (0, .37, .76)]; [brocha(t, .25, .24, p) for t, p in ((1.12, 0), (1.5, .1), (1.76, .2), (2.0, .3), (2.24, .35), (2.48, .4), (2.72, .45))]; gota(.5); golpazo(1.55); sirena(1.3, 1.0, .07, -.5, -.1); frenazo(1.98, .32, .07, -.1); ding(3.1, 2093, .16)
if c == 'salon':
    musica(1.72, 104); [martillo(t) for t in (.14, .52, .90)]; [A(cae(900, 260, .42, .4), t, .05) for t in (1.30,)]; pum(1.72, .85, 40); pum(1.98, .60, 52); pum(2.18, .5, 70); [A(tono(f, 1.1, .4), 2.18, .08, 0, .4) for f in (220, 277, 330)]; sirena(1.95, 1.85, .11, .6, -.6)
if c == 'hoyo':
    musica(1.4, 92); [brocha(t, .28, .18) for t in (0, .30, .62, .93, 1.25)]; golpazo(1.6); frenazo(1.62, .48, .15, -.5); frenazo(1.76, .46, .13, .5); [A(tono(f, .16, .05, (1, .4)), t, .06, -.1) for t, f in ((2.3, 330), (2.72, 370), (3.14, 392), (3.56, 440))]; [A(rui(.25, 200, 1200, .002, .06), t, .06, R(-.5, .5)) for t in (2.05, 2.2, 2.33)]
if c == 'iguales':
    musica(1.5, 116.5); [brocha(t, .32, .18) for t in (0, .36, .72)]; gota(.3); gota(.88); [A(tono(f, .3, .1, (1, .3)), t, .10, p) for t, f, p in ((1.35, 349, .4), (1.5, 440, -.4), (1.65, 523, .3), (1.8, 698, -.2))]; golpazo(1.95); sirena(1.3, 1.5, .07, -.3, .3); [A(rui(.07, 900, 3000, .002, .02), t, .05, p) for t, p in ((2.3, -.4), (2.55, .3))]; ding(3.0, 1865, .12)
ir = np.exp(-tt(.7) / .16) * rng.standard_normal(int(.7 * SR)); ir = bp(ir, 250, 5200); ir /= np.sqrt((ir ** 2).sum())
X = B + .5 * np.stack([fftconvolve(EV[:, k], np.roll(ir, k * 311))[:len(B)] for k in (0, 1)], 1); X = X[:N]; X = np.tanh(X / np.abs(X).max() * 1.5) * .82; X[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]; X[:96] *= np.linspace(0, 1, 96)[:, None]
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X * 32767).astype('<i2').tobytes()); w.close()
