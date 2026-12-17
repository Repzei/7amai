---
title: "Google lader skoler slå AI fra i søgningen efter aftale med FTC"
summary: "Google lader skoler og forældre slå AI-svar fra i Google-søgningen efter en aftale med den amerikanske FTC, som ifølge Reuters koster 1 mia. dollar. Desuden: fire amerikanske delstater sagsøger ni AI-firmaer, angribere kom ind i Redis' byggesystemer, agenter skriver nu det meste af det, OpenAIs modeller laver for firmaer, Cyera rejser 1 mia. dollar, llama.cpp lærer at lytte og tale, og robotter, der ødelægger deres eget arbejde."
date: 2026-12-17 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "coppa", from: 1, more: ["supply-chain-attack", "ai-agent"] }
today:
  - { t: "Google lader skoler og forældre slå AI fra i søgningen efter en aftale med FTC.", why: "Skoler, forældre og alle med børn på Google-konti." }
  - { t: "Fire amerikanske delstater har sagsøgt ni AI-firmaer for at tvinge uvildige sikkerhedstjek igennem.", why: "Alle, der følger, hvem der holder øje med AI-firmaerne." }
  - { t: "Angribere kørte deres egen kode i Redis' byggesystemer, så Redis har skiftet signeringsnøgle.", why: "Alle, der installerer Redis fra firmaets egne Linux-pakker." }
  - { t: "OpenAI siger, at agenter nu skriver 76 % af det, OpenAIs modeller laver for firmaer.", why: "Alle, der beslutter, hvordan deres firma skal bruge AI." }
  - { t: "Cyera har rejst 1 mia. dollar til at holde øje med, hvad AI-agenter gør med data.", why: "Alle, der følger, hvor pengene til AI-sikkerhed går hen." }
other_lang_url: /2026/12/17/
items:
  - { n: 1, anchor: "google-search-ai-off-switch", signal: big, tracks: [general], min: 1.5, source: official, number: "1 mia. dollar", number_label: "er FTC-forliget ifølge Reuters, det største efter den amerikanske børnelov", topic: law, why: "Google sagde, at skoler ikke kunne slå AI fra og beholde søgningen. Efter pres og en FTC-aftale kan de.", do: "Styrer du Google-konti for en skole eller dine børn, så hold øje med den nye søgeindstilling de kommende måneder." }
  - { n: 2, anchor: "states-sue-ai-labs", signal: worth, tracks: [general], min: 1.5, source: reported, number: "10 %", number_label: "af regnekraften vil delstaterne have brugt på sikkerhed", topic: law, why: "Kan gamle regler tvinge uvildige sikkerhedstjek igennem, behøver delstaterne ikke vente på nye AI-love." }
  - { n: 3, anchor: "redis-build-breach", signal: big, tracks: [build, general], min: 1.5, source: official, topic: security, why: "Når angribere har været inde i byggesystemet, kan ingen vide, om det gamle segl er sikkert, så Redis har lavet et nyt.", do: "Installerer du Redis fra packages.redis.io, så skift til den nye signeringsnøgle før næste opdatering.", steps: { title: "Sådan foregik angrebet", list: ["Angriberen kommer ind i en tjeneste til testresultater", "Læser de adgangsoplysninger, der ligger der", "Tilføjer workflows med stjålne GitHub-tokens", "Workflows lækker nøgler og adgangskoder"] } }
  - { n: 4, anchor: "openai-agents-share", signal: worth, tracks: [general, build], min: 1, source: official, topic: business, why: "Firmaer går fra at stille AI spørgsmål til at give den hele opgaver, og de største brugere trækker fra resten.", bars: { title: "Andel af firmaernes OpenAI-tekst fra agenter", max: 100, rows: [{ l: "For et år siden", v: 3, t: "3 %" }, { l: "Sidst i november", v: 76, t: "76 %", hl: true }] } }
  - { n: 5, anchor: "cyera-agent-security", signal: quick, tracks: [general], min: 0.5, source: reported, topic: money, why: "Investorerne satser på, at firmaer vil betale for at holde styr på deres AI-agenter." }
  - { n: 6, anchor: "llama-cpp-speech", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "En stemmeassistent behøver ikke længere sende din stemme til et firmas server.", do: "Hent llama.cpp 1.2.0 fra GitHub, og prøv en talemodel på din egen maskine." }
  - { n: 7, anchor: "robots-know-when-to-stop", signal: worth, tracks: [general], min: 1, source: official, topic: research, why: "En robot, der gør en opgave færdig og så ødelægger den igen, er værre end en, der intet gør. At stoppe skal bygges ind.", number: "26,8 %", number_label: "af forsøgene holdt SmolVLA målet, efter at have nået det i 52,6 %" }
