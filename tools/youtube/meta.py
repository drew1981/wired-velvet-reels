import json,sys
import os
OUT=os.environ.get("OUT",os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","ascii","out"))
# uso: meta.py slug num TITLE minutes "scene line" "extra tags"
slug,num,title,mins,scene,extra=sys.argv[1:7]
L=json.load(open(f'{OUT}/{slug}_raw.json'))
order=['Cmaj9','C6/9','Am9','Am11','Dm9','Em7','Fmaj9','Fmaj7♯11','G13sus4']
used=[c for c in order if c in set(x['n'] for x in L['ch'])]
if len(used)<len(set(x['n'] for x in L['ch'])):   # suoni dal 16/12: tonalità e giri cambiano, accordi nell'ordine in cui compaiono
    used=list(dict.fromkeys(x['n'] for x in L['ch']))
words={'5':'Five','15':'Fifteen','20':'Twenty','10':'Ten'}[mins]
t=f"Drift Session {num} · {title.upper()} — {mins} min hypnotic ambient (chords in CC)"
d=f"""CHORDS IN THE SUBTITLES — turn on captions (CC) to see each chord as it plays and play along. Leave them off and just drift.

{title.upper()} — Drift Session {num}

{words} minutes of slow, drifting chords. {scene}
Warm pads, sparse Rhodes-like notes and a low bass underneath. Nothing rushes.

Tempo: {L['bpm']} BPM
Chords: {' · '.join(used)}

Made for the time that's yours. Headphones on and drift.

#hypnotic #organic #leftfield #wiredvelvet #downtempo #ambientmusic #drone #synth #focusmusic"""
tags="ambient music,hypnotic ambient,ambient chords,play along ambient,ambient jam track,focus music,study music,downtempo,drone,synth ambient,ascii art,wired velvet,"+extra
json.dump({'title':t,'desc':d,'tags':tags},open(f'{OUT}/{slug}.meta.json','w'),ensure_ascii=False,indent=1)
print(len(t),t)
