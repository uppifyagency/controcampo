# Sequenze originali con AI Visual Prompting e GSAP

Per ogni animazione da immagini generate esegui questo percorso completo. Il regista pianifica il movimento. L’agente dedicato di [studio.md](studio.md) scrive tutti i prompt delle singole pose. Il regista li inoltra al generatore dell’host, ispeziona le immagini e le monta in GSAP. La CLI verifica i materiali e prepara il montaggio. Non chiama un modello e non richiede chiavi.

## Prima della generazione

L’esempio storico mostra la struttura. Sostituisci sempre agente e testi con quelli del lavoro corrente.

1. Prima di disegnare le alternative in C definisci lo scopo del movimento, il gesto, le posizioni iniziale e finale, la traiettoria, i tempi normalizzati, il comportamento inverso e il fermo per movimento ridotto. Pianifica le immagini necessarie, comprese quelle intermedie. Se si tratta di una semplice interazione nativa documentala come tale. Non forzare l’uso di immagini dove non servono.
2. Affida allo specialista $controcampo:ai-visual-prompting. Lo specialista applica [AI Visual Prompting](../ai-visual-prompting/SKILL.md) e tutti e sette i capitoli collegati dalla copia locale di [UppifyAgency](https://github.com/uppifyagency/visual-prompt-engineering/tree/main/ai-visual-prompting). Il file uppify.json identifica le revisioni Git. Per ciascun capitolo documenta una decisione o il motivo di esclusione di una tecnica specifica. Usa le raccomandazioni compatibili con il generatore disponibile. Non trasferire sintassi di Midjourney, controlli di seed o nomi di modelli senza supporto effettivo.
3. Scrivi piano.json con prompt_agent e il campo prompt integrale dello specialista per ogni frame, seguendo [l'esempio](esempio.json) e il brief corrente. Applica struttura e lessico dei capitoli 1–2, variazione isolata e ancore dei capitoli 3–4, materiali e istante da congelare dei capitoli 5–6, rapporto fra movimento e inquadratura del capitolo 7. A ogni posizione associale una descrizione visiva autosufficiente del cambiamento e una prova osservabile. Le descrizioni non devono limitarsi a “fotogramma successivo”. Definisci edit come istruzione comune riferita alla posa iniziale.
4. Per le alternative in C conserva piani e provini in C/1 e C/2. Dopo D riporta la sequenza scelta in E/sequenza. S è il percorso assoluto di bin/sequenza.py, Q la directory nuova della sequenza. Non modificare la prova già congelata in C.

    python3 "$S" plan "$Q" piano.json

Rileggi tutti i prompt di prompt.json in ordine. Per ciascuno controlla soggetto, azione, ambiente, materiali, composizione, luce, stile, palette e ottica, oltre alle esclusioni. Prima di chiamare il generatore verifica che il cambiamento sia leggibile rispetto alle pose adiacenti. Se serve correggere un passaggio, crea un nuovo piano numerato fuori dalla directory precedente. Mantieni i tentativi.

## Generazione e montaggio

5. Usa il generatore immagini disponibile nell’host. Una richiesta per immagine, con il testo esatto del campo prompt. Crea la posa 0, guardala e registrala solo se valida. Per ogni altra posa allega sempre la posa 0 approvata come riferimento, anche quando aggiungi una posa vicina per chiarire il gesto. La skill di prompt non genera immagini. Se il generatore manca, conserva i prompt e segnala lo stato incompleto. Nessun servizio a pagamento senza consenso.
6. Guarda ogni risultato a piena risoluzione e accanto ai vicini. Controlla riferimenti fissi, direzione, distanze, volume, riflessi, consistenza del soggetto e coerenza con check. Ripeti le pose fallite, senza sostituire le prove precedenti. Usa PNG omogenei. Registra il vero strumento e annota i limiti osservati.

    python3 "$S" accept "$Q" 0 "$PNG" "$STRUMENTO" "$OSSERVAZIONE"
    python3 "$S" check "$Q"
    python3 "$S" build "$Q" "$DEST"

Ripeti accept in ordine da 0 fino all’ultima immagine prima di check. Se inserisci una posa, riusa solo gli originali dei prompt rimasti identici con lo stesso riferimento. Registra la nuova verifica. Il registro controlla hash e dimensioni, non può certificare l’effettiva lettura della skill o il giudizio visivo.

7. In E/movimento.json scrivi {"mode":"sequence","reason":"motivazione specifica"} e colloca il registro con le immagini in E/sequenza. Per un movimento senza sequenza usa mode native e spiega la scelta. Non inserire prompt privati in F/site. Includi nel sito solo l’output di build e le dipendenze GSAP e ScrollTrigger autorizzate. Carica in ordine GSAP, ScrollTrigger, tempi.js, sequenza.js. Prepara una sezione più alta della finestra con immagine iniziale statica dentro un contenitore sticky. Inizializza così.

    const dispose = controcampo(section, img, 'frames/', tempiControcampo, i => aggiornaIndicatore(i))

La funzione restituisce la pulizia del montaggio. Con movimento ridotto rimuovi anche l’altezza aggiuntiva via CSS. Lascia i controlli in HTML. Il lettore mostra solo fotogrammi reali, senza deformazioni o interpolazioni implicite. Misura il peso, controlla il salto massimo e l’effetto avanti e indietro. Aggiungi pose dove il movimento scatta. Verifica la funzione principale, il fallback, la tastiera e il telefono. Una tavola di poche pose non è una prova di fluidità.
