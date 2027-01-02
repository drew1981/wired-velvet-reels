#!/usr/bin/env python3
"""Suoni, tonalità e giri di accordi che cambiano, sopra la web app Ambient ASCII (copia locale).

Uso: cd APP_DIR && python3 patchsound.py      (modifica index.html sul posto; va lanciato PRIMA di patch16.py)

La pagina patchata legge i parametri dall'indirizzo: index.html?key=K&pad=P&harm=H&air=A
  key  = trasposizione in semitoni rispetto a Do (-5..6)
  pad  = suono del pad (0 Velluto, 1 Archi, 2 Juno, 3 Organo, 4 Nastro, 5 Profondo, 6 Velo); ogni pad ha il suo strumento melodico
  harm = famiglia di accordi (0 Classico, 1 Dorico, 2 Lidio, 4 Minore; 3 = Classico)
  air  = volume dell'aria/rumore filtrato (1 = originale; i reel usano 0.7, vedi gen.py)
  jam=1, tone=0..2
Senza parametri la web app suona esattamente come l'originale (Do maggiore, pad Velluto, giro classico).
Struttura, scene, visual, firma e accordi a schermo restano quelli dell'app.
"""
import sys

s = open('index.html', encoding='utf-8').read()
if 'wvLoop' in s:
    print('gia patchato')
    sys.exit(0)


def rep(old, new):
    global s
    if s.count(old) != 1:
        sys.exit(f'NOT FOUND ({s.count(old)}): {old[:90]}')
    s = s.replace(old, new)


