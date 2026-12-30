"""85 · v16 · EFECTO ESPECIAL: piezas reutilizables (nubes de tinta, trozos, grietas). Lo usa video85.py.
Capas del ¡BUM!: aviso (piedras y casquillos que flotan, el suelo se raja) → carga (la cadena hunde la mina) → golpe (destello, bola de fuego,
onda) → consecuencia (hongo de 14 m, el tanque salta, trozos, un soldado pasa pegado a la cámara) → remate (el comandante cae en su escotilla)."""
import math, random
def ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
R3 = lambda L: [round(x, 3) for x in L]
AU = 2.39996

def hongo(C, u, HG, esc=1.0, sd=8, dur=6.0, n=1.0):
    """bola de fuego → hongo con tallo y sombrero que rueda → humo que se va. C = suelo (x,y,z), u = segundos desde el golpe. [x,y,z,r,color]"""
    o = []
    if u <= 0 or u > dur: return o
    r = random.Random(sd); X, Y, Z = C
    # 1) estallido a ras de suelo
    if u < .75:
        R = esc * (.5 + 3.0 * (1 - math.exp(-u * 7))); k = 1 - ss(.28, .75, u)
        for i in range(int(170 * n)):
            z = (i + .5) / (170 * n); a = i * AU; q = math.sqrt(max(0, 1 - z * z)); f = r.uniform(.78, 1.08); g = r.random()
            c = 2 if g < .42 - .5 * u else 3 if g < .8 - .3 * u else 4 if g < .96 else 5
            s = R * r.uniform(.13, .25) * k
            if s > .05: o.append([X + q * math.cos(a) * R * f, Y + z * R * f * .95, Z + q * math.sin(a) * R * f, s, c])
    # 2) tallo y sombrero
    top = esc * (12.6 * (1 - math.exp(-max(0, u - .04) * 2.3)) + .55 * u); Rc = esc * (.8 + 3.3 * (1 - math.exp(-u * 2.0)) + .28 * u); vt = .32 * max(0, u - .8) ** 1.4
    for i in range(int(150 * n)):      # tallo: sube en espiral y se estrecha en medio
        f = r.random(); a = r.random() * 6.283 + u * 1.4; h = f * top * .92; w = esc * (1.25 - .55 * math.sin(math.pi * min(1, f * 1.15)) + .5 * f * f) * (.55 + .45 * min(1, u * 3)); d = w * (.55 + .45 * r.random())
        age = u * 1.05 + .30 * r.random() - .55 * f * (1 - ss(.5, 1.4, u)); c = 2 if age < .20 else 3 if age < .55 else 4 if age < .88 else 5 if (i % 5) else 6
        s = esc * r.uniform(.42, .85) * ss(0, .16, u - .12 * f) * (1 - .55 * ss(.9, 2.2, u) * (1 - f))
        s *= 1 - ss(0, .45, u - dur * r.uniform(.66, .97))
        if s > .05: o.append([X + math.cos(a) * d + vt * (h / 12), Y + h, Z + math.sin(a) * d - vt * .5 * (h / 12), s, c])
    for i in range(int(300 * n)):      # sombrero: toro que rueda (sube por dentro, baja por fuera)
        a = i * AU; b = r.random() * 6.283 - u * 3.2 * math.exp(-u * .5); ro = r.uniform(.55, 1.0); tub = Rc * .52 * ro; dd = Rc * .62 + math.cos(b) * tub; hh = top + math.sin(b) * tub * .92
        inn = .5 - .5 * math.cos(b); age = u + .34 * r.random() - .32 * inn + .14 * ro; c = 2 if age < .36 else 3 if age < .74 else 4 if age < 1.08 else 5 if (i % 6) else 6
        s = esc * r.uniform(.55, 1.15) * (.45 + .75 * (1 - math.exp(-u * 2.2))) * ss(0, .14, u) * (1 - ss(0, .45, u - dur * r.uniform(.62, .95)))
        if s > .05: o.append([X + math.cos(a) * dd + vt, Y + max(.2, hh), Z + math.sin(a) * dd - vt * .5, s, c])
    # 3) falda de arena que corre por el suelo (la onda)
    for i in range(int(330 * n)):
        a = i * AU; k = r.uniform(.70, 1.08); d = esc * (1.0 + 10.5 * (1 - math.exp(-max(0, u - .03) * 2.1))) * k; s = esc * .62 * ss(.02, .22, u) * (1 - ss(.7, 1.9, u)) * r.uniform(.35, 1.2); x, z = X + math.cos(a) * d, Z + math.sin(a) * d
        if s > .05: o.append([x, HG(x, z) + s * .3 + esc * 1.0 * r.random() ** 2 * ss(.02, .25, u) * (1 - ss(.4, 1.2, u)), z, s, 1 if i % 3 == 0 else 0])
    return [R3(e[:4]) + [e[4]] for e in o]

