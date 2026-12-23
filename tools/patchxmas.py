#!/usr/bin/env python3
"""Scena 18 · Natale per la web app Ambient ASCII (copia locale).

Uso: cd APP_DIR && python3 patchxmas.py      (dopo patchsound.py; poi gen.py --scene 17)

Un abete innevato gira piano nella notte. La musica accende le luci: ogni nota illumina i rami alla sua altezza
(acuta in alto, grave in basso), ogni accordo accende la stella e la luce scende lungo la ghirlanda.
Tutti i movimenti sono agganciati al loop, come nelle altre scene.
"""
import sys

s = open('index.html', encoding='utf-8').read()
if 'function Natale' in s:
    print('gia patchato')
    sys.exit(0)


def rep(old, new):
    global s
    if s.count(old) != 1:
        sys.exit(f'NOT FOUND ({s.count(old)}): {old[:90]}')
    s = s.replace(old, new)


SCENE = r"""
/* ---------- 18 · natale ---------- */
function Natale(){
  const V=[{name:'Abete',desc:"Un abete innevato gira piano nella notte: ogni nota accende le luci alla sua altezza, ogni accordo accende la stella e la luce scende lungo i rami.",
    pal:{bg:['#03060e','#0d1930','#060b16'],c:['#eaf1fb','#ffc46b','#fffaf0','#3c8a68','#7fcfa4','#ff6a58'],vig:.42,gk:1.5}}];
  const CX=540,TY=452,BY=1232,YG=1296,TIERS=6,TURN=TAU*2/60,KT=88;
  let top,flakes,bulbs,houses,seed=rnd(0,99),notes=[],waves=[],star=.35,pool=.3;
  const RB=u=>26+292*Math.pow(u,.94);                                    // raggio del cono
  const HW=u=>{const q=u*TIERS,f=q-Math.floor(q);return RB(u)*(.66+.36*f)}; // sagoma a palchi
  function build(){
    const pines=[...mkPines(-60,340,11,50,140,null,.8),...mkPines(740,W+60,11,50,140,null,.8)];top=new Float32Array(COLS);
    for(let c=0;c<COLS;c++){const x=(c+.5)*CW;top[c]=YG-34-46*vnoise(x*.0042+seed,3)-pineH(pines,x)}
    houses=[[4,0],[11,1],[60,1],[67,0]].map(([c,b])=>({c,r:Math.floor(YG/CH)-1-b,p:rnd(0,TAU)}));
    /* ghirlanda: elica con luci a distanza costante */
    bulbs=[];let u=.055,th=0,i=0;while(u<.985){bulbs.push({u,th,k:i%9===4?2:i%3===1?5:1,f:rnd(.25,.7),p:rnd(0,TAU)});const R=RB(u),d=64/R;th+=d;u+=.0205*d;i++}
    flakes=Array.from({length:290},(_,i)=>{const z=i<175?0:i<260?1:2;return{z,x:rnd(0,W),y:rnd(0,2000),sp:[rnd(28,50),rnd(60,85),rnd(95,140)][z],am:rnd(8,30)*(1+z*.5),f:rnd(.12,.4),p:rnd(0,TAU),a:[rnd(.22,.42),rnd(.28,.5),rnd(.65,.9)][z]}})}
  build();
  const S={name:'Natale',V,get v(){return 0},hz:()=>YG/H,
    map:[['Nota','accende le luci dell\'albero alla sua altezza: acuta in alto, grave in basso'],['Accordo','accende la stella, poi la luce scende lungo la ghirlanda'],['Neve','cade e torna al punto di partenza: a fine reel tutto ricomincia uguale']],
    pal:()=>V[0].pal,setV(){S.reset()},reroll(){seed=rnd(0,99);build();S.reset()},reset(){notes=[];waves=[];star=.35;pool=.3},
    event(e,t){if(e.type==='chord'){waves.push({t0:t});if(waves.length>3)waves.shift()}
      if(e.type==='note'){notes.push({t0:t,u:.1+.84*(1-clamp((e.midi-54)/16,0,1)),a:.55+.6*e.vel});if(notes.length>10)notes.shift()}},
    update(dt,t){notes=notes.filter(n=>t-n.t0<6);waves=waves.filter(w=>t-w.t0<7);
      let st=.32;for(const w of waves){const a=t-w.t0;st+=.95*Math.min(1,a/.25)*Math.exp(-a/1.9)}star+=(st-star)*Math.min(1,dt*9);
      let p=.28+.12*E.bass;for(const n of notes)p+=.34*n.a*n.u*Math.exp(-(t-n.t0)/1.6);for(const w of waves){const a=t-w.t0-3;if(a>-1)p+=.55*Math.exp(-(a*a)/1.6)}pool+=(Math.min(1.1,p)-pool)*Math.min(1,dt*5)},
    draw(t){const rot=TAU*2*lph(t),gr=Math.floor(YG/CH);
      const lit=u=>{let b=0;for(const n of notes){const a=t-n.t0,w=.055+.03*a;b+=n.a*Math.min(1,a/.08)*Math.exp(-a/1.7)*Math.exp(-(((u-n.u)/w)**2))}
        for(const w of waves){const f=(t-w.t0)/3.4;b+=.85*Math.exp(-(((u-f)/.075)**2))*Math.max(0,1-f*.35)}return b};
      /* colline, bosco e case lontane */
      sil(top,YG,.42,3,.15,3);
      for(const h of houses){const{c,r}=h,g=.62+.2*Math.sin(t*qf(.5)+h.p)+.18*E.bass;
        for(let q=-3;q<=3;q++)for(let y=-3;y<=0;y++)if(Math.abs(q)<=2-(y<-1?-y-2:0))set(c+q,r+y,0,0);
        set(c-1,r-2,CI['/'],.75,0);set(c,r-2,CI['\\'],.75,0);set(c-2,r-1,CI['/'],.75,0);set(c-1,r-1,CI['_'],.6,0);set(c,r-1,CI['_'],.6,0);set(c+1,r-1,CI['\\'],.75,0);
        set(c-2,r,CI['|'],.5,4);set(c-1,r,CI['#'],g,1);set(c,r,CI['#'],g*.8,1);set(c+1,r,CI['|'],.5,4);
        for(let i=0;i<9;i++){const y=r-3-i,x=c+1+1.1*Math.sin(i*.75-qf(.6)*t+h.p)*(i/6);put(Math.round(x),y,CI[i%2?'(':')'],.3*(1-i/9),0)}}
      /* neve a terra, con la luce dell'albero */
      for(let r=gr;r<ROWS;r++){const py=(r+.5)*CH,dp=(py-YG)/(H-YG);for(let c=0;c<COLS;c++){const px=(c+.5)*CW,dx=(px-CX)/(330+260*dp),li=pool*Math.exp(-dx*dx*1.6-((py-YG-26)/150)**2),hh=hash(c*1.31+seed,r*2.17),
          dr=Math.sin(px*.0062+r*.9+seed)+.6*Math.sin(px*.013-r*1.7);
        if(dr>1.12)put(c,r,CI[dr>1.4?'~':'-'],.16+.12*(1-dp)+.4*li,li>.3?1:0);
        else if(hh>.7-.5*li)put(c,r,CI[li>.5&&hh>.8?'*':li>.28?':':hh>.9?',':'.'],.12+.14*hh*(1-dp*.5)+.75*li,li>.2?1:0)}}
      /* impronte: qualcuno e' arrivato fin qui */
      for(let i=0;i<17;i++){const q=i/16,y=YG+44+(H-YG-70)*Math.pow(q,1.55),sc=.35+.75*Math.pow(q,1.1),x=CX-40-250*q+70*Math.sin(q*3.6)+(i%2?1:-1)*20*sc,c=Math.floor(x/CW),r=Math.floor(y/CH);
        if(sc>.72){set(c,r,CI['('],.62,0);set(c+1,r,CI[')'],.62,0);set(c,r+1,CI["'"],.5,0);set(c+1,r+1,CI["'"],.5,0)}else set(c,r,CI[sc>.48?'0':'o'],.6,0)}
      /* tronco */
      for(let r=Math.floor(BY/CH);r<=gr;r++)for(let c=34;c<=37;c++)set(c,r,CI[c===34||c===37?'|':(r+c)%2?':':'|'],.5+.25*pool,c===34||c===37?4:1);
      /* abete: la trama gira con l'albero */
      const r0=Math.floor(TY/CH),r1=Math.floor(BY/CH);
      for(let r=r0;r<=r1;r++){const py=(r+.5)*CH,u=clamp((py-TY)/(BY-TY),0,1),hw=HW(u),R=RB(u),q=u*TIERS,f=q-Math.floor(q),L=lit(u);
        for(let c=0;c<COLS;c++){const px=(c+.5)*CW,dx=px-CX,ad=Math.abs(dx);if(ad>hw+CW*.4)continue;
          const an=Math.asin(clamp(dx/(hw+8),-1,1)),kx=wrap(Math.floor((an+rot)/TAU*KT),KT),hh=hash(kx*3.1+seed,r*1.9),h2=hash(kx*1.7,r*4.3+seed),sh=.55+.45*Math.cos(an);
          const edge=ad>hw-CW*1.05,snow=f>.7&&hh>.5-.35*(ad/hw)||f>.86&&hh>.3;
          if(edge)set(c,r,CI[dx<0?'/':'\\'],.62+.3*Math.min(1,L),snow?0:4);
          else if(snow)set(c,r,CI[h2>.6?'*':h2>.3?'~':'^'],(.34+.3*h2)*sh+.3*Math.min(1,L),0);
          else if(hh>.2)set(c,r,CI[hh>.78?'^':hh>.55?(dx<0?'/':'\\'):hh>.38?"'":'.'],((.42+.38*h2)*sh+.4*Math.min(1,L)),L>.45&&h2>.5?1:h2>.62?4:3);
          else set(c,r,0,0)}}
      /* ghirlanda e luci */
      let pv=null;
      for(const b of bulbs){const a=b.th+rot,z=Math.cos(a),R=RB(b.u)*.9,x=CX+R*Math.sin(a),y=TY+b.u*(BY-TY)+z*R*.1;
        if(z>-.05){if(pv&&pv.z>-.05&&Math.hypot(pv.x-x,pv.y-y)<120){const mx=(pv.x+x)/2,my=(pv.y+y)/2+5;put(Math.floor(mx/CW),Math.floor(my/CH),CI['.'],.75*(.4+.6*z),1)}
          const L=lit(b.u),B=clamp((.42+.16*Math.sin(t*qf(b.f*2)+b.p)+L)*(.45+.55*z),0,1.25);
          if(B>.62)glow(x,y,26+34*Math.min(1,B),.5*Math.min(1,B)*(.4+.6*z),b.k);
          set(Math.floor(x/CW),Math.floor(y/CH),CI[B>.85?'@':B>.55?'O':B>.32?'o':'*'],Math.min(1,.3+.8*B),B>1?2:b.k)}
        pv={x,y,z}}
      /* stella: si accende con l'accordo */
      const sy=TY-14,sc=Math.floor(CX/CW),sr=Math.floor(sy/CH),K=Math.min(1.25,star);
      glow(CX,sy+10,70+60*K,.3+.42*K,1);
      const ray=(dx,dy,n,ch,m)=>{for(let i=1;i<=n;i++){const a=m*K*(1-(i-1)/(n+.5));if(a>.05)put(sc+dx*i,sr+dy*i,CI[ch],Math.min(1,.2+a),i<3?2:1)}};
      const n=1+Math.round(5*K);ray(1,0,n+2,'-',1);ray(-1,0,n+2,'-',1);ray(0,-1,Math.min(3,n),'|',1);ray(1,-1,clamp(n-2,1,3),'/',.8);ray(-1,-1,clamp(n-2,1,3),'\\',.8);ray(1,1,Math.max(1,n-3),'\\',.7);ray(-1,1,Math.max(1,n-3),'/',.7);
      set(sc,sr,CI['@'],1,2);set(sc-1,sr,CI['<'],1,2);set(sc+1,sr,CI['>'],1,2);set(sc,sr-1,CI['^'],1,2);
      /* neve che cade */
      for(const f of flakes){const y=wrap(f.y+loopSpeed(f.sp,2000)*t,2000)-40,x=wrap(f.x+f.am*Math.sin(t*qf(f.f)+f.p)+y*.05,W);
        put(Math.floor(x/CW),Math.floor(y/CH),CI[f.z===0?'.':'*'],f.a,f.z===2?2:0)}},
    tag(){return'abete'}};
  return S}
"""

rep('/* ---------- disegno ---------- */\n', SCENE + '/* ---------- disegno ---------- */\n')
rep('Treno,Fondale,Falo],styles=', 'Treno,Fondale,Falo,Natale],styles=')
rep('17 scene', '18 scene')
open('index.html', 'w', encoding='utf-8').write(s)
print('natale ok')
