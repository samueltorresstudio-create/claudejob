# camino109.py — EL SUELO del 109 y el sitio del camión, IGUAL que en escenario109.js (lo comprueba prueba_camino109.py). Metros.
#   caminoZ(x) línea del camino · caminoY(x, d=0) altura (d = metros a un lado; + hacia la cámara) · suelo(x, z) altura en cualquier sitio
#   camion(x, …) → dict para la clave «camion» con el camión YA posado (altura, cabeceo, balanceo, giro de ruedas) · punto(cam, [lx, ly, lz]) → punto del camión en el mundo · conductor(cam) → pies del conductor
#   GORDOS = x de los 12 baches gordos · carga_u(x) → u de la carga para que cada bache gordo dé una sacudida
import math
R, EJE_D, EJE_T, VIA = .50, 2.42, -1.95, .92      # radio de rueda, eje delantero y trasero (x local), media vía
GORDOS = [28.6, 38.0, 48.2, 57.4, 67.6, 77.0, 87.2, 96.6, 106.6, 116.2, 126.2, 135.8]
def _ss(a, b, x): t = max(0., min(1., (x - a) / (b - a))); return t * t * (3 - 2 * t)
# baches: [x, d, hondo, largo, ancho]
BACHES = [[g, .35 * (-1) ** i, .42, .95, 1.75] for i, g in enumerate(GORDOS)] + [[g + o, l, h, .52, .85] for i, g in enumerate([18.6] + GORDOS) for o, l, h in ((3.4, .95 * (-1) ** i, .20), (6.3, -.80 * (-1) ** i, .17))]
LOMAS = [(66, -212, 17), (-150, -220, 13), (232, -205, 13)]      # cerros de los pueblos
def env(x): return _ss(30, 46, x) * (1 - _ss(134, 150, x))
def caminoZ(x): return 2 + 14 * _ss(9, 31, x) - 14 * _ss(160, 184, x) - 1.4 * math.sin(2 * math.pi * (x - 45) / 70) * env(x)
def caminoZp(x): return (caminoZ(x + .05) - caminoZ(x - .05)) / .1
def campo(x, z):
    a = abs(z)
    if a <= 4.7: return 0.
    esp = _ss(138, 144, x) * (1 - _ss(166, 172, x)); lej = _ss(420, 640, abs(x - 65)) * 34
    if z > 0:
        bajo = (-.35 - .5 * _ss(10, 30, x) + .22 * math.sin(x * .11 + .5) * env(x) + .45 * _ss(134, 150, x) + .06 * math.sin(x * .19 + 1) * math.sin(z * .23) * _ss(8, 12, z)); bajo = bajo * (1 - esp * (1 - _ss(23, 30, z))) - .03 * esp
        y = bajo * _ss(4.7, 8.5, z) + _ss(44, 330, z) * (20 + 9 * math.sin(x * .013 + 1) + 5 * math.sin(x * .031 + z * .011))
    else:
        apr = _ss(-14, -8, x) * (1 - _ss(12, 17, x)) * (1 - _ss(11, 15, a)); y = -.45 * _ss(4.7, 8.5, a) * (1 - apr) + _ss(16, 90, a) * 3.2 + _ss(70, 330, a) * (24 + 12 * math.sin(x * .012 + 2.2) + 6 * math.sin(x * .027 + z * .010))
        for cx, cz, al in LOMAS: y += al * math.exp(-((x - cx) / 44) ** 2 - ((z - cz) / 34) ** 2)
    return y + lej * _ss(20, 120, a)
def lado(x, z): return (z - caminoZ(x)) / math.hypot(1, caminoZp(x))
def baches(x, d):
    y = 0.
    for g, l, h, a, b in BACHES:
        q = abs(x - g)
        if q < 4: k = math.exp(-((d - l) / b) ** 2); y += k * (-h * math.exp(-(q / a) ** 2) + .38 * h * math.exp(-((q - a * 1.95) / (a * .55)) ** 2))
    return y * (1 - _ss(2.3, 3.2, abs(d)))
def suelo(x, z):
    y = campo(x, z)
    if 9 < x < 186 and z > 4.7:
        d = lado(x, z)
        if abs(d) < 3.2: y += baches(x, d)
    return y
def caminoY(x, d=0.): return suelo(x, caminoZ(x) + d * math.hypot(1, caminoZp(x)))
def _media(x, z, ry, lx, lz, m):      # suelo medio alrededor de un punto del camión, m metros delante y detrás
    c, s = math.cos(ry), math.sin(ry); t = 0.
    for i in range(-2, 3): a = lx + i * m / 2; t += suelo(x + a * c + lz * s, z - a * s + lz * c)
    return t / 5
def camion(x, z=None, ry=None, suave=.7, dy=0., cab=0., bal=0., **k):
    """Camión posado con el centro en x (en el camino si no se da z). suave = metros que promedia la caja (las ruedas siguen el suelo exacto solas); dy = metros en el aire; cab, bal = radianes de más"""
    if z is None: z = caminoZ(x)
    if ry is None: ry = -math.atan(caminoZp(x))
    q = [[_media(x, z, ry, lx, lz, suave) for lz in (VIA, -VIA)] for lx in (EJE_D, EJE_T)]; yd, yt = sum(q[0]) / 2, sum(q[1]) / 2; L = EJE_D - EJE_T
    c0 = math.atan((yd - yt) / L); b0 = math.atan((q[0][1] + q[1][1] - q[0][0] - q[1][0]) / (4 * VIA))
    return dict(dict(p=[round(v, 4) for v in (x, yt + (yd - yt) * (-EJE_T) / L + dy, z)], ry=round(ry, 5), cab=round(c0 + cab, 5), bal=round(b0 + bal, 5), rueda=round(x / R, 4)), **k)
def punto(cam, l):      # misma cuenta que el grupo 3D: giro ry·bal·cab alrededor del suelo bajo el centro, más susp
    p, ry, a, b = cam['p'], cam.get('ry', 0), cam.get('cab', 0), cam.get('bal', 0); x, y, z = l; y += cam.get('susp', 0)
    x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a); y, z = y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
    return [round(v, 4) for v in (p[0] + x * math.cos(ry) + z * math.sin(ry), p[1] + y, p[2] - x * math.sin(ry) + z * math.cos(ry))]
COND = [1.66, .36, .42]      # pies del conductor (de pie, de 2 m: la cabeza queda en el centro de la ventanilla)
def conductor(cam): return punto(cam, COND)
_X0 = [g - EJE_D - .3 for g in GORDOS] + [GORDOS[-1] - EJE_D + 9.5]
def carga_u(x):
    if x <= _X0[0]: return 0.
    for i in range(12):
        if x < _X0[i + 1]: return (i + (x - _X0[i]) / (_X0[i + 1] - _X0[i])) / 12
    return 1.
