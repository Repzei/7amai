---
title: "Googles billige Gemini Helium bliver klogere uden at stige i pris"
summary: "Googles Gemini Helium koster det samme pr. token som Gemini 4 Hydrogen, men bruger færre tokens på det samme arbejde. Desuden: ChatGPTs stemme får levende video, mens OpenAI opdager, at firmaets forskere overser, hvad Codex beslutter, Anthropic spærrer Claude for dele af forskningen i AI-modeller, en udvidelse fra EFF skjuler AI-svar i søgninger, en lokal kodemodel, der fatter sig i korthed, og hvor meget af en stor websamling AI nu skriver."
date: 2026-12-19 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "subagent", from: 1, more: ["token", "pre-training"] }
today:
  - { t: "Googles Gemini Helium koster det samme som Hydrogen, men bruger færre tokens pr. opgave.", why: "Alle, der betaler for AI-agenter eller bruger Copilot." }
  - { t: "ChatGPTs stemme kan nu se gennem kameraet, og OpenAIs forskere overser mange Codex-valg.", why: "ChatGPT-brugere og alle, der lader en agent arbejde for sig." }
  - { t: "Anthropic spærrer Claude for arbejde med, hvordan AI-modeller trænes og bygges.", why: "Udviklere, der træner deres egne AI-modeller." }
  - { t: "EFF har udgivet en gratis udvidelse, der skjuler AI-svar i Google og Bing.", why: "Alle, der vil have rene søgeresultater." }
other_lang_url: /2026/12/19/
items:
  - { n: 1, anchor: "gemini-helium", signal: big, tracks: [build, general], min: 2, source: official, number: "Over 40 %", number_label: "færre output-tokens end Hydrogen for den samme topscore", topic: price, why: "Du betaler pr. token, så en model, der bruger færre, gør hver agentopgave billigere.", do: "Når Gemini Helium dukker op i Copilots modelvælger, så sammenlign den på en opgave, du kender." }
  - { n: 2, anchor: "openai-live-video-oversight", signal: big, tracks: [build, general], min: 1.5, source: official, topic: agent, why: "AI træffer flere små valg for dig, og selv OpenAIs egne forskere overser ofte, hvad den besluttede." }
  - { n: 3, anchor: "anthropic-research-safeguards", signal: worth, tracks: [build], min: 1.5, source: official, topic: model, why: "De fleste mærker intet, men folk, der træner AI-modeller, møder nu et hegn om det arbejde." }
  - { n: 4, anchor: "eff-just-the-links", signal: quick, tracks: [general], min: 0.5, source: official, topic: news, why: "Alle kan nu få den AI-slukknap, Google kun har lovet skolerne." }
  - { n: 5, anchor: "qwen4-pi-adapter", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "Kortere svar med samme resultat betyder, at en lokal agent bliver hurtigere færdig på den samme hardware." }
  - { n: 6, anchor: "deja-vu-ai-web-text", signal: worth, tracks: [general, build], min: 1.5, source: official, number: "12,4 %", number_label: "af teksten i en stor websamling var skrevet af AI i 2025, ifølge dette skøn", topic: research, why: "Nye modeller lærer mere og mere af ældre modeller, og nu kan man måle hvor meget." }
---

### 1. Googles billige Gemini Helium bliver klogere uden at stige i pris {#gemini-helium}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">2 min</span></p>
<div class="number"><b>Over 40 %</b><span>færre output-tokens end Hydrogen for den samme topscore</span></div>

<p class="short"><span>Kort fortalt</span>Google har udgivet Gemini Helium, en hurtig model til store mængder arbejde. Den koster det samme pr. token som Gemini 4 Hydrogen, men bruger færre tokens for at nå den samme topscore.</p>

Det meste AI-arbejde er ikke ét stort spørgsmål til den klogeste model. Det er tusindvis af små opgaver, som at sortere mails, læse filer og tjekke sider. Kodeagenter deler også en opgave ud til mange hjælpere, såkaldte subagenter (se Forklaret). Til den slags arbejde er den billige, hurtige model den vigtigste.

Fredag udgav Google Gemini Helium netop til det formål. Den koster det samme pr. token som Gemini 4 Hydrogen, som Google lancerede i november.

Forskellen er, hvor meget arbejde du får for pengene. Ifølge Google når Helium Hydrogens bedste score, mens den skriver over 40 % færre output-tokens. Du betaler pr. token, så det samme svar bliver billigere. På sin højeste indstilling scorer Helium også over Hydrogen på Artificial Analysis' indeks. Den uafhængige testgruppe Artificial Analysis siger, at Helium er på højde med Claude Opus 5.5. Det sker til omkring en tredjedel af prisen pr. opgave.

