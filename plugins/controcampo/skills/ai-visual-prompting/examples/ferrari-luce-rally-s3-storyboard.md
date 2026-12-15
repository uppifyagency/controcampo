# 🏁 Ferrari Luce — Rally S3 · Storyboard Fotorealistico + Companion Sora

Storyboard in **9 frame** (8 + un insert flat-lay «Il kit») che racconta la trasformazione e la messa a punto della **Ferrari Luce** (la prima elettrica Ferrari, 2026) in una **vettura da rally Rally S3**: dalla regina vetrata di Maranello all'arma da terra battuta, fango e fari nella notte.

Ogni frame ha **due prompt**:
- **📷 Foto** — still fotorealistico (Layered Blueprint a 9 livelli, skill *AI Visual Prompting*).
- **🎥 Video companion (Sora)** — lo stesso still "che respira": camera bloccata + **un solo movimento lento**.

> ⚠️ **Concept build.** La Luce è una berlina elettrica 4 porte da 2.260 kg disegnata da LoveFrom (Jony Ive · Marc Newson): nessuna "Luce Rally S3" esiste. È una finzione creativa — la tensione lusso↔rally *è* la storia. "Rally S3" è interpretato come **spec rally elettrico special-stage di vertice** (non una classe FIA reale).

---

## 📌 Reference Luce (verificate online, mag. 2026)
- Liftback 5 porte / 5 posti, **5.026 × 1.999 × 1.544 mm**, passo 2.961 mm, **2.260 kg**.
- **Silhouette:** "conchiglia di vetro" sull'abitacolo + fascia di carrozzeria sulla cintura; muso proiettato in avanti (allineamento parabrezza-muso, ala anteriore sospesa); coda corta con accenno di terzo volume + **ala a coda tronca (Kamm)**.
- **Luci:** fanali circolari Ferrari retroilluminati dietro un pannello scuro lucido.
- **Ruote stock:** enormi, 23" ant / 24" post (265/35 · 315/30).
- **Porte:** anteriori normali + posteriori controvento (coach) + portellone.
- **Powertrain:** quad-motor AWD, **1.035 cv**, 122 kWh, 800V, 0–100 in 2,5 s, ~529 km WLTP.
- **Carattere:** "l'auto più divisiva nella storia del Cavallino".

