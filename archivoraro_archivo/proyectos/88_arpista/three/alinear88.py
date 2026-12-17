# alinear88.py — alinea el guion v3 con la voz ORIGINAL (pausas de sil.txt) y pasa los tiempos a la voz RECORTADA (cortes88.json).
# Copia del método de alinear86.py (sin Whisper): casa las pausas con huecos entre palabras (DP) y reparte cada tramo por sílabas.
#   python3 alinear88.py orig.wav → ../audio/words88.json [[t0,t1,palabra,linea],...] en tiempos de voz88_recortada.mp3
import re, json, sys, os, wave, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); A = H + '/../audio'
FR = ["Este soldado clava veinticinco cañones de fusil en una tabla… y le pone una manivela.",
      "Su sargento golpea la tabla: «¡Cada vez que recargamos nos caen encima… y tú montando un arpa!»",
      "Pero él ni levanta la vista. Solo dice: «Que vengan corriendo.»",
      "Y se pone más raro. Carga los veinticinco… y tuerce cada cañón un poquito, uno hacia cada lado.",
      "Desde ese día le llaman «el arpista». «Oye, arpista, ¿nos tocas algo?»",
      "Mientras, el capitán enemigo, con su café, lo tiene calculado.",
      "Cada fusil de esa trinchera tarda veinte segundos en recargar: cuando disparen, a correr.",
      "Es el día más fácil de su guerra.",
      "Y esa cuenta es justo su error.",
      "Verás: es como pasar el dedo por un peine: un solo gesto, y suenan todos los dientes.",
      "Y esta tabla no necesita recargar: veinticinco dientes, un solo giro.",
      "Los fusiles disparan, el enemigo corre, el suelo tiembla… y el arpista espera.",
      "Espera… hasta verles el blanco de los ojos.",
      "Gira la manivela… y la tabla ruge de punta a punta.",
      "La carga entera cae como fichas de dominó.",
      "El sargento, con la cara negra de humo, le suplica: «Arpista… toca otra.»"]
if __name__ == '__main__':
    WS = [(li, w) for li, l in enumerate(FR) for w in l.split()]
    def syl(w):
        w = re.sub(r'[^a-záéíóúüñ]', '', w.lower()); return max(1, len(re.findall(r'[aeiouáéíóúü]+', w))) + .15 * len(w) / 4
    S = np.array([syl(w) for _, w in WS]); C = np.concatenate([[0], np.cumsum(S)])
    def strength(i):
        w = WS[i][1]
        if i + 1 >= len(WS) or WS[i][0] != WS[i + 1][0]: return 0.0
        if re.search(r'(…|\.|\?|!|»|:)$', w): return .2
        if w.endswith(','): return .5
        return 8.0
    wv = wave.open(sys.argv[1]); sr = wv.getframerate(); a = np.frombuffer(wv.readframes(wv.getnframes()), np.int16).astype(np.float32) / 32768
    h = int(.01 * sr); n = len(a) // h; db = 20 * np.log10(np.array([np.sqrt(np.mean(a[i*h:(i+1)*h]**2)) for i in range(n)]) + 1e-9)
    on = np.where(db > db.max() - 38)[0]; t0, tend = on[0] / 100, (on[-1] + 1) / 100
    P = [tuple(map(float, l.split())) for l in open(A + '/sil.txt')]; P = [p for p in P if p[0] > t0 and p[1] < tend]
    speech = (tend - t0) - sum(b - a_ for a_, b in P); rate = C[-1] / speech
    bounds = [t0] + [x for p in P for x in p] + [tend]; spans = [(bounds[2 * i], bounds[2 * i + 1]) for i in range(len(P) + 1)]
    NW = len(WS); INF = 1e18; NS = len(spans); D = np.full((NS + 1, NW + 1), INF); B = np.zeros((NS + 1, NW + 1), int); D[0, 0] = 0
    for k in range(NS):
        dur = spans[k][1] - spans[k][0]
        for i in range(NW):
            if D[k, i] >= INF: continue
            for j in range(i + 1, min(NW, i + 25) + 1):
                r = (C[j] - C[i]) / dur / rate; c = 3 * np.log(r) ** 2 + (strength(j - 1) if j < NW else 0) * (1 if k < NS - 1 else 0)
                if D[k, i] + c < D[k + 1, j]: D[k + 1, j] = D[k, i] + c; B[k + 1, j] = i
    wi = [NW]
    for k in range(NS, 0, -1): wi.append(B[k, wi[-1]])
    wi = wi[::-1]; cuts = json.load(open(A + '/cortes88.json'))
    def rec(t):   # tiempo original → tiempo en la voz recortada
        d = 0
        for c0, c1 in cuts:
            if t >= c1: d += c1 - c0
            elif t > c0: return round(c0 - d, 3)
        return round(t - d, 3)
    out = []
    for si, (s0, s1) in enumerate(spans):
        ws = list(range(wi[si], wi[si + 1])); tot = sum(S[j] for j in ws); t = s0
        for j in ws:
            d = (s1 - s0) * S[j] / tot; out.append([rec(t), rec(t + d), WS[j][1], WS[j][0]]); t += d
        print(f'{rec(s0):6.2f}-{rec(s1):6.2f}', ' '.join(WS[j][1] for j in ws))
    json.dump(out, open(A + '/words88.json', 'w'), ensure_ascii=False)
