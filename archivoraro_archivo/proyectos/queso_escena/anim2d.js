// anim2d.js — poses por fotograma de los personajes APROBADOS (boceto_cuerpos) sobre el decorado 3D.
// CHARS(t, fm, I): fm = datos del fotograma 3D (wx = x de la rueda), I = INFO de la escena.
const ease=t=>t<0?0:t>1?1:t*t*(3-2*t),lerp=(a,b,t)=>a+(b-a)*t,cl=(x,a,b)=>Math.max(a,Math.min(b,x));
const H=2.1;// alto de todos los personajes en el mundo (misma escala que el boceto)
const pick=(L,t)=>{let f=L[0][1];for(const [a,n] of L)if(t>=a)f=n;return f;};
const BLINK=[1.0,2.2,3.15,6.2];const blink=(f,t)=>BLINK.some(b=>t>b&&t<b+.1)&&/chulo|decidido|deadpan/.test(f)?'k_paz':f;
function CHARS(t,fm,I){const {TC,TJ,TL,XJ,XL,CAPX,KX,CR}=I;const n=(a,b)=>Math.sin(t*a+b);const out=[];
  const FACE=[[0,'k_decidido'],[.55,'k_chulo'],[1.5,'k_contento'],[2.5,'k_sorpresa'],[2.85,'k_chulo'],[3.4,'k_contento'],[TC-.06,'k_esfuerzo'],[TJ+.04,'k_abiertos'],[TL-.02,'k_esfuerzo2'],[TL+.28,'k_contento'],[TL+.95,'k_chulo']];
  const face=blink(pick(FACE,t),t);
  const boy={id:'b',tipo:'normal',ropa:'chaleco',pal:'ROJO',face,H};
  if(t<TJ){// en equilibrio sobre la rueda: se balancea, brazos en cruz que compensan, cabeza a la contra
    const big=t>2.45&&t<3.0?Math.sin((t-2.45)/.55*Math.PI)*13*Math.sin((t-2.45)*14):0;
    const crouch=t>TC?ease((t-TC)/(TJ-TC-.03)):0;
    const L=(8*n(2.3,0)+4*n(3.9,1)+2*n(6.1,2)+big)*(1-crouch);const Ln=L/10;
    const tread=.025*Math.abs(Math.sin(fm.wx/0.45*Math.PI));
    Object.assign(boy,{foot:[fm.wx,2*CR+tread,0],rot:L,lean:L*.25,squash:.02*n(9,0)+.22*crouch-.03*(t>TJ-.05?1:0),
      head:[3*n(1.3,1)+L*1.5,0,-L*.55+3*n(1.7,1)-8*crouch],
      pose:{L:{d:[lerp(330,90,crouch),lerp(-40-170*Ln,330,crouch)],hand:'open'},R:{d:[lerp(330,90,crouch),lerp(-40+170*Ln,330,crouch)],hand:'open'}}});}
  else if(t<TL){// mortal: parábola del centro de masas y vuelta completa
    const u=(t-TJ)/(TL-TJ);const hc=H*(2100-1450)/1700;const y0=2*CR+hc,y1=hc*.92,pk=Math.max(y0,y1)+1.45;
    const y=(1-u)*(1-u)*y0+2*u*(1-u)*(2*pk-(y0+y1)/2)+u*u*y1;const x=lerp(XJ,XL,u);const spin=-360*ease(cl((u-.04)/.9,0,1));const tuck=Math.sin(u*Math.PI);
    Object.assign(boy,{foot:[x,y,0],pivot:[595,1450],rot:spin,squash:.16*tuck-.1*(1-tuck)*(u<.2?1:0),noShadow:true,deckShadow:[x,0,0],shOp:.18+.17*(1-tuck),
      head:[0,0,-10*tuck],pose:{L:{d:[lerp(250,40,tuck),lerp(-380,250,tuck)],hand:'open'},R:{d:[lerp(250,40,tuck),lerp(-380,250,tuck)],hand:'open'}}});}
  else{// cae: se aplasta, rebota y «ta-da»
    const u=t-TL;const sq=u<.1?u/.1*.32:.32*Math.exp(-(u-.1)*6.5)*Math.cos((u-.1)*17);const arms=ease((u-.1)/.28);
    Object.assign(boy,{foot:[XL,0,0],squash:sq+.015*n(5,0),rot:2.5*n(2.2,0)*ease(u/.5),lean:1.5*n(2.2,1),
      head:[0,0,7*ease((u-.4)/.4)+3*n(2.1,0)],pose:{L:{d:[lerp(120,260,arms),lerp(250,-400,arms)],hand:'open'},R:{d:[lerp(120,260,arms),lerp(250,-400,arms)],hand:'open'}}});}
  out.push(boy);
  // capitán (cara de palo → sorpresa al ver el mortal)
  const surp=t>TJ+.12&&t<TL+.6;const jolt=surp?Math.exp(-(t-TJ-.12)*4)*Math.sin((t-TJ-.12)*20):0;
  out.push({id:'c',tipo:'pera',ropa:'capitan',pal:'NAVY3',H,foot:[CAPX,0,-.7],face:blink(pick([[0,'k_deadpan'],[TJ+.12,'k_sorpresa'],[TL+.6,'k_deadpan']],t),t),
    rot:1.2*n(1.1,0)+(surp?-3:0),lean:.8*n(1.4,2),squash:.012*n(3.1,0)+.05*jolt,head:[surp?-6:0,surp?-10:0,(surp?-8:3*n(.9,0))],
    pose:surp?{L:{d:[230,-120],hand:'open'},R:{d:[230,-120],hand:'open'}}:{L:{d:[-10,470]},R:{d:[-10,470]}}});
  // cocinero en la puerta, enfadado: le han robado el queso
  if(t<1.6){const sh=Math.sin(t*22)*30*(t>.6?1:0);
    out.push({id:'k',tipo:'gordo',ropa:'delantal',pal:'CREMA',H,foot:[KX+.9,0,1.5],face:pick([[0,'k_sorpresa'],[.6,'k_rabia2']],t),rot:2*n(3,0),lean:1.5*n(4,1),squash:.02*n(6,0),
      head:[0,0,4*n(5,0)],pose:{L:{d:[-120,300],hand:'fist'},R:{d:[120,-330+sh],hand:'fist'}}});}
  return out;}