*Fonti:* [Wikipedia — Ferrari Luce](https://en.wikipedia.org/wiki/Ferrari_Luce) · [Ferrari.com](https://www.ferrari.com/it-IT/magazine/articles/ferrari-luce-unveiled) · [Quattroruote](https://www.quattroruote.it/news/nuovi-modelli/2026/05/25/ferrari_luce_presentazione_prima_elettrica.html) · [CNBC](https://www.cnbc.com/2026/05/26/ferrari-stock-shares-luce-electric-vehicle-ev-launch.html)

---

## ⚙️ Come usare questo file
1. **Piattaforma:** i flag `--ar / --style raw / --seed / --no` sono **sintassi Midjourney**. Su DALL·E / Stable Diffusion / ChatGPT-image rimuovili e descrivi a parole ("16:9, niente testo/loghi"). I prompt Sora vanno in qualsiasi modello video (Sora, Runway, Kling, Veo) — togli ciò che non serve.
2. **Coerenza auto tra frame:** la **frase-DNA identica** (Àncora 🅰️) ripetuta in ogni prompt è ciò che tiene insieme l'auto; `--seed 2026` rende riproducibile il *singolo* frame. Se la Luce "deriva", fissa il **Frame 05 come reference image** (img2img / `--cref` / sref) e rigenera gli altri attorno.
3. **Iterazione:** cambia **una sola variabile per volta** (Ch.3 della skill) per capire cosa sposta il risultato.
4. **Testo/loghi:** rendono male in AI → tenuti al minimo (numero "03" + scudetto come *forma*). Il wordmark "Ferrari" aggiungilo eventualmente in post.
5. **Regola Sora d'oro:** camera bloccata + **un solo elemento** che si muove lento. Più movimenti insieme = caos fuori-concept.

---

## 🔒 Blocchi-àncora (riusati VERBATIM)
- **🅰️ DNA Luce** → `the Ferrari Luce — 2026 electric Ferrari, a long low 5-metre liftback with a seamless glass-canopy "shell" over the cabin wrapped by a smooth body band at the beltline, forward-raked windshield-to-nose line hiding a suspended front wing, short rising Kamm-tail ducktail, circular Ferrari tail-lights glowing through a dark glossy rear panel, minimalist LoveFrom surfacing, flush handles`
- **🅱️ Build Rally S3** → `converted into a Rally S3 gravel car: raised long-travel rally suspension, widened carbon arches, knobby gravel tyres on 18-inch white rally wheels, bonnet-mounted LED light pod, roof intake scoop, front skid plate and underbody guards, mudflaps, hood pins, roll cage visible through the glass, Rosso Corsa over matte-black livery, yellow Scuderia shield, race number "03"`
- **🅲 Realismo** → `hyperrealistic photograph, shot on [CAM], 8k, razor-sharp focus on the car, lifelike reflections and materials, cinematic color grade, subtle analog imperfections — fine 35mm film grain, faint lens dust, soft bloom on highlights, mild RGB fringing at the edges`
- **🅳 Negativi** → `--no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, melted body panels, extra wheels, warped logos, gibberish text, watermark, signature, lowres, oversaturated`

> **Colore:** colore di lancio non confermato dalle fonti → parto da **argento liquido perla** (lusso, Frame 01) che vira a **Rosso Corsa rally** dal Frame 05. **Seed fisso `--seed 2026`** ovunque. Board in `--ar 16:9 --style raw`.

---

## 🎬 L'arco (9 frame)

| # | Beat | Stato auto | Mostra |
|---|------|-----------|--------|
| 01 | **L'inaugurazione** — regina da salone | Stock, argento | il "prima" |
| 02 | **Lo smontaggio** — sventrata in officina | Spogliata | teardown |
| 02B | **Il kit** — flat-lay componenti rally | Pezzi a terra | il corredo |
| 03 | **La gabbia** — saldatura roll cage | Scocca nuda | sicurezza |
| 04 | **L'assetto** — sospensioni + gomme rally | Telaio rialzato | la stance |
| 05 | **La livrea** — il reveal rally | Build completo, pulito | il "dopo" |
| 06 | **Lo shakedown** — primo test, telemetria | Build + prima polvere | messa a punto |
| 07 | **La speciale** — apice, ghiaia che esplode | In gara | money shot |
| 08 | **La notturna** — fango, fari nella notte | Battle-scarred | finale d'arco |

---

## Frame 01 — «L'inaugurazione»
**Beat:** La Luce intatta, da salone, prima di toccarla. Il "prima" assoluto.

**📷 Foto** · *35mm · softbox cenitale · stock argento perla · `--ar 16:9 --seed 2026`*
```
Hyperrealistic photograph of the Ferrari Luce — 2026 electric Ferrari, a long low 5-metre liftback with a seamless glass-canopy "shell" over the cabin wrapped by a smooth body band at the beltline, forward-raked windshield-to-nose line hiding a suspended front wing, short rising Kamm-tail ducktail, circular Ferrari tail-lights glowing through a dark glossy rear panel, minimalist LoveFrom surfacing, flush handles — pristine showroom-stock car in liquid pearl-silver, parked dead-still, hero three-quarter front view, doors closed. Infinite white cyclorama design studio in Maranello, polished concrete floor. Huge soft overhead softbox, smooth gradient studio light, crisp specular highlights tracing the glass canopy, gentle reflection pooling under the car. Editorial automotive product photography, shot on Phase One IQ4 150MP with 35mm lens, f/8, 8k, razor-sharp focus, lifelike reflections and materials, cinematic color grade, subtle analog imperfections — fine 35mm film grain, faint lens dust, soft bloom on highlights, mild RGB fringing at the edges. Clean, aspirational, almost clinical. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, melted body panels, extra wheels, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata · 1 mover: il riflesso scorre · ~6 s, contemplativo*
```
Same pristine Ferrari Luce, same liquid pearl-silver, same white cyclorama studio, same soft gradient lighting and palette as the Frame 01 still — vertical-clean editorial. Framing & lens: locked 35mm hero three-quarter front, the camera does NOT move. Motion behavior: the ONLY movement is a single soft specular highlight that glides slowly along the glass canopy and down the body band, as if the overhead softbox is gently dimming up; the car is completely still; a few faint dust motes drift in the light. Texture cues: glossy paint, crisp glass reflections, fine film grain. Background: empty white void. Sound implied by environment: silent climate-controlled studio, a faint HVAC hum. Slow, restrained, reverent pacing.
```

---

## Frame 02 — «Lo smontaggio»
**Beat:** L'auto da salone viene sventrata. Reparto Corse, di notte.

**📷 Foto** · *24mm wide · fluorescenti freddi + lampada calda · auto spogliata*
```
Hyperrealistic photograph of the Ferrari Luce — 2026 electric Ferrari, long low 5-metre liftback with its seamless glass-canopy "shell" silhouette and circular tail-lights still recognisable — being torn down for a race build: body panels removed and leaning on padded racks, exposed monocoque and floor battery pack, gutted luxury cabin, wiring looms hanging, the liquid-silver doors set aside on blue moving blankets. Two race engineers in dark Ferrari team polos lift a door panel away. Ferrari Corse Clienti workshop, grey epoxy floor, red tool chests, parts laid out neatly on a bench. Cool overhead fluorescent light mixed with one warm task lamp, harsh industrial contrast, hard shadows. Documentary automotive photography, shot on Sony A1 with 24mm lens, f/5.6, 8k, razor-sharp focus, lifelike materials, cinematic grade, subtle analog imperfections — fine film grain, faint lens dust, soft bloom, mild RGB fringing. Tense, surgical mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, melted body panels, extra wheels, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata · 1 mover: gli ingegneri sollevano il pannello · ~6 s*
```
Same stripped Ferrari Luce, same Corse Clienti workshop, same cool-fluorescent-plus-warm-lamp lighting and palette as the Frame 02 still. Framing & lens: locked 24mm wide, camera static. Motion behavior: the ONLY movement is the two engineers slowly and carefully lifting the removed door panel away from the body and carrying it out of the right edge of frame, one smooth controlled motion; a loose wiring loom sways very slightly in their wake; the car itself stays perfectly still. Texture cues: brushed metal, exposed battery cells, fine film grain. Background: deep workshop with tool chests fading into shadow. Sound implied: quiet workshop ambience, a soft metallic clank, distant compressor hum. Measured, methodical pacing.
```

---

## Frame 02B — «Il kit» (insert flat-lay tra 02 e 03)
**Beat:** Tutti i pezzi rasati dalla Luce e quelli che la faranno rinascere, disposti a terra in ordine maniacale (knolling) prima del montaggio. Il corredo della metamorfosi.

**📷 Foto** · *top-down 50mm · softbox + gel rosso/giallo · knolling su cemento scuro + sweep giallo · (alt `--ar 4:5`)*
```
Hyperrealistic top-down flat-lay (bird's-eye knolling) photograph of a complete Ferrari Luce Rally S3 build kit — every rally component laid out in obsessive grid order on a polished dark concrete floor crossed by a single diagonal sweep of Ferrari-yellow backdrop paper: a bundle of chromoly roll-cage tubes, a carbon-fibre racing bucket seat, a coiled six-point harness, four knobby gravel tyres mounted on white 18-inch rally wheels, two long-travel rally dampers, a front skid plate, a pair of mudflaps, a bonnet LED light pod, a roof intake scoop, brake discs with red calipers, hood pins, a coil of orange wiring, and the removed pearl-silver door panel from the donor car. Neatly arranged props frame the kit: a torque wrench, titanium bolts sorted in metal trays, racing gloves, a tyre pyrometer, an open service manual. A polished Scuderia Ferrari shield badge sits dead-centre. Crisp overhead studio softbox with a subtle red-and-yellow gel wash, soft gradient shadows. Top-down product/editorial photography, shot on Hasselblad with 50mm lens, f/8, creamy bokeh at the frame edges, 8k, razor-sharp on the components, lifelike metal, rubber and carbon textures, cinematic color grade, subtle analog imperfections — fine 35mm film grain, faint lens dust, soft bloom, mild RGB fringing. Small on-image label text reads "LUCE · RALLY S3 · 03". Methodical, premium, engineering-catalogue mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, cluttered overlap, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata top-down · 1 mover: mano guantata posa lo scudetto · ~3–4 s*
```
Same Ferrari Luce Rally S3 build-kit flat-lay, same obsessive knolling grid on dark concrete with the diagonal Ferrari-yellow sweep, same overhead softbox with red-and-yellow gel wash and palette as the Frame 02B still. Framing & lens: locked top-down 50mm bird's-eye, the camera does NOT move. Motion behavior: the ONLY movement is a single gloved hand that enters slowly from the lower edge, precisely places the last component — the polished Scuderia shield badge — into the empty centre slot of the layout, and withdraws; a few dust motes drift in the gel light; every other part stays perfectly still. Texture cues: brushed metal, knobby rubber, carbon weave, fine film grain. Background: graphic flat composition, no depth. Sound implied: a quiet workshop, a soft precise metallic set-down click. Slow, deliberate, satisfying knolling pacing.
```

---

## Frame 03 — «La gabbia»
**Beat:** Saldatura del roll cage: l'abitacolo lusso diventa cella di sicurezza.

**📷 Foto** · *50mm · arco di saldatura come key · chiaroscuro · scocca nuda*
```
Hyperrealistic photograph of the bare shell of the Ferrari Luce — 2026 electric Ferrari, glass-canopy "shell" silhouette and forward-raked nose unmistakable — stripped to metal, with a welder fitting a chromoly roll cage seen through the glass canopy, a single carbon racing bucket seat and six-point harness being bolted in where the luxury seats were. The welder, in a leather apron and auto-darkening helmet, strikes an arc mid-weld; a shower of orange sparks flies, frozen sharp by the intense weld light. View through the open front door. Ferrari race workshop at night. Intense blue-white weld arc as the only key light, dramatic chiaroscuro, sparks acting as practical point lights, deep shadows swallowing the background. Shot on Canon EOS R5 with 50mm lens, f/2.0, shallow depth of field, 8k, razor-sharp on the weld and cage, lifelike materials, cinematic grade, subtle analog imperfections — film grain, lens dust, soft bloom on the arc, mild RGB fringing. Industrial, sacred-forge mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, melted body panels, extra wheels, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata · 1 mover: l'arco di saldatura pulsa + scintille · ~4 s*
```
Same bare Ferrari Luce shell, same chromoly roll cage and carbon bucket seat, same night-workshop chiaroscuro and palette as the Frame 03 still. Framing & lens: locked 50mm through the open front door, shallow depth of field, camera static. Motion behavior: the ONLY movement is the weld arc — it flares to life and showers a single cascade of orange sparks once, the intense blue-white light pulsing across the roll cage and glass canopy, then settles back to a low glow; everything else dead still. Texture cues: molten metal glow, sparks bouncing off the floor, prominent film grain. Background: pitch-black workshop revealed only in the arc light. Sound implied: the crackling electric hiss of arc welding, a faint hum. Short, punchy, single-pulse timing.
```

---

## Frame 04 — «L'assetto»
**Beat:** La Luce sollevata: sospensioni rally a lunga escursione e gomme da gara. Nasce la stance.

**📷 Foto** · *24mm worm's-eye · luci da officina + sottoluce · telaio rialzato, primer*
```
Hyperrealistic low worm's-eye photograph of the Ferrari Luce — 2026 electric Ferrari, glass-canopy "shell" silhouette and Kamm-tail still clear above — raised on jack stands mid-build: tall long-travel rally suspension installed, widened carbon arches, big knobby gravel tyres on 18-inch white rally wheels replacing the original oversized show wheels, front skid plate fitted, body still in bare primer-silver with no livery yet. A mechanic in overalls torques a wheel nut with an impact gun, one wheel half-mounted. Race service bay, stacks of gravel tyres, the delicate glass canopy looming over brutal rally underpinnings — luxury meets dirt. Garage work lights plus a cold inspection lamp glowing from underneath. Shot on Nikon Z9 with 24mm wide lens, f/4, low ground-level angle exaggerating ride height and tyres, 8k, razor-sharp, lifelike rubber and metal textures, cinematic grade, subtle analog imperfections — film grain, lens dust, soft bloom, mild RGB fringing. Purposeful, mechanical mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, melted body panels, extra wheels, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata bassa · 1 mover: avvitatore + ruota · ~4 s*
```
Same primer-silver Ferrari Luce on jack stands, same raised rally suspension, gravel tyres and white rally wheels, same garage-plus-underglow lighting and palette as the Frame 04 still. Framing & lens: locked low 24mm worm's-eye, camera static, exaggerated ride height. Motion behavior: the ONLY movement is the mechanic's impact gun spinning the wheel nut — the half-mounted wheel rotates a quarter-turn and stops, the suspension settling a touch on its springs; nothing else moves. Texture cues: knobby rubber, brushed white wheel, oil-sheened metal, fine film grain. Background: blurred service bay with tyre stacks. Sound implied: the staccato rattle of a pneumatic impact wrench, garage echo. Quick, mechanical timing.
```

---

## Frame 05 — «La livrea» (il reveal — rima col Frame 01)
**Beat:** Trasformazione completa: livrea Rosso Corsa, aero, light pod. Il "dopo".

**📷 Foto** · *35mm low hero · rim light drammatico · build completo, ancora pulito*
```
Hyperrealistic photograph of the Ferrari Luce — 2026 electric Ferrari, a long low 5-metre liftback with its seamless glass-canopy "shell", forward-raked nose and circular tail-lights — now fully converted into a Rally S3 gravel car: raised long-travel rally suspension, widened carbon arches, knobby gravel tyres on 18-inch white rally wheels, bonnet-mounted LED light pod switched on, roof intake scoop, front skid plate, mudflaps, hood pins, roll cage visible through the glass, finished in Rosso Corsa over matte-black livery with a yellow Scuderia shield and race number "03" — factory-fresh, spotless, just completed, parked dead-still in a hero three-quarter front reveal. Dark detailing bay, glossy black floor reflecting red. Dramatic rim lighting and a single overhead beam carving the bodywork, light pod glowing, menacing. Editorial automotive photography, shot on Phase One IQ4 with 35mm lens, f/7.1, 8k, razor-sharp, lifelike reflections, cinematic grade, subtle analog imperfections — film grain, lens dust, soft bloom, mild RGB fringing. Heroic, predatory mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, melted body panels, extra wheels, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata (o push-in impercettibile) · 1 mover: il light pod si accende · ~5 s, in crescendo*
```
Same fully-built Ferrari Luce Rally S3, same Rosso Corsa over matte-black livery, race number "03", same dark detailing bay with rim lighting and red-reflecting floor and palette as the Frame 05 still. Framing & lens: locked 35mm low hero three-quarter, camera static (an almost imperceptible slow push-in is allowed). Motion behavior: the ONLY movement is the bonnet LED light pod powering ON — the lamps bloom up to full brightness over about two seconds — and a single bright reflection rolling slowly across the Rosso Corsa flank as the light builds; the car is otherwise dead still. Texture cues: deep glossy red, matte-black accents, knobby rubber, fine film grain. Background: black void detailing bay. Sound implied: a deep electric whine spooling up, a soft relay click. Building, dramatic reveal pacing.
```

---

## Frame 06 — «Lo shakedown»
**Beat:** Primo test su sterrato. Ingegneri, laptop, telemetria. Messa a punto.

**📷 Foto** · *85mm · luce mattutina morbida · prima polvere*
```
Hyperrealistic documentary photograph of the Ferrari Luce — 2026 electric Ferrari, glass-canopy "shell" silhouette unmistakable — now a Rally S3 gravel car in Rosso Corsa and matte-black livery with race number "03", roll cage, gravel tyres and bonnet light pod, sitting on a rural gravel test road during its first shakedown, faint dust drifting around the tyres. A race engineer crouches reading a laptop balanced on the bonnet; a second engineer checks a front tyre with a pyrometer. Misty morning hills, cones marking a corner, a service van in the background. Soft golden-morning light, gentle overcast diffusion, light haze. Shot on Sony A1 with 85mm lens, f/2.8, slight telephoto compression, mid distance, 8k, razor-sharp on car and engineers, lifelike textures, light dust film already settling on the paint, cinematic grade, subtle analog imperfections — film grain, lens dust, soft bloom, mild RGB fringing. Focused, working-team mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, melted body panels, extra wheels, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata · 1 mover: velo di polvere alla deriva · ~6 s, calmo*
```
Same Ferrari Luce Rally S3 in Rosso Corsa with race number "03", same rural gravel test road, same soft golden-morning overcast light and palette as the Frame 06 still. Framing & lens: locked 85mm with slight telephoto compression, camera static. Motion behavior: the primary movement is a thin veil of dust drifting slowly across the frame on the morning breeze; secondarily, the engineer at the laptop lifts his head once to glance down the road; the car idles dead still. Texture cues: fine settling dust on red paint, dewy gravel, film grain. Background: misty hills and a soft-focus service van. Sound implied: a low idling EV whine, distant wind across an open valley, an occasional gravel tick. Calm, observational pacing.
```

---

## Frame 07 — «La speciale» (money shot — freeze esplicito)
**Beat:** In gara. Apice: controsterzo, ghiaia che esplode, leggero volo sul dosso.

**📷 Foto** · *200mm panning · sync a tendina posteriore + ~1/40s · sole filtrato nel bosco*
```
Hyperrealistic action photograph of the Ferrari Luce — 2026 electric Ferrari, glass-canopy "shell" silhouette and Kamm-tail clear — as a Rally S3 gravel car in Rosso Corsa and matte-black livery, race number "03", bonnet light pod, knobby gravel tyres, at full attack mid-corner on a forest gravel special stage: aggressive opposite-lock slide, a huge rooster-tail of gravel and dust exploding off the rear wheels, front wheels cranked, slight crest launch. PEAK action frozen with rear-curtain sync flash — the car body razor-sharp while the spinning wheels and flying gravel streak into motion blur — combined with a panning shutter around 1/40s so the forest background smears with speed. Spruce and pine forest, spectators behind orange tape. Dappled forest sunlight backlighting the glowing dust plume. Shot on Canon EOS R3 with 200mm telephoto, panning, f/4, 8k, razor-sharp on the car, lifelike dust and grit, cinematic grade, subtle analog imperfections — heavy film grain, lens dust, soft bloom, mild RGB fringing. Explosive, high-stakes mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, extra wheels, frozen sterile background, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *pan-tracking sull'auto (sfondo che striscia) · 1 mover: il pennacchio di ghiaia in slow-mo · ~4 s*
```
Same Ferrari Luce Rally S3 in Rosso Corsa with race number "03", same forest gravel special stage, same dappled backlit sunlight and palette as the Frame 07 still. Framing & lens: 200mm telephoto pan-LOCKED onto the car so it stays centred and razor-sharp while the spruce-forest background streaks horizontally with speed (the only camera motion is the tracking pan). Motion behavior: ONE hero motion in slow-motion — the rooster-tail of gravel and dust blossoms off the rear wheels, individual stones arcing up and falling, the plume billowing and catching the backlight, while the car holds its opposite-lock slide angle. Texture cues: airborne grit, glowing dust, knobby rubber, heavy film grain. Background: streaked pine forest, blurred spectators behind orange tape. Sound implied: a barrage of gravel pelting the arches, an electric motor howl, scrubbing tyres. Slow-motion, explosive, high-stakes timing.
```

---

## Frame 08 — «La notturna» (finale d'arco — battle-scarred)
**Beat:** Fine dell'arco: fango, cicatrici di gara, fari volumetrici nella notte di bosco.

**📷 Foto** · *50mm · rear-curtain flash · fari nella nebbia · fango + pioggia su lente*
```
Hyperrealistic night photograph of the Ferrari Luce — 2026 electric Ferrari, glass-canopy "shell" silhouette still readable under the grime — a Rally S3 gravel car in Rosso Corsa and matte-black livery, race number "03", now mud-caked and battle-scarred, stone chips and dirt streaked over the red, blasting through a misty night forest stage. Bonnet LED light pod and headlights throw hard volumetric cones of light into thick fog; the rear brake-lights glow red, faint steam rising off the brakes, a distant spectator flare burning orange through the trees. Frozen with rear-curtain sync flash — car sharp while light cones and fog streak with motion — raindrops smeared across the lens. Night forest, wet mud, drifting fog. The car's own lights are the key light, deep volumetric beams, red brake glow, cold blue ambient. Shot on Sony A1 with 50mm lens, f/2.2, 8k, razor-sharp on the car, lifelike mud, water and grime, cinematic grade, heavy analog imperfections — film grain, rain-smeared lens dust, strong bloom on the headlights, mild RGB fringing, light leaks. Exhausted, triumphant, cinematic mood. --ar 16:9 --style raw --seed 2026 --no cartoon, illustration, cgi, 3d render, plastic toy look, distorted proportions, extra wheels, clean paint, warped logos, gibberish text, watermark, signature, lowres, oversaturated
```

**🎥 Video companion (Sora)** · *camera bloccata · 1 mover: i fasci dei fari spazzano la nebbia · ~6 s, atmosferico*
```
Same mud-caked, battle-scarred Ferrari Luce Rally S3 in dirt-streaked Rosso Corsa with race number "03", same misty night forest stage, same headlight-key volumetric lighting, cold-blue ambient and palette as the Frame 08 still. Framing & lens: locked 50mm, camera static. Motion behavior: the ONE hero motion is the volumetric headlight and light-pod beams sweeping slowly through the drifting fog as the car eases forward through the corner; secondarily the red brake-light glow pulses once and raindrops streak down the lens. Texture cues: caked mud, wet glossy grime, steam off the brakes, rain-smeared glass, film grain. Background: black foggy pine forest, a distant orange spectator flare bleeding through. Sound implied: a muffled EV whine, steady rain, a hiss of brakes, a faint distant crowd. Atmospheric, exhausted-triumph pacing.
```

---

## 🎞️ Sequenza Sora multi-shot — teaser «La Metamorfosi» (~36 s)

Ordine cronologico **01 → 08** (con l'insert 02B): la trasformazione in linea retta. Due modi d'uso:
**(A) montaggio per-shot** *(consigliato)* — genera ogni companion come clip separata (usando lo still gemello come frame iniziale, image-to-video), poi monta secondo questa scaletta. **(B) prompt consolidato** *(sperimentale)* — in fondo, per una singola generazione multi-shot.

### Scaletta di montaggio
| # | Shot | Durata | Movimento (1 solo) | Stacco | Audio/ambiente |
|---|------|:---:|------|------|------|
| 1 | 01 · Inaugurazione | 4 s | riflesso scorre sul vetro | fade-in → cut | ronzio studio |
| 2 | 02 · Smontaggio | 3 s | pannello sollevato via | hard cut | officina, clank |
| 3 | 02B · Il kit | 3 s | mano posa lo scudetto | hard cut | set-down metallico |
| 4 | 03 · La gabbia | 3 s | arco pulsa + scintille | flash-cut sull'arco | sfrigolio saldatura |
| 5 | 04 · L'assetto | 3 s | avvitatore, ruota +¼ giro | hard cut | rattle pneumatico |
| 6 | 05 · La livrea | 5 s | light pod si accende (push-in) | hold → cut | whine elettrico in salita |
| 7 | 06 · Shakedown | 3 s | velo di polvere alla deriva | hard cut | EV al minimo, vento |
| 8 | 07 · La speciale | 6 s | ghiaia in slow-mo (pan) | whip / lampo | ghiaia + howl motore |
| 9 | 08 · La notturna | 6 s | fari spazzano la nebbia | fade to black | pioggia, freni, folla |

**Totale ≈ 36 s** (+ end-card opz. 2 s: `LUCE · RALLY S3` su nero).

### Arco audio/musica (Sora non genera suono → indicazioni per il montaggio)
Silenzio ovattato dello studio → il **ritmo metallico** degli attrezzi (02→04) che accelera come una batteria → un **bass-drop al reveal** (05, l'accensione del light pod) → **picco** sull'azione (07, ghiaia + motore) → coda che si **svuota nella pioggia** (08). Tappeto: drone elettrico cupo che diventa pulsante a metà.

### Regole di continuità (ch07)
Stessa **livrea + `--seed 2026`** in ogni clip · **still gemello come frame iniziale** di ogni shot · **un solo movimento** per shot · palette/luci verbatim. Cambiare styling tra clip spezza la continuità.

### (B) Prompt consolidato — singola generazione multi-shot (sperimentale)
```
A 36-second hyperrealistic cinematic rally teaser titled "The Metamorphosis": a single edited sequence of nine hard-cut shots following ONE car — the Ferrari Luce, 2026 electric Ferrari, instantly recognisable by its seamless glass-canopy "shell" silhouette and forward-raked nose — being transformed from a pristine luxury liftback into a Rosso Corsa Rally S3 gravel car. Keep the SAME car identity and, from shot 6 on, the SAME Rosso Corsa over matte-black livery with race number "03" across every shot; each shot uses a locked camera and exactly ONE slow motion; consistent filmic grain and cinematic grade throughout.
Shot 1 (4s) — pearl-silver stock Luce in an infinite white studio, a single specular highlight glides across the glass canopy. Hard cut.
Shot 2 (3s) — the same car stripped in a race workshop, two engineers lift a body panel away. Hard cut.
Shot 3 (3s) — top-down flat-lay of the rally build kit knolled on dark concrete with a yellow sweep, a gloved hand sets a Scuderia badge into the centre. Hard cut.
Shot 4 (3s) — the bare shell seen through its open door, a welder's blue-white arc flares and showers sparks once over a roll cage. Hard cut.
Shot 5 (3s) — low worm's-eye, the car on jack stands, an impact gun spins a wheel nut on a knobby gravel tyre. Hard cut.
Shot 6 (5s) — dark detailing bay, the finished Rosso Corsa Rally S3 car, its bonnet LED light pod blooms on, a reflection rolls across the red flank. Hard cut.
Shot 7 (3s) — soft golden morning, the rally car on a gravel test road, a thin veil of dust drifts past. Whip cut.
Shot 8 (6s) — slow-motion, telephoto pan tracking the car mid opposite-lock slide on a forest gravel stage, a huge rooster-tail of gravel blossoms, background streaking with speed. Hard cut.
Shot 9 (6s) — night forest in fog, the same car now mud-caked and battle-scarred, its headlight beams sweep through the fog, then fade to black.
8k, lifelike materials and reflections, subtle analog imperfections — fine film grain, lens dust, soft bloom, mild RGB fringing. --ar 16:9
```
> ⚠️ La generazione multi-shot in un colpo solo è **meno affidabile** sulla coerenza dell'auto: il percorso primario resta **(A) clip per-shot + montaggio**.

---

## ✅ Checklist regia (perché funziona)
- **Arco completo:** prima (01) → build & messa a punto (02–06) → gara (07) → finale (08).
- **Rima visiva:** Frame 01 (regina argento in studio) ↔ Frame 05 (predatore rosso in studio buio) = lo stesso hero shot, trasformato.
- **9 livelli** riempiti in ogni still; **front-load** del soggetto; **analog imperfection layer** ovunque per il realismo.
- **Freeze dichiarato** nelle azioni (07 rear-curtain + panning ~1/40s; 08 rear-curtain) — niente blur "fangoso".
- **Sora = restraint:** ogni companion = 1 movimento lento, camera bloccata (07 pan-tracking dichiarato), styling/luci verbatim, suono implicito dall'ambiente.

## ▶️ Prossimi passi possibili
- ✅ ~~Frame flat-lay componenti~~ → **fatto (Frame 02B «Il kit»)**.
- ✅ ~~Sequenza Sora multi-shot~~ → **fatta (teaser «La Metamorfosi», sopra)**.
- Variante **livrea storica** (es. omaggio Martini / 037) come set alternativo a una variabile.
- Adattamento prompt a **piattaforma specifica** (DALL·E / SD / Veo / Kling) togliendo la sintassi Midjourney.
- **Render reali** dei 9 still → image-to-video di ogni companion → montaggio del teaser.
