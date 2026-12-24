# proy.py — dónde cae en pantalla (1080x1920) cada personaje y la bala de cada boceto: python3 proy.py stb.json [01,02]
import json, math, sys
def pr(p, l, fov, q):
    f = [l[i]-p[i] for i in range(3)]; n = math.sqrt(sum(a*a for a in f)); f = [a/n for a in f]; r = [-f[2], 0, f[0]]; m = math.hypot(r[0], r[2]); r = [a/m for a in r]
    u = [r[1]*f[2]-r[2]*f[1], r[2]*f[0]-r[0]*f[2], r[0]*f[1]-r[1]*f[0]]; d = [q[i]-p[i] for i in range(3)]; z = sum(a*b for a, b in zip(d, f)); k = 960/math.tan(math.radians(fov/2))/z if z > .05 else 0
    return round(540 + k*sum(a*b for a, b in zip(d, r))), round(960 - k*sum(a*b for a, b in zip(d, u))), round(z, 1)
if __name__ == '__main__':
    HH = dict(fl=1.34, sa=1.36, mo=1.56, gl=1.06, gv=1.72, e1=1.34, e2=1.26, e3=1.08, e4=1.42, e5=1.30, bo=1.42, ab=1.10)
    for s in json.load(open(sys.argv[1])):
        if len(sys.argv) > 2 and s['name'][:2] not in sys.argv[2].split(','): continue
        print(s['name']); 
        for c in s['chars']:
            f = c['foot']; f = f if len(f) == 3 else [f[0], 0 if f[0] < 5 else 6.1, f[1]]; print('  ', c['who'], 'pies', pr(s['p'], s['l'], s['fov'], f), 'cabeza', pr(s['p'], s['l'], s['fov'], [f[0], f[1]+HH[c['who']]*1.05, f[2]]))
        for o in s.get('obj3', []):
            if o['k'].startswith('bol'): print('  ', o['k'], pr(s['p'], s['l'], s['fov'], o['p']))
