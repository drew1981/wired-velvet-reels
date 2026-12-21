#!/usr/bin/env python3
"""YouTube Shorts di Wired // Velvet: gli stessi reel verticali da 60 s di Instagram (cartella reels/) escono anche come Shorts.

  shorts.py plan DAL AL     -> stampa in JSON gli Shorts da caricare: reel in reels/ con data tra DAL e AL (AAAA-MM-GG)
                               non ancora in shorts.json, con titolo, descrizione, tag e video correlato
  shorts.py add FILE ID     -> registra in shorts.json lo Short caricato (FILE = nome del reel, ID = ID YouTube)

Il "video correlato" di ogni Short è una sessione lunga già pubblica (porta le visualizzazioni dove si fanno le ore).
"""
import datetime, json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
REELS = HERE.parent.parent / 'reels'
HIST = HERE / 'shorts.json'
ROT = HERE / 'rotation.json'

# scena -> (titolo inglese, riga descrittiva)
SCENES = {
    'Cimatica': ('Sand on a Trembling Plate', 'Sand redrawn on a trembling plate each time the harmony shifts.'),
    'Marea': ('Striped Sun, Slow Tide', 'A striped sun slips into the sea while the tide keeps time.'),
    'Germoglio': ('One Tree, Endless Loop', 'One tree growing in a slow loop, leaf by leaf.'),
    'Orbita': ('A Distant World in Orbit', 'A distant world turning slowly, rings of light around it.'),
    'Pioggia': ('Rain over a Sleepless City', 'Rain over a city that will not sleep, windows lighting up one by one.'),
    'Cielo': ('A Nebula Breathing', 'A nebula breathing in the dark, one note at a time.'),
    'Segnale': ('Signal in the Static', 'A faint signal drifting through the static.'),
    'Montagne': ('Ridges in the Fog', 'Ridges dissolving into fog, a few lights still awake on the slopes.'),
    'Viaggio': ('Violet Road to a Low Sun', 'A violet road unrolling toward a sun that never fully rises.'),
    'Fluido': ('Slow Liquid Light', 'Liquid light folding over itself, slowly.'),
    'Lago': ('First Light on the Lake', 'First light over a still lake, a lone cabin mirrored in cold water.'),
    'Cassetta': ('Cassette in the Dark', 'A cassette spinning in the dark, the meters breathing left and right.'),
    'Aurora': ('Aurora over a Dark Ridge', 'Curtains of light swaying over a dark ridge, stars in still water below.'),
    'Faro': ('Lighthouse at Night', 'A lighthouse keeping watch over a black sea, the beam sweeping the water.'),
    'Treno': ('Night Train Home', 'A night train carrying everyone home through the city, lit windows passing by.'),
    'Fondale': ('Jellyfish in Deep Water', 'Jellyfish pulsing through deep blue water, trailing pale light.'),
    'Falo': ('Campfire under the Stars', 'A small fire under the stars, sparks rising into the dark.'),
}

TAGS = ('ambient music,ambient loop,jazz chords,play along,ambient jam track,chords on screen,ascii art,'
        'downtempo,leftfield,wired velvet,shorts')


def related(date):
    """Sessione lunga (15-20 min) più recente già pubblica a quella data; altrimenti la più recente."""
    hist = json.loads(ROT.read_text())['history']
    pub = [h for h in hist if h['id'] and h['date'] < date]
    longs = [h for h in pub if h['min'] >= 15]
    h = max(longs or pub, key=lambda x: x['date'])
    return h


def plan(dal, al):
    done = {h['file'] for h in json.loads(HIST.read_text())} if HIST.exists() else set()
    out = []
    for f in sorted(REELS.glob('wired-velvet_*.mp4')):
        m = re.match(r'wired-velvet_(\d{4}-\d{2}-\d{2})_([A-Za-z]+)-', f.name)
        if not m or f.name in done or not (dal <= m.group(1) <= al):
            continue
        date, scene = m.group(1), m.group(2)
        title, line = SCENES.get(scene, (scene, ''))
        rel = related(date)
        desc = (f"{line}\n"
                "The chords are on screen: grab any instrument and play along, or just drift.\n"
                f"Longer sessions with the chords in CC are on the channel, like {rel['title']} ({rel['min']} min).\n\n"
                "Made for the time that's yours. Headphones on and drift.\n\n"
                "#ambientmusic #ambientloops #jazzchords #downtempo #leftfield")
        out.append({'file': f.name, 'reel_date': date, 'scene': scene,
                    'title': f"{title} · ambient loop with jazz chords on screen",
                    'desc': desc, 'tags': TAGS,
                    'related_title': rel['title'], 'related_id': rel['id'],
                    'size': f.stat().st_size})
    print(json.dumps(out, ensure_ascii=False, indent=1))


def add(file, vid, when):
    hist = json.loads(HIST.read_text()) if HIST.exists() else []
    hist.append({'file': file, 'id': vid, 'scheduled': when})
    HIST.write_text(json.dumps(hist, ensure_ascii=False, indent=1) + '\n')
    print('ok', len(hist))


if __name__ == '__main__':
    if sys.argv[1] == 'plan':
        plan(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'add':
        add(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else '')
