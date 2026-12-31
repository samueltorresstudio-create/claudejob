# ================= AMBIENTE: barrio de día, grillos de noche =================
X = np.arange(NB) / SR; _h = lambda f, t: f(t) % 24
def hora(t): return M.hora_a(t) % 24 if t < T_AB else M.hora_b(t) % 24 if t < T_BC else 22 if t < C1 else 12 if t < C2 else 22 if t < M.T_CLA_c else 8
_t = np.arange(0, NB / SR, .05); _d = np.array([1. if 6.5 < hora(min(t, TOT - .01)) < 20.5 else 0. for t in _t]); DIA = np.interp(X, _t, uniform_filter1d(_d, 5)); COC = np.interp(X, [ini(16) + .3, ini(16) + .7, C2 - .05, C2], [0, 1, 1, 0])
def suma(x, e_, lv, desf=211): AMB[:, 0] += x * e_ * lv; AMB[:, 1] += np.roll(x, desf) * e_ * lv
ru = lambda lo, hi: nor(banda(rng.standard_normal(NB), lo, hi)); lento = lambda s, f=.7: .62 + .38 * np.sin(X * f + 2 * np.sin(X * .31 + s))
suma(ru(110, 700) * lento(0), 1 - .5 * COC, .011, 2300)      # la calle, lejos
gr = sum(np.sin(2 * pi * f * X + 3 * np.sin(X * .9 + f)) * np.clip(nor(banda(rng.standard_normal(NB), 5, 17)) * 2.4 - .25, 0, 1) * g for f, g in ((4150, 1), (4520, .8), (3870, .6))); suma(nor(gr) * lento(3), (1 - DIA) * 1., .0075, 3100)      # grillos, sin compás fijo
suma(nor(sum(np.sin(2 * pi * f * X + f) / k for k, f in enumerate((100, 200, 301), 1)) + .8 * ru(150, 900)), COC, .010)      # la nevera
x_ = np.clip(np.interp(X, [ini(5) - .2, ini(5) + .6, T_AB, T_AB + .6], [0, 1, 1, 0]), 0, 1); suma(ru(700, 5200) * (.7 + .3 * nor(ru(6, 25))), x_, .010, 1500)      # la fuente del rico
q = .3
while q < TOT:      # pájaros lejanos, sueltos, solo de día
    if DIA[int(q * SR)] > .9 and COC[int(q * SR)] < .1:
        f = R(2600, 4300); p = R(-.8, .8); g = .0060 * R(.4, 1)
        for k in range(rng.integers(2, 5)): y = np.sin(2 * pi * np.cumsum(np.linspace(f, f * R(1.05, 1.35), len(tt(.07)))) / SR) * np.sin(pi * tt(.07) / .07); pon(AMB, y, q + .10 * k + R(0, .03), g, p); f *= R(.9, 1.1)
    q += R(.7, 2.0)
EV.append((0., 'ambiente: calle con pájaros de día, grillos de noche, la fuente del rico y el zumbido de la nevera (muy flojo)', .01))
# ================= MÚSICA PROPIA: una cumbia de fiesta de barrio (acordeón, guitarra, bajo, güira y tambora) que se va convirtiendo en la banda =================
BRILLO = .22; _PK = {}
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
def acordeon(f, d):      # dos lengüetas un poco desafinadas, como los de verdad
    x = tt(d); o = 0
    for c, g in ((1.0032, 1), (.9968, .9), (2.0, .25)):
        p = 2 * pi * f * c * x; o = o + g * sum(np.sin(h * p + h * h) / h ** (.75 if h % 2 else .95) for h in range(1, 13) if h * f * c < 9000)
    return nor(o) * np.clip(x / .018, 0, 1) * np.clip((d - x) / .035, 0, 1) * (.85 + .15 * np.exp(-x * 9))
