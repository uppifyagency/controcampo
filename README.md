<p align="center">
  <img src="docs/assets/copertina.svg" width="100%" alt="Controcampo — Regia creativa per siti web. Plugin per Codex, versione 0.5.6.">
</p>

<p align="center">
  <strong><a href="https://github.com/uppifyagency/controcampo/releases/download/v0.5.6/Controcampo-0.5.6-Standalone.zip">Scarica il plugin ↓</a></strong>
  &nbsp; · &nbsp; <a href="#installazione">Installazione</a>
  &nbsp; · &nbsp; <a href="#come-funziona">Come funziona</a>
  &nbsp; · &nbsp; <a href="#due-skill">Le due skill</a>
  &nbsp; · &nbsp; <a href="LEGGIMI.md">Guida tecnica ↗</a>
</p>

**Controcampo** è un plugin per Codex che trasforma un brief o un sito esistente in un’esperienza web navigabile. Coordina direzione artistica, testi, prompt fotografici, sviluppo e collaudo, dalla prima inquadratura fino al momento in cui il visitatore completa la sua scelta.

## Un giro di prova

Immagina **Molo 04**, un piccolo servizio di battelli. Il tramonto attira l’attenzione. La prova decisiva arriva quando qualcuno cambia la data della corsa e torna al riepilogo. Ha ancora il battello giusto?

![Molo 04, esempio illustrativo. La rotta diventa uno storyboard e una pagina da cui scegliere il giorno.](docs/assets/dal-brief-al-sito.svg)

Dopo l’installazione, incolla questa richiesta in Codex.

```text
$controcampo:regia Crea il sito di Molo 04, un servizio immaginario
di battelli al tramonto. Voglio scegliere data e corsa, modificare
la data senza perdere la corsa e salvare un promemoria sul telefono.
Usa la skill interna di prompting. Lavora in locale con dati dimostrativi.
```

Per riprogettare un sito esistente, sostituisci l’indirizzo con quello del brand e indica cosa deve riuscire a fare il visitatore.

```text
$controcampo:regia Ripensa https://example.org per permettere a chi
visita il sito di confrontare le esperienze e preparare una richiesta.
Verifica pagine, prezzi e condizioni. Segnala eventuali incongruenze.
```

## Come funziona

![Le otto fasi di Controcampo, dalla strategia alla giuria.](docs/assets/metodo.svg)

**A–B · Trovare l’idea.** Regia ricostruisce l’offerta, le fonti e i percorsi. Sviluppa tre concept e scrive quattro titoli per ciascuno. Restano due direzioni da confrontare.

**C–D · Vedere prima di costruire.** Lo specialista prepara moodboard, storyboard e prompt per ogni scena. Il generatore immagini disponibile in Codex produce gli asset. Un valutatore indipendente confronta le due proposte e può scartarle entrambe.

**E–F · Dare un ruolo al movimento.** Il prototipo collega l’apertura a un gesto utile. Il sito include pagine interne, errori, ritorno e modifica. Chi preferisce ridurre le animazioni può seguire un percorso diretto.

**G–H · Verificare l’esito.** Il design lint controlla il percorso nel browser e conserva anche i fotogrammi intermedi. La giuria registra la prima impressione prima di navigare, poi rivaluta il sito dopo l’uso. I giudizi umani e quelli degli agenti restano distinti.

[Protocollo di progetto](plugins/controcampo/skills/regia/protocollo.md) · [Copywriting](plugins/controcampo/skills/regia/copywriting.md) · [Movimento con GSAP](plugins/controcampo/skills/regia/capitoli.md) · [Design lint](plugins/controcampo/skills/regia/design.md)

## Due skill

| Quando ti serve | Richiama |
| --- | --- |
| Progettare, costruire e verificare il sito completo | [`$controcampo:regia`](plugins/controcampo/skills/regia/SKILL.md) |
| Ottenere la direzione fotografica e i prompt per immagini o sequenze | [`$controcampo:ai-visual-prompting`](plugins/controcampo/skills/ai-visual-prompting/SKILL.md) |

Puoi usare la seconda skill da sola. Parti dall’intenzione creativa e lascia allo specialista le scelte di luce, ottica e composizione.

```text
$controcampo:ai-visual-prompting Per Molo 04 racconta in tre scene
l’ultima partenza della giornata. Prepara un prompt fotografico per
ogni scena e un prompt video abbinato. Mantieni riconoscibile lo
stesso battello. Lascia spazio al titolo HTML nella prima immagine.
```

[Guarda uno storyboard completo con nove coppie di prompt](plugins/controcampo/skills/ai-visual-prompting/examples/ferrari-luce-rally-s3-storyboard.md) · [Come si passa dai prompt alle immagini](plugins/controcampo/skills/regia/studio.md)

## Installazione

Servono **Codex CLI con supporto ai plugin locali** e **Python 3.10+** su macOS o Linux. Scegli una cartella permanente per il plugin.

```bash
git clone https://github.com/uppifyagency/controcampo.git
cd controcampo
codex plugin marketplace add "$PWD"
codex plugin add controcampo@controcampo-local
```

Apri una nuova sessione Codex nella cartella del tuo progetto e prova uno dei brief qui sopra.

**Preferisci lo ZIP?** [Scarica la versione 0.5.6](https://github.com/uppifyagency/controcampo/releases/download/v0.5.6/Controcampo-0.5.6-Standalone.zip), estraila conservando le cartelle nascoste e segui [Inizia qui](INIZIA-QUI.md).

<details>
<summary><strong>Requisiti per immagini, browser e video</strong></summary>

Per il flusso creativo completo servono strumenti per consultare le fonti, delegare a specialisti separati e generare immagini. La skill di prompting produce testi. Imagegen o il generatore disponibile nell’ambiente produce le immagini. Modelli, credenziali e abbonamenti rimangono esterni al plugin.

Per il collaudo, nel tuo ambiente Python esegui

```bash
python3 -m pip install Pillow playwright
python3 -m playwright install chromium
```

Per i filmati servono `ffmpeg` e `ffprobe` nel PATH. Per creare varianti WebP riproducibili serve `cwebp`.

</details>

<details>
<summary><strong>Verifica locale e disinstallazione</strong></summary>

Dalla radice del repository puoi controllare la versione del motore e le istruzioni della CLI.

```bash
python3 plugins/controcampo/bin/regia.py --version
python3 plugins/controcampo/bin/regia.py --help
```

Per rimuovere il plugin da Codex

```bash
codex plugin remove controcampo@controcampo-local
```

</details>

## Cosa ricevi

- **Il sito** con frontend statico, risorse e percorsi navigabili. Per servizi esterni e transazioni servono integrazioni dedicate. Le simulazioni vanno dichiarate.
- **Lo studio privato** con sorgenti, prompt, scelte di regia, versioni scartate, acquisizioni e limiti osservati. Rimane separato dal pacchetto da consegnare.
- **Le verifiche** sulla build effettiva. Un controllo automatico può rilevare un comando coperto, mentre la qualità della composizione richiede una valutazione visiva.

La versione **0.5.6 è sperimentale**. La pubblicazione del sito richiede un’autorizzazione separata.

---

La skill [AI Visual Prompting di UppifyAgency](https://github.com/uppifyagency/visual-prompt-engineering/tree/62da66e6632fa2f9417f4ad47ea9a4144512c196) è inclusa con la propria [licenza MIT](plugins/controcampo/skills/ai-visual-prompting/LICENSE). Questa licenza riguarda la skill incorporata. Il resto di Controcampo è distribuito con [licenza MIT](LICENSE).
