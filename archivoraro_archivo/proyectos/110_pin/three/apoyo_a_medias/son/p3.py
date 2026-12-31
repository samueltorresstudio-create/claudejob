# ----- propios del 110 -----
pos = lambda x, k=30.: max(-.65, min(.65, x / k))
def grano(d, lo, hi, v0=14, v1=60, s=.45): return nor(banda(rng.standard_normal(len(tt(d))), lo, hi)) * (1 - s + s * np.abs(nor(banda(rng.standard_normal(len(tt(d))), v0, v1))))      # roce áspero que nunca va a compás
def brochazo(d, a=.02, fin=.10):      # brocha ancha y cargada: cerdas mojadas arrastrando pintura
    x = tt(d); e = np.clip(x / a, 0, 1) * np.clip((d - x) / fin, 0, 1) * (.75 + .25 * np.sin(pi * x / d)); return cap(nor(grano(d, 350, 2600) + .55 * grano(d, 2200, 6500, 20, 90) + .75 * grano(d, 110, 420, 8, 26)) * e, cap(rui(.07, 150, 1500, .001, .018), bar(210, 95, .09, .025) * .6) * .8)
def chof(): return cap(bar(R(260, 330), R(110, 140), .10, .028), rui(.10, 300, 2600, .002, .025) * .7, tarde(bar(480, 820, .06, .018) * .35, .05))      # pintura o agua blanda
def gota(): return bar(R(520, 760), R(1000, 1500), .06, .014, -3) * .8
def pop(f=360): x = tt(.09); return np.sin(2 * pi * np.cumsum(np.linspace(f, f * 2.3, len(x))) / SR) * env(.09, .002, .022)      # algo que brota
def chapuzon(g=1): return cap(bum(.7, 120, 45, .12) * .7, rui(1.1, 350, 5200, .012, .24), tarde(azar_(.7, .028, lambda: gota(), -.7) * .35, .16))
def pitido(f, d=.075): x = tt(d); return (np.sin(2 * pi * f * x) + .35 * np.sin(6 * pi * f * x)) * np.minimum(1, x / .003) * np.clip((d - x) / .012, 0, 1)
def caja(): return cap(clic(900), tarde(cap(campana(2093, .9, .22), campana(2637, .9, .22) * .8, campana(3951, .5, .10) * .4), .06), rui(.05, 900, 6000, .0008, .012) * .5)      # caja registradora
def papel(d=.16): return azar_(d, .012, lambda: rui(R(.008, .03), R(1200, 2600), R(6500, 11000), .0008, R(.003, .010)))
def billetes(d=.5): return cap(papel(d) * .8, rui(d, 1500, 8000, d * .15, d * .28) * .35)
def cristal(f=2300, c=.20): return cap(mod(f * R(.96, 1.04), (1, 2.32, 4.25, 6.4), .7, c, .45), rui(.01, 3000, 9000, .0003, .002) * .4)
def corcho(): return cap(bar(1100, 260, .10, .022) * 1.1, bum(.25, 210, 90, .04) * .9, rui(.05, 700, 7000, .0004, .010) * .8, tarde(rui(.4, 2500, 9500, .02, .10) * .35, .03))
def espuma(d): x = tt(d); return nor(grano(d, 1500, 9500, 6, 40, .35) + .5 * grano(d, 400, 1700, 6, 30)) * np.clip(x / .03, 0, 1) * np.exp(-x * 2.2) + .25 * azar_(d, .02, gota)[:len(x)]
def fuego(d=.6): return rui(d, 90, 1400, .05, d * .33)
def chisp(d, cada=.014): return azar_(d, cada, lambda: rui(R(.006, .018), R(1800, 3600), R(7000, 12000), .0002, R(.0012, .0045)), -.85)      # chisporroteo de cohete, al azar
def estallido(k=.5, tipo='bola'):      # k = 0…1 lo grande que es: golpe hondo + chasquido + chisporroteo que se apaga
    y = cap(bum(.9 + .9 * k, R(88, 118) - 22 * k, R(28, 36), .10 + .22 * k) * 1.1, rui(.06, 700, 8000, .0003, .010 + .006 * k) * .9, rui(1.0 + .7 * k, 60, 900, .002, .14 + .18 * k) * .8)
    return cap(nor(y), tarde(chisp(dict(palma=.55, bola=.75, aro=.45, sauce=1.5).get(tipo, .7), dict(sauce=.009).get(tipo, .016)) * (.20 + .12 * k), R(.07, .13)))