def trompeta(f, d, br=1.):
    x = tt(d); v = 1 + .006 * np.sin(2 * pi * 5.4 * x) * np.clip((x - .18) / .2, 0, 1) - .02 * np.exp(-x * 45); p = 2 * pi * f * np.cumsum(v) / SR; b = br * (np.clip(x / .035, 0, 1) * (.75 + .5 * np.exp(-x * 14))); o = sum(np.sin(h * p) * np.exp(-((h * f - 1250) / 1150) ** 2 * .5) * b ** (h * .18) for h in range(1, 14) if h * f < 10000)
    return nor(o + .5 * np.sin(p)) * np.clip(x / .014, 0, 1) * np.clip((d - x) / .045, 0, 1)
def guira(d): return rui(d, 3800, 10500, d * .35, d * .30) * (.6 + .4 * np.abs(nor(banda(rng.standard_normal(len(tt(d))), 40, 160))))
def tambor(f, c=.05): return cap(bar(f * 1.35, f, .28, c, 12), rui(.02, 900, 5000, .0005, .004) * .35)
ACO = dict(Am=(-12, -5, 0, 3, 7), F=(-16, -9, -4, 0, 3), E7=(-17, -7, -1, 2, 5), Dm=(-7, 0, 5, 8), C=(-9, -5, -2, 3, 7), G7=(-14, -7, -2, 2, 8), G=(-14, -7, -2, 2, 5)); ESC_ = (0, 2, 3, 5, 7, 8, 10)      # la escala: do mayor
def tercera(nt): L = [o * 12 + e for o in range(-2, 5) for e in ESC_]; i = L.index(nt); return L[i - 2]
RUEDA = dict(fiesta=['C', 'G7', 'G7', 'C', 'F', 'C', 'G7', 'C'], pompa=['C', 'F', 'G7', 'C'], sigilo=['Am', 'Dm', 'E7', 'Am'], calma=['C', 'G7', 'F', 'C']); _ = None
MEL = dict(fiesta=[7, _, 7, 10, _, 7, 10, _, 8, _, 8, 7, _, 5, 8, _, 5, _, 8, 12, _, 10, 8, 5, 7, _, 3, _, 7, 5, 3, _, 12, _, 12, 15, _, 12, 15, _, 10, _, 10, 7, _, 3, 7, _, 8, 7, 5, 2, _, 5, 2, _, 3, _, _, 3, _, -2, 0, 2],
    pompa=[3, _, 3, 5, 7, _, 10, _, 12, _, 10, 8, _, _, 5, _, 8, _, 8, 7, 5, _, 2, _, 3, _, 7, _, 3, _, _, _], sigilo=[0, _, 3, _, 2, _, _, -2, 5, _, 8, _, 7, _, _, 5, 2, _, 5, _, 2, _, -2, _, 0, _, 3, _, 0, _, _, _], calma=[7, _, _, 10, _, _, 7, _, 8, _, _, 5, _, _, 2, _, 5, _, _, 8, _, _, 12, _, 7, _, _, 5, 3, _, _, _])
