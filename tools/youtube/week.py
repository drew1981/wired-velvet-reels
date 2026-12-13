#!/usr/bin/env python3
"""Settimana YouTube di Wired // Velvet: 3 corti da 5 min (mar, ven, sab) + 1 lungo da 15 min (dom), alle 15:00.

  week.py plan      -> (esce con SKIP e codice 3 se la settimana è già programmata) scrive ascii/slate.txt (cartella accanto al repository) e plan.json per la settimana che inizia dal prossimo martedì
  week.py meta      -> crea OUT/SLUG.meta.json (titolo, descrizione, tag) per ogni video del piano
  week.py advance '{"SLUG":"VIDEO_ID",...}'  -> avanza i puntatori di rotation.json e aggiunge la cronologia
"""
import datetime, json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).parent
ROT = HERE / 'rotation.json'
WORK = pathlib.Path(__file__).resolve().parents[3] / 'ascii'
PLAN = WORK / 'plan.json'


def slugify(t):
    return ''.join(c if c.isalnum() else '-' for c in t.lower()).strip('-')


def plan():
    R = json.loads(ROT.read_text())
    d = datetime.date.today() + datetime.timedelta(days=1)
    while d.weekday() != 1:          # martedì
        d += datetime.timedelta(days=1)
    days = [d, d + datetime.timedelta(days=3), d + datetime.timedelta(days=4), d + datetime.timedelta(days=5)]
    booked = {h['date'] for h in R['history']}
    if any(x.isoformat() in booked for x in days):
        print('SKIP: la settimana dal', d.isoformat(), 'è già programmata')
        sys.exit(3)
    WORK.mkdir(parents=True, exist_ok=True)
    items, num = [], R['next_session']
    for i in range(3):
        s = R['short'][(R['short_next'] + i) % len(R['short'])]
        items.append(dict(s, minutes=5, dur=300, date=days[i].isoformat()))
    l = R['long'][R['long_next'] % len(R['long'])]
    items.append(dict(l, minutes=15, dur=900, date=days[3].isoformat()))
    for it in items:
        it['num'] = num
        it['slug'] = f"ds{num:02d}-{slugify(it['title'])}"
        num += 1
    PLAN.write_text(json.dumps(items, ensure_ascii=False, indent=1))
    (WORK / 'slate.txt').write_text(''.join(
        f"{it['slug']}|{it['dur']}|{it['scene']}|{it['variant']}|{it['palette']}|{it['title']}|{it['minutes']} min · chords in CC\n"
        for it in items))
    for it in items:
        print(it['date'], it['slug'], f"scena {it['scene']} var {it['variant']} pal {it['palette']}")


def meta():
    for it in json.loads(PLAN.read_text()):
        subprocess.run(['python3', str(HERE / 'meta.py'), it['slug'], f"{it['num']:02d}", it['title'],
                        str(it['minutes']), it['line'], it['tags']], check=True)


def advance(ids):
    R = json.loads(ROT.read_text())
    items = json.loads(PLAN.read_text())
    R['short_next'] = (R['short_next'] + 3) % len(R['short'])
    R['long_next'] = (R['long_next'] + 1) % len(R['long'])
    R['next_session'] = items[-1]['num'] + 1
    for it in items:
        R['history'].append({'date': it['date'], 'session': it['num'], 'title': it['title'],
                             'min': it['minutes'], 'id': ids.get(it['slug'], '')})
    ROT.write_text(json.dumps(R, ensure_ascii=False, indent=2) + '\n')
    print('rotation aggiornata:', R['next_session'], R['short_next'], R['long_next'])


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'plan':
        plan()
    elif cmd == 'meta':
        meta()
    elif cmd == 'advance':
        advance(json.loads(sys.argv[2]))
