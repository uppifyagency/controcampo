# Studio visivo · dalla direzione alle immagini

La direzione decide quale lavoro deve svolgere ciascuna immagine. Un agente specializzato applica [AI Visual Prompting di UppifyAgency](../ai-visual-prompting/SKILL.md) e scrive i prompt definitivi. Imagegen riceve quei testi integralmente e produce i file. Il regista li valuta nella pagina reale. Questa procedura vale per ogni immagine generata, anche singola, e per le tavole private, non solo per i fotogrammi.

## Prima della produzione

- In A separa marchi e materiali approvati, immagini da generare, vincoli e diritti mancanti. Non inventare documentazione fotografica del cliente. Se un prodotto esiste, chiedi o recupera il riferimento autorizzato prima di attribuirgli forma, grafica o materiali specifici. In un concept dichiara i materiali sintetici.
- In B mappa le sezioni, lo scopo del visitatore, le due direzioni superstiti, il rapporto con titolo e azione, il taglio desktop e quello mobile. Individua quello che resta riconoscibile anche in un interno. Per ogni direzione prepara una moodboard di materiali, colori, luce, caratteri e fotografie e uno storyboard leggibile con inizio, gesto, cambiamento, esito e possibilità di ritorno. Il bordo di una tavola non diventa la grafica del sito.
- Definisci cosa produrre come identità (simbolo, pittogrammi, texture, icona, confezione) e cosa appartiene a una pagina (apertura, dettaglio, fotografia di sezione, taglio verticale). Richiedi file isolati quando devono essere usati separatamente. Una tavola illustrata non è un set di file di produzione. Non promettere un logo vettoriale da un PNG. Usa SVG o CSS originali quando è più adatto.

## Consegna al prompt specialist

Chiedi esplicitamente un agente separato dedicato ai prompt per il progetto, mantenendo nello stesso contesto la direzione approvata. Se la delega non è disponibile o non è consentita, fermati al brief per le nuove immagini, dichiaralo e continua il lavoro indipendente. Non sostituire i suoi prompt con un assemblaggio del regista.

> Usa $controcampo:ai-visual-prompting sul brief allegato. Scegli la direzione fotografica e prepara i prompt finali per Imagegen, uno per file ID.txt. Includi moodboard, storyboard, asset richiesti e un prompt completo per ogni fotogramma necessario. Come nel [caso Ferrari](../ai-visual-prompting/examples/ferrari-luce-rally-s3-storyboard.md), stabilisci cosa resta identico, cosa cambia e il gesto di ogni scena. Se richiesto aggiungi i companion video in un documento separato. Mantieni privati capitoli usati, criteri e note. Non generare immagini.

Questa è una skill interna del plugin. Nel contesto dello specialista invocala per nome. Se l'host non la espone per nome, carica la stessa [skill completa](../ai-visual-prompting/SKILL.md) dalla cartella del plugin e dichiara il metodo. Il regista trasmette solo brief, destinazioni e vincoli reali. Lascia allo specialista tutte le scelte fotografiche non imposte dal cliente. Su un giro da zero evita riferimenti, prompt e giudizi di prove precedenti. Inoltra ogni prompt integralmente. Se occorre correggere, chiedi una nuova versione allo specialista. Il modello applica la skill, la CLI controlla i file e non genera prompt.

## Registro C/studio

Usa S uguale al percorso assoluto di bin/studio.py e Q uguale a W/C/studio. Tieni bozze e tentativi scartati fuori da Q. Non sovrascrivere una prova già usata.

    mkdir -p "$Q"
    python3 "$S" form > "$Q/brief.json"

Compila direction, audience, anchors, palette e sections. Per ogni voce di items usa id univoco minuscolo, kind fra moodboard, storyboard, brand, hero, section, detail, mobile, texture, section presa dalla mappa, purpose, check, agent, chapters (numeri da 1 a 7), transparent booleano e reference (null o ID precedente). Salva i file ID.txt ricevuti. Per un tipo iniziale non necessario annota in omitted il motivo, per esempio un marchio già approvato. Le immagini proprie del cliente vanno in supplied come percorso relativo a F/site con origin e sha256 del file effettivo. Non usare supplied per aggirare il passaggio allo specialista.

    python3 "$S" prepare "$Q"
    python3 "$S" request "$Q" hero
    python3 "$S" accept "$Q" hero "$PNG" imagegen "$OSSERVAZIONE"
    python3 "$S" check "$Q"

Per ogni richiesta inoltra al generatore l’oggetto JSON di request senza riscrivere il prompt. Guarda prima il riferimento e poi il risultato. Raccogli solo PNG verificati con accept. Non generare in parallelo un’immagine e il suo riferimento. Se un lavoro richiede più giri, prepara un nuovo registro che includa i file già approvati e le decisioni nuove, ricontrollando impronte e prompt mantenuti. La prima foto può essere il riferimento per moodboard e storyboard se si parte da un’identità visiva esistente. Per un progetto da zero usa normalmente la moodboard come prima esplorazione.

Una posa richiede sempre un prompt completo dello specialista. Nel piano di sequenza indica prompt_agent e, in ogni frame, prompt oltre ad action, at e check. Segui [sequenze.md](sequenze.md) per generazione, controllo e GSAP. Le tavole sono indicazioni di regia, non fotogrammi per l’animazione.

## Controllo e consegna

In D prova le proposte con testo e CTA. In F usa solo immagini di produzione verificate e mantieni le tavole, i prompt e i verbali fuori dal frontend. Le sequenze hanno un registro separato in E. Per una verifica isolata senza sequenze usa check con --site seguito dalla directory di esportazione. Per sostituzioni o tagli generati registra una nuova immagine, non riusare la ricevuta precedente. In G verifica leggibilità del marchio, ingombro a 32 px, contrasto, tagli, movimento ridotto e coerenza di prodotto fra pagine. Documenta gli scarti.

Il programma controlla impronte, dipendenze, presenza della trasparenza, dimensioni e provenienza dichiarata dei raster locali. Non invoca servizi esterni, non verifica l’identità di un agente, i diritti, la qualità estetica o immagini incorporate in CSS e SVG come dati. L’operatore controlla anche questi casi.