---

### 1. Google lader skoler slå AI fra i søgningen efter aftale med FTC {#google-search-ai-off-switch}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>1 mia. dollar</b><span>er FTC-forliget ifølge Reuters, det største efter den amerikanske børnelov</span></div>

<p class="short"><span>Kort fortalt</span>Google lader skoler og forældre slå AI-svar fra i søgningen for elever. Det sker efter en aftale med den amerikanske forbrugermyndighed FTC, som ifølge Reuters koster Google 1 mia. dollar.</p>

Elever bruger Google-søgning hver dag, og søgningen sætter nu AI øverst: AI Overviews over linkene og en chatlignende AI Mode. Mange skoler ville have en udgave uden. I november sagde Google, at AI og søgning var "dybt integreret", så skolerne ikke kunne slå AI fra og beholde søgningen.

Nu har Google skiftet kurs. Skolernes administratorer kan vælge en udgave af søgningen uden AI Overviews, AI Mode og Lens, Googles søgning med kameraet. Fanerne til web, billeder, video, nyheder og bøger bliver.

Gemini bliver slået fra som standard for skoler, og forældre kan gøre det samme derhjemme via Family Link. Indstillingerne kommer "i de kommende måneder".

Ændringen følger en aftale med FTC, som mener, at Google lod børn under 13 år bruge Gemini uden forældrenes samtykke. Det strider mod COPPA, en amerikansk lov om børns privatliv (se Forklaret). Ifølge Reuters betaler Google 1 mia. dollar, det største forlig efter loven, foran TikToks 400 mio. dollar.

Men beløbet kommer fra Reuters. Googles eget indlæg nævner aftalen med FTC, ikke pengene.

<div class="why"><b>Derfor er det vigtigt</b><p>For en måned siden sagde Google, at skolerne ikke kunne slå AI fra og beholde søgningen. Efter pres fra skoler og forældre og en aftale med FTC viser det sig, at de kan. Indbygget AI er ofte et forretningsvalg, og valg kan laves om.</p></div>

<p class="todo"><b>Gør dette:</b> Styrer du Google-konti for en skole eller dine børn, så hold øje med den nye søgeindstilling de kommende måneder.</p>