WV = r"""
/* ---------- wired.velvet: suoni, tonalita' e giri che cambiano (tools/patchsound.py) ----------
   index.html?key=-5..6&pad=0..6&harm=0..4&air=0..1 ; senza parametri la web app resta identica */
const WV=(()=>{const q=new URLSearchParams(location.search),n=k=>q.has(k)?(parseInt(q.get(k),10)||0):0;
  const a=parseFloat(q.get('air'));
  return{air:a>=0&&a<=2?a:1,on:q.has('key')||q.has('pad')||q.has('harm'),key:n('key'),pad:n('pad'),harm:n('harm'),jam:q.get('jam')==='1',tone:n('tone')}})();
/* pad: [forma d'onda, detune in cent, livello, moltiplicatore di frequenza]; lead = strumento melodico */
const WV_PADS=[
 {name:'Velluto',v:[['sawtooth',-6,.5,1],['sawtooth',7,.5,1],['triangle',0,.9,1]],lvl:.042,att:2.4,attK:.4,rel:1.3,cut:760,q:.6,lfo:300,lead:'rhodes'},
 {name:'Archi',v:[['sawtooth',-11,.42,1],['sawtooth',0,.36,1],['sawtooth',12,.42,1]],lvl:.034,att:3.6,attK:.55,rel:2.2,cut:1050,q:.3,lfo:380,lead:'soft'},
 {name:'Juno',v:[['square',-5,.4,1],['square',6,.4,1],['sawtooth',0,.25,.5]],lvl:.03,att:1.6,attK:.3,rel:1.6,cut:820,q:1.1,lfo:450,lead:'rhodes'},
 {name:'Organo',v:[['sine',0,1,1],['triangle',0,.45,.5],['sine',3,.22,2]],lvl:.05,att:1.2,attK:.25,rel:1,cut:1500,q:.2,lfo:150,lead:'felt'},
 {name:'Nastro',v:[['triangle',-4,.8,1],['triangle',5,.8,1],['sine',0,.5,.5]],lvl:.05,att:2,attK:.35,rel:1.8,cut:1300,q:.4,lfo:200,lead:'soft',wow:9},
 {name:'Profondo',v:[['sawtooth',-8,.5,.5],['sawtooth',8,.45,1],['triangle',0,.7,1]],lvl:.044,att:3,attK:.5,rel:2.5,cut:520,q:1.6,lfo:260,lead:'felt'},
 {name:'Velo',v:[['sine',-9,.7,1],['sine',0,.8,1],['sine',9,.7,1],['triangle',0,.25,2]],lvl:.045,att:2.8,attK:.5,rel:2,cut:2000,q:.2,lfo:120,lead:'rhodes'}];
const WVP=WV_PADS[((WV.pad%7)+7)%7];
/* famiglie di accordi, scritte in Do: [nome, basso, voci del pad, note dell'accordo, note sicure per la melodia] */
const WV_H=[
 {name:'Classico',tonic:'C',mode:'',sig:0,start:['Cmaj9','C6/9'],end:'G13sus4',ch:[
   ['Cmaj9',36,[52,55,59,62],[0,4,7,11,2],[0,2,4,7,9,11]],['C6/9',36,[52,57,62],[0,4,7,9,2],[0,2,4,7,9]],
   ['Am11',33,[50,55,60,64],[9,0,4,7,2],[9,11,0,2,4,7]],['Am9',33,[48,55,59,64],[9,0,4,7,11],[9,11,0,4,7]],
   ['Em7',40,[50,55,59,64],[4,7,11,2],[4,7,9,11,2]],['Fmaj7♯11',41,[47,52,57,60],[5,9,0,4,11],[5,7,9,11,0,4]],
   ['Fmaj9',41,[45,52,55,60],[5,9,0,4,7],[5,7,9,0,4]],['Dm9',38,[53,57,60,64],[2,5,9,0,4],[2,4,5,9,0]],
   ['G13sus4',43,[48,53,57,64],[7,0,5,9,4],[7,9,0,2,4,5]]],
  next:{'Cmaj9':['Fmaj9','Fmaj7♯11','Dm9','Em7','Am9','Am11'],'C6/9':['Fmaj9','Fmaj7♯11','Dm9','Em7','Am9','Am11'],
   'Am11':['Fmaj9','Fmaj7♯11','Dm9','Em7'],'Am9':['Fmaj9','Fmaj7♯11','Dm9','Em7'],'Em7':['Fmaj9','Fmaj7♯11','Dm9','Am9','Am11'],
   'Fmaj9':['Em7','Am9','Dm9','Fmaj7♯11'],'Fmaj7♯11':['Em7','Am11','Dm9','Fmaj9'],'Dm9':['Em7','Fmaj9','Am9','Fmaj7♯11']}},
 {name:'Dorico',tonic:'C',mode:' dorian',sig:10,start:['Cm9'],end:'F13',ch:[
   ['Cm9',36,[51,55,58,62],[0,3,7,10,2],[0,2,3,5,7,10]],['F13',41,[51,57,62],[5,9,0,3,2],[5,7,9,0,2,3]],
   ['B♭maj9',34,[50,53,57,60],[10,2,5,9,0],[10,0,2,5,7,9]],['E♭maj9',39,[50,55,58,65],[3,7,10,2,5],[3,5,7,10,2,0]],
   ['Gm11',43,[50,53,58,60],[7,10,2,5,0],[7,10,0,2,5]],['Dm11',38,[53,55,57,60],[2,5,9,0,7],[2,5,7,9,0]]],
  next:{'Cm9':['B♭maj9','E♭maj9','Gm11','Dm11'],'B♭maj9':['E♭maj9','Cm9','Gm11'],'E♭maj9':['Dm11','B♭maj9','Gm11'],
   'Gm11':['Cm9','E♭maj9','Dm11'],'Dm11':['Gm11','E♭maj9','Cm9']}},
 {name:'Lidio',tonic:'C',mode:' lydian',sig:7,start:['Cmaj9♯11'],end:'D/C',ch:[
   ['Cmaj9♯11',36,[52,54,59,62],[0,4,7,11,6,2],[0,2,4,6,7,9,11]],['D/C',36,[50,54,57,62],[2,6,9,0],[2,4,6,9,11,0]],
   ['Em9',40,[50,55,59,66],[4,7,11,2,6],[4,6,7,9,11,2]],['Bm11',35,[52,57,62,66],[11,2,6,9,4],[11,2,4,6,9]],
   ['Am9',33,[48,55,59,64],[9,0,4,7,11],[9,11,0,2,4,7]],['Gmaj9',43,[50,54,57,59],[7,11,2,6,9],[7,9,11,2,4,6]]],
  next:{'Cmaj9♯11':['Em9','Am9','Gmaj9','Bm11'],'Em9':['Am9','Bm11','Cmaj9♯11','Gmaj9'],'Bm11':['Em9','Cmaj9♯11','Am9'],
   'Am9':['Bm11','Gmaj9','Em9'],'Gmaj9':['Cmaj9♯11','Em9','Am9']}},
 null,
 {name:'Minore',tonic:'A',mode:' minor',sig:0,start:['Am9'],end:'E7sus4',ch:[
   ['Am9',33,[48,55,59,64],[9,0,4,7,11],[9,11,0,4,7]],['Fmaj7',41,[52,57,60,64],[5,9,0,4],[5,7,9,0,4]],
   ['Dm9',38,[53,57,60,64],[2,5,9,0,4],[2,4,5,9,0]],['Em7',40,[50,55,59,64],[4,7,11,2],[4,7,9,11,2]],
   ['Cmaj9',36,[52,55,59,62],[0,4,7,11,2],[0,2,4,7,9,11]],['G6',43,[50,55,59,64],[7,11,2,4],[7,9,11,2,4]],
   ['E7sus4',40,[50,57,59,64],[4,9,11,2],[4,9,11,2,7]]],
  next:{'Am9':['Fmaj7','Dm9','Cmaj9','Em7'],'Fmaj7':['G6','Em7','Dm9','Cmaj9'],'Dm9':['Em7','G6','Am9','Fmaj7'],
   'Em7':['Fmaj7','Am9','Dm9'],'Cmaj9':['G6','Fmaj7','Dm9'],'G6':['Am9','Em7','Fmaj7']}}];
const WVH=WV_H[((WV.harm%WV_H.length)+WV_H.length)%WV_H.length]||WV_H[0];
const WV_FL=['C','D♭','D','E♭','E','F','G♭','G','A♭','A','B♭','B'],WV_SH=['C','C♯','D','D♯','E','F','F♯','G','G♯','A','A♯','B'],WV_L={C:0,D:2,E:4,F:5,G:7,A:9,B:11};
const wvFlatKey=[1,3,5,6,8,10].includes((((WVH.sig+WV.key)%12)+12)%12);
function wvName(nm,T){return nm.replace(/([A-G])([♭♯]?)/g,(m,L,a)=>{const pc=(((WV_L[L]+(a==='♭'?-1:a==='♯'?1:0)+T)%12)+12)%12;
  if(WV_SH[pc].length===1)return WV_SH[pc];return(wvFlatKey||a==='♭')?WV_FL[pc]:WV_SH[pc]})}
function wvLoop(n){const g=WVH.next,E=WVH.end,seq=[pick(WVH.start)];let guard=0;
  while(seq.length<n-1&&guard++<500){const l=seq.at(-1),o=(g[l]||[]).filter(x=>x!==l&&x!==E);if(!o.length)break;seq.push(pick(o))}
  while(seq.length<n-1)seq.push(pick(Object.keys(g).filter(x=>x!==E&&x!==seq.at(-1))));
  seq.push(E);return seq.map(x=>byName['@'+x])}
if(WV.on){const T=WV.key,sh=x=>(((x+T)%12)+12)%12;
  const list=WVH.ch.map(([nm,b,pad,tones,safe],id)=>{let bb=b+T;while(bb>45)bb-=12;while(bb<28)bb+=12;
    const pd=pad.map(m=>{m+=T;return m>67?m-12:m}).sort((x,y)=>x-y);
    return{name:wvName(nm,T),src:nm,bass:bb,pad:pd,tones:tones.map(sh),safe:safe.map(sh),id}});
  CHORDS.length=0;CHORDS.push(...list);for(const k of Object.keys(byName))delete byName[k];
  for(const c of list){byName[c.name]=c;byName['@'+c.src]=c}
  const ph=[];for(let i=0;i<8;i++)ph.push(wvLoop(4).map(c=>c.name));PHRASES.length=0;PHRASES.push(...ph)}
window.__WVinfo={on:WV.on,key:wvName(WVH.tonic,WV.on?WV.key:0)+WVH.mode,pad:WVP.name,harm:WVH.name,air:WV.air,jam:WV.jam,tone:['Soffio','Rhodes','Nastro'][((WV.tone%3)+3)%3]};
function wvPad(au,c,t,dur){const X=au.ctx,P=WVP,end=t+dur+P.rel*5+2;for(const m of c.pad){const fr=mtof(m),env=X.createGain();
  env.gain.setValueAtTime(0,t);env.gain.linearRampToValueAtTime(P.lvl,t+Math.min(P.att,dur*P.attK));env.gain.setValueAtTime(P.lvl,t+dur);
  env.gain.setTargetAtTime(0,t+dur,P.rel);env.connect(au.padF);let wg=null;
  if(P.wow){const w=X.createOscillator();w.frequency.value=.3+(m%5)*.05;wg=X.createGain();wg.gain.value=P.wow;w.connect(wg);w.start(t);w.stop(end)}
  for(const[type,det,lv,mul]of P.v){const o=X.createOscillator(),og=X.createGain();o.type=type;o.frequency.value=fr*mul;o.detune.value=det;
    og.gain.value=lv;if(wg)wg.connect(o.detune);o.connect(og);og.connect(env);o.start(t);o.stop(end)}}}
const WVJ={tone:((WV.tone%3)+3)%3,A:((WV.key+WV.pad+24)%2)?'eco':'glide',ST:[[3,.5],[5,.25],[4,1/3]][((WV.tone%3)+3)%3]};
const wvClash=(m,pad)=>pad.some(p=>{const d=Math.abs(m-p);return d===1||d===13});
function wvCand(c,nx){const r=[];for(let m=57;m<=72;m++){if(!c.tones.includes(m%12)||wvClash(m,c.pad))continue;
  if(nx&&(!nx.safe.includes(m%12)||wvClash(m,nx.pad)))continue;r.push(m)}return r}
function wvNear(C,x){let b=0;for(let i=1;i<C.length;i++)if(Math.abs(C[i]-x)<Math.abs(C[b]-x))b=i;return b}
function wvJamLoop(n){const c=wvLoop(4),r=[];for(let i=0;i<n;i++)r.push(c[i%4]);return r}
function wvPlan(S,c,nx,ci){const p=ci%8,st=STEP,out=[],tone=WVJ.tone;if(S.jm===undefined){S.jm=64;S.jd=1}
  let C=wvCand(c,nx);if(C.length<2)C=wvCand(c,null);if(C.length<2)return out;
  const glide=(s,dir)=>{const i=wvNear(C,S.jm),a=C[i],b=C[i+dir]!==undefined?C[i+dir]:C[i-dir];
    out.push({s,off:0,v:.62,g:{m:a,to:b,gt:1.5*st,gd:.34,dur:3.2*st,tone}});S.jm=b;S.jd=b>a?1:-1};
  const eco=(s,rev)=>{const i=wvNear(C,S.jm),j=C[i+2]!==undefined?i+2:i-2;if(C[j]===undefined)return;let a=C[i],b=C[j];if(rev)[a,b]=[b,a];
    out.push({s,off:0,v:.6,g:{m:a,dur:.9*st,tone}});out.push({s:s+3,off:0,v:.5,g:{m:b,dur:1.4*st,tone}});S.jm=b};
  if(p===1||p===5){const v=p===5;if(WVJ.A==='glide')glide(3,v?-S.jd:(S.jm<64?1:-1));else eco(4,v)}
  else if(p===3&&nx){const A=wvCand(c,nx),N=wvCand(nx,null);if(A.length&&N.length){const a=A[wvNear(A,S.jm)];
      const B=N.filter(m=>m!==a&&Math.abs(m-a)<=4);if(B.length){const b=B[wvNear(B,a)];
        out.push({s:13,off:.5,v:.55,g:{m:a,to:b,gt:2.5*st-.38,gd:.38,dur:4*st,tone}});S.jm=b}}}
  else if(p===6){const i=wvNear(C,S.jm+(S.jd>0?-2:2)),a=C[i],[k,sp]=WVJ.ST,dn=C[i-1]!==undefined?C[i-1]:C[i+1];
    for(let j=0;j<k;j++){const x=9+j*sp;out.push({s:Math.floor(x),off:x-Math.floor(x),v:.58*[1,.78,.6,.46,.36][j],g:{m:a,dur:.08,tone}})}
    const x=9+k*sp;out.push({s:Math.floor(x),off:x-Math.floor(x),v:.42,g:{m:a,to:dn,gt:.6*st,gd:.45,dur:1.8*st,tone}});S.jm=dn}
  return out}
function wvJamStep(S,t,o){const s=S.step;
  if(s===0){if(S.pi>=S.phrase.length)newPhrase(S);const c=S.chord=S.phrase[S.pi++];S.next=S.pi<S.phrase.length?S.phrase[S.pi]:null;
    if(!S.next&&S.fixed)S.next=S.fixed[0];S.ci=S.ci===undefined?0:S.ci+1;
    o.pad(c,t,STEPS*STEP);o.bass(c.bass,t);o.air(c,t,rnd(.35,.6));o.ev({t,type:'chord',chord:c,next:S.next});o.ev({t,type:'bass'});
    S.jq=wvPlan(S,c,S.next,S.ci)}
  if(S.jq)for(const h of S.jq)if(h.s===s){const tt=t+h.off*STEP;o.rh(h.g,tt,h.v);o.ev({t:tt,type:'note',midi:h.g.m,vel:h.v})}
  S.step=(s+1)%STEPS}
function wvJamNote(au,g,t,v){const X=au.ctx,T=g.tone,fr=mtof(g.m),f2=g.to?mtof(g.to):fr,end=t+g.dur+7;
  const env=X.createGain(),lp=X.createBiquadFilter(),pn=X.createStereoPanner();lp.type='lowpass';lp.frequency.value=[1500,1800,1300][T];
  pn.pan.value=g.m%2?.3:-.3;env.connect(lp);lp.connect(pn);
  for(const[dst,lv]of[[au.master,.42],[au.dl,.55],[au.rev,.8]]){const x=X.createGain();x.gain.value=lv;pn.connect(x);x.connect(dst)}
  const lv=.2*v,atk=Math.min([.09,.012,.035][T],g.dur*.5);env.gain.setValueAtTime(0,t);env.gain.linearRampToValueAtTime(lv,t+atk);
  if(T===1)env.gain.setTargetAtTime(lv*.45,t+atk,.7);env.gain.setTargetAtTime(0,t+g.dur,g.dur<.2?.04:[.9,1.1,.8][T]);
  const os=[],fq=(pr,m)=>{pr.setValueAtTime(fr*m,t);if(g.to){pr.setValueAtTime(fr*m,t+g.gt);pr.exponentialRampToValueAtTime(f2*m,t+g.gt+g.gd)}};
  const mk=(type,det,gn)=>{const o=X.createOscillator(),og=X.createGain();o.type=type;o.detune.value=det;og.gain.value=gn;fq(o.frequency,1);
    o.connect(og);og.connect(env);o.start(t);o.stop(end);os.push(o);return o};
  if(T===0){mk('sine',0,1);mk('triangle',0,.22);const vb=X.createOscillator(),vg=X.createGain();vb.frequency.value=4.6;
    vg.gain.setValueAtTime(0,t);vg.gain.linearRampToValueAtTime(7,t+.5);vb.connect(vg);for(const o of os)vg.connect(o.detune);vb.start(t);vb.stop(end)}
  else if(T===1){const c=mk('sine',0,1),mo=X.createOscillator(),mg=X.createGain();fq(mo.frequency,1);
    mg.gain.setValueAtTime(fr*.9*v,t);mg.gain.setTargetAtTime(fr*.08,t+.005,.4);mo.connect(mg);mg.connect(c.frequency);mo.start(t);mo.stop(end)}
  else{mk('triangle',-6,.8);mk('triangle',6,.8);const w=X.createOscillator(),wg=X.createGain();w.frequency.value=.6;wg.gain.value=10;
    w.connect(wg);for(const o of os)wg.connect(o.detune);w.start(t);w.stop(end)}}
function wvLead(au,m,t,vel){const X=au.ctx,fr=mtof(m),env=X.createGain();env.connect(au.rhF);
  if(WVP.lead==='soft'){const c=X.createOscillator(),mo=X.createOscillator(),mg=X.createGain();c.frequency.value=fr;mo.frequency.value=fr;
    mg.gain.setValueAtTime(fr*.6*vel,t);mg.gain.setTargetAtTime(fr*.05,t+.005,.5);mo.connect(mg);mg.connect(c.frequency);
    env.gain.setValueAtTime(0,t);env.gain.linearRampToValueAtTime(.16*vel,t+.012);env.gain.setTargetAtTime(0,t+.03,2.1);
    c.connect(env);c.start(t);mo.start(t);c.stop(t+9);mo.stop(t+9);return}
  const a=X.createOscillator(),b=X.createOscillator(),bg=X.createGain();a.type='triangle';a.frequency.value=fr;b.frequency.value=fr*2;bg.gain.value=.18;
  env.gain.setValueAtTime(0,t);env.gain.linearRampToValueAtTime(.2*vel,t+.006);env.gain.setTargetAtTime(.06*vel,t+.01,.25);env.gain.setTargetAtTime(0,t+.4,1.1);
  a.connect(env);b.connect(bg);bg.connect(env);a.start(t);b.start(t);a.stop(t+7);b.stop(t+7)}
"""