def cohete(d): x = tt(d); f = curva([420, 760, 1250, 1500], d) * (1 + .02 * nor(banda(rng.standard_normal(len(x)), 12, 40))); return nor((np.sin(2 * pi * np.cumsum(f) / SR) * .6 + nor(banda(rng.standard_normal(len(x)), 900, 6000)) * .55) * np.clip(x / .05, 0, 1) * np.clip((d - x) / .05, 0, 1) * (.35 + .65 * x / d))      # el cohete que sube (una cosa que vuela)
def zumbido(d): x = tt(d); f = 158 + 5 * np.sin(2 * pi * 3.1 * x); p = 2 * pi * np.cumsum(f) / SR; return nor(np.tanh(2.2 * sum(np.sin(h * p + h) / h ** .7 for h in range(1, 9))) + .8 * grano(d, 1200, 5200, 60, 160, .6)) * np.clip(x / .012, 0, 1) * np.clip((d - x) / .02, 0, 1)      # móvil que vibra: un zumbido seguido
def silbato(d, f0, f1): x = tt(d); p = 2 * pi * np.cumsum(np.linspace(f0, f1, len(x)) * (1 + .012 * np.sin(2 * pi * 6.2 * x))) / SR; return (np.sin(p) + .15 * np.sin(2 * p)) * np.clip(x / .03, 0, 1) * np.clip((d - x) / .04, 0, 1)      # flauta de émbolo
def cerdas_bote(): return cap(chof(), tarde(brochazo(.22, .02, .08) * .5, .04))
def polilla(d):      # aleteo seco, desigual
    return cacho([(q, cap(rui(.03, 500, 3800, .004, .008), bar(170, 110, .03, .01) * .4), R(.3, 1)) for q in np.cumsum(R(.045, .125, int(d / .07))) if q < d - .05], d)
def cohetes(L, g0=.30, tope=9e9, lanza=.035):      # [(estalla, sube, x en pantalla −1…1, tamaño 0…1, tipo, n)]
    for tb, su, x, k, tipo, n in L:
        if tb > tope: continue
        a = max(tb - su, 0); fa = fase(tb)
        if fase(a) == fa and a > 0: A(cohete(tb - a), a, lanza, x, .2, n='sube un cohete' if n else None)
        A(estallido(k, tipo), Q(tb), g0 * (.45 + .75 * k), x, .30, n=n)

