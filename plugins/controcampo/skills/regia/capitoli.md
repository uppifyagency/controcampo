# Racconto a scorrimento · 0.5.6

Scegli il montaggio nativo quando si passa tra composizioni autonome. Per una ripresa continua con pose fotografiche usa sequenze.md. In E documenta mode native e la ragione. Distingui sempre nel rapporto le due tecniche. Non presentare una rivelazione come ripresa di camera.

1. Prima della composizione definisci l'azione diretta e un racconto facoltativo. Mantieni i testi, l'esito e la scelta disponibili anche senza GSAP. Conserva il contenuto in ordine di lettura. Per ciascuna scena specifica cosa cambia, cosa conserva e come tornare. Affida allo specialista le immagini di produzione separate dalla tavola.
2. Con studio.py webp C/studio hero F/site/hero.webp 1440 86 puoi produrre una variante di distribuzione. Servono cwebp nel PATH e la stessa versione dell'encoder al controllo. Non si esportano tavole private. La ricevuta privata consente di ripetere la codifica e confrontare i byte durante check --site. Non sovrascrivere una variante. Registra le immagini prima delle fasi che sigillano il registro.
3. Copia capitoli.js insieme alle dipendenze autorizzate GSAP e ScrollTrigger. Dentro la radice disponi un elemento data-stage con pulsanti type="button" data-stop, uno per posizione. Mostra i pulsanti solo sotto .is-story. Solo in tale modalità usa un contenitore più alto della finestra e data-stage sticky alto 100svh con top 0. Nel flusso naturale presenta contenuti statici completi. Su finestre basse e con movimento ridotto il lettore ritorna a questo flusso.
4. Chiama la funzione con posizioni crescenti fra 0 e 1. La durata totale della timeline corrisponde all'intero scorrimento. Usa selettori locali. Esegui dispose prima di cambiare pagina.

    const dispose = controcampoChapters(root, [0, .5, 1], (tl, stage) => {
      tl.from(stage.querySelector('.seconda'), {clipPath:'inset(0 100% 0 0)', duration:.5}, 0)
      tl.from(stage.querySelector('.terza'), {clipPath:'inset(100% 0 0 0)', duration:.5}, .5)
    })

5. Controlla in G le fermate, l'inversione e l'interruzione. Prova cambio della preferenza di movimento a pagina aperta, rotazione, tastiera, telefono, desktop e tablet. Confronta anche i campioni fra le fermate. Verifica che il raccordo conservi un soggetto leggibile, che il percorso diretto resti disponibile e che la scelta effettiva si ritrovi nell'esito e al ritorno. Registra filmati, pesi e differenze rispetto alla versione precedente. Non promuovere una sola schermata.
