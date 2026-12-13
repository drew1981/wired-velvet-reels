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
rep("const DURS=[30,45,60,70,90]","const DURS=[30,60,300,600,900,1200,1800]")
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
s=open('index16.html',encoding='utf-8').read()
# --- Lago in 16:9 ---
rep("const YL=1060;let v=0,seed=rnd(0,99),drops,top,cabX,sl=-.08,slT=-.08,big=[],flash=[],glow=0,sunX=rnd(300,780);","const YL=600;let v=0,seed=rnd(0,99),drops,top,cabX,sl=-.08,slT=-.08,big=[],flash=[],glow=0,sunX=rnd(420,1500);")
rep("drops=mkDrops([150,280,90][v],YL+8,H+40);cabX=rnd(260,820);const pines=mkPines(-40,W+40,40,50,150,x=>Math.abs(x-cabX)<90);","drops=mkDrops([230,420,140][v],YL+8,H+40);cabX=rnd(380,1540);const pines=mkPines(-40,W+40,70,70,200,x=>Math.abs(x-cabX)<90);")
rep("reroll(){v=ri(3);seed=rnd(0,99);sunX=rnd(300,780);build();S.reset()}","reroll(){v=ri(3);seed=rnd(0,99);sunX=rnd(420,1500);build();S.reset()}")
rep("let x=R(140,940),y=250;const pts=[[x,y]];while(y<YL-220){y+=R(50,110);x+=R(-70,70);pts.push([x,y])}","let x=R(240,1680),y=60;const pts=[[x,y]];while(y<YL-140){y+=R(40,80);x+=R(-70,70);pts.push([x,y])}")
rep("big.push({x:R(80,W-80),y:YL+R(40,760),t0:t,a:e.vel})","big.push({x:R(80,W-80),y:YL+R(30,450),t0:t,a:e.vel})")
# --- Aurora in 16:9 ---
rep("const YG=1430,YW=1210,AUR=ramp(\" .:!|\");let v=0,seed=rnd(0,99),stars=mkStars(170,58),","const YG=870,YW=700,AUR=ramp(\" .:!|\");let v=0,seed=rnd(0,99),stars=mkStars(280,30),")
rep("reroll(){v=ri(3);seed=rnd(0,99);stars=mkStars(170,58);build();S.reset()}","reroll(){v=ri(3);seed=rnd(0,99);stars=mkStars(280,30);build();S.reset()}")
rep("const pines=mkPines(-40,W+40,30,40,150);top=new Float32Array(COLS);hill=new Float32Array(COLS);","const pines=mkPines(-40,W+40,55,30,110);top=new Float32Array(COLS);hill=new Float32Array(COLS);")
rep("hill[c]=YG-30-60*vnoise(x*.003+seed,5);","hill[c]=YG-20-40*vnoise(x*.003+seed,5);")
rep("top[c]=v===2?YW-(520*Math.pow(Math.max(0,1-x/430),1.3)+430*Math.pow(Math.max(0,(x-640)/440),1.2))","top[c]=v===2?YW-(300*Math.pow(Math.max(0,1-x/760),1.3)+250*Math.pow(Math.max(0,(x-1140)/780),1.2))")
rep("const hu=v===1?300:250;","const hu=v===1?190:160;")
rep("const NK=()=>v===1?3:2,BASE=[[940,760],[860,720,580],[900,740]];","const NK=()=>v===1?3:2,BASE=[[560,450],[520,430,350],[540,445]];")
rep("yb[k][c]=B[k]+600*(","yb[k][c]=B[k]+330*(")
rep("pulses.push({x:90+(e.midi-55)/14*900,","pulses.push({x:120+(e.midi-55)/14*1680,")
rep("rip.push({x:R(100,W-100),y:YW+R(60,560),t0:t,a:e.vel})},\n    update(dt,t){pulses=","rip.push({x:R(100,W-100),y:YW+R(40,340),t0:t,a:e.vel})},\n    update(dt,t){pulses=")
open('index16.html','w',encoding='utf-8').write(s)
print('ok4')
