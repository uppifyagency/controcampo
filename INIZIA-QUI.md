# Controcampo 0.5.6 · Inizia qui

Plugin locale per Codex CLI su macOS o Linux. Le due skill sono già incluse. Non serve clonare altri progetti. Il programma Codex, i modelli, gli strumenti di generazione e i relativi abbonamenti rimangono a carico di chi lo usa.

## Installazione

1. Estrai tutto lo ZIP in una cartella permanente, conservando le directory nascoste .agents e .codex-plugin. Apri il terminale nella cartella che contiene questo file e la cartella plugins.
2. Verifica di avere Codex CLI con supporto ai plugin locali e Python 3.10 o successivo. Il pacchetto è stato provato con Codex CLI 0.177.4.
3. Esegui i due comandi in sequenza.

    codex plugin marketplace add "$PWD"
    codex plugin add controcampo@controcampo-local

4. Apri una nuova sessione Codex nella cartella in cui vuoi creare il progetto. Per provare solo la direzione fotografica, incolla questa richiesta.

    $controcampo:ai-visual-prompting Prepara uno storyboard fotografico di tre scene per una torrefazione immaginaria. Restituisci i prompt pronti per Imagegen, uno per scena.

Per un sito completo puoi iniziare così.

    $controcampo:regia Crea un sito per una torrefazione immaginaria. Voglio confrontare tre caffè e salvare una scheda di degustazione. Usa la skill interna di prompting. Lavora in locale senza pubblicare.

## Strumenti per il flusso completo

Usa un ambiente Codex con accesso agli strumenti per immagini, browser e agenti separati. Le skill non incorporano un generatore immagini o modelli. Per il collaudo installa Pillow e Playwright nel tuo ambiente Python, poi Chromium. Per i filmati servono ffmpeg e ffprobe nel PATH. Per ottimizzare i PNG serve cwebp.

    python3 -m pip install Pillow playwright
    python3 -m playwright install chromium

Per istruzioni complete vedi LEGGIMI.md. Per rimuovere il plugin esegui codex plugin remove controcampo@controcampo-local. La licenza MIT della skill UppifyAgency è in plugins/controcampo/skills/ai-visual-prompting/LICENSE.
