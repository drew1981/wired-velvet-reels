#!/usr/bin/env python3
"""Rotazione di suoni, tonalità e giri per i video di wired.velvet (reel e YouTube).

  sound.py next [ETICHETTA]   -> stampa gli argomenti per gen.py/gen16.py (es. "--key 2 --pad 1 --harm 3")
                                 e avanza il contatore in sound.json, annotando l'etichetta in history
  sound.py peek               -> come next ma senza avanzare

Le combinazioni girano su cicli di lunghezza diversa (11 tonalità, 7 pad, 5 famiglie di accordi),
così due video vicini non hanno mai lo stesso suono e la stessa tonalità.
Mai scrivere la tonalità in caption, titoli o miniature: serve solo per i log.
"""
import json, pathlib, sys, datetime

F = pathlib.Path(__file__).parent / 'sound.json'
KEYS = [2, -3, 5, -2, 3, -4, 1, -1, 4, -5, 0]        # Re, La, Fa, Si♭, Mi♭, La♭, Re♭, Si, Mi, Sol, Do
PADS = [1, 4, 2, 5, 3, 6, 0]                          # Archi, Nastro, Juno, Profondo, Organo, Velo, Velluto
HARMS = [1, 3, 2, 4, 0]                               # Dorico, Prestito, Lidio, Minore, Classico
PAD_NAMES = ['Velluto', 'Archi', 'Juno', 'Organo', 'Nastro', 'Profondo', 'Velo']
HARM_NAMES = ['Classico', 'Dorico', 'Lidio', 'Prestito', 'Minore']


def load():
    return json.loads(F.read_text()) if F.exists() else {'i': 0, 'history': []}


def combo(i):
    return KEYS[i % len(KEYS)], PADS[i % len(PADS)], HARMS[i % len(HARMS)]


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'peek'
    d = load()
    k, p, h = combo(d['i'])
    print(f'--key {k} --pad {p} --harm {h}')
    if cmd == 'next':
        d['history'].append({'i': d['i'], 'date': datetime.date.today().isoformat(),
                             'tag': sys.argv[2] if len(sys.argv) > 2 else '',
                             'key': k, 'pad': PAD_NAMES[p], 'harm': HARM_NAMES[h]})
        d['history'] = d['history'][-60:]
        d['i'] += 1
        F.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
