# Caricare e programmare un video su YouTube Studio (da Chrome)

Il Chrome di Andrea è già collegato al canale Wired // Velvet (ID UCHVkkgyhmiVdSd74mjgGa7w).
Il caricamento diretto di file grandi con lo strumento file_upload non è possibile (limite 3,8 MB),
quindi il video passa da un ramo temporaneo del repo pubblico e la pagina di Studio lo scarica da sola.

## 1. Ramo temporaneo con le parti del video
```bash
BASE="$(cd .. && pwd)"   # dalla radice del repository: la cartella che lo contiene
rm -rf "$BASE/upload-wt" && mkdir -p "$BASE/upload-wt" && cd "$BASE/upload-wt"
git init -q -b upload-AAAA-MM-GG && git remote add origin https://github.com/drew1981/wired-velvet-reels
mkdir dsNN && split -b 40M -d -a 2 "$BASE/ascii/out/SLUG.mp4" dsNN/v.mp4.p   # per ogni video
git add -A && git -c user.name="drew1981" -c user.email="drew1981@users.noreply.github.com" commit -q -m "Caricamento temporaneo per YouTube (da cancellare)"
git push -q origin upload-AAAA-MM-GG && git rev-parse HEAD   # SHA da usare negli URL raw
```
Dopo aver programmato tutti i video il ramo va cancellato, ma dalla sessione GitHub rifiuta la cancellazione (HTTP 403):
non riprovare e non forzare il push. Nel riepilogo ad Andrea metti il link https://github.com/drew1981/wired-velvet-reels/branches
per cancellarlo lui con un clic (icona del cestino accanto a upload-AAAA-MM-GG).

## 2. Studio: apri il caricamento e passa il file
Apri `https://studio.youtube.com/channel/UCHVkkgyhmiVdSd74mjgGa7w/videos/upload?d=ud`, poi con javascript_tool:
```js
window.__wv={state:'fetching',got:0};
window.__wvUpload=async(base,n,name)=>{try{const parts=[];for(let i=0;i<n;i++){const r=await fetch(base+String(i).padStart(2,'0'));if(!r.ok)throw new Error('part '+i+' '+r.status);const b=await r.blob();parts.push(b);window.__wv.got+=b.size}
const file=new File(parts,name,{type:'video/mp4'});const h=await crypto.subtle.digest('SHA-256',await file.arrayBuffer());window.__wv.sha=[...new Uint8Array(h)].map(x=>x.toString(16).padStart(2,'0')).join('');window.__wv.size=file.size;
const input=document.querySelector('input[name=Filedata]');const dt=new DataTransfer();dt.items.add(file);input.files=dt.files;input.dispatchEvent(new Event('change',{bubbles:true}));window.__wv.state='sent'}catch(e){window.__wv.state='error';window.__wv.err=String(e)}};
window.__wvUpload('https://raw.githubusercontent.com/drew1981/wired-velvet-reels/SHA/dsNN/v.mp4.p', NUMERO_PARTI, 'drift-session-NN-slug.mp4'); 'started'
```
Controlla `JSON.stringify(window.__wv)` finché `state` è `sent` e confronta `sha` con `sha256sum` del file.

## 3. Dettagli
- Titolo e descrizione (dal file SLUG.meta.json) con javascript_tool, poi verifica con innerText:
```js
const set=(el,t)=>{el.focus();document.execCommand('selectAll',false,null);document.execCommand('insertText',false,t);el.dispatchEvent(new Event('input',{bubbles:true}))};
const tb=[...document.querySelectorAll('ytcp-uploads-dialog #textbox')];set(tb[0],TITOLO);set(tb[1],DESCRIZIONE);tb.map(e=>e.innerText)
```
- Miniatura: con `find` cerca il file-input nascosto della sezione Miniatura e usa file_upload con SLUG-thumbnail.jpg.
- "No, non è destinato ai bambini". Poi "Mostra impostazioni avanzate": "No" alla promozione a pagamento, "No, non è stata utilizzata l'AI", tag: "Elimina tutto" e poi scrivi i tag separati da virgola. Lingua del video Inglese e categoria Musica sono già i predefiniti del canale.

## 4. Elementi video: sottotitoli con gli accordi
"Avanti", poi Sottotitoli "Aggiungi" → "Carica file". Non premere "Continua" (aprirebbe la finestra di Windows):
cerca il file-input nascosto dei sottotitoli e usa file_upload con SLUG.en.srt. Quando compaiono gli accordi premi "Fine".

## 5. Visibilità: programma
"Avanti" fino a Visibilità. Espandi "Programmazione", apri il calendario e scegli il giorno,
apri il campo orario e scegli l'opzione "15:00", fuso "(GMT+0100) Ora locale". Premi "Programma"
e controlla la conferma "Video programmato … alle ore 15:00".

## 6. Playlist delle sessioni lunghe
Nei Dettagli, menu "Playlist": spunta "Drift Sessions · hypnotic ambient jam tracks (chords in CC)" (creata il 21/12/2026
con le Drift Session 01–10). Aiuta la riproduzione automatica da una sessione all'altra, cioè le ore di visualizzazione.

## 7. Shorts (dal 21/12/2026)
I reel verticali da 60 s di Instagram (cartella `reels/`, li genera l'attività della domenica alle 11:23) escono anche
come YouTube Shorts: è il canale di scoperta che su YouTube corrisponde ai Reels.
- `python3 tools/youtube/shorts.py plan DAL AL` stampa titolo, descrizione e tag degli Shorts da caricare
  (reel con data tra DAL e AL non ancora in `shorts.json`).
- Il file non va diviso: è già su main, URL `https://raw.githubusercontent.com/drew1981/wired-velvet-reels/SHA/reels/FILE`
  (SHA = commit di main). Stesso script del punto 2 ma con un solo `fetch` dell'URL intero; controlla lo sha256.
- Titolo e descrizione con lo script del punto 3. "No, non è destinato ai bambini", "Mostra impostazioni avanzate",
  "No" alla promozione a pagamento, "No, non è stata utilizzata l'AI", tag ("Elimina tutto" e poi i tag del plan).
  Niente miniatura né sottotitoli. "Avanti" fino a Visibilità, programmazione alle 18:00 del giorno del reel,
  fuso "(GMT+0100) Ora locale". La conferma mostra un link youtube.com/shorts/ID.
- `python3 tools/youtube/shorts.py add FILE ID AAAA-MM-GGT18:00` per registrarlo, poi commit di `shorts.json`.
- "Video correlato" (il link dallo Short a una sessione lunga) richiede la verifica una tantum del canale
  ("Funzionalità avanzate"): finché Andrea non la fa, la pagina apre "Verifica una tantum necessaria". Premi "Annulla"
  e non fare la verifica: la descrizione cita già la sessione lunga.
