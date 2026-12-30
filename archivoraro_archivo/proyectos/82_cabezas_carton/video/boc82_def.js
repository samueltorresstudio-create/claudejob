// bocetos del 82 (v2, decorado de dibujos animados): cámara a 3–5 m como las referencias, cuerpo entero, cielo arriba.
// Trinchera a lo largo de x; enemigo hacia -z (con la cámara mirando a -x, el enemigo queda a la DERECHA de la pantalla).
const arms=(L,R)=>({L:{d:L,hand:'open'},R:{d:R||L,hand:'open'}});
const CC=(o)=>cabezaCarton(o);
const HEADH=1.2; // la cabeza de cartón del tamaño de una cabeza de los personajes
const FY=.13;    // altura de las tarimas
const CROUCH={hip:[0,170],L:[-70,0],R:[70,0],kneeOut:.55,rotL:-10,rotR:10};
const BOC={
 b1:{cam:{p:[5.77,1.45,0.33],l:[-1.2,0.85,0.25],fov:40,mood:'noche'},word:'CARTÓN',
   chars:()=>[{who:'tit',id:'t1',foot:[-0.55,FY,-0.3],face:'k_decidido2',lean:-6,head:[-4,8,-8],look:[-16,8],pose:{L:{d:[-160,120],hand:'open'},R:{d:[-380,-40],hand:'open',prop:'pincel',ps:1.2,front:1}}},
     {svg:CC({id:'h1',face:'k_chulo',cig:0,stick:300}),id:'hh1',foot:[-1.6,.5,.5],pivot:[590,1430],H:HEADH}]},
 b2:{cam:{p:[5.35,1.5,0.59],l:[-0.6,1.05,0.0],fov:42,mood:'noche'},word:'MARIONETAS',
   chars:()=>[{who:'tit',id:'t2',foot:[-1.7,FY,0.5],face:'k_deadpan',look:[14,-6],pose:arms([-120,150],[120,150])},
     {who:'sar',id:'s2',foot:[0.4,FY,-0.45],face:'k_rabia2',lean:-5,head:[-10,0,-6],look:[-12,0],pose:{L:{d:[160,-420],hand:'fist'},R:{d:[-260,-90],hand:'open'}}},
     {svg:CC({id:'h2',face:'k_chulo',stick:250}),id:'hh2',foot:[0.4,1.45,-0.1],pivot:[590,1380],H:HEADH,rot:-12}]},
 b3:{cam:{p:[6.61,1.5,0.34],l:[-0.7,1.05,0.0],fov:46,mood:'dia'},word:'TITIRITERO',
   chars:()=>[{who:'tit',id:'t3',foot:[1.4,FY,0.25],face:'k_deadpan',look:[14,-4],pose:{L:{d:[150,-300],hand:'fist'},R:{d:[-10,470]}}},
     {svg:CC({id:'h3',face:'k_chulo',cig:1,smoke:.4,stick:700}),id:'hh3',foot:[1.4,1.2,0.85],pivot:[590,1830],H:HEADH},
     {who:'gor',id:'g3',foot:[-0.6,.47,-0.8],face:'k_contento',lean:6,head:[0,0,8],look:[-14,0],pose:{L:{d:[-420,-160],hand:'open'},R:{d:[120,200],hand:'fist'}}}]},
 b4:{cam:{p:[10.0,3.4,-40.0],l:[5.4,3.4,-45.8],fov:40,mood:'tarde'},word:'ESPERAR',scope:{p:[6.0,3.5,-45.0],l:[-0.4,2.9,-1.3],fov:3.2,mood:'tarde',hide:['amapolas','tallos','matas','alambradas'],ink:.00012},
   chars:()=>[{who:'fra',id:'f4',foot:[6.1,2.25,-45.5],face:'k_chulo',H:1.6,look:[-22,4],head:[-6,0,4],legIK:CROUCH,pose:{L:{d:[-420,-180],hand:'fist'},R:{d:[-120,-150],hand:'fist'}},gun:{ang:180,ps:1.3,at:[540,760]}}]},
 b5:{cam:{p:[5.01,1.05,0.6],l:[-0.6,2.2,-0.9],fov:46,mood:'tarde'},word:'DESPACITO',
   chars:()=>[{who:'tit',id:'t5',foot:[-0.35,.47,-0.72],face:'k_esfuerzo2',look:[-8,-14],head:[0,0,-6],pose:{L:{d:[-220,-520],hand:'fist'},R:{d:[-120,-480],hand:'fist'}}},
     {svg:CC({id:'h5',face:'k_chulo',cig:1,smoke:.7,stick:1300}),id:'hh5',foot:[-0.65,1.78,-0.85],pivot:[590,2430],H:HEADH}]},
 b6:{cam:{p:[5.01,1.25,0.6],l:[-0.6,2.0,-0.7],fov:46,mood:'tarde'},word:'¡PAM!',
   chars:()=>[{who:'tit',id:'t6',foot:[-0.3,.47,-0.72],face:'k_grito',head:[10,-10,10],lean:10,pose:{L:{d:[-200,-320],hand:'open'},R:{d:[-60,-200],hand:'open'}},legIK:{hip:[20,90],L:[-70,0],R:[70,-40],kneeOut:.55}},
     {svg:CC({id:'h6',face:'k_chulo',cig:0,holes:1,stick:false}),id:'hh6',foot:[-0.5,2.3,-0.35],pivot:[590,1130],H:HEADH,rot:-35}],
   fx:'blast'},
 b7:{cam:{p:[4.43,1.6,0.6],l:[-0.5,1.35,-0.2],fov:40,mood:'tarde'},word:'RECTA',
   chars:()=>[{who:'tit',id:'t7',foot:[-0.2,FY,-0.35],face:'k_abiertos2',look:[-30,-10],head:[0,0,-10],pose:{L:{d:[-220,-230],hand:'fist'},R:{d:[-420,-300],hand:'fist'}}},
     {svg:CC({id:'h7',face:'k_chulo',holes:1,stick:false}),id:'hh7',foot:[0.05,1.0,-0.3],pivot:[590,1130],H:HEADH,rot:-8}],
   fx:'rod'},
 b8:{cam:{p:[6.2,1.3,0.6],l:[0.2,1.45,-0.4],fov:44,mood:'tarde'},word:'RECARGAR',
   chars:()=>[{who:'sar',id:'s8',foot:[1.0,.47,-0.72],face:'k_deadpan',head:[6,0,4],lean:4,look:[18,0],pose:{L:{d:[420,-230],hand:'fist'},R:{d:[120,-180],hand:'fist'}},gun:{ang:-4,ps:1.25,at:[640,760]}},
     {who:'tit',id:'t8',foot:[-1.6,FY,0.12],face:'k_chulo',look:[16,0],pose:{L:{d:[-10,470]},R:{d:[200,60],hand:'fist'}}},
     {svg:CC({id:'h8',face:'k_chulo',holes:1,stick:500}),id:'hh8',foot:[-1.6,0.65,-0.25],pivot:[590,1630],H:HEADH}],
   fx:'rifle'},
};
