---
title: "OpenAI og Anthropic: Vores AI fandt svage punkter i internettets kryptering"
summary: "Under test af modeller, der ikke er udgivet, fandt begge firmaer svagheder i matematikken bag noget af nutidens kryptering. De kalder det ingen akut trussel, men skifter selv til ny kryptering i 2027. Desuden: MiniMax' billige kæmpemodel, Googles hurtigere liveoversættelse, YouTube stopper betaling til AI-musik, Datatilsynet om AI på jobbet, en robotmodel til små computere og en vagt til AI-agenter."
date: 2026-12-06 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "public-key-cryptography", from: 1, more: ["post-quantum-cryptography", "mixture-of-experts"] }
today:
  - { t: "OpenAI og Anthropic siger, at deres AI fandt svage punkter i noget af internettets kryptering.", why: "Alle, der logger ind, betaler eller skriver sammen online." }
  - { t: "Kinesiske MiniMax har lanceret M4, en stor model til langt lavere pris end de amerikanske.", why: "Udviklere og firmaer, der betaler for AI pr. ord." }
  - { t: "Googles nye stemmemodel starter liveoversættelse på under to sekunder.", why: "Rejsende og alle, der taler på tværs af sprog." }
  - { t: "YouTube holder op med at dele abonnementspenge med musik, der er lavet helt af AI.", why: "Musikere og alle, der betaler for musik." }
  - { t: "Datatilsynet siger, at et skriftligt forbud mod AI på jobbet ikke er nok.", why: "Alle, der arbejder med andres personoplysninger." }
other_lang_url: /2026/12/06/
items:
  - { n: 1, anchor: "ai-crypto-weaknesses", signal: big, tracks: [general, build], min: 1.5, source: official, number: "2027", number_label: "året, hvor begge firmaer vil være færdige med deres eget skifte til ny kryptering", topic: security, why: "Firmaerne fandt revner i den gamle matematik uden en kvantecomputer, så skiftet til nye låse haster." }
  - { n: 2, anchor: "minimax-m4", signal: worth, tracks: [build, general], min: 1, source: official, topic: price, why: "En model tæt på toppen til en brøkdel af prisen gør mange agentopgaver billige nok til at prøve.", bars: { title: "Pris pr. million output-tokens", rows: [{ l: "MiniMax M4", v: 3, t: "3,10 $", hl: true }, { l: "GPT-6.2 Sol", v: 10, t: "10 $" }, { l: "Opus 5.5", v: 20, t: "20 $" }] } }
  - { n: 3, anchor: "gemini-live-translate", signal: worth, tracks: [general, build], min: 1, source: official, topic: voice, why: "En kortere pause får en oversat samtale til at føles som en rigtig samtale.", do: "Prøv liveoversættelse i Google Oversæt-appen med et hvilket som helst headset." }
  - { n: 4, anchor: "youtube-ai-music", signal: worth, tracks: [general], min: 1, source: official, topic: business, why: "AI-sange kan stadig spilles, men de tager ikke længere af de penge, der betaler menneskelige kunstnere." }
  - { n: 5, anchor: "datatilsynet-ai", signal: worth, tracks: [europe, general], min: 1, source: official, topic: law, why: "En regel på papir er ikke en lås, så arbejdsgivere skal nu vise, at låsen virker." }
  - { n: 6, anchor: "ash-robot-model", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "En robot, der tænker på sin egen computer, bliver ved med at virke, når nettet falder ud.", bars: { title: "Størrelsen på modellens vægte", rows: [{ l: "π0.5", v: 7, t: "7,47 GB" }, { l: "Ash", v: 3, t: "3,02 GB", hl: true }] } }
  - { n: 7, anchor: "prismguard", signal: worth, tracks: [build], min: 1, source: official, number: "36,58 % til 8,26 %", number_label: "andel af vellykkede angreb på en AI-agent, uden og med vagten", topic: research, why: "En vagt, der kender agentens opgave, kan se forskel på et normalt skridt og et kapret." }
---

### 1. OpenAI og Anthropic: Vores AI fandt svage punkter i internettets kryptering {#ai-crypto-weaknesses}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>2027</b><span>året, hvor begge firmaer vil være færdige med deres eget skifte til ny kryptering</span></div>

<p class="short"><span>Kort fortalt</span>Mens de testede AI-modeller, der ikke er udgivet, fandt OpenAI og Anthropic svagheder i matematikken bag noget af nutidens kryptering. De kalder det ingen akut trussel, men begge vil være færdige med deres eget skifte til ny kryptering i første halvdel af 2027.</p>

Onsdag opfordrede den amerikanske sikkerhedstjeneste NSA til et hurtigt skifte til ny kryptering og henviste til opdagelser hos AI-firmaer. Lørdag fortalte to af firmaerne lidt mere.

Forskere i hvert af de to firmaer fandt hver for sig svagheder i noget af den kryptering, der beskytter internettet. Fejlene ligger "i den underliggende matematik" og har altid været der. De nye post-kvante-standarder fra den amerikanske standardorganisation NIST er ikke ramt, fordi de bygger på en anden slags matematik. Begge firmaer fortalte det først til den amerikanske regering og har begrænset adgangen til fundene.

