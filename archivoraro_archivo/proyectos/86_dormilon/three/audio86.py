# audio86.py — sonido del VÍDEO COMPLETO del 86 (sin voz): música A del 82, viento, un efecto por acción, silencio en «ese agujerito es justo su error».
# Uso (desde three/): python3 audio86.py salida.wav
import os, sys, wave, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, '/home/user/claudejob/.claude/skills/archivoraro/scripts')
sys.path.insert(0, '/home/user/claudejob/archivoraro_archivo/proyectos/82_cabezas_carton/video')
import video86 as V
from audio_core import Mix, SR
import musopts as MO
OUTF = sys.argv[1]; TOTAL = V.TOT; CUT = TOTAL - .05
WK = os.path.join(os.path.dirname(os.path.abspath(OUTF)), 'aud86'); os.makedirs(WK, exist_ok=True)
json.dump({'total': TOTAL, 'cut': CUT, 'ev': [], 'beats': []}, open(WK + '/events.json', 'w'))
m = Mix(WK, seed=86); rng = np.random.default_rng(86)
def thud(w, g=.2): m.add(m.layer(m.hit(110, 40, .35, .14), m.noise(.1, 150, 1500, .001, .06) * .6), w, g)
def step(w, g=.05): m.add(m.layer(m.hit(140, 60, .1, .07), m.noise(.06, 300, 2500, .002, .05) * .7), w, g, rng.uniform(-.2, .2))
def rope(w, g=.06): m.add(m.noise(.18, 1200, 5000, .01, .15), w, g)
def ping(w, g=.18):
    m.add(m.layer(m.tone(2600, .35, .0005, .3) * .5, m.tone(3900, .25, .0005, .2) * .3, m.noise(.05, 2000, 9000, .0005, .04)), w, g)
    m.add(m.noise(.25, 200, 1800, .002, .2), w + .01, g * .6)
def shot(w, g=.35): m.add(m.layer(m.hit(90, 30, .5, .35), m.noise(.5, 300, 6000, .001, .4)), w, g); m.add(m.echo(m.noise(.4, 200, 2000, .002, .3)), w + .15, g * .25)
def kick(w, g=.3): m.add(m.layer(m.noise(.05, 800, 7000, .0005, .04), m.hit(200, 70, .15, .1)), w, g, .1)
def click(w, g=.08): m.add(m.layer(m.tone(3200, .03, .0005, .02), m.noise(.02, 3000, 9000, .0005, .015)), w, g)
def laugh(w, g=.045, f=392):
    for k in range(5): m.add(MO.pluck(MO.NT(7 + 2 * k, f)), w + k * .11, g)
def snore(w, g=.035): m.add(m.noise(.7, 90, 600, .25, .35), w, g)
def walk(a, b, every=.27, g=.05):
    k = a
    while k < b: step(k, g); k += every
def heart(a, b, g=.12):
    k = a
    while k < b: m.add(m.hit(60, 40, .12, .1), k, g); m.add(m.hit(55, 38, .1, .08), k + .17, g * .7); k += .62
