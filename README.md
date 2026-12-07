# wired-velvet-reels

Reel di [@wired.velvet](https://www.instagram.com/wired.velvet/) generati con la web app Ambient ASCII
(1080×1920, 60 s in loop, accordi di Do maggiore). I file in `reels/` servono a Buffer per la
pubblicazione programmata su Instagram.

## Generazione

- `tools/setup.sh` prepara Chrome headless e il font.
- `tools/gen.py OUT.mp4 --dur 60 --scene N --alt` apre la web app Ambient ASCII (index.html dell'artifact,
  cartella in `APP_DIR`), sceglie la scena, registra il reel e lo scarica. L'audio va poi convertito in AAC:
  `ffmpeg -i raw.mp4 -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4`.
- `tools/rotation.json` tiene la rotazione delle 17 scene (`next` = posizione in `order`). Le scene 11–17
  (Lago, Cassetta, Aurora, Faro, Treno, Fondale, Falò) sono arrivate con la versione 1.2 della web app.

## Gorilla LAB

La cartella `gorilla-lab/` contiene i Reel di @gorillalabroma con lo stesso flusso (GitHub raw + Buffer).
Vedi `gorilla-lab/README.md` e `gorilla-lab/calendario.json`.