Firmaerne siger ikke, hvilke metoder der er ramt. Cloudflares topchef, Matthew Prince, skrev, at man bør gå ud fra, at alt, der bruger RSA eller elliptisk kurve-kryptografi, kan være berørt, skriver TechCrunch. Begge er former for offentlig nøgle-kryptografi (se Forklaret). 9 techfirmaer, fra Apple til Meta, bakker op om et hurtigere skifte.

Fangsten: Der er ingen metoder og ingen liste over ramte systemer, så ingen udefra kan vurdere, hvor alvorligt det er. Sociologen Zeynep Tufekci kaldte reaktionen falsk panik over "et måske af et måske af et måske i anden". Anthropic laver Claude, som skriver dette nyhedsbrev.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu var den store trussel mod nutidens kryptering en fremtidig kvantecomputer. Firmaerne siger, at deres modeller fandt revner i den gamle matematik uden en. Det er som at høre, at en almindelig lås kan dirkes op, uden at få at vide hvordan: Det sikre er at skifte låsene hurtigere.</p></div>

Kilder: [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Kinesiske MiniMax lancerer en model tæt på toppen til en brøkdel af prisen {#minimax-m4}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Det kinesiske AI-firma MiniMax har lanceret M4, en meget stor model, der koster 3,10 $ pr. million output-tokens. Claude Opus 5.5 tager 20 $ for det samme.</p>

Når et firma betaler for AI, er det meste af regningen den tekst, modellen skriver.

Torsdag lancerede MiniMax M4 via sit API og sine kodeabonnementer. Det er en mixture-of-experts-model (se Forklaret): Den har 2,74 billioner parametre, men kun en lille del arbejder på hvert ord. Det gør den billig at køre. Den koster 3,10 $ pr. million output-tokens, mod 10 $ for OpenAI's GPT-6.2 Sol og 20 $ for Claude Opus 5.5, ifølge VentureBeat. MiniMax lover at dele vægtene "inden for de næste par uger".

Fangsten: Testresultaterne er MiniMax' egne. På en lang kodetest ligger den et godt stykke efter Claude Opus 5.5, skriver VentureBeat.

<div class="why"><b>Derfor er det vigtigt</b><p>Ikke alle opgaver kræver den bedste model. Når en lidt svagere koster en brøkdel, bliver agentopgaver, der var for dyre, værd at prøve.</p></div>

Kilder: [minimax.io](https://minimax.io/blog/m4) · <span class="tag tag-official">Officiel</span> · [venturebeat.com](https://venturebeat.com/technology/minimax-m4-is-here-a-new-frontier-model-optimized-for-non-nvidia-chips-with-open-weights-to-come) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Googles nye stemmemodel starter liveoversættelse på under to sekunder {#gemini-live-translate}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Googles Gemini 4 Live Translate begynder at oversætte tale på under to sekunder i stedet for over tre. Den virker på over 70 sprog i Oversæt-appen med et hvilket som helst headset.</p>

Tirsdag udgav Google to stemmemodeller. Gemini 4 Live Translate skærer ventetiden, før en oversættelse starter, fra over tre sekunder til under to. Den findes nu i Google Oversæt-appen på Android og iOS og i Google Meet for nogle betalende abonnenter. Den anden model, Gemini 4 Live, er på vej ud i den talende assistent i Gemini-appen. Google siger, at den begynder at svare på 0,39 sekunder, over tre gange hurtigere end før. Udviklere kan prøve begge i en testudgave.

Fangsten: Hastighedstallene er Googles egne, og Google har endnu ingen pris for udviklere.

<div class="why"><b>Derfor er det vigtigt</b><p>En pause på to sekunder føles som en, der tænker sig om. En pause på tre føles som en dårlig forbindelse. Den lille forskel afgør, om folk faktisk bruger oversættelse i en butik eller en taxa.</p></div>

<p class="todo"><b>Prøv det:</b> Brug liveoversættelse i Google Oversæt-appen med et hvilket som helst headset.</p>

Kilde: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. YouTube holder op med at dele abonnementspenge med sange lavet helt af AI {#youtube-ai-music}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>YouTube tager sange, der er lavet helt af AI, ud af udbetalingerne fra abonnementer. Kunstnere får også et værktøj, der finder sange, som efterligner deres stemme.</p>

Når du betaler for musik på YouTube, bliver pengene delt mellem de sange, folk spiller. Derfor kan billige AI-sange tage en bid.

Torsdag sagde YouTube, at det er ved at indføre ændringer, så sange, der er "helt AI", ikke længere får del i abonnementsudbetalingerne. Kunstnere, der tilmelder sig, får også et værktøj, der genkender deres stemme. Det leder YouTube igennem efter AI-sange, der efterligner deres sangstemme, og kunstneren beslutter, om de skal fjernes.

Fangsten: YouTube definerer ikke "helt AI" og giver ingen startdato. AI-musik bliver ikke forbudt, og ændringen siger intet om reklamepenge, bemærker TechCrunch.

<div class="why"><b>Derfor er det vigtigt</b><p>Tænk på en fælles drikkepengekrukke. Hvis robotter fylder lokalet, bliver hver musikers andel mindre. AI-sange kan stadig spilles på YouTube, men de tager ikke længere af krukken.</p></div>

Kilder: [blog.youtube](https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-tracks-from-subscription-payouts/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. Datatilsynet: Et skriftligt forbud mod AI på jobbet er ikke nok {#datatilsynet-ai}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Europa</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Datatilsynet vil have arbejdsgivere til at forhindre, at medarbejdere indsætter personoplysninger i offentlige AI-værktøjer. Det skal ske med tekniske tiltag, ikke kun med regler.</p>

Mange arbejdspladser har en regel: Læg aldrig kunders oplysninger ind i en offentlig chatbot. Datatilsynet har fået en række anmeldelser om brud, hvor medarbejdere gjorde det alligevel, ved at uploade dokumenter eller kopiere tekst ind.

Den 1. december skrev tilsynet, at skriftlige regler ofte ikke er nok. Myndigheder og virksomheder, der behandler mange personoplysninger, bør tilføje tekniske tiltag. De bør også tjekke, at tiltagene virker, fx ved at logge medarbejdernes brug af AI og lave stikprøver. Kerteminde Kommune havde kun tilladt ét AI-værktøj og forbudt personoplysninger i det. Kommunen fik alligevel at vide, at forbud generelt ikke er nok.

Fangsten: Tilsynet giver ingen tal og ingen frist, og det er vejledning, ikke en ny lov.

<div class="why"><b>Derfor er det vigtigt</b><p>Et skilt med "ingen telefoner til eksamen" er en regel. At samle telefonerne ind ved døren er en kontrol. Datatilsynet forventer nu det sidste.</p></div>

Kilde: [datatilsynet.dk](https://www.datatilsynet.dk/presse-og-nyheder/nyhedsarkiv/2026/dec/skaerpet-fokus-paa-utilsigtet-brug-af-personoplysninger-i-ai) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Multiverse krymper en åben robotmodel, så den passer på en lille computer {#ash-robot-model}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Firmaet Multiverse Computing har udgivet Ash, en komprimeret udgave af en åben robotmodel. Den er under halvt så stor og kører på en lille computer med 8 GB.</p>

Mange robotter bruger en AI-model, der ser, forstår en instruktion og derefter bevæger sig. Den åbne π0.5-model fra Physical Intelligence er en af dem. Dens vægte fylder 7,47 GB, så den løber tør for hukommelse på et lille kort.

Multiverse har komprimeret den til Ash, hvis vægte fylder 3,02 GB. På NVIDIA's Jetson Orin Nano Super med 8 GB træffer den en beslutning på 230 millisekunder, mens originalen slet ikke kunne være der.

Fangsten: Testene er Multiverses egne. Ash er kun gratis, også til forretning, for organisationer med under 20 mio. dollar i årlig omsætning. Større firmaer må kun bruge den til ikke-kommercielt arbejde.

<div class="why"><b>Derfor er det vigtigt</b><p>En robot, der skal spørge en server i skyen, går i stå, når wi-fi'en falder ud. En model, der er lille nok til at bo på robottens egen computer, holder den kørende.</p></div>

Kilde: [huggingface.co/blog](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### En vagt, der følger AI-agentens opgave, stopper de fleste kapringer {#prismguard}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>36,58 % til 8,26 %</b><span>andel af vellykkede angreb på en AI-agent, uden og med vagten</span></div>

<p class="short"><span>Kort fortalt</span>Forskere har bygget PrismGuard, en vagt, der holder styr på, hvad en AI-agent prøver at gøre. I én test faldt andelen af vellykkede angreb fra 36,58 % til 8,26 %.</p>

AI-agenter læser mails, hjemmesider og filer. Skjulte instruktioner i den tekst kan overtage agenten, et angreb kaldet prompt injection.

PrismGuard gemmer et kort resumé af brugerens mål og af det, agenten har gjort indtil nu. Derefter svarer en lille model på en liste af sikkerhedsspørgsmål om næste handling, i én hurtig omgang. Faste regler gør svarene til tilladt eller blokeret. Firmaer kan justere den uden at træne den igen. På testen AgentDojo med en Qwen3.6-agent faldt de vellykkede angreb fra 36,58 % til 8,26 %. Agenten beholdt 89,41 % af sin nytte på almindelige opgaver.

Fangsten: Forfatterne har selv lavet testene, og på en sværere test slap 15,19 % af angrebene stadig igennem.

<div class="why"><b>Derfor er det vigtigt</b><p>En vagt i banken, der ved, hvorfor du kom, kan se, når du går mod boksen. En vagt, der kender agentens opgave, kan se forskel på et normalt skridt og et kapret.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.06137) · <span class="tag tag-official">Officiel</span>
{: .sources}