def polvo(C, u, esc=1.0, sd=1, n=16, dur=.9, col=(0, 1), alto=1.0):
    """golpe de polvo pequeño (pisadas, caídas, objetos que se plantan en el suelo)"""
    o = []
    if u <= 0 or u > dur: return o
    r = random.Random(sd); k = 1 - math.exp(-u * 6)
    for i in range(n):
        a = i / n * 6.283 + r.uniform(-.2, .2); d = esc * (.12 + .75 * k) * r.uniform(.7, 1.15); s = esc * .22 * (.45 + .55 * alto) * ss(0, .05, u) * (1 - u / dur) ** .8 * r.uniform(.5, 1.25)
        if s > .012: o.append(R3([C[0] + math.cos(a) * d, C[1] + s * .5 + alto * esc * .45 * k * r.random() ** 2, C[2] + math.sin(a) * d, s]) + [col[1] if i % 3 == 0 else col[0]])
    return o

def lluvia(C, u, HG, n=60, sd=3, v0=(5, 15), esc=1.0, tipos=(0, 1, 1, 2, 3, 3, 9, 6, 2), g=11., clip=None, tam=1.0):
    """trozos que salen disparados, giran, caen, botan una vez y se quedan en el suelo"""
    o = []
    if u <= 0: return o
    r = random.Random(sd)
    for i in range(n):
        a = r.random() * 6.283; vh = r.uniform(1.2, 6.2) * esc; vy = r.uniform(*v0) * math.sqrt(esc); w = [r.uniform(-11, 11) for _ in range(3)]; s = r.uniform(.6, 1.25); k = tipos[i % len(tipos)]
        tl = 2 * vy / g; x0 = math.cos(a); z0 = math.sin(a)
        if u < tl: x, z, y, rr = vh * u, vh * u, vy * u - g / 2 * u * u, u
        else:
            q = u - tl; vb = vy * .26; tb = 2 * vb / g; m = min(q, tb); d = vh * tl + vh * .35 * m; x = z = d; y = max(0, vb * m - g / 2 * m * m); rr = tl + .4 * m
        px, pz = C[0] + x0 * x, C[2] + z0 * z
        o.append([k] + R3([px, max(HG(px, pz) + .04, C[1] + .15 + y) if u < tl else HG(px, pz) + .05 + y, pz, w[0] * rr + i, w[1] * rr, w[2] * rr, s * tam]))
    return o

def flotan(C, a, HG, n=34, sd=5, t0=-1.15):
    """aviso: piedras, casquillos y tuercas se levantan del suelo temblando y giran despacio; con el golpe salen disparadas"""
    o = []; r = random.Random(sd)
    if a < t0 or a > .9: return o
    for i in range(n):
        an = r.random() * 6.283; d = .30 + 1.75 * r.random() ** .7; h = (.10 + .75 * r.random()) * ss(t0 + .4 * r.random(), -.05, a); k = (3, 4, 3, 9, 4, 3)[i % 6]; s = r.uniform(.4, .95)
        x, z = C[0] + math.cos(an) * d, C[2] + math.sin(an) * d; tr = .012 * ss(t0, -.1, a)
        if a > 0: v = r.uniform(7, 16); x += math.cos(an) * v * a; z += math.sin(an) * v * a; h += r.uniform(3, 11) * a - 5 * a * a
        o.append([k] + R3([x + tr * math.sin(a * 71 + i), HG(x, z) + .03 + h + tr * math.sin(a * 83 + i * 2), z + tr * math.cos(a * 67 + i), a * r.uniform(-4, 4) + i, a * r.uniform(-4, 4), i * 1.7 + a * 2, s]))
    return o

def grietas(C, HG, n=11, L=7, sd=3, paso=(.16, .42)):
    r = random.Random(sd); out = []
    for i in range(n):
        a = i / n * 6.283 + r.uniform(-.2, .2); x, z = C[0], C[2]; p = [[x, z]]
        for k in range(L): a += r.uniform(-.55, .55); d = r.uniform(*paso); x += math.cos(a) * d; z += math.sin(a) * d; p.append([x, z])
        out.append([R3([q[0], HG(*q) + .05, q[1]]) for q in p])
    return out
