#!/usr/bin/env python3
"""audio110.py — sonido del 110 «El PIN en la fachada». python3 audio110.py SALIDA.wav [lista]
TODOS los golpes van atados a la palabra o a las variables de escenas110_a/_b/_c.py (M.T_PUM_a, M.FU_b…): si un animador mueve algo, el sonido se recoloca solo. Si una variable desaparece, se usa su palabra (RES) y se avisa.
Voz: ../audio/voz110_original.mp3 SIN TOCAR (ni corte ni pausa); la música y los efectos bajan cuando habla. SINVOZ=1 la deja fuera.
Sale SALIDA.wav (48 kHz, ya con su volumen final: al montar NO se le pasa loudnorm) y SALIDA.json (lista de sonidos). PISTAS=1 guarda además las pistas sueltas para medir.
El sonido va en 4 FASES (hasta «cero», hasta el corte 1, hasta el corte 2, final): al acabar cada una se corta de golpe todo lo suyo, ecos incluidos. Así el silencio de «cero» es silencio de verdad.
Sin viento en los movimientos de cámara (queja del 82), sin golpecitos regulares (queja del 85) y sin voces inventadas: solo habla su MP3."""
import json, math, os, subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly, lfilter
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import video110 as V
OUT = sys.argv[1]; SR = 48000; TOT = V.TOT; COLA = 3.0; N = int(round(TOT * SR)); NB = N + int(COLA * SR); pi = math.pi
rng = np.random.default_rng(110); R = rng.uniform; Q = lambda t: math.ceil(t * 30 - 1e-6) / 30      # Q = primer fotograma en el que se ve
tw, ini, ult = V.tw, V.ini, V.ult; C1, C2, T_BC, T_AB = V.T_C1, V.T_C2, V.T_BC, V.T_AB
RES = dict(T_TIR_a=lambda: tw(1, 'tarjeta'), T_CIE_a=lambda: tw(1, 'en'), T_LAN_a=lambda: tw(1, 'colgó') + .06, T_CLA_a=lambda: tw(1, 'tarjeta', 1) + .26, T_COG_a=lambda: tw(1, 'lado') + .42, T_LLE_a=lambda: tw(2, 'por') + .17, T_MET_a=lambda: tw(2, 'por') + .28, T_PUM_a=lambda: tw(2, 'escupe') + .02, T_BOF_a=lambda: tw(2, 'escupe') + .13, T_DES_a=lambda: tw(2, 'escupe') + .68, T_SUB_a=lambda: ult(2) + .02,
    T_PIS_b=lambda: tw(6, 'piscina') - .02, T_CH1_b=lambda: tw(6, 'piscina') + .26, T_CH2_b=lambda: tw(6, 'piscina') + .44, T_BARB_b=lambda: tw(6, 'barbacoa') + .10, T_SAL_b=lambda: tw(6, 'hasta') + .06, T_TRAY_b=lambda: tw(8, 'pide') - .06, T_POP_b=lambda: tw(8, 'langosta') + .02, T_LID_b=lambda: tw(8, 'langosta') + .64, T_LAZ_b=lambda: tw(8, 'todos') + .14, T_CAT_b=lambda: tw(8, 'todos') + .76, T_FRE_b=lambda: tw(9, 'camión') + .24, T_TAP_b=lambda: tw(9, 'champán') + .04, T_IDO_b=lambda: ult(9) + .10, T_SUST_b=lambda: tw(9, 'champán') + .30,
    T_APA_c=lambda: tw(12, 'cero') + .05, T_ENC_c=lambda: tw(13, 'paga') - .04, T_VUE_c=lambda: tw(14, 'es') - .22, T_COP_c=lambda: tw(11, 'PIN') + .22, T_SLT_c=lambda: tw(12, 'vibra') + .06, T_CAZ_c=lambda: tw(12, 'móvil') + .10, T_ABF_c=lambda: tw(15, 'cobró') + .16, T_TOM_c=lambda: tw(16, 'tarjetas') - .10, T_LAN_c=lambda: tw(17, 'invitar') + .12, T_CAE_c=lambda: tw(18, 'baja') + .22, T_POL_c=lambda: tw(18, 'vacía') - .02, AL2_c=lambda: tw(18, 'abre', 1) + .10, T_TAC_c=lambda: tw(18, 'abre', 1) + .76, MO2_c=lambda: tw(18, 'otro') - .06, T_SUB_c=lambda: tw(18, 'bote') - .02, T_PIN_c=lambda: tw(18, 'bote') + .30)
FALTAN = []
class _M:      # los tiempos de la animación; si falta uno, su palabra
    def __getattr__(s, n):
        if hasattr(V, n): v = getattr(V, n)
        elif n in RES: v = RES[n](); FALTAN.append(n)
        else: sys.exit(f'FALTA {n} en escenas110_*.py: ha cambiado de nombre')
        setattr(s, n, v); return v
M = _M()
APA, ENC = M.T_APA_c, M.T_ENC_c; SIL = ini(13) + .10      # de APA a SIL no suena NADA, solo su voz
PH = [APA, C1, C2, NB / SR]; FUN = [.010, .05, .05, .01]; fase = lambda w: next(i for i, p in enumerate(PH) if w < p - 1e-4)
FX, VALLE, MUS = [np.zeros((4, NB, 2), np.float32) for _ in range(3)]; AMB = np.zeros((NB, 2)); EV = []
# ================= herramientas (las del 102-109) =================
def A(x, w, g, pan=0, rv=.12, n=None):      # g = pico real; rv = cuánto va al eco de la calle; n = nombre para la lista
    if w >= TOT - .004 or len(x) < 2: return
    if APA - .005 <= w < SIL: sys.exit(f'SONIDO DENTRO DEL SILENCIO en {w:.2f}: {n}')
    if not np.isfinite(x).all(): sys.exit(f'SONIDO ROTO en {w:.2f}: {n}')
    f = fase(max(0, w)); x = nor(x); pon(FX[f], x, w, g, pan)
    if rv: pon(VALLE[f], x, w, g * rv, pan * .5)
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
def ponv(x, w, g, pan, rv=0, n=None):      # sonido largo que se mueve de lado: pan = lista de posiciones a lo largo de su duración
    f = fase(w); x = nor(x) * g; i = int(round(w * SR)); x = x[:NB - i]; p = np.clip(np.interp(np.arange(len(x)), np.linspace(0, len(x), len(pan)), pan), -.9, .9)
    y = np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1) * 1.414; FX[f][i:i + len(x)] += y
    if rv: VALLE[f][i:i + len(x)] += y * rv
    if n: EV.append((round(w, 3), n, round(float(g), 2)))