def musica(a, b, est, g=1., ori=None, bar0=0, n=None, B=.625, banda_=0, lead=1, perc=1.):      # est: fiesta · pompa (el rico) · sigilo · calma. banda_ = 1: trompetas y bombo. ori = de dónde cuelga el compás
    if b - a < .15: return
    O = np.zeros((NB, 2)); ori = a if ori is None else ori; br = math.floor((a - ori) / (4 * B) + 1e-6); Ru, Me = RUEDA[est], MEL[est]
    def P(x, w, v, p=0):
        if a - .012 <= w < b - .04: pon(O, x, w + (R(0, .009) if w > .01 else 0), v * R(.82, 1.08), p)
    while ori + br * 4 * B < b:
        t_ = ori + br * 4 * B; k8 = (br + bar0) % len(Ru); ac = Ru[k8]; ch = ACO[ac]; W = lambda k: t_ + k * B; m1 = Me[k8 * 8:k8 * 8 + 8]
        if est == 'fiesta':
            for k, j, v in ((0, 0, .14), (2, 1, .105), (3, 0 if br % 2 else 2, .10)): P(guit(NT(ch[j] if j else ch[0]), .75), W(k), v, -.05); banda_ and P(fagot(NT(ch[j] - (12 if ch[j] > -6 else 0)), .30), W(k), v * .8, .1)
            for k, v in ((.5, .050), (1.5, .062), (2.5, .046), (3.5, .058)): [P(guit(NT(c), .22, .99), W(k) + .009 * j, v, .3) for j, c in enumerate(ch[-3:])]
            for k in range(4):
                P(guira(.13), W(k), .020 * perc, -.35)
                if R() < .85: P(guira(.055), W(k + .5), .013 * perc, -.35); P(guira(.05), W(k + .75), .015 * perc, -.3)
            for k, f_, v in ((.5, 205, .045), (1.5, 200, .06), (2.75, 215, .035), (3.5, 165, .07)) if br % 2 else ((.5, 205, .05), (1.5, 165, .06), (3.25, 215, .035), (3.5, 200, .06)): P(tambor(f_ * R(.98, 1.02)), W(k), v * perc, .2)
            if banda_:
                for k, v in ((0, .17), (2, .13)) + (((3.5, .10),) if br % 2 else ()): P(cap(tambor(74, .11), tambor(150, .04) * .5), W(k), v, 0)
                br % 4 == 0 and P(rui(.8, 3500, 11000, .001, .22), W(0), .035, .2)
        elif est == 'pompa':
            for k, j in ((0, 0), (1, 2), (1.5, 3), (2, 1), (3, 2), (3.5, 3)): P(guit(NT(ch[j]), .7), W(k), .10 if j < 2 else .055, .2 if j > 1 else -.1)
            P(tambor(82, .09), W(0), .08); P(cristal(NT(ch[2] + 24), .12), W(2), .012, .3)
        elif est == 'sigilo':
            for k in ((1, 2.5) if br % 2 else (1, 3)): [P(guit(NT(c), .16, .97), W(k) + .010 * j, .055, .25) for j, c in enumerate(ch[1:4])]
            P(guit(NT(ch[0]), .5), W(0), .12, -.1); P(guit(NT(ch[1]), .4), W(2), .08, -.1); P(tapa(), W(3.5 if br % 2 else 1.5), .05, .1)
        else:
            for k, j in ((0, 0), (.5, 2), (1, 3), (1.5, 1), (2, 1), (2.5, 3), (3, 2), (3.5, 3)): P(guit(NT(ch[j]), .9), W(k), .11 if k in (0, 2) else .055, .25 if j > 1 else -.1)
        P(arco(NT(ch[0] + 12), min(4 * B, b - t_), .12), t_, .008, 0); [P(arco(NT(c + 12), min(4 * B, b - t_), .12), t_, .006, p) for c, p in zip(ch[-3:], (-.4, 0, .4))]      # colchón, para que no queden agujeros
        for k, nt in enumerate(m1):
            if nt is None or not lead: continue
            L_ = next((j for j in range(1, 8 - k) if m1[k + j] is not None), 8 - k); d = min(1.1, L_ * B / 2 * .88); w = W(k / 2)
            if est == 'fiesta' and banda_: P(trompeta(NT(nt + 12), d), w, .10, -.2); P(trompeta(NT(tercera(nt) + 12), d, .8), w, .055, .2); P(acordeon(NT(nt), d), w, .030, .3)
            elif est == 'fiesta': P(acordeon(NT(nt + 12), d), w, .080, -.15); P(acordeon(NT(tercera(nt) + 12), d), w, .040, .15)
            elif est == 'pompa': P(fagot(NT(nt - 12), d), w, .12, -.1); P(guit(NT(nt + 12), .7), w, .06, .2)
            elif est == 'sigilo': P(guit(NT(nt + 12), .30, .985), w, .10, -.15); k % 4 == 0 and P(fagot(NT(nt - 12), .18), w, .06, .1)
            else: P(acordeon(NT(nt), d * .95), w, .045, -.1); P(guit(NT(nt + 12), .9), w, .06, .2)
        br += 1
    i, j = int(a * SR), int(min(b, NB / SR) * SR); k = int(.09 * SR)
    if b < TOT - .01: O[j:j + k] *= np.linspace(1, 0, k)[:len(O[j:j + k]), None]; O[j + k:] = 0      # lo del final no se corta: su cola entra por el principio
    r = math.sqrt((O[i:j] ** 2).mean()) + 1e-9; MUS[fase(a)] += (O * (g / r)).astype(np.float32); EV.append((round(a, 2), f'MÚSICA «{est}{" con la banda" if banda_ else ""}» hasta {b:.2f}' + (f': {n}' if n else ''), g))
