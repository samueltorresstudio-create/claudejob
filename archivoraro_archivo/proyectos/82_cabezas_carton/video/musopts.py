# Tres músicas alternativas para el 82. Cada una: fn(m, a, b, g) que añade a m.bed.
import numpy as np
import sys
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
from audio_core import SR
rng = np.random.default_rng(821)
t = lambda n: np.arange(int(n * SR)) / SR
NT = lambda s, base=293.66: base * 2 ** (s / 12)
_PK = {}
def pluck(f, d=.4, damp=.996):
    k = (round(f, 2), d, damp)
    if k in _PK: return _PK[k]
    n = int(d * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n): j = i % p; out[i] = buf[j]; buf[j] = .5 * (buf[j] + buf[(i + 1) % p]) * damp
    out *= np.clip(np.arange(n) / (.002 * SR), 0, 1); _PK[k] = out; return out
def sbass(f, d=.35): x = t(d); return (np.sin(2 * np.pi * f * x) + .4 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 7) * np.clip(x / .006, 0, 1)
def piano(f, d=1.2): x = t(d); return sum(a * np.sin(2 * np.pi * f * h * x) * np.exp(-x * (2.5 + h)) for h, a in ((1, 1), (2, .45), (3, .2), (4, .1))) * np.clip(x / .003, 0, 1)
def bowed(f, d, a=.08):
    x = t(d); env = np.clip(x / a, 0, 1) * np.clip((d - x) / .08, 0, 1); vib = .004 * np.sin(2 * np.pi * 5.5 * x)
    ph = 2 * np.pi * f * (x + np.cumsum(vib) / SR); return sum(np.sin(h * ph) / h ** 1.3 for h in range(1, 7)) * env
def tick(m): return m.noise(.03, 3000, 9000, .0005, .02)
def kick(): x = t(.25); return np.sin(2 * np.pi * (55 + 60 * np.exp(-x * 30)) * x) * np.exp(-x * 14)
def brushn(m): return m.noise(.12, 2000, 8000, .02, .09)

# A · «Travesura de espías»: contrabajo pizzicato que camina + clarinete/fagot de dibujos (Sol menor, 112 bpm, swing)
def optA(m, a, b, g=1.0, mel=True):
    B = 60 / 120; tt, bar = a, 0
    walk = [[0, 3, 5, 6], [7, 6, 5, 3], [-4, -2, 0, 3], [2, 5, 7, 2]]
    roots = [0, 0, -4, 2]
    tune = [7, None, 10, 7, 6, None, 5, 3, 2, None, 3, 5, 7, None, None, None]
    while tt < b - .1:
        for k in range(4):
            w = tt + k * B
            if w < b: m.add(sbass(NT(walk[bar % 4][k] - 24, 196), .4), w, .3 * g, bed=True); m.add(kick(), w, (.09 if k % 2 == 0 else .04) * g, bed=True)
            sw = w + B * .62
            if sw < b: m.add(tick(m), sw, .03 * g, .3, bed=True)
            if w < b: m.add(tick(m), w, .018 * g, -.3, bed=True)
            if k in (1, 3) and w < b: m.add(brushn(m), w, .03 * g, .1, bed=True)
            if k in (1, 3) and w < b: m.add(pluck(NT(roots[bar % 4] + 7, 196)) * .7 + pluck(NT(roots[bar % 4] + 10, 196)) * .5, w, .05 * g, -.2, bed=True)
        if mel and bar % 4 in (0, 1, 2):
            for k in range(8):
                n = tune[(k + (bar % 2) * 8)]
                w = tt + k * B / 2 + (B * .12 if k % 2 else 0)
                if n is not None and w < b: m.add(bowed(NT(n, 196), B * .45, .02) * .9, w, .028 * g, .15, bed=True)
        tt += 4 * B; bar += 1

# B · «Ingenio en la trinchera»: ukelele/banjo rasgueado alegre en Re mayor, silbido arriba, 120 bpm
def optB(m, a, b, g=1.0, mel=True):
    B = 60 / 120; tt, bar = a, 0
    prog = [[0, 4, 7], [5, 9, 12], [7, 11, 14], [0, 4, 7], [-3, 0, 4], [5, 9, 12], [7, 11, 14], [7, 11, 14]]
    tune = [12, 14, 16, 14, 12, 9, 7, 9, 11, 12, 14, 11, 12, None, 7, None]
    while tt < b - .1:
        ch = prog[bar % 8]
        for k in range(8):
            w = tt + k * B / 2
            if w >= b: break
            if k in (0, 3, 4, 6):
                for j, c in enumerate(ch if k % 2 == 0 else ch[::-1]): m.add(pluck(NT(c), .35, .993), w + j * .012, .03 * g, .25, bed=True)
            if k in (0, 4): m.add(sbass(NT(ch[0] - 24)), w, .13 * g, bed=True); m.add(kick(), w, .05 * g, bed=True)
            if k in (2, 6): m.add(brushn(m), w, .025 * g, -.1, bed=True)
        if mel and bar % 8 < 6:
            for k in range(4):
                n = tune[(k + bar * 4) % 16]; w = tt + k * B
                if n is not None and w < b:
                    x = t(B * .9); f = NT(n + 12); env = np.clip(x / .04, 0, 1) * np.clip((B * .9 - x) / .1, 0, 1)
                    m.add(np.sin(2 * np.pi * f * (x + .002 * np.sin(2 * np.pi * 6 * x))) * env + m.noise(B * .9, f, f * 1.5, .04, .1)[:len(x)] * .08, w, .03 * g, -.2, bed=True)
        tt += 4 * B; bar += 1

# C · «Archivo secreto»: piano en ostinato + cuerdas graves y tic de reloj, misterio con chispa (La menor, 92 bpm)
def optC(m, a, b, g=1.0, mel=True):
    B = 60 / 92; tt, bar = a, 0
    prog = [(0, [0, 3, 7]), (-4, [-4, 0, 3]), (-7, [-7, -3, 0]), (-5, [-5, -1, 2])]
    ost = [0, 7, 12, 7, 3, 7, 12, 7]
    while tt < b - .1:
        root, ch = prog[bar % 4]
        d = min(4 * B, b - tt) + .2
        m.add(bowed(NT(root - 24, 220), d, .5) * .8 + bowed(NT(ch[1] - 12, 220), d, .5) * .5, tt, .03 * g, bed=True)
        for k in range(8):
            w = tt + k * B / 2
            if w < b: m.add(piano(NT(root + ost[k], 220), .9), w, (.05 if k % 4 == 0 else .032) * g, .2 * (1 if k % 2 else -1), bed=True)
            if w < b: m.add(tick(m), w, (.018 if k % 2 == 0 else .008) * g, .35, bed=True)
        if mel and bar % 2 == 1:
            for k, n in enumerate([12, 15, 14, 10] if bar % 4 == 1 else [12, 10, 7, 11]):
                w = tt + k * B
                if w < b: m.add(piano(NT(n + 12, 220), 1.5), w, .035 * g, -.1, bed=True)
        tt += 4 * B; bar += 1
