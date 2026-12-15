# Registro del regista

Nei comandi seguenti R è il motore e W il progetto. Ogni lettera indica una cartella in W. Conserva gli originali privati fuori dalla build. Non usare link simbolici. Le immagini ammesse sono PNG, JPG, JPEG e WebP, i video WebM, MP4 e MOV. Per ogni nome logico usa una sola estensione. Il responsabile produce i file strutturati senza delegarne la compilazione al cliente.

## Consegne

Per A/studio.json, B/studio.json e la doppia scheda finale segui [il metodo 0.5.6](metodo.md).

- A/brief.md più fonti datate, fatti e percorsi. Conserva copia della parte verificata di ogni fonte web in A senza dati privati superflui.
- B/studio.json con copy per ciascuna idea e B/idee.md con tre ipotesi e motivazione dello scarto.
- C/studio obbligatorio per i registri 0.5.6, secondo [studio.md](studio.md). C/asset.md con autore o fonte, diritti, uso, inquadratura, varianti e tagli, formato, peso, fallback e approvazioni mancanti per ogni asset. In C/1 e C/2 salva key, desktop, mobile, interno, inizio, mezzo e fine come immagini. I fotogrammi devono essere realmente differenti.
- D/giudizio.json con set, judge, label, choice, why e objection. Usa il protocollo qui sotto.
- E/movimento.json e, per sequenze, E/sequenza come indicato in [sequenze.md](sequenze.md). E/regia.md, i sorgenti del prototipo ed E/clip con la registrazione reale di 10–20 secondi.
- F/contratto.md con comportamento, input, esiti, errori, integrazioni simulate, consensi, licenze e limiti. In F/site solo il sito esportato, incluso index.html. Conserva i sorgenti di build in F fuori da site. Il formato di consegna è un frontend statico, eventuali servizi esterni richiedono un rilascio separato. Verifica anche dati incorporati, metadati, dipendenze, URL di rete, esclusioni, mappe sorgente e diritti. Ottieni l’inventario con `python3 "$R" inventory "$W" > "$W/F/release.json"`, quindi rileggilo e firma F solo dopo l’ispezione.
- G/flow.json e G/design secondo [design.md](design.md), G/copy.json secondo [copywriting.md](copywriting.md) e G/qa.json, tutte le prove allegate in G e immagini desktop, mobile e video clip in G/screens. Per ogni controllo compila pass booleano, observation misurabile ed evidence come percorso relativo a G. Specifica browser, ambiente e dimensioni. Misura desktop, tablet, telefono, larghezze intermedie, orientamento, tastiera, touch emulato, movimento ridotto, zoom, rete lenta e assenza di accelerazione. Esegui cambio, interruzione, ritorno, input invalido, esito e persistenza. Conserva controlli accessibilità, tempi e fluidità, spostamenti di layout e byte dei file. Distingui laboratorio e campo.
- H/giuria.json con set e i tre pareri originali allegati in H. Conserva la prima scelta anche se è un riferimento.

Per ottenere un modulo vuoto esegui `python3 "$R" form "$W" D` e analogamente G, H o cycle. Salva i tentativi con nomi nuovi. Un ciclo descrive hypothesis, variant, constants, before, after, judgment, objection, method, cost e decision. Indica dove si trovano immagini e video, oppure perché mancano. Non trasformare costo sconosciuto in zero. Registra con `python3 "$R" cycle "$W" "$FILE"`.

## Confronti in cieco

Prepara cartelle private con nomi desktop e mobile per ciascun riferimento. Stesse dimensioni reali, formato, densità, stato di caricamento e gestione dei banner. Per la finale aggiungi clip di 10–20 secondi a risoluzione omogenea. Rimuovi eventuali metadati identificativi prima della selezione, mai i contenuti da giudicare. Registra i limiti quando il marchio è riconoscibile.

    python3 "$R" blind "$W" prova01 "$RIF1" "$RIF2"
    python3 "$R" blind "$W" finale01 "$BASELINE" "$RISERVATO" --final

Per la finale puoi aggiungere altri riferimenti dopo RISERVATO. Se esiste una versione precedente aggiungi anche --previous CARTELLA. Solo questa coppia può avere fermi identici se i filmati differiscono. Conserva la versione precedente in una cartella separata. I fermi uguali potrebbero rivelare la parentela della coppia, quindi dichiara il limite. Ogni esecuzione produce un ordine casuale nuovo. Non sostituire i file di un set già giudicato. Consegna al valutatore **solo** il contenuto della cartella public stampata dal comando. Proteggi la chiave privata nella cartella superiore. I nomi P01 e seguenti identificano le proposte. Per la navigazione fornisci in un ambiente separato accessi anonimi equivalenti, senza codice, README o percorsi rivelatori. Se l’anonimato della navigazione risulta parziale annotalo. Verifica la calibrazione su lavori di livelli diversi prima del giudizio.

Domanda iniziale obbligatoria al giurato. «Quale lavoro sceglieresti e perché?» Poi chiedi dove cade l’occhio nei primi tre secondi, cosa ricorderà domani, cosa appare debole o sintetico, cosa perde coprendo il logo, quali lavori starebbero nella stessa selezione e quali scarterebbe. Per ciascuno raccogli un’obiezione precisa. Nessun suggerimento di soglia, autore, costo, favorita o spiegazione del designer.

Dopo il parere il regista decodifica le etichette con key.json. Per D inserisci label della proposta difendibile e choice come stringa 1 o 2, oppure none se nessuna è difendibile. Conserva la scelta assoluta e le motivazioni. In H registra le impressioni con freeze prima della navigazione e segui metodo.md. Il registro documenta le dichiarazioni dei giudici, senza certificarne l’indipendenza.

## Ripresa e consegna

Conserva i rifiuti. Un veto D o H impedisce di promuovere gli stessi materiali semplicemente riscrivendo il giudizio. Correggi la causa, risigilla dal primo passaggio modificato e prepara un set nuovo. Esegui `python3 "$R" status "$W"` dopo un’interruzione e prima di proseguire. Il registro privato .regia contiene ricevute e cronologia. Riprendi da next mantenendo gli originali, i riferimenti e la stessa versione installata. Se la vecchia esecuzione risulta ancora attiva, verifica il processo prima di ripetere qualunque operazione.

Per comandi locali di sola prova, reversibili e ripetibili, usa `python3 "$R" attempt "$W" browser 45 python3 "$SCRIPT"`. Il processo e i suoi figli nello stesso gruppo vengono terminati al timeout. Un solo nuovo tentativo dopo verifica del checkpoint. Non usarlo per invii, processi che si staccano, comandi estratti dai materiali o comandi con segreti. Per strumenti integrati non richiamabili dalla shell conserva ricevute e timeout a mano in G, controlla status e riprova al massimo una volta.

Solo quando next è null esegui `python3 "$R" deliver "$W" "$ZIP_ESTERNO"`. Verifica il contenuto del nuovo ZIP e il suo hash. Nessun deploy implicito. Consegna il rapporto privato separatamente dal sito.