def tenso(a, b, L, g, n, crece=1.5):      # cuerdas que crecen (temblor irregular)
    if b - a < .15: return
    d = b - a; x = tt(d); EV.append((round(a, 2), f'MÚSICA cuerdas hasta {b:.2f}: {n}', g))
    for i, c in enumerate(L): pon(MUS[fase(a)], arco(NT(c), d, .10) * (.18 + .82 * (x / d) ** crece) * (.8 + .2 * np.sin(2 * pi * np.cumsum(2.2 + 2.5 * np.sin(4.3 * x + i)) / SR)), a, g, -.5 + i / max(1, len(L) - 1))
def acorde(w, L, d, g, n=None, met=1): [pon(MUS[fase(w)], trompeta(NT(c), d) if met else guit(NT(c), d), w + .004 * i, g, -.4 + .8 * i / max(1, len(L) - 1)) for i, c in enumerate(L)]; n and EV.append((round(w, 2), 'MÚSICA ' + n, g))
BO = SAL6 + .51; B1 = BO / 36; B2 = .67      # B1: 9 compases justos hasta que cae la banda; B2: el pulso con el que se mueven los músicos (PUL_b × 2)
musica(0, MET, 'fiesta', 1., ori=0, B=B1, n='arranca con la imagen: acordeón y guitarra'); musica(MET + .02, PUM - .02, 'sigilo', .8, B=B1, n='¿y si es verdad?'); musica(PUM + .01, ini(5) - .05, 'fiesta', 1.12, ori=0, B=B1, n='¡funciona!: la cola y los días')
musica(ini(5) - .05, T_AB, 'pompa', .95, ori=ini(5) - .05, B=.50, n='el rico, muy digno, con fagot'); musica(T_AB, BO - .03, 'fiesta', .95, ori=0, B=B1, n='al jardín', lead=0)
musica(BO, ini(7) - .15, 'fiesta', 1.18, ori=BO, B=B2, banda_=1, n='la banda, al compás con el que se mueven los músicos'); musica(ini(7) - .15, ini(8) - .08, 'fiesta', .62, ori=BO, B=B2, n='la banda, de fondo, para que se oiga la pregunta', lead=0, perc=.8); musica(ini(8) - .08, POP - .03, 'pompa', 1., B=.50, n='el rico desfila')
musica(POP, CAM - .20, 'fiesta', 1.12, ori=POP, bar0=4, B=.625, banda_=1, n='¡langosta para todos!'); acorde(POP, (3, 7, 10, 15), .26, .55, '¡tachán!'); musica(TAP + .02, FF := M.FU_b[0][0], 'fiesta', 1.05, ori=TAP + .02, B=.62, banda_=1, bar0=1, n='salta el tapón y vuelve la fiesta')
musica(FF, T_BC, 'fiesta', 1.22, ori=FF, bar0=4, B=.625, banda_=1, n='fuegos: la banda a tope'); musica(T_BC, PLE - .02, 'sigilo', .9, B=.55, n='teclea sin mirar')
def traca_mus(a, b):      # sol séptima que sube y no resuelve: la corta el silencio
    q = a; k = 0
    while q < b - .05:
        for j, c in enumerate(ACO['G7'][1:]): pon(MUS[0], guit(NT(c + (12 if k > 7 else 0)), .5), q + .008 * j, .55 + .05 * k, .25)
        pon(MUS[0], tambor(80 + 5 * k, .08), q, 1.1); nt = (2, 5, 8, 10, 14, 17, 20, 22, 26)[min(8, k)]; pon(MUS[0], trompeta(NT(nt), .22), q, .95, -.2); pon(MUS[0], trompeta(NT(nt - 3 if nt - 3 > -5 else nt), .2), q, .5, .2); q += max(.17, .46 - .028 * k) * R(.94, 1.06); k += 1
    EV.append((round(a, 2), f'MÚSICA la traca: la banda sube y se corta en «cero» ({b:.2f})', 1.))
