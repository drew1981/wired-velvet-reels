import re,sys
s=open('index.html',encoding='utf-8').read()
def rep(old,new,count=1):
    global s
    n=s.count(old)
    if n<count: sys.exit(f'NOT FOUND ({n}): {old[:80]}')
    s=s.replace(old,new)
rep('const W=1080,H=1920,CW=15,CH=24,COLS=72,ROWS=80','const W=1920,H=1080,CW=15,CH=24,COLS=128,ROWS=45')
rep('<canvas id="cv" width="1080" height="1920"','<canvas id="cv" width="1920" height="1080"')
rep("small.width=180;small.height=320","small.width=320;small.height=180")
rep("sx.drawImage(layer,0,0,180,320)","sx.drawImage(layer,0,0,320,180)")
rep("createRadialGradient(540,860,300,540,960,1250)","createRadialGradient(960,500,320,960,540,1250)")
rep("c.fillText('wired // velvet',540,272)","c.fillText('wired // velvet',960,74)")
rep("c.fillText(ov.name,540,P.sign?326:300)","c.fillText(ov.name,960,P.sign?124:96)")
rep("const DURS=[30,45,60,70,90]","const DURS=[30,60,600,900,1200,1800]")
rep("VBIT=12000000","VBIT=5000000")
rep("const L=buildLoop(D);","const L=buildLoop(D);window.__lastLoop={D:L.D,bpm:L.bpm,names:L.names,ch:L.ev.filter(e=>e.type==='chord').map(e=>({t:e.t,n:e.chord.name}))};")
rep("aspect-ratio:9/16;margin:0 auto","aspect-ratio:16/9;margin:0 auto")
rep(".stage{position:relative;width:min(100%,calc(74vh * 9 / 16))",".stage{position:relative;width:min(100%,calc(74vh * 16 / 9))")
# --- Montagne in 16:9 ---
rep("const LAY=4,AMP=[230,200,170,140]","const LAY=4,AMP=[150,130,112,92]")
rep("const YL=1180;const bases=()=>v===2?[700,800,900,1010]:[860,990,1120,1260];","const YL=700;const bases=()=>v===2?[400,455,510,575]:[520,615,710,810];")
rep("stars=mkStars(110,38),fog=.55,fogT=.55,MX=rnd(260,820),MY=rnd(430,540)","stars=mkStars(170,16),fog=.55,fogT=.55,MX=rnd(300,1620),MY=rnd(170,240)")
rep("seed=rnd(0,100);MX=rnd(260,820);MY=rnd(430,540);stars=mkStars(110,38);","seed=rnd(0,100);MX=rnd(300,1620);MY=rnd(170,240);stars=mkStars(170,16);")
rep("rip.push({x:rnd(80,W-80),y:YL+rnd(60,320),t0:t,a:e.vel})},\n    update(dt,t){fog+=","rip.push({x:rnd(80,W-80),y:YL+rnd(40,300),t0:t,a:e.vel})},\n    update(dt,t){fog+=")
open('index16.html','w',encoding='utf-8').write(s)
print('ok')
s=open('index16.html',encoding='utf-8').read()
rep("gr.addColorStop(hz,b[1])","gr.addColorStop(clamp(hz,0,1),b[1])")
rep("factories.forEach((f,i)=>{const s=f();","factories.forEach((f,i)=>{try{const s=f();")
rep("thumbs[i].drawImage(work,0,0,216,384)})}","thumbs[i].drawImage(work,0,0,216,384)}catch(e){console.log('thumb err',i,e.message)}})}")
open('index16.html','w',encoding='utf-8').write(s)
print('ok2')
s=open('index16.html',encoding='utf-8').read()
rep("""  for(const[a,t]of evs){if(a[0]==='pad')padChord(au,a[1],t,a[3]);else if(a[0]==='bass')bassAt(au,a[1],t);else if(a[0]==='air')airTo(au,a[1],t,a[3]);else rhodes(au,a[1],t,a[3])}
  const buf=await off.startRendering()""","""  /* sessioni lunghe: gli eventi si programmano a blocchi da 8 s durante il render (suspend/resume),
     cosi' il grafo resta piccolo e il tempo cresce in modo lineare con la durata */
  const play=([a,t])=>{if(a[0]==='pad')padChord(au,a[1],t,a[3]);else if(a[0]==='bass')bassAt(au,a[1],t);else if(a[0]==='air')airTo(au,a[1],t,a[3]);else rhodes(au,a[1],t,a[3])};
  const CHK=8,total=len/SR;let k=0;while(k<evs.length&&evs[k][1]<CHK)play(evs[k++]);
  for(let T=CHK;T<total-.1;T+=CHK){const TT=T;off.suspend(TT).then(()=>{while(k<evs.length&&evs[k][1]<TT+CHK)play(evs[k++]);off.resume()})}
  const buf=await off.startRendering()""")
open('index16.html','w',encoding='utf-8').write(s)
print('ok3')
