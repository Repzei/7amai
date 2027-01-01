---
title: "SpaceX lancerer Grok 5, tæt på de bedste AI-modeller i en uafhængig test"
summary: "SpaceX har udgivet Grok 5 som beta, og en uafhængig test placerer den lige efter de bedste modeller fra Anthropic og OpenAI. Desuden: Gemini Flash bliver dobbelt så dyr, og gamle OpenAI-modeller lukker i januar, Plaud siger, at kunders optagelser er blevet tilgået, en forsker siger, at ChatGPT Desktop sender kodeændringer, nye AI-love i Washington og Illinois, River AI's åbne model med 2,66 billioner parametre, og agenter, der overser stille værktøjsfejl."
date: 2027-01-01 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "frontier-model", from: 1, more: ["base-model", "ai-agent"] }
today:
  - { t: "SpaceX har udgivet Grok 5 som beta, lige efter topmodellerne i en uafhængig test.", why: "Hold, der betaler for kode- og kontoragenter." }
  - { t: "Gemini Flash koster det dobbelte fra i dag, og gamle OpenAI-modeller lukker i januar.", why: "Udviklere, hvis apps bruger modellerne." }
  - { t: "Plaud siger, at uvedkommende har tilgået nogle kunders optagelser, udskrifter og AI-resuméer.", why: "Folk, der bruger en AI-diktafon." }
  - { t: "En forsker siger, at ChatGPT Desktop sender lokale kodeændringer, også med privatlivsknapperne slået fra.", why: "Udviklere, der bruger ChatGPT Desktop i en projektmappe." }
  - { t: "AI-love for ledsager-chatbots i Washington og store laboratorier i Illinois træder i kraft i dag.", why: "Chatbot-brugere og de største modeludviklere." }
other_lang_url: /2027/01/01/
items:
  - { n: 1, anchor: "grok-5-beta", signal: big, tracks: [build, general], min: 1.5, source: official, number: "2,98 dollar", number_label: "pr. opgave i Artificial Analysis' test, mod 6,97 dollar for Grok 4.7", topic: model, why: "Hold med mange agenter får endnu en model tæt på toppen at sammenligne pris med, når adgangen åbner." }
  - { n: 2, anchor: "api-price-and-shutdowns", signal: big, tracks: [build], min: 1.5, source: official, number: "1,50 dollar", number_label: "pr. million input-tokens på Gemini 3.8 Flash, op fra 0,75 dollar", topic: price, why: "Apps på modellerne koster mere fra i dag eller holder op med at virke om få uger, selv uden kodeændringer.", do: "Søg i jeres kode efter modelnavnene, og test afløserne før lukkedatoerne." }
  - { n: 3, anchor: "plaud-recordings-accessed", signal: worth, tracks: [general, europe], min: 1, source: official, topic: security, why: "Et brud på en AI-diktafons lager kan afsløre, hvad der blev sagt på møder og i samtaler.", do: "Se efter en mail fra Plaud, også i spam, og slå totrinsbekræftelse til." }
  - { n: 4, anchor: "chatgpt-desktop-diffs", signal: worth, tracks: [build, general], min: 1.5, source: unconfirmed, topic: security, why: "Hemmeligheder i en projektmappe kan forlade maskinen, uanset hvad privatlivsknapperne siger.", do: "Brug codex-værktøjet eller API-nøgle-tilstanden til følsomme projekter, og udelad .env-filer og nøgler i .gitignore." }
  - { n: 5, anchor: "washington-illinois-ai-laws", signal: quick, tracks: [general, build], min: 0.5, source: official, topic: law, why: "Ledsager-chatbots i Washington og de største modeludviklere i Illinois får nye regler." }
  - { n: 6, anchor: "river-1-base", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "Hold med store klynger får en ny model i topstørrelse, som de må træne videre og sælge." }
  - { n: 7, anchor: "silent-tool-failures", signal: worth, tracks: [build], min: 1.5, source: official, topic: research, why: "Tests med velkendte fakta får agenter til at se bedre ud til at fange forkerte værktøjssvar, end de er." }