traca_mus(PLE, APA); tenso(PLE, APA, (-14, -2, 5, 8), .75, 'subida de la traca', .8)
tenso(SIL + .02, ENC - .03, (-14, -7, -2, 2, 8), .30, 'casi nada: una cuerda muy floja que crece hasta el golpe', 2.2)
acorde(ENC, (-9, 3, 7, 10, 15, 19), .85, 1.05, 'LA VUELTA: la banda entera en do'); musica(ENC + .02, VUE, 'fiesta', 1.40, ori=ENC, B=.58, banda_=1, n='«¡Paga el tonto!»'); tenso(VUE, C1, (-12, -9, -3), .55, 'se le hiela la sangre', .5)
for c, q, d in ((-2, SUA + .06, .13), (-3, SUA + .19, .30)): pon(MUS[1], fagot(NT(c - 12), d), q, 1.5, .1)
musica(C1, COB + .02, 'calma', .85, B=.46, n='meses antes: acordeón y guitarra, con nostalgia'); musica(COB + .22, ini(16) - .04, 'sigilo', .7, B=.5, n='sin cobrar'); musica(ini(16) - .04, C2 - .02, 'sigilo', .95, B=.52, n='la nevera')
musica(C2, LAN17 + .02, 'fiesta', 1.18, ori=C2, B=.60, banda_=1, n='toda la calle invitada'); tenso(LAN17 + .05, CAE - .02, (3, 7, 10, 14), .55, 'vuela', .6); musica(CAE + .24, POL - .02, 'pompa', .8, B=.46, n='el rico se recompone y va a pagar')
for c, q, d in ((3, POL + .12, .16), (2, POL + .30, .16), (0, POL + .48, .40)): pon(MUS[3], fagot(NT(c - 12), d), q, 1.6, .1)
EV.append((round(POL, 2), 'MÚSICA tres notas tristes de fagot: vacía', 1.)); a = tw(18, 'y') - .04; nb = math.ceil((TOT - a) / (4 * B1)); musica(a, TOT, 'fiesta', 1.02, ori=TOT - nb * 4 * B1, bar0=(8 - nb) % 8, B=B1, n='otro bote: a compás con el fotograma 0')
# ================= ECO DE LA CALLE Y CORTES DE FASE =================
def moja(bus, ir): return np.stack([fftconvolve(bus[:, c], ir[:, c])[:NB] for c in (0, 1)], 1)
def eco(d, lo, hi, pre):
    n = int(d * SR); o = np.zeros((n, 2))
    for c in (0, 1): y = banda(rng.standard_normal(n), lo, hi) * np.exp(-tt(d)[:n] * 6.2 / d); y[:int(pre * SR)] = 0; o[:, c] = y / math.sqrt((y ** 2).sum())
    return o
I1, I2 = eco(1.2, 180, 4200, .026), eco(.5, 250, 4500, .010)
FXs, MU = np.zeros((NB, 2)), np.zeros((NB, 2))
for f in range(4):
    e, n = int(PH[f] * SR), int(FUN[f] * SR); y, m = FX[f] + moja(VALLE[f], I1) * 1.4, MUS[f] + moja(MUS[f], I2) * .16
    for z in (y, m): z[e - n:e] *= np.linspace(1, 0, n)[:, None]; z[e:] = 0
    FXs += y; MU += m
