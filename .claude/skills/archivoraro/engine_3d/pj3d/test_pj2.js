import {THREE,setup,lights,M,mesh} from './common.js';
import {personaje,pose} from './pj3d2.js';
const {r,scene}=setup('#3aa8e0','#9adcf4');lights(scene,[-20,40,40],0xfff4e0,2.2,0xcfe8ff,0x8a6a4a,1.0,30);
const deck=mesh(new THREE.PlaneGeometry(60,30),M(0xb07436),0,0,0);deck.rotation.x=-Math.PI/2;
const cam=new THREE.PerspectiveCamera(18,1080/1920,1,200);const Q=new URLSearchParams(location.search);cam.position.set(.2,2.4,36);cam.lookAt(.2,1.9,0);
const L=[
 [{tipo:'normal',ropa:'chaleco',pal:'ROJO',base:'#c81e2a',hat:'gorra',face:'k_chulo',sash:'#f7c531'},-2.4,0,0,'k_chulo'],
 [{tipo:'normal',ropa:'chaleco',pal:'ROJO',base:'#c81e2a',hat:'gorra',face:'k_contento',sash:'#f7c531'},-.75,-.7,.15,'k_contento'],
 [{tipo:'pera',ropa:'capitan',pal:'NAVY3',base:'#2c3a64',hat:'tricornio'},.95,.25,0,'k_deadpan'],
 [{tipo:'gordo',ropa:'delantal',pal:'CREMA',base:'#e2d8c6',hat:'cocinero'},2.75,-.35,-.1,'k_sorpresa'],
];
for(const [o,x,turn,tilt,face] of L){const P=await personaje(scene,Object.assign({R:.55},o));
  const hy=P.legL-30*P.k;pose(P,{pos:[x,0,0],rotY:turn*.6,hipY:hy,headTurn:turn*.6,headTilt:tilt,face,
   feet:[[x-P.hipW,0,0],[x+P.hipW,0,0]],handsLocal:[[-P.B.rowW(.3)[1]-.35,hy+P.B.h*.35,.1],[P.B.rowW(.3)[1]+.35,hy+P.B.h*.35,.1]]});}
r.render(scene,cam);window.DONE=1;
