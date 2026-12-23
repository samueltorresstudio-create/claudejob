# altura del suelo del 90 (la misma cuenta que gy en campo90.js)
import math
S = math.sin
def ss(a, b, x): t = max(0., min(1., (x - a) / (b - a))); return t * t * (3 - 2 * t)
def nz(x, z): return S(x * .41 + 1.3) * S(z * .53 - .7) + .6 * S(x * .97 + z * .61) + .4 * S(x * 1.9 - z * 1.3)
def gy(x, z):
    if x < -150: return 0.
    if x > 150: u = x - 300; h = math.hypot(u, z); return .12 * nz(u * .5, z * .5) * ss(6, 16, h) * (1 - ss(13, 18, z)) + 1.6 * ss(26, 60, h) * (1 + .4 * nz(u * .12, z * .12)) * (1 - ss(6, 18, z)) + 2.03 * ss(8, 18, z) + 7.0 * ss(35, 64, z) * (1 + .16 * nz(u * .2, 2) * ss(38, 50, z)) - 9 * ss(66, 88, z)
    y = .05 * nz(x * .9, z * .9) * ss(4, 9, math.hypot(x * .7, z)); y += -7.2 * ss(-9, -26, z) + (7.2 - 2.2) * ss(-38, -56, z) - 3.5 * ss(-70, -92, z)
    y += .9 * nz(x * .16, z * .16) * ss(-14, -24, z) * (1 - ss(-46, -55, z)); y += -13 * ss(8.5, 30, z); y += -3.0 * ss(24, 60, abs(x)) * (1 - ss(-10, -30, z)); return y