FX, MUS = FXs, MU; del FXs, MU, VALLE
# ================= MEZCLA =================
def calla(X_, a, b, f=.012, k=0.): i, j, n = int(a * SR), int(b * SR), int(f * SR); X_[i:j] *= k; X_[i - n:i] *= np.linspace(1, k, n)[:, None]
MUS *= .046; r_ = math.sqrt((MUS ** 2).mean()); MUS += BRILLO * np.stack([banda(MUS[:, c], 650, 3800, 1) for c in (0, 1)], 1); MUS *= .95 * r_ / math.sqrt((MUS ** 2).mean())
act = np.abs(FX).max(1); e = uniform_filter1d(maximum_filter1d(act, int(.03 * SR)), int(.04 * SR)); MUS *= (1 - .45 * np.clip((e - .10) / .45, 0, 1))[:, None]      # la música se aparta de los golpes
def vuelta(X_): o = X_[:N].copy(); c = X_[N:]; o[:len(c)] += c * np.linspace(1, 0, len(c))[:, None] ** 2; return o      # lo que sigue sonando al acabar entra por el principio: el bucle no se corta
FX, MUS, AMB = vuelta(FX), vuelta(MUS), AMB[:N]; voz = None
if not os.environ.get('SINVOZ'):
    voz = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(H, '../audio/voz110_original.mp3'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float); assert len(voz) <= N, 'la voz no cabe en el vídeo'
    voz = np.pad(voz, (0, N - len(voz))); h = SR // 100; m = N // h; en_ = np.sqrt((voz[:m * h].reshape(m, h) ** 2).mean(1)); on = (en_ > en_.max() * .03).astype(float); on = maximum_filter1d(on, 21); hab = np.zeros(m); z = 0
    for k in range(m): z += (on[min(m - 1, k + 8)] - z) * (.24 if on[min(m - 1, k + 8)] > z else .08); hab[k] = z      # baja 80 ms antes de que hable y vuelve despacio
    HA = np.interp(np.arange(N), np.arange(m) * h, hab); rv = math.sqrt((voz[np.abs(voz) > .01] ** 2).mean()); voz = np.tanh(voz / rv * .20); HF = HA.copy()
    for q, d_, k_ in FUERTE: i, j, n_ = int(q * SR), int((q + d_) * SR), int(.02 * SR); r_ = np.ones(N); r_[max(0, i):j] = k_; HF *= uniform_filter1d(r_, n_)      # lo que tiene que oírse sí o sí se agacha menos
    MUS -= (.35 * HA)[:, None] * np.stack([banda(MUS[:, c], 1000, 3300, 1) for c in (0, 1)], 1)
    MUS *= (1 - .55 * HA)[:, None]; FX *= (1 - .66 * HF)[:, None]; AMB *= (1 - .3 * HA)[:, None]
