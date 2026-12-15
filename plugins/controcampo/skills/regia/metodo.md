# Metodo 0.5.6

Usa un progetto nuovo per ogni prova. I registri precedenti si leggono con il loro motore. Mantieni separate le prove di calibrazione e quelle su clienti mai visti. I moduli JSON sono strumenti del regista. Compilali tu a partire da osservazioni reali.

## A e B · Prima di disegnare

Genera i modelli solo se non esistono ancora. Per le revisioni conserva sempre una copia privata.

    python3 "$R" form "$W" A > "$W/A/studio.json"
    python3 "$R" form "$W" B > "$W/B/studio.json"

In A compila task, success, budget inclusi tempo e asset, revisions come limite intero. Registra almeno due riferimenti pertinenti con URL distinti, premio verificato, data e osservazione. Per study descrivi una decisione visibile, lo svantaggio e la regola da provare. Per reserved il coordinatore conserva i dettagli fuori dal contesto degli autori. L'autore riceve il brief filtrato. Non mostrare il riferimento riservato in D. Verifica la versione premiata e segnala le differenze dal sito attuale. Se la ricerca è incompleta, non inventare premi.

In B descrivi tre idee. Per ognuna compila anche copy secondo [copywriting.md](copywriting.md). Per ognuna indica soggetto, azione, composizione desktop, versione mobile autonoma e dettaglio distintivo. Numerale da 1 a 3. Registra quale scarti in discard e il motivo in reason. In portfolio_review descrivi le somiglianze con le ultime sei aperture disponibili e la decisione presa. Se mancano precedenti, dichiaralo. I due concept superstiti diventano C/1 e C/2 in ordine di apparizione. Descrizioni identiche bloccano B. Descrizioni diverse non garantiscono varietà visiva.

## C, D ed E · Prima del codice definitivo

Prima lavora in monocromia. Cambia posizione del soggetto, asse di lettura, rapporto fra titolo e gesto e distribuzione dei vuoti. Confronta a pari larghezza. Prepara la tavola privata con coppie desktop e mobile e aggiungi i precedenti disponibili come ulteriori argomenti.

    python3 "$(dirname "$R")/tavola.py" "$W/C/tavola.html" "Uno=$W/C/1" "Due=$W/C/2"

Usa Solo masse, poi Solo telefono. Se restano la stessa gerarchia e lo stesso gesto cambiando solo l'immagine, torna a B. Riporta il giudizio in asset.md. Il file è privato, non usarlo come materiale anonimo. Confronta anche una pagina interna e l'esito finale. Rispetta D prima di prototipare. In E registra il gesto, l'interruzione, il ritorno e il percorso ridotto. In G verifica che errori e riepiloghi restino visibili dopo un cambio e che lo stato sia coerente.

## H · Due tempi distinti

Dopo blind --final, mostra ai tre giudici soltanto le aperture anonime per cinque secondi. Nessun filmato, punteggio o navigazione prima della registrazione. Il coordinatore controlla l'accesso, il programma non può verificare cosa abbia visto un giudice.

    python3 "$R" form "$W" impressions > "$W/H/impressioni.json"

Compila set con il nome del confronto, poi art, interaction, utility con judge distinto, kind (ai oppure human), first_impression (etichetta Pxx anche per un riferimento) e reason. Rileggi tutti i dati e registra una volta per revisione G.

    python3 "$R" freeze "$W"
    python3 "$R" form "$W" H > "$W/H/giuria.json"

Ora mostra clip e versioni navigabili a parità di accesso. Non rivelare la chiave. Conserva le tre schede originali. Registra after_use, why con il motivo degli eventuali cambi, objection, navigation e frames. Indica veto e blocker come booleani per il candidato dopo decodifica. Documenta anche i dissensi. Ogni giudice assegna a ciascuna variante comparabile quattro voti interi 1–10 con evidenza specifica per voce. I riferimenti esterni con obiettivi diversi restano qualitativi. Se disponibile, previous entra nel confronto con punteggi separati.

- Design 40% — tipografia, ritmo, composizione, ritagli e continuità fra apertura e interno.
- Usabilità 30% — tempo, errori, aiuti, ritorno, tastiera, telefono e movimento ridotto.
- Creatività 20% — riconoscibilità senza logo e utilità del gesto specifico.
- Contenuto 10% — promesse verificabili, prezzi, azioni, esito e informazioni mancanti.

Usa 1 per un fallimento documentato, 5 per una prestazione ordinaria, 10 per una soluzione eccezionale con riscontri puntuali. Una prova assente lascia la fase aperta. Evita punteggi fittizi.

    python3 "$R" seal "$W" H
    python3 "$R" report "$W"

Il rapporto privato mantiene anche le bocciature. Le terne individual seguono art, interaction, utility. La regola interna richiede almeno due preferenze finali assolute per il candidato, mediana ponderata superiore al controllo, usabilità mediana almeno pari e nessun veto o blocco. Un ribaltamento iniziale resta nel rapporto. Dati mancanti si completano, una bocciatura richiede revisione delle prove a monte. I pesi provengono da [Awwwards](https://www.awwwards.com/about-evaluation/). Opportunità di premio, parità con la giuria ufficiale e conversioni reali non sono deducibili.

## Convalida del metodo

Congela versione e hash. Usa tre brief nuovi, uno alla volta, stesso budget, controllo indipendente senza plugin e 0.2.0 come previous. Registra primo tentativo e revisioni, tempo e costi. Per proporre l'adozione servono almeno due casi promossi con mediana sopra previous e nessun blocco nei tre. Riporta le sconfitte. Distingui sempre esito AI provvisorio, giudizio di un art director e prove con persone del pubblico previsto. Nessuna autorizzazione alla pubblicazione deriva dai punteggi.
