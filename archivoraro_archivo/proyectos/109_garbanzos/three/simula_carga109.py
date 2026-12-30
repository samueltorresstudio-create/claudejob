# simula_carga109.py — LA CARGA EN CORTE: 12 sacudidas simuladas (patatas ovaladas + maleta rígida, con rozamiento). python3 simula_carga109.py → carga109.js (un JSON con «export default» delante, para que sync.sh lo copie)
# Metros, ejes de la caja: x −2,05…2,05 (centro 0), y 0 = suelo de la caja. Patata = dos discos de radio R separados ±C a lo largo (se dibuja como óvalo de semiejes R+C y R, que cabe dentro).
# Cada sacudida: todo salta, la maleta salta más, debajo queda hueco, las patatas vecinas ruedan dentro y la maleta cae un escalón más arriba.
import numpy as np, json, base64, math, sys, os, time
from numba import njit
AQUI = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(int(os.environ.get('SEM', 109)))
HW, W, H, RC, NS, NF, FPS = 2.05, 1.15, .75, .06, 12, 28, 30; N = int(os.environ.get('N', 215)); G9 = 9.8; HOL = .0012      # HOL: holgura del choque, para que ni a medio camino se toquen de más
@njit(cache=True)
def caja(px, py, sx, sy, a):      # distancia de un punto a la maleta (esquinas redondas) y normal hacia fuera
    c, s = math.cos(a), math.sin(a); dx, dy = px - sx, py - sy; lx, ly = dx * c + dy * s, -dx * s + dy * c; hx, hy = W / 2 - RC, H / 2 - RC; qx, qy = abs(lx) - hx, abs(ly) - hy; ix, iy = (1. if lx >= 0 else -1.), (1. if ly >= 0 else -1.)
    if qx > 0 and qy > 0: d = math.hypot(qx, qy); nx, ny = ix * qx / d, iy * qy / d; d -= RC
    elif qx > qy: d = qx - RC; nx, ny = ix, 0.
    else: d = qy - RC; nx, ny = 0., iy
    return d, nx * c - ny * s, nx * s + ny * c
