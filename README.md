# wired-velvet-reels

Reel di [@wired.velvet](https://www.instagram.com/wired.velvet/) generati con la web app Ambient ASCII
(1080×1920, 60 s in loop). Da dicembre 2026 suono, tonalità e giro di accordi cambiano a ogni video (vedi sotto). I file in `reels/` servono a Buffer per la
pubblicazione programmata su Instagram.

## Generazione

- `tools/setup.sh` prepara Chrome headless e il font.
- `tools/gen.py OUT.mp4 --dur 60 --scene N --alt` apre la web app Ambient ASCII (index.html dell'artifact,
  cartella in `APP_DIR`), sceglie la scena, registra il reel e lo scarica. L'audio va poi convertito in AAC:
  `ffmpeg -i raw.mp4 -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4`.
- `tools/rotation.json` tiene la rotazione delle 17 scene (`next` = posizione in `order`). Le scene 11–17
  (Lago, Cassetta, Aurora, Faro, Treno, Fondale, Falò) sono arrivate con la versione 1.2 della web app.
- `tools/patchxmas.py` (dopo `patchsound.py`) aggiunge alla copia locale la scena 18 "Natale": un abete innevato le cui luci
  si accendono con le note. Si genera con `gen.py --scene 17`; resta fuori dalla rotazione.

## Suoni, tonalità e giri che cambiano

- `tools/patchsound.py` (da lanciare nella cartella della web app, PRIMA di `patch16.py`) modifica la copia locale di
  `index.html`: la pagina accetta `?key=K&pad=P&harm=H`. Senza parametri suona come l'originale.
  - `key`: trasposizione in semitoni da Do (-5..6); gli accordi a schermo prendono il nome giusto.
  - `pad`: 0 Velluto (originale), 1 Archi, 2 Juno, 3 Organo, 4 Nastro, 5 Profondo, 6 Velo; ogni pad ha il suo
    strumento melodico (Rhodes, Rhodes morbido o piano felt). Niente campane né suoni acuti.
  - `harm`: famiglie di accordi jazz: 0 Classico, 1 Dorico, 2 Lidio, 3 Prestito (iv, ♭VI, ♭VII), 4 Minore.
  - `air`: volume dell'aria/rumore filtrato (1 = originale). Dal 23/12/2026 i reel escono a 0.7 (-30%): è il valore di
    serie di `gen.py`, che scrive `air` nella riga finale "sound". I video YouTube 16:9 (`gen16.py`) restano a 1.
- `tools/sound.py next ETICHETTA` stampa gli argomenti da passare a `gen.py`/`gen16.py` (`--key --pad --harm`) e avanza
  la rotazione in `tools/sound.json` (cicli di 11 tonalità, 7 pad, 5 famiglie).
- Mai scrivere la tonalità in caption, titoli o miniature.

## YouTube (16:9, sessioni lunghe)

- `tools/patch16.py` parte da `index.html` della web app Ambient ASCII e scrive `index16.html`: canvas 1920×1080
  (griglia 128×45), firma in alto al centro, durate lunghe (10–30 min) e la scena Montagne adattata all'orizzontale.
  Le altre scene sono ancora pensate per il verticale.
- `tools/gen16.py OUT.mp4 --dur 1200 --scene 7 --variant 1 --palette 2 --no-chords` registra la sessione e scrive
  `OUT.json` con il giro di accordi e i tempi.
- `tools/srt.py OUT.json OUT.srt` crea i sottotitoli con l'accordo corrente (si accendono con CC su YouTube).
- Audio in AAC: `ffmpeg -i raw.mp4 -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4`.
- `youtube/` contiene il primo video (Night Ridge), diviso in parti (`cat parte_* > video.mp4`).
- `tools/youtube/`: programmazione settimanale (3 corti da 5 min mar/ven/sab + 1 lungo da 15 min dom, alle 15:00).
  `week.py plan|meta|advance`, `batch.sh` (render + x264 + sottotitoli + miniatura), `rotation.json`, `UPLOAD.md` (caricamento in Studio).
  Mai scrivere la tonalità ("C major") in titoli, descrizioni e miniature.
- `tools/youtube/shorts.py`: dal 21/12/2026 i reel di `reels/` escono anche come YouTube Shorts alle 18:00
  (`plan DAL AL`, `add FILE ID`, cronologia in `shorts.json`). Procedura in `UPLOAD.md`, punto 7.
