import json,sys
L=json.load(open(sys.argv[1])); D=L['D']
ch=sorted([c for c in L['ch'] if 0<=c['t']<D], key=lambda c:c['t'])
def ts(x):
    ms=int(round(x*1000)); h=ms//3600000; m=ms//60000%60; s=ms//1000%60; return f"{h:02}:{m:02}:{s:02},{ms%1000:03}"
out=[]
for i,c in enumerate(ch):
    a=c['t']; b=(ch[i+1]['t'] if i+1<len(ch) else D)-0.04
    out.append(f"{i+1}\n{ts(a)} --> {ts(b)}\n{c['n']}\n")
open(sys.argv[2],'w',encoding='utf-8').write('\n'.join(out))
print(len(ch),'cues', ch[0], ch[-1])