@njit(cache=True)
def paso(X, V, A, O, R, C, WI, S, SV, dt, mu, amort, IT, wS, wI, m0, m1):
    n = len(R); P = X.copy(); X[:] = X + V * dt; X[:, 1] -= G9 * dt * dt; A0 = A.copy(); A += O * dt; S0 = S.copy(); S += SV * dt; S[1] -= G9 * dt * dt
    cel = .25; nx = int(2 * HW / cel) + 2; ny = 40; cab = -np.ones((nx, ny), np.int64); sig = -np.ones(n, np.int64); CI = np.empty(n * 10, np.int64); CJ = np.empty(n * 10, np.int64); m = 0
    for i in range(n):
        a, b = min(nx - 1, max(0, int((X[i, 0] + HW) / cel))), min(ny - 1, max(0, int(X[i, 1] / cel)))
        for u in range(max(0, a - 1), min(nx, a + 2)):
            for v in range(max(0, b - 1), min(ny, b + 2)):
                j = cab[u, v]
                while j >= 0:
                    if (X[i, 0] - X[j, 0]) ** 2 + (X[i, 1] - X[j, 1]) ** 2 < (R[i] + R[j] + C[i] + C[j] + .01) ** 2 and m < n * 10: CI[m] = i; CJ[m] = j; m += 1
                    j = sig[j]
        sig[i] = cab[a, b]; cab[a, b] = i
    for it in range(IT):
        for k in range(m):
            i, j = CI[k], CJ[k]
            for p in (-1, 1):
                for q in (-1, 1):
                    ox, oy, ux_, uy_ = p * C[i] * math.cos(A[i]), p * C[i] * math.sin(A[i]), q * C[j] * math.cos(A[j]), q * C[j] * math.sin(A[j])
                    dx, dy = X[i, 0] + ox - X[j, 0] - ux_, X[i, 1] + oy - X[j, 1] - uy_; d = math.hypot(dx, dy) + 1e-12; pen = R[i] + R[j] + HOL - d
                    if pen <= 0: continue
                    nxx, nyy = dx / d, dy / d; ax, ay = ox - nxx * R[i], oy - nyy * R[i]; bx, by = ux_ + nxx * R[j], uy_ + nyy * R[j]
                    ri, rj = ax * nyy - ay * nxx, bx * nyy - by * nxx; l = pen / (2 + WI[i] * ri * ri + WI[j] * rj * rj)
                    X[i, 0] += nxx * l; X[i, 1] += nyy * l; X[j, 0] -= nxx * l; X[j, 1] -= nyy * l; A[i] += WI[i] * ri * l; A[j] -= WI[j] * rj * l
                    tx, ty = -nyy, nxx; s = (X[i, 0] - P[i, 0] - (A[i] - A0[i]) * ay - X[j, 0] + P[j, 0] + (A[j] - A0[j]) * by) * tx + (X[i, 1] - P[i, 1] + (A[i] - A0[i]) * ax - X[j, 1] + P[j, 1] - (A[j] - A0[j]) * bx) * ty
                    ti, tj = ax * ty - ay * tx, bx * ty - by * tx; f = max(-mu * l, min(mu * l, s / (2 + WI[i] * ti * ti + WI[j] * tj * tj)))
                    X[i, 0] -= f * tx; X[i, 1] -= f * ty; X[j, 0] += f * tx; X[j, 1] += f * ty; A[i] -= WI[i] * ti * f; A[j] += WI[j] * tj * f
        for i in range(n):
            for p in (-1, 1):
                ox, oy = p * C[i] * math.cos(A[i]), p * C[i] * math.sin(A[i]); d, ux, uy = caja(X[i, 0] + ox, X[i, 1] + oy, S[0], S[1], S[2]); pen = R[i] + HOL - d
                if pen > 0:
                    ax, ay = ox - ux * R[i], oy - uy * R[i]; cx, cy = X[i, 0] + ax - S[0], X[i, 1] + ay - S[1]; ri, rn = ax * uy - ay * ux, cx * uy - cy * ux; l = pen / (1 + WI[i] * ri * ri + wS + wI * rn * rn)
                    X[i, 0] += ux * l; X[i, 1] += uy * l; A[i] += WI[i] * ri * l; S[0] -= ux * l * wS; S[1] -= uy * l * wS; S[2] -= wI * rn * l
                    tx, ty = -uy, ux; s = (X[i, 0] - P[i, 0] - (A[i] - A0[i]) * ay) * tx + (X[i, 1] - P[i, 1] + (A[i] - A0[i]) * ax) * ty - ((S[0] - S0[0] - (S[2] - S0[2]) * cy) * tx + (S[1] - S0[1] + (S[2] - S0[2]) * cx) * ty)
                    ti = ax * ty - ay * tx; f = max(-.5 * mu * l, min(.5 * mu * l, s / (1 + WI[i] * ti * ti))); X[i, 0] -= f * tx; X[i, 1] -= f * ty; A[i] -= WI[i] * ti * f
                for (ux, uy, e) in ((0., 1., X[i, 1] + oy), (1., 0., X[i, 0] + ox + HW), (-1., 0., HW - X[i, 0] - ox)):
                    pen = R[i] - e
                    if pen > 0:
                        ax, ay = ox - ux * R[i], oy - uy * R[i]; ri = ax * uy - ay * ux; l = pen / (1 + WI[i] * ri * ri); X[i, 0] += ux * l; X[i, 1] += uy * l; A[i] += WI[i] * ri * l; tx, ty = -uy, ux
                        s = (X[i, 0] - P[i, 0] - (A[i] - A0[i]) * ay) * tx + (X[i, 1] - P[i, 1] + (A[i] - A0[i]) * ax) * ty; ti = ax * ty - ay * tx; f = max(-mu * l, min(mu * l, s / (1 + WI[i] * ti * ti))); X[i, 0] -= f * tx; X[i, 1] -= f * ty; A[i] -= WI[i] * ti * f
        c, s = math.cos(S[2]), math.sin(S[2])
        for ex, ey in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            ax, ay = ex * (W / 2 - RC), ey * (H / 2 - RC); rx, ry = ax * c - ay * s, ax * s + ay * c - RC; pen = -(S[1] + ry)
            if pen > 0 and wS > 0: w = wS + wI * rx * rx; S[1] += pen * wS / w; S[2] += wI * rx * pen / w
    k = math.exp(-amort * dt); V[:] = (X - P) / dt * k; O[:] = (A - A0) / dt * k; SV[:] = (S - S0) / dt * k
    for i in range(n):
        v = math.hypot(V[i, 0], V[i, 1])
        if v > 3.2: V[i] *= 3.2 / v