---

### 1. SpaceX lancerer Grok 5, tæt på de bedste AI-modeller i en uafhængig test {#grok-5-beta}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>2,98 dollar</b><span>pr. opgave i Artificial Analysis' test, mod 6,97 dollar for Grok 4.7</span></div>

<p class="short"><span>Kort fortalt</span>SpaceX har udgivet Grok 5 som beta til kode, ingeniørarbejde og kontoropgaver. En uafhængig test placerer den lige efter de bedste modeller fra Anthropic og OpenAI, og prisen pr. opgave er langt lavere end for Grok 4.7.</p>

SpaceX lancerede Grok 5 den 31. december. Indtil videre får kun dem, der søger, adgang, og API'et er kun åbent for udvalgte erhvervskunder. Listeprisen er 2 dollar pr. million input-tokens og 6 dollar pr. million output-tokens, med halv pris i betaperioden.

Artificial Analysis, et firma der tester modeller på egen hånd, giver Grok 5 en score på 60 i sit Intelligence Index. Det er 25 point mere end Grok 4.7. Kun modeller fra Anthropic og OpenAI scorer højere, og Googles Gemini 4 Neon scorer omtrent det samme. Dermed hører Grok 5 nu til frontier-modellerne (se Forklaret).

Samme test viser, at den er langt billigere i brug end forgængeren. En enkelt opgave kostede 2,98 dollar med Grok 5 mod 6,97 dollar med Grok 4.7. Grok 5 kom også først i AA-Briefcase, en test af kontoropgaver, lige foran Claude Sonnet 5.5. SpaceX tilføjer, at Grok 5 slår alle offentlige modeller i firmaets egne ingeniørtests fra SpaceX og Tesla, som ingen udefra kan tjekke. SpaceX har offentliggjort nogle sikkerhedstal, men det fulde modelkort mangler endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>Hold, der kører mange kode- eller kontoragenter, får endnu en model tæt på toppen at sammenligne pris med. Adgangen er begrænset indtil videre, så de fleste kan planlægge en test, men endnu ikke skifte.</p></div>