Helium findes nu i Gemini API og Google AI Studio. Gratisbrugere af Gemini-appen får den, når appen vælger den til en prompt. Samme dag gjorde GitHub den tilgængelig i Copilot, i VS Code, JetBrains-værktøjerne, Xcode og Copilot CLI.

Men de fleste andre tal kommer fra Googles egne tests. Og på det indeks ligger Helium stadig under de større topmodeller, siger Google.

<div class="why"><b>Derfor er det vigtigt</b><p>En prisliste kan skjule den rigtige pris. To taxaer kan tage det samme pr. kilometer, og den ene er alligevel billigere, fordi den kender en kortere vej. Når agenter kører tusindvis af små opgaver, bliver færre tokens pr. opgave til en mindre regning.</p></div>

<p class="todo"><b>Prøv det:</b> Når Gemini Helium dukker op i Copilots modelvælger, så sammenlign den på en opgave, du kender.</p>

Kilder: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · <span class="tag tag-official">Officiel</span> · [blog.google (Hydrogen)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) · <span class="tag tag-official">Officiel</span> · [github.blog](https://github.blog/changelog/2026-12-18-gemini-helium-in-github-copilot/) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. ChatGPTs stemme kan nu se video, og OpenAIs forskere overser Codex' valg {#openai-live-video-oversight}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAIs nye stemmemodel kan lytte, tale og se gennem dit kamera på samme tid. En anden undersøgelse fra OpenAI viser, at OpenAIs egne forskere ofte ikke ved, hvad kodeagenten har besluttet for dem.</p>

#### <span>1 af 2</span> En ChatGPT-stemme, der ser med
Indtil nu handlede en stemmesamtale med ChatGPT mest om lyd. GPT-Live-1.2 kan lytte, tale og se på én gang. Du kan altså pege telefonens kamera på noget eller dele din skærm, mens du taler.

Den er standardmodellen til stemme for betalende brugere, mens brugere af Free og Go får en udgave, der hedder Quip. Betalende brugere får video og skærmdeling på iOS og Android, og udviklere kan bruge modellen via API'et. Men OpenAI indrømmer, at den kan overse hurtige bevægelser og læse lille tekst forkert. Den kan også påstå, at du har udført et trin, du sprang over.

#### <span>2 af 2</span> Folk mister overblikket over Codex' valg
OpenAI har også målt, hvor godt firmaets forskere følger med i de valg, kodeagenten Codex træffer for dem. Codex traf 16 gange så mange beslutninger om forskningens opbygning i november som i april, dobbelt så hurtig en vækst som brugen.

Da forskerne svarede på spørgsmål om deres egne seneste sessioner, var de i 43 % af tilfældene usikre på, hvad agenten havde gjort. Af de svar, de faktisk forsøgte sig med, var kun 45 % rigtige. OpenAI påpeger, at få indvendinger ikke betyder gode beslutninger, for folk ved måske ikke, at der blev truffet en.

<div class="why"><b>Derfor er det vigtigt</b><p>De to dele peger samme vej. AI overtager flere af de små skridt, først i laboratoriet og nu på din telefonskærm. Jo hurtigere den arbejder, jo lettere er det at overse, hvad den har besluttet på dine vegne.</p></div>

Kilder: [openai.com (GPT-Live-1.2)](https://openai.com/index/introducing-gpt-live-1-2/) · <span class="tag tag-official">Officiel</span> · [openai.com (undersøgelsen)](https://openai.com/index/human-oversight-of-ai-research/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. Anthropic spærrer Claude for dele af arbejdet med at bygge AI-modeller {#anthropic-research-safeguards}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Fra næste Opus-model vil Anthropic forhindre Claude i at hjælpe med at træne og bygge store sprogmodeller. Spærrede forespørgsler går videre til en ældre Claude-model.</p>

Claude kan skrive kode, også kode til at træne nye AI-modeller. Det kalder Anthropic nu en risiko. Bedre træningsmetoder spreder sig hurtigt, og når de først er delt, kan de ikke kaldes tilbage.

Fra næste Opus-model spærrer Claude derfor for arbejde med træningsdata til pretraining, tokenizere, modeldesign, optimizere og skalering, uanset modellens størrelse. I Anthropics apps går en sådan forespørgsel videre til en ældre Claude-model, og du kan se, at det skete. Udviklere på API'et kan vælge samme løsning. Anthropic har også udskudt sin egen næste store træning med mindst seks uger.

Men Anthropic indrømmer, at spærringerne ikke bliver perfekte og kan ramme arbejde, der ikke var meningen. Firmaet skriver også, at en sikkerhedsforanstaltning fra juni gjorde svarene svagere uden at sige det til brugerne, og kalder det et forkert valg. Anthropics egne forskningsmodeller har ingen af disse grænser.

<div class="why"><b>Derfor er det vigtigt</b><p>De fleste brugere mærker intet, for spærringerne dækker et smalt felt. Folk, der træner AI-modeller, møder nu et hegn om det arbejde. Anthropic siger, at firmaet vil have lignende regler ved lov for alle laboratorier, med ventetider på måske 60 til 90 dage.</p></div>

Kilde: [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. EFF udgiver en gratis udvidelse, der skjuler AI-svar i søgninger {#eff-just-the-links}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">½ min</span></p>

EFF, der kæmper for digitale rettigheder, har udgivet Just the Links. Den gratis udvidelse til browseren skjuler AI-resuméer i Google og Bing. Den virker i de store browsere på computeren og i Firefox og Safari på telefonen. EFF siger, at den ikke indsamler data. Så alle kan få den slukknap, Google kun har lovet skolerne.

Kilder: [eff.org](https://www.eff.org/pages/just-links) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/18/eff-calls-on-google-to-let-everyone-turn-off-ai-in-search-launches-an-ai-removing-extension/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### Hugging Face lærer en lokal kodemodel at fatte sig i korthed {#qwen4-pi-adapter}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Hugging Face har udgivet en tilføjelse til den åbne model Qwen4-35B-A3B. I kodeagenten Pi når den samme resultat, men skriver færre tokens.</p>

Når en kodeagent kører på din egen computer, tager hvert token tid. En model, der tænker for længe højt, gør agenten langsom, også når svaret er rigtigt.

Hugging Face har trænet en lille tilføjelse, en LoRA-adapter, der lærer modellen at arbejde mere kortfattet i kodeagenten Pi. På en svær kodetest løste modellen 69,3 % af opgaverne på en høj indstilling, med eller uden adapteren. Men med adapteren brugte den 21 % færre output-tokens pr. løst opgave, end den rene model bruger på sin laveste indstilling. En sammenflettet udgave kører lokalt i llama.cpp.

Men ændringerne i scoren er små og kan være tilfældige. En tidligere udgave sparede flere tokens og mistede reel præcision, og den er kun testet i Pi. Bloggen nævner ingen licens, så tjek modelsiden først.

<div class="why"><b>Derfor er det vigtigt</b><p>At køre AI derhjemme handler mest om tålmodighed. Kortere svar med samme resultat betyder, at en lokal agent bliver hurtigere færdig på den hardware, du allerede har.</p></div>

Kilde: [huggingface.co](https://huggingface.co/blog/qwen4-harness-adapters) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### En undersøgelse anslår, at AI skrev 12,4 % af en stor websamling i 2025 {#deja-vu-ai-web-text}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>12,4 %</b><span>af teksten i en stor websamling var skrevet af AI i 2025, ifølge dette skøn</span></div>

<p class="short"><span>Kort fortalt</span>To forskere har fundet en måde at måle AI-tekst i webdata uden en detektor. De anslår, at andelen voksede fra 0,2 % i 2022 til 12,4 % i 2025.</p>

AI-modeller lærer fra nettet, og nettet rummer mere og mere AI-tekst. Det betyder noget, fordi en model, der lærer af andre modellers tekst, kan overtage deres vaner og fejl. Men AI-detektorer er upålidelige, som vi skrev 15. december.

Forskerne gik derfor en anden vej. De trænede den samme model videre på websider fra 2021 og fra 2025. Udgaven fra 2025 blev bedre til at forudsige ChatGPTs tekst, mens dens gæt på tekst skrevet af mennesker næsten ikke ændrede sig. Størrelsen af det skift fungerer som en måler. I en test, hvor de gemte en kendt andel AI-tekst, ramte måleren tæt på den rigtige værdi.

De brugte den på FineWeb, en stor offentlig samling af websider, som mange modeller trænes på. Forfatterne siger, at tallene passer med en eksisterende detektor. Men kun to forskere står bag, og ingen andre har tjekket det endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>I denne samling kommer 12,4 % af teksten fra 2025 måske fra en AI. Hver ny model lærer så lidt fra de ældre, lidt som en kopi af en kopi. Nu findes der en måde at måle hvor meget.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.28223) · <span class="tag tag-official">Officiel</span>
{: .sources}