# ================= A · EL BROCHAZO, LA TARJETA Y LOS VECINOS (frase 1) =================
TIR, CIE, LAN_, CLA, COG, LLE, MET, PUM, BOF, DES, SUB = M.T_TIR_a, M.T_CIE_a, M.T_LAN_a, M.T_CLA_a, M.T_COG_a, M.T_LLE_a, M.T_MET_a, M.T_PUM_a, M.T_BOF_a, M.T_DES_a, M.T_SUB_a
A(cap(brochazo(.46, .001, .07), bum(.4, 130, 60, .06) * .35), 0, .40, -.15, .10, n='BROCHAZO gigante en el fotograma 0'); fuerte(0, .40, .45)
A(brochazo(.30, .02, .08), .46, .26, .1, .10, n='brochazo'); A(brochazo(.27, .02, .07), .75, .24, .2, .10, n='brochazo'); A(brochazo(CIE - 1.0, .015, .09), 1.0, .32, .05, .14, n='brochazo que cierra el 0'); fuerte(1.0, .4, .6)
for q in (.21, .58, .9, 1.17, 1.49, 1.66, 1.98, 2.31): A(gota(), q + R(-.03, .03), R(.02, .045), R(-.4, .5), .10, n='gotas de pintura' if q < .3 else None)
A(cap(chof(), bum(.35, 150, 70, .05) * .6), CIE - .01, .28, .1, .15, n='¡chof!: el 0 queda cerrado'); fuerte(CIE, .08, .6)
x = tt(.55); A(np.sin(2 * pi * np.cumsum(150 + 90 * np.exp(-x * 7) + 14 * np.sin(2 * pi * 15 * x)) / SR) * env(.55, .003, .13) + .25 * mod(420, MADERA, .55, .05)[:len(x)], TIR + .02, .16, .15, .12, n='la cuerda da el tirón (nada de viento)')
A(cap(bum(.8, 78, 34, .17), clic(420) * .2), Q(CIE + .22), .26, 0, .12, n='se lee la casa entera: golpe grave y blando')
A(gozne(.62, 210, 270), CIE + .28, .045, .3, .15, n='la cuerda cruje al columpiarse'); A(gozne(.45, 250, 200), CIE + 1.35, .028, .3, .15)
A(fiu(CLA - LAN_, 700, 1300), LAN_, .055, .2, .10, n='la tarjeta vuela girando'); [A(tela(.05, 1500, 7000), LAN_ + q, R(.025, .045), .2 - .2 * q, .05) for q in (.05, .15, .23, .34, .42, .52, .60)]
A(cap(clic(1500), tarde(clic(2100) * .7, .045), boing(260, 210, .32, 14) * .35), Q(CLA), .22, 0, .12, n='clic: la tarjeta, colgada del cordel'); fuerte(CLA, .06, .55)
for k, i in enumerate((1, 9, 4, 14, 6, 11, 2, 16, 8, 12)): A(pop(R(260, 520)), CLA - .50 + .046 * k + R(-.016, .016), R(.05, .10), R(-.6, .6), .10, n='los vecinos brotan' if k == 0 else None)
A(cap(tela(.13, 500, 4200), mod(660, MADERA, .1, .016) * .7), tw(1, 'lado') + .03, .10, -.1, .10, n='giran la cabeza a la vez')
A(cap(clic(1200), papel(.06), boing(300, 420, .24, 16) * .5), COG - .02, .20, 0, .10, n='el abuelo arranca la tarjeta'); fuerte(COG, .06, .6)
# ================= A · EL CAJERO (frase 2) =================
for q, p, n in ((M.Z1_a, -.1, 'zancada gigante'), (M.Z2_a, -.2, None), (LLE, -.1, 'llega al cajero')): A(cap(paso(), bum(.3, 130, 60, .05) * .5), Q(q), .15, p, .12, n=n)
for q in (COG + .07, M.Z1_a + .02, M.Z2_a + .02): A(boing(190, 330, .24, 17), q, .045, 0, .08)
A(chirrido(.14, 900, 700), LLE + .02, .05, -.1, .08, n='frena en seco')
A(cap(clic(1300), tarde(rui(.16, 500, 2600, .03, .06) * .5, .03), tarde(clic(800) * .7, .17)), MET, .15, -.1, .05, n='mete la tarjeta')
for j, q in enumerate(M.PUL_a): A(cap(pitido((1230, 1480, 1230, 1660)[j]) * .6, clic(1700) * .3), q, .075, -.2, .05, n='teclea 2-5-8-0' if j == 0 else None)
a = tw(2, 'y'); d = PUM - a - .02; x = tt(d); A((nor(grano(d, 60, 260, 5, 14, .3)) + .5 * azar_(d, .03, lambda: hierro(R(260, 620), .12, .02), .8)[:len(x)]) * (.12 + .88 * (x / d) ** 2), a, .20, -.15, .12, n='el cajero tiembla, retumba y se hincha'); A(gozne(d * .8, 170, 420), a + d * .2, .055, -.15, .1)
w = Q(PUM); A(cap(bum(.9, 120, 40, .16), hierro(330, .8, .14) * .6, rui(.05, 600, 9000, .0004, .012) * .7), w, .58, -.15, .20, n='¡PUM!: escupe el billete'); fuerte(w, .16, .30)
w = Q(BOF); A(cap(rui(.05, 500, 6500, .0005, .011), bar(300, 140, .07, .02) * .7, papel(.12) * .4), w, .42, 0, .10, n='¡plaf!: 50 € en la cara'); fuerte(w, .08, .40); A(boing(420, 180, .45, 18), w + .05, .08, 0, .10, n='el billete tiembla en la cara')
A(caja(), w + .32, .10, -.3, .25, n='caja registradora'); A(papel(.14), DES - .02, .10, 0, .08, n='se lo despega'); A(papel(.22), tw(2, 'cincuenta') + .50, .05, .1, .08, n='lo mira a contraluz'); A(brillo([NT(c, 880) for c in (3, 7, 10)], .05), tw(2, 'euros') + .04, .06, .1, .3, n='es de verdad: brillo'); [A(paso(), tw(2, 'euros') + q, .08, .1, .08, n='da saltitos' if q < .4 else None) for q in (.30, .61)]
# ================= A · LA COLA Y LOS DÍAS (frases 3-4) =================
esc = [0, 3, 5, 7, 10, 12, 15, 17, 19, 22, 24, 27]
for k, j in enumerate((3, 4, 6, 7, 9, 10, 12, 14, 15, 18, 20, 22)): A(cap(pop(NT(esc[k], 262)), mod(NT(esc[k], 524), MADERA, .12, .022) * .6), M.BRO_a(j) + R(-.018, .018), R(.07, .12), -.4 + .07 * k, .16, n='brotan en fila, cada uno más agudo' if k == 0 else None)
for k, q in enumerate(M.SAC_a):
    A(cap(bar(190, 95, .14, .04), hierro(R(300, 420), .25, .05) * .5, tarde(billetes(.55) * .8, .03)), Q(q), (.17, .24, .18, .15, .23, .25)[k], -.35, .14, n=f'el cajero escupe billetes ({k + 1})'); fuerte(q, .07, .65)
    if k in (1, 5): A(caja(), q + .10, .075, -.3, .25, n='caja registradora')
    for j in range(5): A(paso('suave'), q + .33 + .035 * j + R(0, .025), R(.02, .05), R(-.5, .4), .06, n='la cola avanza de un saltito' if j == k == 0 else None)
    andar(q + .20, min(q + 1.0, ini(5)), .17, .045, -.3, .3, 'suave')
