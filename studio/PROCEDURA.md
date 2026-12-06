# ReelStoria Studio — procedura giornaliera (3 video al giorno)

Proprietario: Mouhamed Faye. Parla italiano semplice: rispondigli in italiano breve, un passo alla volta.

## Regola principale: SEMPRE la sua approvazione
Mai pubblicare senza il suo "ok" esplicito in chat. Prepara i video, mandali con SendUserFile, aspetta la risposta.
Solo dopo l'ok: carica sul sito e programma su TikTok.

## Formato di ogni video
- Verticale 1080x1920, 30 fps, durata ~67 s (1 minuto e 7). Serie a episodi, finale "continua..." + "Vuoi la parte X? Scrivilo nei commenti".
- Titolo serie in alto (es. "3:33 · PARTE 2"), sottotitoli grandi (top 720px su 540x960), parole chiave colorate.
- Immagini che cambiano spesso: 12-16 scene, tagli con flash nero, zoom lenti, grana, vignetta.
- Personaggi 2D: funzione `ch()` negli esempi (esempi/*.html). Telefono: funzione `phone()`.
- Il render: pagina HTML con `render(t)` deterministico → `rec.py` (Playwright + /usr/bin/google-chrome, viewport 540x960, scale 2) → JPEG → ffmpeg.

## Generi: mescolare, 3 storie DIVERSE al giorno
Ruotare tra: horror/mistero (serie 3:33, Il compagno nuovo), comico/assurdo, combattimenti/azione (senza sangue),
amicizia e compagni leali, curiosità e misteri della storia (fatti veri, verificati con ricerca web),
"come vede il mondo" una persona con ADHD o una malattia (rispettoso, accurato, niente consigli medici, niente stereotipi).
Continuare le serie che funzionano (guardare analytics Metricool) + 1 storia nuova.

## Voce (Speko)
- Voce scelta dall'utente: Cartesia "Giancarlo" voice 029c3c7a-b6d9-44f0-814b-200d849830ff, model sonic-3.5,
  constraints.allowedProviders.tts=["cartesia"], speed 0.9, intent.language "it".
- Post-processing per renderla pesante: `asetrate=44100*0.93,aresample=44100,atempo=0.92` (allunga ~x1.17) + `aecho=0.8:0.6:60|120:0.25|0.15`.
- Per storie comiche si può usare speed 1.0 e meno eco. Per personaggi femminili cercare voci italiane con voices_search.
- Tempi delle parole: audio_transcribe(language it, word_timestamps true) sul link della sintesi → allineare le scene.

## Suoni e musica (fatti in codice, originali, niente diritti)
- sfx_horror.py: drone, colpi, battito, scricchiolii, gocce, pioggia, statica. musica_horror.py: carillon, archi, pianoforte.
- Per altri generi scrivere musica adatta (comico: pizzicato/fagotto in maggiore; azione: percussioni + basso pulsante; emozione: pad + piano lento).
- Mix: voce volume 1.7, sfx 0.8, musica 1.15 (+aecho), alimiter 0.95. Musica ben udibile ma sotto la voce.

## Pubblicazione (dopo l'ok)
1. Sito: repo GitHub fayebirame8888-creator/naby-faye-2d, pubblicato con GitHub Pages: https://fayebirame8888-creator.github.io/naby-faye-2d/ (si aggiorna da solo dal branch main in ~1 minuto). Netlify NON si usa più (crediti finiti).
   Copia il video come `nome_epN.mp4`, crea la copertina `thumbs/nome_epN.jpg` (ffmpeg -ss <secondo con immagine forte> -frames:v 1 -vf scale=360:640 -q:v 4),
   e aggiungi UNA riga IN CIMA all'array `STORIES` in index.html: {file, title, shelf: "horror" | "vere" | altri scaffali, dur, date}.
   Per un genere nuovo (es. "risate", "amicizia", "adhd") aggiungi anche uno scaffale nell'array `SHELVES` (id, title, sub). Commit + push.
   Il link pubblico diventa https://fayebirame8888-creator.github.io/naby-faye-2d/nome_epN.mp4 (aspetta ~1 minuto; in alternativa https://raw.githubusercontent.com/fayebirame8888-creator/naby-faye-2d/main/nome_epN.mp4).
2. TikTok via Metricool: createScheduledPost, blogId 8597119, timezone Europe/Rome, providers [{"network":"tiktok"}],
   media [link netlify], tiktokData con "title" (obbligatorio) e "isAigc": true, privacy PUBLIC_TO_EVERYONE.
3. Orari (dati Metricool del profilo): 10:00, 14:00, 18:00. Non mettere due video a meno di 3 ore.

## Onestà
Non promettere che la pagina diventerà virale. Non inventare fatti storici o medici: verificarli prima.

## STILE CAPCUT (approvato dall'utente: "incredibile") — usarlo per comico, curiosità, storia, azione, amicizia
Esempio completo: esempi/guerra_emu_capcut.html + musica_comica_capcut.py + parole_sottotitoli.py.
- Sottotitoli parola per parola (font Anton, maiuscolo, bordo nero, parola attiva gialla con "pop"), max 3 parole per gruppo, top 690px.
  Tempi dalle word_timestamps di audio_transcribe. Se la voce ripete una frase (succede con Cartesia), taglia il pezzo doppio con ffmpeg aselect.
- Zoom "punch-in" a ogni scena, transizioni a scorrimento con sfocatura, scossoni sui momenti forti, emoji Noto Color Emoji che saltano.
- Colori vivaci, intro di 1,5 s con titolo grande, finale con "Scrivilo nei commenti".
- Musica allegra (marcia/pizzicato) + whoosh, pop, rullo di tamburi, trombetta triste, fanfara. Musica con sidechaincompress sotto la voce.
- Voce: Cartesia Giancarlo speed 1.0 senza abbassare il tono.
Per horror/mistero restare sullo stile buio di 333_ep2.html.

## Vendite del kit (deciso il 6/12)
- NIENTE sconti: l'utente ha detto no per ora. Non creare codici sconto.
- NIENTE pubblicità del kit nei video (deciso dall'utente il 6/12 sera): nessun "il kit è nel profilo", nessun video promo. Solo storie belle.
- Priorità ai contenuti: storie su malattie e condizioni (es. ADHD, come vede il mondo chi ce l'ha), storie vere, horror, comiche. Informazioni mediche corrette e verificate, tono rispettoso, nessun consiglio medico.
- Per ogni video scrivi anche il testo di un COMMENTO DA FISSARE, che l'utente incolla e fissa su TikTok, per esempio:
  "Parte 2 domani 👀 Tu cosa avresti fatto?" (senza link e senza pubblicità del kit)

## VOCE PROFESSIONALE (approvata: "perfetto") — per salute, malattie, ADHD, spiegazioni serie
- Cartesia Giancarlo (029c3c7a-b6d9-44f0-814b-200d849830ff, sonic-3.5), speed 1.0, NESSUN abbassamento di tono, nessuna eco.
- Dopo la sintesi solo `atempo` per arrivare a ~67 s (es. atempo=1.03). Ritmo approvato: come esempi/adhd_professionale.html.
- Stile CapCut con colori calmi (verde acqua #1f8a8a), musica lo-fi (musica_lofi_professionale.py), suoni delle situazioni.
- Finale: invito a commentare + "parlane con un medico" quando si parla di salute.
- La voce pesante (tono abbassato + eco) si usa SOLO per horror.