# ---------- música ----------
E0 = V.T0[6] - .2                       # el enemigo: sin melodía
MO.optA(m, 0, V.T_ASOMA - .6, .9); MO.optA(m, V.T_ASOMA - .6, V.T_PING, .6, mel=False); MO.optA(m, V.T_PING + .2, E0, .9)
MO.optA(m, E0, V.T_PUSH9 + .2, .7, mel=False); MO.optA(m, V.T_PUSH9 + .2, V.C1, .3, mel=False)   # «su error»: baja, pero sin silencio muerto
# silencio en «Y ese agujerito es justo su error.» → la casa (silencio de casa) → tensión
MO.optA(m, V.C2, V.T_DISP14 - .1, .55, mel=False); MO.optA(m, V.T_BRILLA - .1, CUT, .95)
m.amb(m.bed_noise(150, 1100, .5, .2), 0, V.C1, .012); m.amb(m.bed_noise(200, 900, .2, .1), V.C1, V.C2, .02)
# la casa: tic-tac de reloj (que no haya silencios muertos) y música muy baja sin melodía
k = V.C1 + .15
while k < V.C2 - .1: m.add(m.layer(m.tone(2400 if int((k - V.C1) / .5) % 2 else 1900, .03, .0005, .025), m.noise(.02, 2500, 8000, .0005, .015)), k, .05); k += .5
MO.optA(m, V.C1 + .1, V.C2 - .1, .35, mel=False)
m.amb(m.bed_noise(150, 1100, .5, .2), 0, 0.01, .0); m.amb(m.bed_noise(150, 1100, .5, .2), V.C2, CUT, .012)
# ---------- frases 1-2 (como el clip) ----------
for k in range(V.NV): m.whoosh(V.T_ATA0 + k * V.VUELTA + .05, .022, .18); rope(V.T_ATA0 + k * V.VUELTA + .12, .03)
rope(V.T_NUDO - .08, .09); thud(V.T_NUDO + .01, .14); m.add(m.layer(m.hit(320, 120, .08, .05), m.noise(.04, 1500, 6000, .0005, .03)), V.T_NUDO, .12)
walk(V.T_BAJA + .15, V.T_SIENTA - .1); thud(V.T_SIENTA, .1)
m.whoosh(V.T_GIRO + .2, .04, .5); m.sting(V.T_TELE - .05, .04); m.whoosh(V.T_ACER - .1, .04, .6); m.whoosh(V.T_ACER + .5, .035, .5)
shot(V.T_DISP1, .3); m.whoosh(V.T_BALA0 + .05, .05, .7); ping(V.T_PING, .2)   # francotirador presentado: zoom, rodeo, disparo, bala, ¡ping!
walk(V.T_SG0, V.T_SG1, .25, .07); m.whoosh(V.T_GOLPE - .12, .04, .2); kick(V.T_GOLPE, .32); thud(V.T_GOLPE + .02, .1)
# frase 3: el dedo · se queda de piedra
m.ding(V.T_DEDO + .1, .025, 1568); snore(V.fin(2) + .2)
# frase 4: se levanta, va al fusil; clics de la mira milímetro a milímetro
walk(V.T_LEV + .4, V.T_FUSIL); walk(V.T_LEV + .3, V.T_LEV + 2.6, .3, .03)
m.whoosh(V.T_SCOPE_IN + .1, .03, .6)
for s in V.SALTOS: click(s, .1)
m.whoosh(V.fin(3) + .15, .03, .4)   # v9: el círculo de la mira se cierra
# frase 5: cuerda al gatillo, vuelve, tropiezo
for k in range(4): rope(V.T_GAT + .3 + k * .3, .04)
walk(V.T_VUELVE, V.T_SIENTA2 - .05); thud(V.T_SIENTA2, .08); walk(V.T_FG0, V.T_TROP, .3, .04)
m.add(m.noise(.3, 1500, 6000, .02, .25), V.T_TROP, .06); m.whoosh(V.T_TROP + .05, .03, .3)
# frase 6: risas
laugh(V.T_BURLA + .2); laugh(V.T_BURLA + .9, .04, 440); laugh(V.fin(5) - .3, .04, 330)
# frase 7: prismáticos y viaje
click(V.T_PRIS + .2, .06); m.whoosh(V.T_VUELO0 + .2, .05, 1.4); m.whoosh(V.T_ORB0, .03, .9)
# frase 8: dispara; nuestras balas rebotan
m.whoosh(V.tw(6, "detrás"), .035, .5); shot(V.T_DISP8, .26); m.whoosh(V.T_DISP8 + .3, .035, .5)
for s in V.CHISPAS: ping(s, .14)
# frase 9: golpe de silencio
m.sting(V.T_PUSH9 + .05, .045)
# casa: la mirilla se pone negra
m.add(m.hit(80, 50, .25, .2), V.T_NEGRA, .2); m.sting(V.T_NEGRA + .02, .05)
# frases 12-13: latido y la luz se apaga
m.whoosh(V.C2 + .8, .03, .5); m.ding(V.tw(11, "lucecita"), .018, 1568)   # v9: se abre el círculo de la mira; se enciende la lucecita
heart(V.T_IN13 - .5, V.T_IMPACTO - .05)   # v9: el latido sigue mientras la bala vuela
m.ding(V.tw(12, "brilla"), .02, 1760); m.ding(V.tw(12, "brilla", 1), .02, 1760); m.add(m.hit(70, 40, .4, .3), V.T_APAGA, .25)
# frase 14: va a la cuerda, tira, disparo, bala, impacto
walk(V.T_SG_VA0, V.T_SG_VA1); rope(V.T_TIRA14 - .1, .1)
shot(V.T_DISP14, .5); m.whoosh(V.T_IN15, .05, .8)
m.add(m.layer(m.tone(2300, 1.3, .25, .35) * .35, m.noise(1.3, 1500, 7000, .3, .4) * .5), V.T_IN15 + .5, .06); m.whoosh(V.T_IMPACTO - .5, .05, .5)   # v9: silbido de la bala por la mira
m.add(m.layer(m.tone(1800, .4, .0005, .35) * .5, m.noise(.08, 2000, 9000, .0005, .06)), V.T_IMPACTO, .2); thud(V.T_IMPACTO + .02, .15)
m.ding(V.T_BRILLA + .05, .03, 2093); m.whoosh(V.T_OUT16 + .2, .03, .5)
# v10: final: celebran (risas y saltos) → ¡chsss! → almohada → ronca → el dedo
laugh(V.T_FIESTA, .05, 392); laugh(V.T_FIESTA + .25, .045, 494); thud(V.T_FIESTA + .1, .05); thud(V.T_FIESTA + .45, .05)
m.add(m.noise(.55, 2500, 7000, .04, .3), V.T_CHIST, .09)                      # ¡chsss!
m.add(m.noise(.25, 200, 1200, .02, .2), V.T_ALMOHADA + .3, .06)                # la almohada
snore(V.T_ACURRUCA + .2, .045); snore(V.T_ACURRUCA + 1.3, .04)
m.ding(V.T_DEDO_FIN + .05, .03, 1568)
# ---------- mezcla ----------
rms = lambda x: np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-6] ** 2))
bed = m.bed / rms(m.bed) * .06; fx = m.fx / (np.abs(m.fx).max() + 1e-9) * .6
mix = (bed + fx)[:int(TOTAL * SR)]; fo = int(.4 * SR); ci = int(CUT * SR); mix[ci - fo:ci] *= np.linspace(1, 0, fo)[:, None]; mix[ci:] = 0
mix *= .9 / np.abs(mix).max()
with wave.open(OUTF, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('audio', round(TOTAL, 2), 's')