# ================= A · EL RICO EN SU TRONO (frase 5) =================
BRI, TRO, PAG5, TON5 = tw(5, 'brinda'), tw(5, 'trono'), tw(5, 'paga'), tw(5, 'tonto')
A(cap(cristal(2150, .30), cristal(3220, .2) * .4), BRI, .10, -.1, .30, n='la copa de oro'); A(chof(), BRI + .06, .05, -.1, .1); A(brillo([NT(c, 440) for c in (3, 7, 10, 15, 19)], .045), TRO, .07, .1, .4, n='el trono: brillo de oro')
A(cap(cristal(2150, .25), tarde(chof(), .03) * .8), PAG5 + .04, .11, -.2, .25, n='brinda y se le derrama'); [A(gota(), PAG5 + q, R(.02, .05), -.4, .1) for q in (.22, .31, .37, .49)]; A(cap(chof(), rui(.18, 600, 4500, .01, .05) * .5), TON5 + .10, .11, -.2, .12, n='segundo chorretón')
for q in (ult(5) + .02, ult(5) + .16): A(cap(tela(.1), bar(160, 90, .07, .02)), q, .035, .1, .08)
# ================= B · LA FIESTA (frase 6) =================
PIS, CH1, CH2, BARB, SAL6, BAN = M.T_PIS_b, M.T_CH1_b, M.T_CH2_b, M.T_BARB_b, M.T_SAL_b, tw(6, 'banda')
A(cap(clic(2400), tarde(brillo([NT(c, 880) for c in (0, 4, 7)], .06) * .6, .05)), tw(6, 'jardín') + .05, .065, -.3, .25, n='se encienden las bombillas')
x = tt(.42); A((nor(banda(rng.standard_normal(len(x)), 300, 3200)) * .6 + np.sin(2 * pi * np.cumsum(np.linspace(90, 340, len(x))) / SR)) * np.clip(x / .03, 0, 1) * np.clip((.42 - x) / .05, 0, 1), PIS, .15, -.25, .12, n='la piscina se hincha de golpe'); A(boing(150, 260, .4, 13), PIS + .38, .12, -.25, .12, n='goma tensa')
for q, p, g, n in ((CH1, -.35, .28, '¡chapuzón!'), (CH2, -.15, .24, 'el segundo chapuzón')): A(chapuzon(), Q(q), g, p, .16, n=n); fuerte(q, .10, .6)
A(baja_silbando(.42, 1900, 700), BARB - .43, .06, .25, .12, n='la barbacoa cae del cielo'); w = Q(BARB); A(cap(chapa(110, .8, .13), hierro(300, .8, .15) * .6, bum(.5, 110, 45, .1)), w, .42, .25, .15, n='¡CLONC!: la barbacoa aterriza'); fuerte(w, .12, .45)
A(hierro(340, .4, .07), BARB + .37, .11, .25, .12, n='rebota'); A(hierro(380, .3, .05), BARB + .56, .05, .25, .12); A(fuego(.6), BARB + .02, .15, .25, .10, n='sale la llamarada')
sis = M.T_SUST_b - BARB - .2; x = tt(sis); ponv((nor(banda(rng.standard_normal(len(x)), 3500, 9500)) * .5 + azar_(sis, .045, lambda: rui(.012, 2500, 9000, .0003, .003))[:len(x)]) * np.clip(x / .3, 0, 1) * np.clip((sis - x) / .3, 0, 1), BARB + .2, .028, [.3, .15, .3, .3], .05, n='la carne chisporrotea')
for w_, x0, d_, n in (('bombo', 0, -.04, '¡POM!: cae el del bombo'), ('trompeta', -.3, .02, 'cae el de la trompeta'), ('guitarra', .3, .10, 'cae el de la guitarra')): A(boing(180, 380, .28, 15), SAL6 + d_ + .02, .05, x0, .08); A(cap(paso(), bum(.5, 105, 52, .12) * (1.2 if w_ == 'bombo' else .3)), Q(SAL6 + d_ + .46), .24 if w_ == 'bombo' else .11, x0, .12, n=n)
fuerte(SAL6 + .42, .14, .6)
# ================= B · «¿Y A TI NO TE IMPORTA?» (frase 7) =================
mo, esc_, sip = ini(7) - .30, tw(7, 'importa') + .12, tw(7, 'nada', 0, True) - .52
A(bocado(), mo, .14, .1, .05, n='muerde la brocheta'); A(crac(3, .08, 520) * .6, mo + .16, .06, .1, .04); A(cap(rui(.08, 900, 6000, .003, .018), bar(500, 250, .04, .012) * .4), esc_, .10, .1, .06, n='se le escapa un trocito'); A(chof() * .6, esc_ + .46, .03, 0, .05)
x = tt(.24); A(nor(banda(rng.standard_normal(len(x)), 900, 3800)) * np.sin(pi * x / .24) * (.6 + .4 * x / .24), sip + .02, .05, -.2, .05, n='el pintor da un sorbo, tan tranquilo'); A(cap(mod(520, MADERA, .1, .02), clic(900) * .4), tw(7, 'tonto') + .03, .07, -.2, .15, n='mira de reojo a la mansión: toc')
for q in (tw(6, 'barbacoa') + .62, ini(7) + .5, tw(7, 'importa') + .5): A(cap(fiu(.18, 400, 700) * .5, tarde(rui(.25, 2500, 9000, .004, .08), .5)), q, .045, .35, .06, n='voltea la hamburguesa' if q < ini(7) else None)
# ================= B · LA TARJETA Y LA LANGOSTA (frase 8) =================
COG8, TAR8, TRAY, POP, LID, LAZ, CAT = tw(8, 'coge'), tw(8, 'tarjeta'), M.T_TRAY_b, M.T_POP_b, M.T_LID_b, M.T_LAZ_b, M.T_CAT_b
andar(ini(8) - .10, COG8 + .4, .20, .11, .6, .05, 'fino', 'el rico desfila con sus zapatos de oro')
A(cap(clic(1500), papel(.05) * .6, boing(280, 400, .26, 15) * .5), COG8 + .01, .19, 0, .10, n='coge la tarjeta del cordel'); fuerte(COG8, .06, .6); A(brillo([NT(c, 880) for c in (3, 10, 15)], .05), TAR8 + .02, .065, 0, .3, n='la tarjeta brilla')
andar(tw(8, 'pide') - .80, TRAY, .17, .05, .6, .3, 'fino'); A(hierro(900, .3, .06), TRAY, .07, .2, .15, n='agarra la bandeja')
w = Q(POP); A(cap(campana(620, 1.4, .38), hierro(760, .5, .1) * .4, bum(.4, 150, 60, .07) * .7), w, .34, .1, .25, n='¡TIN!: salta la campana'); A(boing(160, 420, .42, 16), w + .01, .16, .1, .12, n='sale la langosta'); fuerte(w, .12, .45)
for q, g in ((.33, .12), (.55, .15), (.62, .09), (.80, .12)): A(cap(mod(R(900, 1200), MADERA, .06, .010), clic(R(1300, 1900)) * .6), POP + q, g, .1, .10, n='clac de las pinzas' if q < .4 else None)
w = Q(LID); A(cap(campana(520, 1.3, .34), mod(240, MADERA, .15, .03) * .6), w, .27, .3, .25, n='¡clonc!: la campana, de sombrero en el mayordomo'); fuerte(w, .10, .55)
A(fiu(CAT - LAZ, 900, 500), LAZ, .07, 0, .12, n='la langosta vuela a los vecinos'); A(cap(tela(.2), mod(420, MADERA, .1, .02) * .5, bar(180, 90, .1, .03)), CAT, .15, .1, .12, n='la cazan')
# ================= B · EL CAMIÓN DE CHAMPÁN (frase 9) =================
CAM, FRE, TAP, IDO = tw(9, 'camión'), M.T_FRE_b, M.T_TAP_b, M.T_IDO_b
ponv(motor(1.15, [62, 60, 44, 30, 27], [.2, 1, .9, .35, .2], .8), CAM - .55, .20, [.9, .5, 0, 0], .1, n='el camión entra lanzado (motor continuo)')
a = CAM - .16; A(cap(derrape(FRE - a + .06), chirrido(FRE - a, 980, 640) * .75), a, .34, .15, .18, n='FRENAZO: derrapa'); fuerte(a, FRE - a, .72)
w = Q(FRE); A(cap(bum(.6, 88, 38, .13), lamento(.3, 180, 130) * .4, azar_(.35, .035, lambda: cristal(R(1900, 3300), .08), -.6) * .45), w, .32, 0, .16, n='se clava: cabecea y tintinean las botellas'); fuerte(w, .09, .5); A(aire(.35), FRE + .05, .07, .1, .12)
w = Q(TAP); A(corcho(), w, .56, .2, .28, n='¡POP!: el tapón'); fuerte(w, .10, .28); A(espuma(1.0), TAP + .03, .17, .15, .12, n='sale el chorro de espuma'); A(baja_silbando(.5, 900, 1500) * .7, TAP + .06, .035, .3, .2); A(cap(chof(), cristal(2000, .15) * .5), TAP + .42, .08, 0, .1, n='se le llena la copa')
ponv(motor(1.5, [30, 40, 52, 48], [.3, 1, .7, 0], .7), IDO, .12, [0, -.3, -.8, -.9], .1, n='el camión se va')
# ================= B · LOS FUEGOS (frase 10) =================
cohetes([(q[0], q[1], pos(q[2][0], 26), min(1, max(0, (q[3] - 9) / 8)), q[6], ('EL PRIMER ESTALLIDO: revienta el cielo' if i == 0 else 'estallido')) for i, q in enumerate(M.FU_b) if q[0] < T_BC], .34); w = Q(M.FU_b[0][0]); A(bum(1.6, 74, 26, .4), w, .40, 0, .3); fuerte(w, .16, .38); fuerte(tw(10, 'tonto'), .10, .6)
A(cap(cristal(2150, .28), tarde(chof(), .04) * .4), tw(10, 'paga') + .02, .09, .1, .3, n='el rico brinda')
# ================= C · TECLEA SIN MIRAR (frase 11) =================
PIN, MIR, MIS = tw(11, 'PIN'), tw(11, 'mira'), tw(11, 'mismo'); COP = M.T_COP_c
cohetes([(q[0], .40, pos(q[1], 20), (q[3] - 8) / 11, q[5], 'estallido lejano') for q in M.FU_c if q[0] < tw(12, 'plena') - .01] + [(q[0], q[1], pos(q[2][0], 26), .4, q[6], None) for q in M.FU_b if q[0] >= T_BC], .13, lanza=.015)
andar(T_BC - .05, T_BC + .60, .15, .06, .6, .3, 'bota', 'llega el del datáfono'); A(fiu(.5, 900, 600), COP + .02, .05, .2, .1, n='tira la copa por encima del hombro'); w = COP + .86; A(cap(cristal(1900, .16), clic(1500) * .5), w, .10, .4, .25, n='la copa rebota en la calzada'); A(cristal(2100, .10), w + .28, .05, .45, .25); A(cristal(2250, .07), w + .45, .025, .45, .25)
for j, q in enumerate(M.TEC_c): A(cap(pitido((988, 1175, 988, 1319)[j], .085) * .7, clic(1700) * .4), q, .10, .25, .05, n='teclea 2-5-8-0 sin mirar' if j == 0 else None)
A(cap(pitido(1319, .10), tarde(pitido(1760, .16), .11)), MIR + .22, .075, .25, .12, n='bip-bip: pago aceptado'); A(cap(tela(.18), boing(240, 330, .3, 13) * .5), MIS, .075, 0, .08, n='se encoge de hombros')
# ================= C · MOMENTO ESPECIAL: LA TRACA, «CERO», EL SILENCIO Y LA VUELTA (frases 12-14) =================
PLE, VIB, SLT, CAZ, SALD = tw(12, 'plena'), tw(12, 'vibra'), M.T_SLT_c, M.T_CAZ_c, tw(12, 'saldo')
TR = [q for q in M.FU_c if PLE - .01 <= q[0] < APA - .06]; FZ = [.95, .30, .55, .18, .75, .35, .62, .22, .88, .30, .16, .70, .45, .92, .28, .66, 1.0]      # unos gordos y otros pequeños: una traca de verdad no lleva compás
for j, q in enumerate(TR): k = FZ[j % 17]; A(estallido(k, q[5]), Q(q[0]) + (R(-.012, .03) if k < .6 else 0), .13 + .34 * k * (.8 + .2 * j / len(TR)), pos(q[1], 40), .30, n='TRACA: estallido' if j in (0, len(TR) - 1) else None); k > .8 and fuerte(q[0], .09, .55)
d = APA - PLE; x = tt(d); ponv((azar_(d, .010, lambda: rui(R(.006, .03), R(900, 2600), R(6000, 11000), .0002, R(.002, .008)), .55)[:len(x)] + .55 * nor(grano(d, 50, 320, 3, 9, .5))) * np.clip(x / .15, 0, 1) * (.45 + .55 * x / d), PLE, .24, [-.4, .3, -.2, .3, 0], .25, n='TRACA: petardeo y retumbo sin parar')
for q in range(9): a_ = PLE + d * q / 9 + R(0, .15); a_ + .3 < APA and A(cohete(.28), a_, R(.02, .04), R(-.6, .6), .2)
A(zumbido(SLT - VIB + .12), VIB - .10, .19, .1, .05, n='bzzz: vibra el móvil'); fuerte(VIB - .10, SLT - VIB + .1, .55); A(boing(330, 640, .3, 17), SLT, .10, .15, .08, n='le salta de la mano'); A(cap(rui(.05, 400, 3500, .0006, .012), bar(210, 110, .06, .02)), CAZ, .17, .1, .06, n='lo caza'); A(zumbido(.28), CAZ + .03, .13, .1, .05, n='sigue vibrando'); fuerte(CAZ, .3, .6)
A(cap(campana(1318, .9, .2), tarde(campana(1760, 1., .24), .09)), SALD - .03, .12, .1, .2, n='mensaje del banco'); fuerte(SALD - .03, .2, .6); EV.append((round(APA, 3), f'SILENCIO TOTAL hasta {SIL:.2f}: se cortan traca, música, ecos y ambiente; solo queda su voz', 0))
# los vasos suben en ola, de atrás adelante, muy flojito
for k, c in enumerate(sorted(M.CAL_c, key=lambda q: q[3])):
    if k % 2 == 0 and c[3] > SIL: A(cristal(NT((15, 19, 22, 27, 31, 34, 39, 43)[(k // 2) % 8], 440) if k else 1300, .30), c[3] + R(0, .02), .030 + .004 * k, pos(c[1], 6), .35, n='los vasos se levantan en ola' if k == 0 else None)
w = Q(ENC); fuerte(w - .01, .26, .02); fuerte(w + .25, .35, .45)
A(cap(bum(2.4, 82, 25, .75) * 1.2, rui(.10, 500, 9500, .0003, .022), rui(2.0, 45, 1100, .002, .5) * .8, hierro(150, 1.6, .4) * .30), w, 1.15, 0, .40, n='LA VUELTA: el golpe más fuerte del vídeo'); [A(estallido(1, 'sauce'), w + q, .62, p, .35, n=None) for q, p in ((.0, 0), (.03, -.5), (.045, .5))]
A(rui(1.5, 3500, 12000, .001, .35), w, .22, 0, .3, n='platillazo'); A(nor(sum(np.sin(2 * pi * f * tt(.05)) for f in (90, 180))) * env(.05, .001, .02), w, .2)
cohetes([(q[0], .38, pos(q[1], 22), (q[3] - 8) / 11, q[5], 'estallido de la fiesta') for q in M.FU2_c if q[0] > ENC + .08 and q[0] < C1 - .05], .27, lanza=.02)
TON13 = tw(13, 'tonto'); A(cap(bum(.9, 96, 38, .22), nor(cap(*[tarde(paso(), R(0, .06)) for _ in range(6)])) * .5), Q(TON13 + .02), .34, 0, .2, n='la calle entera salta'); fuerte(TON13, .10, .5)
for q in np.cumsum(R(.015, .06, 60)): ENC + .5 + q < C1 - .1 and A(rui(.025, R(900, 1500), R(3500, 6500), .0005, .007), ENC + .5 + q, R(.02, .055) * (1 if ENC + .5 + q < ult(13) + .2 else .5), R(-.6, .6), .12, n='aplausos' if q < .06 else None)
VUE, SUA = M.T_VUE_c, tw(14, 'suya'); A(cap(fiu(.24, 500, 1100) * .7, tarde(clic(1300), .22)), VUE, .13, 0, .1, n='le da la vuelta a la tarjeta'); fuerte(VUE + .2, .06, .6)
A(cap(bum(.45, 90, 40, .12), mod(196, MADERA, .3, .05) * .5), Q(SUA + .05), .30, 0, .15, n='«SR. RICO»: golpe seco'); fuerte(SUA + .05, .07, .55); w = VUE + .22 + .42; w < C1 - .08 and A(cap(clic(800), mod(330, MADERA, .15, .03)), w, .10, .2, .1, n='se le cae el móvil')
# ================= C · EL PASADO: LA MANSIÓN PINTADA Y SIN COBRAR (frase 15) =================
for a, b, g in ((M.P1_c, M.P1f_c, .26), (M.P2_c, M.P2f_c, .30)): A(brochazo(b - a + .10, .02, .10), a, g, -.1, .14, n='brochazo a la mansión'); fuerte(a, .12, .7); A(chof(), b, g * .4, .1, .1)
A(brillo([NT(c, 440) for c in (3, 7, 10, 12, 15, 19)], .05), M.P2f_c + .06, .06, .1, .35, n='la mansión, morada entera'); andar(tw(15, 'pintado') - .10, tw(15, 'mansión') + .14, .19, .07, .7, .3, 'fino', 'llega el rico'); A(papel(.35), tw(15, 'mansión') + .10, .075, .3, .06, n='abanica el fajo'); A(tela(.16), tw(15, 'mansión') + .32, .05, -.2, .06, n='él pone la mano')
[A(cap(mod(R(560, 640), MADERA, .08, .012), clic(900) * .3), tw(15, 'y') + q, .055, .25, .10, n='que no, que no: el dedo' if q < .05 else None) for q in (.03, .13, .29)]
COB = tw(15, 'cobró'); A(cap(tela(.10, 300, 2200), tarde(cap(bar(170, 90, .08, .025), clic(700) * .5), .04), tarde(llaves(4, .15) * .25, .05)), COB + .01, .15, .25, .08, n='se guarda el fajo'); A(cap(paso(), bum(.2, 150, 70, .04) * .5), COB + .20, .11, -.2, .1, n='pisotón del pintor'); andar(COB + .14, M.T_ABF_c + .5, .17, .055, .3, .7, 'fino')
ABF = M.T_ABF_c; A(cap(gozne(.72, 95, 150), lamento(.7, 120, 90) * .5, nor(grano(.75, 50, 240, 4, 12, .4)) * .5), ABF, .20, 0, .22, n='la mansión se abre como una casa de muñecas'); A(cap(bum(.5, 95, 45, .10), mod(140, MADERA, .4, .08) * .7), ABF + .76, .24, 0, .18, n='tope: toc'); fuerte(ABF + .76, .07, .65)
# ================= C · LA NEVERA (frase 16) =================
NEV, TOM, NIL, ECH = tw(16, 'nevera'), M.T_TOM_c, tw(16, 'ni'), tw(16, 'echó'); A(cap(tela(.12), brillo([NT(c, 880) for c in (0, 7)], .06) * .5), NEV + .02, .06, .1, .2, n='ahí está el PIN')
A(cap(clic(1500), tarde(clic(2100) * .6, .03), papel(.04) * .4), Q(TOM), .22, .15, .08, n='clac: quita la tarjeta azul'); fuerte(TOM, .05, .55); [A(clic(R(1700, 2600)), TOM + q, g, .2, .05, n='las demás se balancean' if q < .15 else None) for q, g in ((.12, .05), (.21, .035), (.37, .03), (.49, .018))]
A(cap(fiu(.12, 500, 900) * .6, tela(.12)), NIL - .20, .07, -.1, .06, n='la esconde'); andar(NIL - .35, ECH, .18, .07, .7, .25, 'fino', 'pasa el rico'); [A(cap(bocado(), tarde(crac(3, .06, 640) * .5, .10)), ECH + q, g, .25, .05, n='come y ni mira' if q < 0 else None) for q, g in ((-.14, .10), (.28, .07))]
A(cristal(NT(27, 440), .22), ECH + .47, .055, -.1, .3, n='le guiña un ojo'); andar(ECH + .46, C2, .18, .04, .3, .7, 'fino')
# ================= C · EL MANTEO (frase 17) =================
cohetes([(q[0], .40, pos(q[1], 20), (q[3] - 8) / 11, q[5], 'estallido de la fiesta') for q in M.FU3_c if q[0] >= C2 and q[0] < M.T_CLA_c - .2], .24, lanza=.018)
s1, s2 = M.SAL3_c; LAN17, CAE = M.T_LAN_c, M.T_CAE_c
A(cap(boing(150, 330, .4, 12), tela(.2)), C2 + .01, .15, 0, .1, n='lo mantean: ¡arriba!'); A(cap(tela(.22, 200, 2400), bum(.4, 100, 52, .08)), s1[1], .17, 0, .1, n='cae en los brazos'); A(cap(boing(160, 380, .42, 12), tela(.2)), s2[0], .17, 0, .1, n='¡arriba otra vez!'); A(cap(tela(.22, 200, 2400), bum(.4, 95, 50, .08)), s2[1], .18, 0, .1)
w = Q(LAN17); A(cap(boing(140, 460, .55, 11), bum(.4, 120, 55, .08) * .7, tela(.2) * .6), w, .30, 0, .15, n='¡y a volar!: el lanzamiento largo'); fuerte(w, .10, .6); m_ = (LAN17 + CAE) / 2; A(silbato(m_ - LAN17 - .05, 420, 1500), LAN17 + .05, .060, 0, .25, n='sube (flauta de émbolo)'); A(silbato(CAE - m_ - .06, 1500, 330), m_ + .04, .070, .1, .25, n='y cae')
w = Q(CAE); A(cap(bum(.8, 100, 36, .17), rui(.25, 200, 2600, .001, .05) * .6, tierra(.35, .10) * .5), w, .48, .05, .18, n='¡PLOF!: aterriza en el jardín'); fuerte(w, .12, .42); A(boing(260, 140, .4, 14), w + .10, .07, .05, .1); A(cap(chof(), cristal(1500, .05) * .3), CAE + .08, .07, .3, .08, n='salta el café')
# ================= C · CARTERA VACÍA Y OTRO BOTE (frase 18) =================
ABR, CAR, POL, AL2, TAC, MO2, SUBC, PINC = tw(18, 'abre'), tw(18, 'cartera'), M.T_POL_c, M.AL2_c, M.T_TAC_c, M.MO2_c, M.T_SUB_c, M.T_PIN_c
andar(tw(18, 'pagarle') + .02, tw(18, 'pagarle') + .5, .19, .07, -.1, .1, 'fino', 'se acerca a pagar'); A(cap(tela(.14), clic(700) * .3), ABR + .08, .07, 0, .06, n='saca la cartera'); A(cap(gozne(.20, 330, 420) * .6, tarde(clic(1000) * .6, .02), tela(.15) * .5), CAR - .06, .12, 0, .08, n='la abre: cuero que cruje')
ponv(polilla(1.6), POL, .095, [-.05, .1, .35, .3, .1], .12, n='sale una polilla'); fuerte(POL, .5, .6); [A(cap(tela(.06, 300, 2000), mod(300, MADERA, .06, .01) * .4), POL + q, g, 0, .05, n='la sacude: nada' if q < .4 else None) for q, g in ((.36, .07), (.47, .05), (.63, .06))]
w = Q(AL2); A(cap(corcho() * .5, hierro(520, .5, .09), chof() * .6), w, .32, .1, .14, n='¡plop!: abre otro bote'); fuerte(w, .08, .5); A(fiu(TAC - AL2 - .05, 600, 900), AL2 + .04, .04, .05, .1, n='la tapa vuela'); A(cerdas_bote(), MO2 + .02, .16, .15, .1, n='moja la brocha')
A(cap(boing(170, 360, .3, 13), gozne(.2, 240, 340) * .5), SUBC, .13, .2, .1, n='la cuerda tira de él'); w = Q(TAC); A(cap(hierro(430, .8, .18), mod(230, MADERA, .15, .03) * .5), w, .25, 0, .15, n='¡clonc!: la tapa, en la cabeza del rico'); fuerte(w, .08, .55)
if TOT - PINC > .08: A(brochazo(TOT - PINC + .02, .015, .05), PINC, .36, -.1, .12, n='BROCHAZO nuevo: empalma con el del fotograma 0'); fuerte(PINC, .2, .6)