rep(" ['Am9','Dm9','Fmaj9','G13sus4'],['Cmaj9','Dm9','Em7','Fmaj7♯11']];\n",
    " ['Am9','Dm9','Fmaj9','G13sus4'],['Cmaj9','Dm9','Em7','Fmaj7♯11']];\n" + WV)
rep("function loopChords(n){const TON=", "function loopChords(n){if(WV.on)return WV.jam?wvJamLoop(n):wvLoop(n);const TON=")
rep("function padChord(au,c,t,dur){const X=au.ctx;", "function padChord(au,c,t,dur){if(WV.on)return wvPad(au,c,t,dur);const X=au.ctx;")
rep("function rhodes(au,m,t,vel){const X=au.ctx,", "function rhodes(au,m,t,vel){if(typeof m==='object')return wvJamNote(au,m,t,vel);if(WV.on&&WVP.lead!=='rhodes')return wvLead(au,m,t,vel);const X=au.ctx,")
rep("const padF=f('lowpass',760,.6),lfo=ctx.createOscillator(),lfoG=g(300);",
    "const padF=f('lowpass',WVP.cut,WVP.q),lfo=ctx.createOscillator(),lfoG=g(WVP.lfo);")
rep("function airTo(au,c,t,g){", "function airTo(au,c,t,g){g*=WV.air;")
rep("function stepAt(S,t,o){const s=S.step;", "function stepAt(S,t,o){const s=S.step;if(WV.jam&&WV.on)return wvJamStep(S,t,o);")
rep("function buildLoop(D){const n=Math.max(2,Math.round(D/(STEPS*STEP))),", "function buildLoop(D){const n=WV.jam&&WV.on?Math.max(4,Math.round(D/(STEPS*STEP)/4)*4):Math.max(2,Math.round(D/(STEPS*STEP))),")
rep("const fb=g(.36)", "const fb=g(WV.jam?.46:.36)")
rep("return{ctx,master,padF,rhF,bLP,prevBass:null,aF,aG,revG,dl}}", "return{ctx,master,padF,rhF,bLP,prevBass:null,aF,aG,revG,dl,rev}}")
rep("env.gain.setValueAtTime(0,t);env.gain.setTargetAtTime(.26,t+.01,.18);", "env.gain.setValueAtTime(0,t);env.gain.setTargetAtTime(WV.jam?.15:.26,t+.01,WV.jam?.6:.18);")
open('index.html', 'w', encoding='utf-8').write(s)
print('sound ok')