@njit(cache=True)
def solape(X, A, R, C, S):
    m = 0.; n = len(R)
    for i in range(n):
        for p in (-1, 1):
            xi, yi = X[i, 0] + p * C[i] * math.cos(A[i]), X[i, 1] + p * C[i] * math.sin(A[i])
            for j in range(i + 1, n):
                if abs(yi - X[j, 1]) < .2 and abs(xi - X[j, 0]) < .2:
                    for q in (-1, 1): m = max(m, R[i] + R[j] - math.hypot(xi - X[j, 0] - q * C[j] * math.cos(A[j]), yi - X[j, 1] - q * C[j] * math.sin(A[j])))
            d, a, b = caja(xi, yi, S[0], S[1], S[2]); m = max(m, R[i] - d, R[i] - yi, R[i] - HW - xi, xi - HW + R[i])
    return m
R = rng.uniform(.053, .070, N); C = R * rng.uniform(.34, .68, N); WI = 1 / (.25 * ((R + C) ** 2 + R ** 2)); mS = 52.; wS, wI = 1 / mS, 6 / (mS * (W * W + H * H)); DT = 1 / 30 / 24
def corre(s, T, mu=.55, am=.4, IT=5, fija=False):
    X, V, A, O, S, SV = s
    for k in range(int(round(T / DT))):
        S0 = S.copy(); paso(X, V, A, O, R, C, WI, S, SV, DT, mu, am, IT, 0. if fija else wS, 0. if fija else wI, 0., 0.)
        if fija: S[:] = S0; SV[:] = 0
# llenado: la maleta en el fondo y las patatas caen en lluvia, más por el centro, para que hagan montón
X = np.zeros((N, 2)); y = .13; i = 0
while i < N:
    s = max(.40, 1 - max(0, y - 1.35) * .26); xs = np.arange(-HW + .12, HW - .11, .215) + rng.uniform(-.01, .01)
    for q in xs:
        if i < N and abs(q) < HW * s and not (abs(q) < W / 2 + .13 and y < H + .13): X[i] = (q, y); i += 1
    y += .20
st = [X, rng.normal(0, .2, (N, 2)), rng.uniform(0, 6.28, N), np.zeros(N), np.array([0., H / 2, 0.]), np.zeros(3)]; copia = lambda s: [q.copy() for q in s]
corre(st, 2.4, am=1.2, IT=8, fija=True); corre(st, 1.0, am=8, IT=12, fija=True)
sup = lambda X: [round(float(max([X[i, 1] + R[i] for i in range(N) if abs(X[i, 0] - x) < .15] or [0])), 2) for x in np.linspace(-1.9, 1.9, 9)]
print('lleno, solape mm', round(1000 * solape(st[0], st[2], R, C, st[4]), 2), 'superficie', sup(st[0]), flush=True)
FR = [(st[0].copy(), st[2].copy(), st[4].copy())]; ESC = [.095, .10, .105, .11, .115, .115, .115, .115, .115, .115, .11, .08]; y0 = H / 2      # al final queda ENCIMA del montón, con más de media maleta por fuera de las tablas
TS = .23; TAk = lambda k: .12 + .016 * k      # el golpe levanta la maleta en TS segundos y la aguanta en el aire TA (las de los lados ruedan debajo); luego cae sola
def sacude(s, J, k, seed):
    TA = TAk(k)
    r = np.random.default_rng(seed); X, V, A, O, S, SV = s; h = X[:, 1] / 1.6; F = min(1.2, .85 + .03 * k); lado = r.choice([-1, 1])
    V[:, 1] += F * (.70 + .45 * h) + r.normal(0, .12, N); V[:, 0] += r.normal(0, .16, N) - .42 * X[:, 0] * np.clip(h, 0, 1.2) ** 2; O += r.normal(0, 2.5, N)
    y0, x0, a0 = S[1], S[0], S[2]; a1 = lado * .035; enc = []; q = (np.abs(X[:, 0]) > .5) & (np.abs(X[:, 0]) < 1.15) & (X[:, 1] < y0 + .1); V[q, 0] -= (.8 + .07 * k) * np.sign(X[q, 0])
    if k > 6: q = (np.abs(X[:, 0] - x0) < W / 2 + .05) & (X[:, 1] > y0 + H / 2 - .02); V[q, 0] += (.9 + .12 * (k - 6)) * np.sign(X[q, 0] - x0 + 1e-6); O[q] -= 9 * np.sign(X[q, 0] - x0 + 1e-6)      # las que van encima ruedan hacia los lados: la maleta se queda limpia
    for i in range(int(round(NF / FPS / DT))):
        t = (i + 1) * DT
        if t <= TS + TA:
            u = min(1, t / TS); e = u * (1.6 - .2 * u - .4 * u * u); S0 = np.array([x0 * (1 - .3 * e), y0 + J * e, a0 + (a1 - a0) * e]); S[:] = S0; SV[:] = 0; paso(X, V, A, O, R, C, WI, S, SV, DT, .45, .4, 5, 0., 0., 0., 0.); S[:] = S0; SV[:] = 0
        else: paso(X, V, A, O, R, C, WI, S, SV, DT, .55, .5 if t < .7 else 4., 6, wS, wI, 0., 0.)
        if (i + 1) % 24 == 0: enc.append((X.copy(), A.copy(), S.copy()))
    for j in range(15): corre(s, DT * 24, am=2.5 + .4 * j, IT=9); enc.append((X.copy(), A.copy(), S.copy()))      # el asentamiento también se graba
    return enc[:20] + [enc[int(round(q)) - 1] for q in np.linspace(20, len(enc), 9)[1:]]