Kilder: [blog.google](https://blog.google/products-and-platforms/products/education/ai-products-controls/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/16/google-will-let-schools-switch-off-ai-in-search-after-1b-ftc-settlement/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Fire amerikanske delstater sagsøger ni AI-firmaer for at få uvildige sikkerhedstjek {#states-sue-ai-labs}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>10 %</b><span>af regnekraften vil delstaterne have brugt på sikkerhed</span></div>

<p class="short"><span>Kort fortalt</span>Fire amerikanske delstater har sagsøgt OpenAI, Anthropic, Google, Meta, SpaceX og fire kinesiske AI-firmaer. De vil have en domstol til at stoppe risikable nye modeller, til nogen udefra har tjekket dem.</p>

De fleste forsøg på at tøjle AI-firmaerne har været nye love, og de tager år at vedtage. Fire delstater med New Mexico i spidsen prøver en anden vej. Onsdag anlagde de sag ved en føderal domstol i Rhode Island. De bruger regler, der allerede findes, fx om offentlig gene og en gammel regel om "unormalt farlige" aktiviteter.

Delstaterne kræver ingen penge. De vil have en pause for nye højrisikomodeller, til et uafhængigt tjek finder dem rimeligt sikre. De vil også have eksterne kontrollører betalt af firmaerne, offentlige rapporter om sikkerhedshændelser og mindst 10 % af regnekraften brugt på sikkerhed.

Tidligere forskere fra OpenAI har afgivet erklæringer under ed i sagen. De siger, at lanceringsholdene godkendte deres egne sikkerhedsvurderinger, og at sikkerhedsarbejdet ofte skulle forsvare lanceringer, der allerede var besluttet. En tidligere Anthropic-forsker siger, at firmaets sikkerhedspolitik blev ændret kort før en lancering.

Det er påstande, ikke afgørelser. Anthropic siger, at AI har brug for stærkt statsligt tilsyn, men er uenig i søgsmålet. OpenAI har ikke kommenteret.

<div class="why"><b>Derfor er det vigtigt</b><p>Sagen tester, om regler skrevet længe før AI er nok til at tvinge uvildige sikkerhedstjek igennem hos firmaerne. Giver en dommer dem ret, behøver delstaterne ikke vente på nye AI-love.</p></div>

Kilder: [techcrunch.com (søgsmålet)](https://techcrunch.com/2026/12/16/state-ags-say-they-dont-need-new-laws-to-rein-in-frontier-ai/) · <span class="tag tag-reported">Rapporteret</span> · [fortune.com](https://fortune.com/2026/12/16/russian-roulette-attorney-general-25-billion-meta-openai-google-anthropic/) · <span class="tag tag-reported">Rapporteret</span> · [techcrunch.com (erklæringerne)](https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Angribere kom ind i Redis' byggesystemer, og Linux-pakkerne har fået en ny nøgle {#redis-build-breach}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Angribere brugte stjålne GitHub-tokens til at køre deres egen kode i de systemer, der bygger Redis. Redis har ikke fundet manipulerede pakker, men har skiftet signeringsnøgle, så de, der installerer Linux-pakkerne, skal tilføje den nye.</p>

Redis er en hurtig database, som mange webapps bruger. Den bygges og udsendes af automatiske pipelines på GitHub, og de pipelines har mange nøgler. Det gør dem til et yndet mål (se Forklaret).

Søndag kom en angriber ind i en tjeneste, Redis bruger til testresultater, og læste de adgangsoplysninger, der lå der. Mandag brugte angriberen stjålne GitHub-tokens til at tilføje workflows, der lækker adgangskoder og nøgler, til Redis' repositories.

Angriberen tog også 8,4 MB backupdata fra 26 små kundedatabaser. Redis har slået GitHub Actions fra i 208 repositories.

Indtil videre har Redis ikke fundet manipulerede pakker eller Docker-images, men gennemgangen fortsætter. For en sikkerheds skyld har Redis skiftet den nøgle, der signerer Linux-pakkerne.

<div class="why"><b>Derfor er det vigtigt</b><p>En signeringsnøgle er det segl, der fortæller din computer, at en pakke virkelig kommer fra Redis. Når angribere har været inde i byggesystemet, kan ingen vide, om det gamle segl er sikkert, så Redis har lavet et nyt.</p></div>

<p class="todo"><b>Gør dette:</b> Installerer du Redis fra packages.redis.io på Debian, Ubuntu, Rocky eller AlmaLinux, så fjern den gamle nøgle og tilføj den nye før næste opdatering.</p>

Kilde: [redis.io](https://redis.io/blog/security-incident-redis-development-systems-122026/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. OpenAI: Agenter skriver nu det meste af det, modellerne laver for firmaer {#openai-agents-share}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>I OpenAIs egne tal for erhvervskunder står agentværktøjer nu for 76 % af det, modellerne skriver for firmaer. For et år siden var det 3 %.</p>

At bruge AI på arbejdet betød før at stille en chatbot et spørgsmål. En agent er noget andet: Den får en opgave og arbejder sig igennem den trin for trin, ofte i flere minutter.

OpenAI har talt de tokens (orddele), modellerne skriver for erhvervskunder. Sidst i november kom 76 % fra agentprodukter som Codex, mod 3 % et år før.

De førende firmaer trækker også fra. De øverste 10 % bruger nu 8,1 gange så mange tokens pr. bruger som et typisk firma, mod 4,9 gange i maj.

Men det er OpenAIs egne tal om egne produkter, og OpenAI sælger agenter. En andel af tokens tæller også skrevne ord, ikke udført arbejde.

<div class="why"><b>Derfor er det vigtigt</b><p>Firmaer går fra at stille AI spørgsmål til at give den hele opgaver. De største brugere bruger allerede AI langt mere end resten, og forskellen vokser i stedet for at blive mindre.</p></div>

Kilde: [openai.com](https://openai.com/index/enterprise-ai-in-2027/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 5. Cyera rejser 1 mia. dollar til at holde øje med, hvad AI-agenter gør med data {#cyera-agent-security}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">½ min</span></p>

<p class="short"><span>Kort fortalt</span>Sikkerhedsfirmaet Cyera har rejst 1 mia. dollar til at holde øje med AI-agenter på arbejde.</p>

Cyera er nu vurderet til 20 mia. dollar, op fra 12 mia. dollar i juni, skriver TechCrunch. Firmaets værktøjer afgør på stedet, om en agent må røre et bestemt stykke data. Investorerne satser på, at firmaer vil betale for at holde styr på deres agenter.

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/16/cyera-a-cybersecurity-startup-focused-on-agent-safety-raises-1b/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### llama.cpp kan nu lytte og tale på din egen computer {#llama-cpp-speech}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Den nye llama.cpp 1.2.0 kan gøre tale til tekst og tekst til tale. Chat, lytning og tale kan nu køre i ét gratis værktøj på din egen maskine.</p>

llama.cpp er en gratis motor, som mange bruger til at køre AI-modeller på deres egen computer. Indtil nu handlede den mest om tekst.

Version 1.2.0, der kom onsdag, tilføjer Cohere Transcribe 2.0, som skriver ned, hvad du siger. Den tilføjer også stemmemodeller som Phonon og Fish Audio, der læser tekst højt. MCP, den fælles måde at koble AI til værktøjer på, er nu bygget ind, men slået fra som standard.

Men talefunktionerne er helt nye i denne udgave, så de er kun lidt afprøvet endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>En stemmeassistent sender normalt din stemme til et firmas server. Med lytning, tænkning og tale i ét lokalt værktøj kan du bygge en, hvor intet forlader din maskine.</p></div>

<p class="todo"><b>Prøv det:</b> Hent llama.cpp 1.2.0 fra GitHub, og prøv en talemodel på din egen maskine.</p>

Kilde: [github.com/ggml-org](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Robotter gør tit en opgave færdig og ødelægger den igen, men en lille rettelse hjælper {#robots-know-when-to-stop}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>26,8 %</b><span>af forsøgene holdt SmolVLA målet, efter at have nået det i 52,6 %</span></div>

<p class="short"><span>Kort fortalt</span>Robotters AI når tit målet, bliver ved med at bevæge sig og mister det igen. En lille tilføjelse, der fortæller robotten, hvornår den skal stoppe, løser en del af problemet.</p>

Robottest regner som regel en opgave for løst, i det øjeblik målet er nået. Men robottens AI ved ikke, at den er færdig, så den bliver ved og kan ødelægge arbejdet.

Et hold forskere har målt, hvor tit det sker. På en standardtest nåede den åbne model SmolVLA målet i 52,6 % af forsøgene, men holdt det kun i 26,8 %.

Deres løsning er en lille ekstra del, der forudsiger, om målet holder, og stopper robotten, når det gør. Med den steg andelen af opgaver, der stadig var løst efter en kort pause, til 35,6 %. Men testene kørte på standardopgaver, og artiklen er et nyt preprint.

<div class="why"><b>Derfor er det vigtigt</b><p>En robot, der rydder bordet og så vælter tingene igen, er værre end en, der intet gør. At vide, hvornår man skal stoppe, lyder enkelt, men det skal bygges ind.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.19947) · <span class="tag tag-official">Officiel</span>
{: .sources}