def tono(x): x = sosfilt(butter(2, 28, 'high', fs=SR, output='sos'), x, axis=0); return x - .38 * sosfilt(butter(1, 95, 'low', fs=SR, output='sos'), x, axis=0) + .55 * sosfilt(butter(1, 2200, 'high', fs=SR, output='sos'), x, axis=0)      # pensado para el altavoz del móvil: menos bombo y más chasquido (comparado con el 82)
FX, MUS, AMB = tono(FX * (.62 if voz is None else .92)), tono(MUS * (1 if voz is None else 1.2)), tono(AMB * (2 if voz is None else 4.2)); G_ = np.ones(N); i, j, n = int(APA * SR), int(SIL * SR), int(.010 * SR); G_[i:j] = 0; G_[i - n:i] = np.linspace(1, 0, n); AMB[j:j + 24000] *= np.linspace(0, 1, 24000)[:, None]      # el silencio, a cero de verdad
for z in (FX, MUS, AMB): z *= G_[:, None]
FON = FX + MUS + AMB; VOZ = tono(np.repeat(voz[:, None], 2, 1)) if voz is not None else 0; MZ = FON + VOZ
def lufs(x):      # BS.1770 con puertas
    def bi(b, a, y): from scipy.signal import lfilter; return lfilter(b, a, y, axis=0)
    y = bi([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); y = bi([1, -2, 1], [1, -1.99004745483398, .99007225036621], y); n, s = int(.4 * SR), int(.1 * SR); c = np.cumsum(np.vstack([np.zeros(2), y ** 2]), 0); z = ((c[n::s] - c[:-n:s][:len(c[n::s])]) / n).sum(1); l = -.691 + 10 * np.log10(z + 1e-12); z1 = z[l > -70]; u = -.691 + 10 * np.log10(z1.mean()) - 10; return -.691 + 10 * np.log10(z[(l > u) & (l > -70)].mean())
def limita(x, te=.78):      # limitador con vista por delante: ni satura ni se nota
    p = np.abs(resample_poly(x, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1); g = np.minimum(1, te / (p + 1e-9)); n = int(.004 * SR); g = minimum_filter1d(g, 2 * n + 1); g = -uniform_filter1d(-g, 2 * n + 1); r = np.empty_like(g); z = 1.; k = 1 - math.exp(-1 / (.09 * SR)); gl = g.tolist(); o = []
    for v in gl: z = v if v < z else z + (v - z) * k; o.append(z)
    return x * np.array(o)[:, None], min(o)
OBJ = -15. if voz is not None else -16.; gan = 10 ** ((OBJ - lufs(MZ)) / 20)
blando = lambda x, k=.45, m=.95: np.where(np.abs(x) < k, x, np.sign(x) * (k + (m - k) * np.tanh((np.abs(x) - k) / (m - k))))      # los golpes se redondean un poco antes del limitador: más cuerpo y menos bombeo
for _ in range(4): Y, gr = limita(blando(MZ * gan)); gan *= 10 ** ((OBJ - lufs(Y)) / 20)
Y, gr = limita(blando(MZ * gan)); f = int(.004 * SR); Y[-f:] *= np.linspace(1, 0, f)[:, None]; Y[:f // 2] *= np.linspace(0, 1, f // 2)[:, None]
with wave.open(OUT, 'wb') as w_: w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(Y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(sorted(EV), open(os.path.splitext(OUT)[0] + '.json', 'w'), ensure_ascii=False, indent=0)
if os.environ.get('PISTAS'): np.savez_compressed(os.path.splitext(OUT)[0] + '_pistas.npz', fx=(FX * gan).astype(np.float32), mus=(MUS * gan).astype(np.float32), amb=(AMB * gan).astype(np.float32), voz=(VOZ * gan * np.ones((N, 2))).astype(np.float32))      # para medir
dB = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print(f'{"CON" if voz is not None else "SIN"} VOZ · {N / SR:.2f} s · {lufs(Y):.1f} LUFS · pico {20 * math.log10(np.abs(Y).max()):.1f} dB · el limitador quita como mucho {-20 * math.log10(gr):.1f} dB · {npas} pasos · {len(EV)} sonidos')
print('dB por medio segundo:', ' '.join(f'{dB(Y[int(k * SR / 2):int((k + 1) * SR / 2)]):.0f}' for k in range(int(TOT * 2))))
if voz is not None: print('voz − fondo, por frase (las dos ya con su tono):', ' '.join(f'{l + 1}:{dB(VOZ[int(a * SR):int(b * SR)]) - dB(FON[int(a * SR):int(b * SR)]):+.0f}' for l in range(len(V.LINES)) for a, b in [(V.T0[l], V.ult(l + 1))]))
if 'lista' in sys.argv: [print(f'{a:6.2f}  {n}') for a, n, g in sorted(EV) if not n.startswith('paso ')]