t0 = time.time()
for k in range(NS):
    ob = (sum(ESC[:k + 1]) - (y0 - H / 2)) * (1 if k < 9 else 1); ob = min(ob, .19); lo, hi, mejor = ob, ob + .30, None      # lo que falte de una sacudida se recupera en la siguiente
    for q in range(8):
        J = (lo + hi) / 2; s = copia(st); g = sacude(s, J, k, 100 * k + q % 2); sube = s[4][1] - y0; nota = abs(sube - ob) + (.6 if k == NS - 1 else .25) * max(0, abs(s[4][2]) - (.05 if k == NS - 1 else .10)) + .05 * abs(s[4][0])
        if mejor is None or nota < mejor[0]: mejor = (nota, s, g, J, sube)
        if abs(sube - ob) < .014 and abs(s[4][2]) < (.07 if k == NS - 1 else .13): break
        if sube < ob: lo = J
        else: hi = J
        if hi - lo < .02: lo, hi = ob, ob + .30 + .02 * q
    nota, s2, g, J, sube = mejor; b0, c0 = st[0], st[4]; st = s2; X = st[0]; den = lambda Z, S: (abs(Z[:, 0] - S[0]) < W / 2) & (Z[:, 1] < S[1] - H / 2 + .02)
    nue = int((den(X, st[4]) & ~den(b0, c0)).sum()); y0 = st[4][1]; FR += g
    print(f'{k + 1:2d} salto {J * 100:4.1f} sube {sube * 100:5.1f} cm · base de la maleta {y0 - H / 2:.2f} m · giro {math.degrees(st[4][2]):5.1f}° x {st[4][0]:.2f} · entran debajo {nue} · solape máx {1000 * max(solape(a, b, R, C, c) for a, b, c in g):.2f} mm · sup {sup(X)} · {time.time() - t0:.0f} s', flush=True)
m = [solape((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, R, C, (a[2] + b[2]) / 2) for a, b in zip(FR, FR[1:])]; print('solape a medio camino entre fotogramas: máx %.2f mm, media %.2f mm' % (1000 * max(m), 1000 * np.mean(m)))
base = np.floor(FR[0][1] / (2 * math.pi)) * 2 * math.pi; Q = np.array([np.column_stack([np.round(a * 8000), np.round((b - base) * 1000)]) for a, b, c in FR]).astype('<i2')
d = dict(nota='int16 en base64: fotograma, patata, (x*8000, y*8000, giro*1000 rad, sin saltos de vuelta). maleta: [x, y del centro, giro] por fotograma. Sacudida k (0…11): fotogramas k*28 … k*28+28, u = k/12 … (k+1)/12', n=N, fot=len(FR), sac=NS, porSac=NF, r=[round(float(v), 4) for v in R], c=[round(float(v), 4) for v in C], maleta=[[round(float(v), 4) for v in c] for a, b, c in FR], b64=base64.b64encode(Q.tobytes()).decode())
open(AQUI + '/carga109.js', 'w').write('export default ' + json.dumps(d, separators=(',', ':')) + ';\n'); print('carga109.js', os.path.getsize(AQUI + '/carga109.js') // 1024, 'KB', len(FR), 'fotogramas')
