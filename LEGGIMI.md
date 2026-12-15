# Controcampo 0.5.6

Studio creativo per Codex. Richiede Codex con plugin locali, Python 3.10 o successivo su macOS o Linux, ffmpeg e ffprobe nel PATH e capacità di consultare le fonti, produrre immagini, navigare e registrare il browser e ricorrere a valutatori indipendenti. Il plugin non include modelli, chiavi o abbonamenti. Non abilita permessi. L’assistente esegue il lavoro creativo con gli strumenti dell’host.

## Novità della 0.5.6

Il plugin espone $controcampo:regia e $controcampo:ai-visual-prompting. La seconda skill contiene la distribuzione originale UppifyAgency, i sette capitoli, tre strumenti di consultazione, licenza MIT ed esempio Ferrari. Il registro upstream.json in regia fissa revisione e impronte Git. Per produrre il sito usa Regia con il brief. Per ottenere solo prompt chiedi direttamente alla skill di prompting di produrre lo storyboard e i prompt per ogni scena.

## Design lint

Il design lint controlla quattro campioni intermedi per gesto su due profili, verifica testo e attributi della scelta con bindings e segnala immagini dominanti ripetute, possibili vuoti e superamento del budget di byte. Vedi design.md nella skill regia. I vecchi audit vanno verificati con il motore originale.

## Montaggio e immagini

Il lettore capitoli.js collega composizioni autonome con GSAP, scorrimento reversibile, pulsanti e alternativa statica. Vedi capitoli.md nella skill regia. Il comando studio.py webp genera varianti ottimizzate con ricevute riproducibili tramite cwebp.

## Funzioni precedenti

[Studio visivo](plugins/controcampo/skills/regia/studio.md). L’agente dedicato con AI Visual Prompting prepara i prompt di moodboard, storyboard, identità visiva, scatti di sezione e sequenze. Il generatore dell’host produce i file. Le fasi C e F controllano il registro, le immagini di produzione e i riferimenti. Per generare sono necessari un host che consenta la delega e uno strumento immagini. Usa una cartella nuova. Le versioni precedenti restano leggibili con il motore originale.

[Dal brief al sito e design lint](plugins/controcampo/skills/regia/design.md). Inizia da un URL, un nome o una cartella. Per il lint occorrono Playwright Python con Chromium e Pillow. Il sigillo G richiede G/design con rapporto, immagini e revisione. La giuria creativa è separata dai controlli tecnici. Il modulo B richiede quattro piste editoriali per ciascuna idea. Usa un registro nuovo.

Il [copywriting](plugins/controcampo/skills/regia/copywriting.md) entra nella scelta del concept. Ogni idea in B include il proprio testo e il motivo della scelta. Il comando form copy recupera il testo selezionato. In G il controllo copy-check confronta le parole rilevate su desktop, mobile e con movimento ridotto. Usa un registro nuovo per questa versione. Per i progetti precedenti mantieni il motore originale.

[Sequenze con UppifyAgency e GSAP](plugins/controcampo/skills/regia/sequenze.md). Nuova fase E con movimento.json. I vecchi registri restano con il motore originale. Servono un generatore immagini dell’host e GSAP per i montaggi. Il pacchetto contiene la skill di prompting per uso interno. Non includere la skill nelle build dei clienti.

Versione sperimentale. Usa una nuova cartella per ogni prova. I registri 0.2 e 0.3 rimangono con il motore originale. Leggi il [metodo](plugins/controcampo/skills/regia/metodo.md) prima di iniziare. I comandi form A e B preparano il confronto creativo. tavola.py genera un confronto offline. freeze registra la prima impressione prima della navigazione. report conserva esiti e dissensi. La valutazione è interna e richiede prove indipendenti.

## Installazione

Estrai lo ZIP in una cartella permanente. Dalla radice estratta, quella che contiene .agents e plugins, esegui i due comandi in sequenza.

    codex plugin marketplace add "$PWD"
    codex plugin add controcampo@controcampo-local

Avvia una nuova sessione Codex nella cartella di lavoro scelta. Richiesta di esempio su una riga, sostituendo l’URL con quello pubblico del brand.

    $controcampo:regia Rifai https://example.org per ottenere più richieste di appuntamento.

Per disinstallare usa `codex plugin remove controcampo@controcampo-local`. Il lavoro salvato nelle cartelle del cliente rimane separato dall’installazione.

## Modificare un progetto

Fornisci il brief o il percorso della cartella già inizializzata e la modifica desiderata. Conserva gli originali in una directory distinta. Rettifiche alle fonti web richiedono un aggiornamento della copia verificata in A. Le modifiche a file locali registrati, asset e build vengono rilevate al comando status. Lo storico dei tentativi rimane in .regia. Archivia a parte i file che vuoi conservare prima di modificarli. L’autore delle prove è responsabile della loro autenticità, della composizione del confronto e dei diritti. Un hash non dimostra l’originalità né la licenza di un’immagine.

La [skill](plugins/controcampo/skills/regia/SKILL.md) contiene il metodo e il [protocollo](plugins/controcampo/skills/regia/protocollo.md) specifica i comandi e gli artefatti. La [CLI](plugins/controcampo/bin/regia.py) gira senza rete. Usa `python3 bin/regia.py --help` dalla cartella del plugin. Tieni il lavoro privato. Lo ZIP del sito include solo file autorizzati del frontend e non distribuisce il plugin.

## Limiti

La versione richiede un operatore Codex che sappia produrre gli asset e distinguere i giudizi reali. Il comando blind rende casuale l’ordine dei file e nasconde i nomi delle varianti. Non rimuove loghi, metadati o elementi riconoscibili. Isolare i contesti resta indispensabile. I controlli di formato non sostituiscono valutazioni visive, legali o di accessibilità. Nessun servizio esterno è configurato in automatico. Tempi di produzione e costi dipendono da host, materiali e numero di revisioni. Misurali nel registro dei cicli.

Il [quaderno di produzione](plugins/controcampo/skills/regia/produzione.md) guida riprese e confronto fra fermo e movimento. Lo strumento [rushes.py](plugins/controcampo/bin/rushes.py) campiona una registrazione locale e misura gli intervalli del filmato.
