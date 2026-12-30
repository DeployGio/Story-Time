# Story-Time (ex clipping)

Da Gio 20/12 questo repo è il **canale Story time**: qui si pubblica soltanto. Le regole per fare i video stanno in Motore-3D (vedi la skill).
I video roblox 3D "In questa città..." li renderizza `DeployGio/Motore-3D` (ex blox-serie) sul PC di Gio; questo repo li prende e li
pubblica su YouTube e TikTok (Buffer).

## Pubblicare un video
I video si fanno nella discussione "Clipping" e si pubblicano solo col sì di Gio. Il video è già pronto (mp4):
- **Carica un file dal ramo** (`carica-file.yml`): YouTube con la copertina, più TikTok via Buffer, all'ora scelta.
- **TikTok adesso** (`tiktok-adesso.yml`): manda subito un video su TikTok.
- **Annulla un'uscita programmata** (`annulla.yml`).
Quello che è uscito è scritto in `data/storico.json`.

## Secrets
- `BLOX_TOKEN`: token GitHub fine-grained solo per Motore-3D (basta Contents: Read).
- `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` (oppure `data/yt_token.enc`).
- `collega-youtube.yml` + `scripts/`: per ricollegare il canale se il token scade.

Il codice vecchio (Storia automatico, statistiche) è nella storia git.

## File che fanno partire un invio (regola 21/12, dopo i doppioni su TikTok)
`da-caricare/carica.json` (carica su YouTube + TikTok), `tiktok-adesso.json`, `annulla/richiesta.json`.
- Partono solo quando il file viene AGGIUNTO o CAMBIATO in un ramo che esiste già; un ramo nuovo non fa partire niente.
- Se il file manca non succede niente (anche cancellarlo è sicuro).
- **Il video NON si mette in questo repo** (Gio 24/12: è pubblico, lo vedrebbero tutti prima dell'uscita). mp4 e copertina vanno in un ramo
  di `DeployGio/Motore-3D` (privato), cartella `da-pubblicare/`, e in `carica.json` / `tiktok-adesso.json` si scrive
  `"file": "3d:<ramo di Motore-3D>:da-pubblicare/<nome>.mp4"` (uguale per `copertina`). Lo scarica `clipping/prendi.py`.
- Dopo ogni invio il file va CANCELLATO nel commit successivo, e non deve mai arrivare su main: su main non ci sono file di invio.
