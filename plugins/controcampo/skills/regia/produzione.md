# La prova da fare prima di scrivere il sito

## Soggetto, inquadratura e riconoscibilità
Dai un nome al dettaglio che un cliente reale riconoscerebbe anche se la scritta fosse coperta. Metti il dettaglio nel primo fotogramma, poi fai una prova controfattuale. Se attribuendolo a un concorrente la scena resta altrettanto pertinente, manca ancora una decisione sul brand. Cerca nei cataloghi, in un gesto di lavoro o nel modo in cui l’utente sceglie. La spettacolarità non autorizza a inventare la sede o le caratteristiche del prodotto.

Per ogni asset generato usa [lo studio visivo](studio.md). Per le sequenze applica [AI Visual Prompting a ogni posa](sequenze.md) prima della generazione.

Definisci prima ciò che resta fisso. Soggetto e sua azione osservabile, luogo e scala, tracce d’uso nei materiali, profilo e direzione della luce, palette e resa ottica. Per ogni inquadratura aggiungi distanza della camera e piano a fuoco, direzione delle ombre, spazio occupato dalla scritta, elemento che deve rimanere leggibile, esclusioni e natura della finzione. Nella variante diagnostica cambia una decisione alla volta. Se il generatore non permette di fissare il seme, richiedi continuità con un originale autorizzato e annota che la variabilità non è controllata.

Controlla la vista verticale con un test di riconoscimento di tre secondi. Mostrala da sola. Se manca il profilo che rende leggibile l’oggetto, pianifica una seconda ripresa verticale più larga o da una quota diversa. Se hai perso la firma del brand non tentare di recuperarla con un altro titolo. Salva nel progetto privato le immagini scartate, prompt, versioni, fonti e autorizzazioni. Fai una ripresa di dettaglio che risolva una vera domanda prima di comporre l’interno.

## Dalla tavola al movimento
Concorda la stessa caratteristica visiva tra chi produce l’asset e chi sviluppa la scena. Fissa l’angolo, la scala, l’ora o la traccia di usura che resta costante quando cambia il mezzo. Confronta il fotogramma immediatamente prima, uno durante e uno dopo. Una scena intermedia di qualità inferiore riapre C o E. Se la camera viaggia, verifica occlusioni e parallasse della vera geometria. Una foto ingrandita non è una ripresa spaziale.

Prima della giuria usa il programma ausiliario del plugin e guarda personalmente le immagini.

    python3 "$(dirname "$R")/rushes.py" "$W/E/clip.mp4" "$W/E/analisi-01"

Servono ffmpeg e ffprobe. Il comando produce un foglio di dodici immagini e le più grandi lacune fra i tempi del filmato. Guarda anche i fotogrammi originali in quegli intervalli. Misura separatamente i tempi del browser. Un filmato a cadenza costante può duplicare immagini e nascondere stalli. Registra carico, dispositivo, dimensioni e modalità di acquisizione. Confronta gli esperimenti sullo stesso percorso. Se cambi anche macchina o dimensioni dichiara il limite.

## Il montaggio deve guadagnarsi il tempo
Cronometra separatamente l’utente che vuole saltare tutto e quello che vuole esplorare. Quale informazione, scelta o passaggio di stato si porta dietro il movimento? Prova l’azione al primo istante, a metà e al ritorno. Se la scena è una deviazione, rendila una possibilità volontaria separata. Il ramo veloce deve arrivare allo stesso risultato, senza attendere caricamenti grafici. Lo stato visibile, la ricevuta e il file esportato vanno confrontati sullo stesso caso dopo un cambio. Non confondere una misura fatta con una simulazione con la preferenza di sistema o con un dispositivo fisico.


## La relazione tra azione e soggetto
Prima di realizzare i due concept riducili a sagome, senza titoli o colori. Annota il primo piano, la traiettoria dello sguardo e quale relazione fra soggetto e azione consente di scegliere. Se in entrambi i casi basterebbe sostituire la figura senza cambiare la struttura o il gesto, riprogetta il più debole. Il controllo si ripete a dimensione telefono. Non imporre una variazione arbitraria quando una convenzione è necessaria al servizio.

## Prova di non sostituzione
Conferma una scelta A con la preferenza X e conserva il riepilogo. Entra dal secondo percorso, esplora B cambiando soltanto la preferenza di consultazione in Y e torna al riepilogo. Devono restare A e X fino a un’azione esplicita di modifica. Ripeti dopo ricarica e con la cronologia. Poi conferma B e Y. Confronta stato, riepilogo e contenuto esportato. La ricevuta relativa ad A non deve risultare valida per B. Conserva le prove per entrambi i formati e indica l'eventuale persistenza deliberata di preferenze globali. Per progetti senza selezione persistente verifica la reversibilità di un altro gesto rilevante al compito.