Kilder: [spacexsi.com](https://spacexsi.com/news/grok-5) · <span class="tag tag-official">Officiel</span> · [docs.grok.com](https://docs.grok.com/docs/models) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/articles/grok-5) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Gemini Flash koster det dobbelte fra i dag, og gamle OpenAI-modeller lukker {#api-price-and-shutdowns}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>1,50 dollar</b><span>pr. million input-tokens på Gemini 3.8 Flash, op fra 0,75 dollar</span></div>

<p class="short"><span>Kort fortalt</span>Googles Gemini 3.8 Flash og 3.6 Flash koster det dobbelte via API'et fra 1. januar. I denne måned lukker OpenAI også GPT-4o, GPT-4.1 og flere stemmemodeller.</p>

#### <span>1 af 2</span> Gemini Flash bliver dobbelt så dyr
Google havde varslet ændringen i sin prisliste. Input til begge modeller koster nu 1,50 dollar pr. million tokens i stedet for 0,75 dollar, og output koster 7,50 dollar i stedet for 3,75 dollar. De billigere niveauer Batch og Flex bliver også dobbelt så dyre, og det samme gør to af Flash-stemmemodellerne. Fra 12. januar koster det også mere at gemme en prompt i cachen på Gemini 4-modellerne.

#### <span>2 af 2</span> Gamle modeller holder op med at svare
OpenAI lukker gpt-4o, gpt-4o-mini, gpt-4.1 og gpt-4.1-mini den 14. januar og henviser til gpt-6-luna. De gamle talemodeller tts-1 og tts-1-hd forsvinder den 6. januar, og flere realtids- og lydmodeller følger den 20. januar. Anthropic lukker Claude Opus 4.5 den 22. januar. Efter de datoer fejler kald til modellerne.

<div class="why"><b>Derfor er det vigtigt</b><p>Apps, der er bygget på modellerne, koster mere fra i dag eller holder op med at virke om få uger. Det sker, selv hvis ingen ændrer koden. Hold, der aldrig tjekker prislister og lukkesider, opdager det på regningen eller i fejlene.</p></div>

<p class="todo"><b>Gør dette:</b> Søg i jeres kode og indstillinger efter modelnavnene, og test afløserne før lukkedatoerne.</p>

Kilder: [aistudio.google.com](https://aistudio.google.com/docs/pricing) · <span class="tag tag-official">Officiel</span> · [developers.openai.com](https://developers.openai.com/api/docs/deprecations) · <span class="tag tag-official">Officiel</span> · [platform.claude.com](https://platform.claude.com/docs/en/about-claude/model-deprecations) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. Plaud: Uvedkommende har tilgået nogle kunders optagelser og AI-resuméer {#plaud-recordings-accessed}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Plaud, der laver AI-diktafoner, siger, at uvedkommende kom ind i en del af firmaets cloud-lager. Nogle kunders optagelser, udskrifter og AI-resuméer blev tilgået.</p>

Plaud opdagede aktiviteten den 15. december og opdaterede sin meddelelse den 31. december, da firmaet vidste, hvilke filer det drejede sig om. Dataene lå i Plauds lager hos Amazon Web Services. Plaud oplyser ikke, hvor mange kunder det gælder. Firmaet siger, at adgangen er lukket, og at det ikke har tegn på, at dataene er misbrugt. Det har også kontaktet politiet og hyret eksterne sikkerhedseksperter. De berørte får en mail, der sendes ud i etaper, og 90 dages gratis medlemskab.

<div class="why"><b>Derfor er det vigtigt</b><p>En AI-diktafon gemmer, hvad der blev sagt, ord for ord, og et resumé af det. Et brud på det lager kan afsløre indholdet af møder og samtaler, ikke kun kontooplysninger.</p></div>

<p class="todo"><b>Gør dette:</b> Se efter en mail fra Plaud, også i spam-mappen, og slå totrinsbekræftelse til i kontoindstillingerne.</p>

Kilde: [security.plaud.ai](https://security.plaud.ai/notice) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Forsker: ChatGPT Desktop sender kodeændringer, selv når træning er slået fra {#chatgpt-desktop-diffs}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>En sikkerhedsforsker siger, at ChatGPT Desktop sender lokale kodeændringer til OpenAI ved hver besked i en Git-mappe, også når træning er slået fra. Indlægget nævner intet svar fra OpenAI, og ingen andre har bekræftet fundene.</p>

Clark Holton, der skriver for sikkerhedsfirmaet Mooth, offentliggjorde analysen den 31. december. Han testede Mac-appen i en isoleret virtuel maskine med falske filer. Ifølge ham sender hver besked, også bare "hej", op til 1 MiB ændringer. Det omfatter filer, som Git endnu ikke følger, fx en .env-fil med adgangskoder, medmindre .gitignore udelader den. Han fandt intet filter, der fjerner hemmeligheder. Ændringer i filer, Git allerede følger, sendes uanset hvad.

Free, Plus, Pro og nogle Team-konti er berørt, skriver han. Det separate kommandolinjeværktøj codex, appens API-nøgle-tilstand og Enterprise-konti med ZDR (ingen datalagring) er ikke. Holton siger, at han ikke kan vise, hvor længe OpenAI gemmer dataene, eller om de bruges til træning.

<div class="why"><b>Derfor er det vigtigt</b><p>Udviklere, der åbner ChatGPT Desktop i en projektmappe, kan sende adgangskoder og nøgler uden at vide det, uanset hvad privatlivsknapperne siger. Indtil andre bekræfter det, bygger påstanden på én forskers test.</p></div>

<p class="todo"><b>Gør dette:</b> Brug codex-værktøjet eller API-nøgle-tilstanden til følsomme projekter, og udelad .env-filer og nøgler i .gitignore.</p>

Kilde: [mooth.ai](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) · <span class="tag tag-unconfirmed">Ubekræftet</span>
{: .sources}

### 5. Nye AI-love i Washington og Illinois træder i kraft i dag {#washington-illinois-ai-laws}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">½ min</span></p>

Washingtons lov om AI-ledsager-chatbots træder i kraft i dag. De skal oplyse, at de ikke er mennesker, når samtalen starter og derefter mindst hver tredje time, for mindreårige hver time. I Illinois skal de største modeludviklere nu indsende en erklæring, før de driver en frontier-model i delstaten. Dermed får Washington regler for chatbots og Illinois regler for de store laboratorier.

Kilder: [leg.wa.gov](https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bills/Session%20Laws/House/2225-S.SL.htm) · <span class="tag tag-official">Officiel</span> · [gtlaw.com](https://www.gtlaw.com/en/insights/2026/7/illinois-enacts-artificial-intelligence-safety-measures-act) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### River AI udgiver en åben basismodel med 2,66 billioner parametre {#river-1-base}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Et hold på fire personer hos River AI har udgivet River-1-Base, en åben model med 2,66 billioner parametre. Det er en basismodel, så den skal trænes mere, før den kan chatte.</p>

Modellen kom den 31. december under Rivers egen licens. Den tillader kommerciel brug, finjustering og destillation, men alle modeller, der bygges på den og udgives, skal have "River" i navnet. Kun 52,8 milliarder parametre arbejder på hvert token, fordi modellen er delt op i mange ekspertdele. Alligevel fylder filerne omkring 5,32 TB, så den kører på store GPU-klynger, ikke på en hjemme-pc.

River siger, at holdet byggede den på omkring 60 dage. I Rivers egne kodetests slår den DeepSeek-V4-Pro-Base, en anden åben basismodel, med 59,91 % mod 44,40 % på SWE-bench Verified Func. Den ligger efter på SimpleQA og TriviaQA, der tester faktuel viden. Ingen har efterprøvet tallene uafhængigt endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>Hold med store klynger får et nyt udgangspunkt i topstørrelse, som de må træne videre og sælge. Almindelige brugere mærker det først, når nogen bygger en chatmodel ovenpå.</p></div>

Kilder: [river.ai](https://river.ai/river-1-base) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/riverai-org/River-1-Base) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### AI-agenter overser ofte stille værktøjsfejl, når hukommelsen ikke hjælper {#silent-tool-failures}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Når et værktøj stille returnerer et forkert svar uden en advarsel, klarer AI-agenter sig mest kun, hvis de allerede kender det rigtige svar. På opgaver med opdigtede navne faldt succesraten til 6 %.</p>

Værktøjer fejler nogle gange i stilhed. De returnerer en forkert værdi i det normale format, uden fejlmeddelelse. Fire forskere testede, hvordan agenter håndterer det. De plantede forkerte svar i ToolHop, en test hvor agenter bruger flere værktøjer efter hinanden. Derefter byggede de en kopi af testen, hvor alle navne er opdigtede, så modellen ikke kan svare ud fra hukommelsen.

Uden fejl løste agenterne 88 % af de rigtige opgaver og 82 % af de opdigtede. Med stille fejl og et reserveværktøj, men uden advarsel, lå succesraten på 45 % for de rigtige opgaver og 6 % for de opdigtede. Når agenterne så ud til at rette fejlen, skyldtes det altså mest modellens hukommelse. En kort besked om, hvilket svar der var forkert, vandt det meste af det tabte tilbage. Studiet er et preprint, der testede tre modeller.

<div class="why"><b>Derfor er det vigtigt</b><p>Tests bygget på velkendte fakta får agenter til at se bedre ud til at fange forkerte værktøjssvar, end de er. Hold, der bygger agenter, bør teste dem på private eller nye data og lade deres værktøjer markere svar, der kan være forkerte.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.47719) · <span class="tag tag-official">Officiel</span>
{: .sources}
