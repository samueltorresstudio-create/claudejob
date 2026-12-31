import sys,os
H='/home/user/claudejob/archivoraro_archivo/proyectos/110_pin/three'; sys.path.insert(0,H)
import video110 as V
v=vars(V); f=lambda x:f"{x:.2f}".replace('.',',')
E=[(v['T_AB'],'—','La cámara sale del trono: el rico bebe y se queda atrás. Barrido de aire, 1 s'),
(v['JAR_b'],'jardín','Suben las guirnaldas y se encienden las bombillas (hasta +0,55 s)'),
(v['T_CH1_b']-.56,'una (piscina)','El bañista calvo despega'),(v['T_CH2_b']-.56,'','El del flotador despega'),
(v['T_PIS_b'],'piscina','La piscina se hincha de golpe (0,42 s): soplido de goma y ¡plop!'),
(v['T_CH1_b'],'piscina','Primer zambombazo en el agua'),(v['T_CH2_b'],'piscina','Segundo zambombazo'),
(v['T_BARB_b']-.44,'una (barbacoa)','La barbacoa cae del cielo: silbido hasta el golpe'),
(v['T_BARB_b'],'barbacoa','GOLPE de la barbacoa en el suelo, llamarada y chispas'),(v['T_BARB_b']+.465,'barbacoa','Primer bote (metal)'),(v['T_BARB_b']+.69,'barbacoa','Segundo bote, pequeño'),
(v['BAR_b']+.62,'barbacoa','Voltea la primera hamburguesa'),
(v['T_SAL_b'],'hasta','La banda salta por encima del sofá'),(v['T_SAL_b']+.47,'banda','Cae el del bombo: BUM'),(v['T_SAL_b']+.53,'banda','Cae el trompeta'),(v['T_SAL_b']+.61,'banda','Cae el guitarra. Desde aquí la banda toca, un bombo cada 0,335 s, hasta %s'%f(v['T_SUST_b'])),
(v['Q7_b']-.33,'¿Y a ti…','El vecino muerde la brocheta'),(v['IMP_b']+.12,'importa','Se le escapa el trocito de carne'),(v['NAD_b']-.52,'antes de «Para nada»','El pintor sorbe con la pajita (0,4 s)'),(v['TON_b'],'tonto','Mira de reojo a la mansión: silencio o nota corta'),
(v['Q8_b'],'Así que','La cámara pasa por encima del cordel'),(v['COG_b'],'coge','El rico arranca la tarjeta: clac de la pinza'),(v['T_TRAY_b'],'pide','Le quita la bandeja al mayordomo'),
(v['T_POP_b'],'langosta','Salta la campana (metal) y sale la langosta'),(v['T_POP_b']+.42,'langosta','Abre las pinzas: clac-clac'),(v['T_LID_b'],'para','La campana cae de sombrero en el mayordomo: CLONC'),
(v['T_LAZ_b'],'todos','Lanza la langosta'),(v['T_CAT_b'],'Al día','La cazan los vecinos'),
(v['SIG_b']-.05,'siguiente','Pasa una noche entera en medio segundo: barrido, grillos, gallo'),
(v['CAM_T_b']-.12,'un','Entra el camión: motor y goma chillando'),(v['T_FRE_b'],'camión','FRENAZO: cabecea y se asienta'),
(v['T_TAP_b'],'champán','¡PUM!, salta el tapón y sale el chorro (0,9 s)'),(v['T_IDO_b'],'champán (final)','El camión arranca y se va (1 s)'),
(v['Q10_b']+.1,'Al otro','Cae la noche'),(v['FUE_b']-.62,'castillo','Sube el primer cohete: silbido')]
nom={'palma':'grande, de palmera','bola':'redondo','aro':'aro fino','sauce':'sauce, el mayor'}
pal=lambda t:max([w for w in V.WORDS if w[0]<=t+.03],key=lambda w:w[0])[2]
for tb,su,p,r,c,c2,k,sd in v['FU_b']: E.append((tb,pal(tb),f'ESTALLIDO {nom[k]}, {"a la izquierda" if p[0]<-3 else "a la derecha" if p[0]>4 else "en el centro"} (radio {f(r)[:-3] if r==int(r) else f(r)})'+(' · ya en la parte C' if tb>v['T_BC'] else '')))
E+=[(v['RI0_b'],'(risa de la voz)','El rico se ríe, hasta %s'%f(v['RI1_b'])),(v['PAG_b']+.02,'¡Paga','Primer brindis, alza la copa'),(v['TO2_b']+.04,'tonto','Segundo brindis, más alto')]
E.sort(key=lambda e:e[0])
o=['# 110 · SUCESOS DE LA PARTE B (frases 6 a 10, de 19,00 a 37,00 s)','Sin cortes. Los segundos salen de la voz definitiva (`voz110.json`).','','| Segundo | Palabra | Qué pasa |','|---|---|---|']+[f'| {f(a)} | {b} | {c} |' for a,b,c in E]
open(H+'/SUCESOS110_B.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o[4:]))
