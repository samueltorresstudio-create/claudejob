def guit(f, d=.9, sec=.996, dur=0):      # cuerda pulsada, afinada de verdad (dur = apagada con la mano)
    k = (round(f, 1), round(d, 2), sec)
    if k not in _PK:
        p = max(2, int(SR / f)); n = int(d * SR * 1.03) + p; r_ = np.random.default_rng(int(f * 10)); buf = r_.uniform(-1, 1, p); buf = np.convolve(buf, [.2, .6, .2], 'same'); buf -= .55 * np.roll(buf, max(1, int(p * .18))); buf -= buf.mean(); o = np.zeros(n + p); o[:p] = buf
        for i in range(p, n, p): pr_ = o[i - p:i]; o[i:i + p] = (sec * .5 * (pr_ + np.roll(pr_, 1)))[:len(o[i:i + p])]
        x = tt(d); o = np.interp(np.arange(len(x)) * f * (p + .5) / SR, np.arange(len(o)), o); o = nor(o) + .35 * nor(banda(o, 90, 260)); _PK[k] = nor(o) * np.clip((d - x) / .06, 0, 1) * np.minimum(1, x / .0015)
    return _PK[k]
def fagot(f, d): x = tt(d); return sum(math.exp(-((h * f - 480) / 330) ** 2) * np.sin(h * 2 * pi * f * x + h) + .22 / h * np.sin(h * 2 * pi * f * x) for h in range(1, 13)) * np.minimum(1, x / .016) * np.clip((d - x) / .05, 0, 1) * (1 - .25 * np.clip(x / .3, 0, 1))
def arco(f, d, a=.10): x = tt(d); p = 2 * pi * np.cumsum(f * (1 + .005 * np.sin(2 * pi * 5.6 * x) * np.clip(x / .3, 0, 1))) / SR; return sum(np.sin(h * p + h * h) / h ** 1.4 for h in range(1, 8)) * np.clip(x / a, 0, 1) * np.clip((d - x) / min(.12, d / 3), 0, 1)
def palma(sorda=0):      # dos o tres personas que no dan a la vez
    y = np.zeros(int(.13 * SR))
    for _ in range(3): c = cap(rui(.05, *((350, 1500) if sorda else (900, 5200)), .0006, R(.006, .013)), mod(R(380, 520) if sorda else R(950, 1350), (1, 1.6, 2.5), .05, .008) * .5); i = int(R(0, .013) * SR); y[i:i + len(c)] += c * R(.5, 1)
    return nor(y)
def tapa(): return cap(bar(R(150, 175), 85, .09, .022), rui(.03, 500, 3200, .0006, .006) * .4)      # golpe en la tapa de la guitarra
