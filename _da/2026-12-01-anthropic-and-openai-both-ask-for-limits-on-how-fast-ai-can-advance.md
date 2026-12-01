---
title: "Anthropic og OpenAI beder begge om grænser for, hvor hurtigt AI må udvikle sig"
summary: "Samme dag udskød Anthropic sin næste model og bad om love, der bremser den mest kraftfulde AI, og OpenAI foreslog sine egne grænser. Desuden: EU forbyder fra i morgen AI-værktøjer, der laver falske nøgenbilleder, Cursor bliver til Grok Build, Google skiller AI-træning fra søgehistorikken, en gratis model fra Mistral til at søge i billeder, og en test, hvor agenter slår eksperter i forskning."
date: 2026-12-01 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "pre-training", from: 1, more: ["recursive-self-improvement", "deepfake"] }
today:
  - { t: "Anthropic har udskudt sin næste model, og både Anthropic og OpenAI beder om grænser for AI's tempo.", why: "Alle, der spekulerer på, hvem der skal bremse AI, og hvordan." }
  - { t: "Fra 2. december forbyder EU AI-værktøjer, der laver seksuelle billeder af folk uden samtykke.", why: "Alle med et foto på nettet, og firmaer med billedværktøjer i Europa." }
  - { t: "Cursor hedder nu Grok Build, og terminal-appen kan hente dine indstillinger fra Claude Code.", why: "Udviklere, der bruger Cursor, Claude Code eller Codex." }
  - { t: "Google lader dig beholde søgehistorikken uden at træne AI på den, og flytter Gemini 2.5-brugere.", why: "Google-brugere og udviklere, hvis apps bruger Gemini 2.5." }
other_lang_url: /2026/12/01/
items:
  - { n: 1, anchor: "labs-pace-ai", signal: big, tracks: [general], min: 2, source: official, number: "6 uger", number_label: "mindst, så længe udskyder Anthropic træningen af sin næste model", topic: model, why: "Hidtil var det kritikerne, der bad firmaerne bremse. Nu siger to af dem det selv, og det ene udskyder sin egen model.", tiles: [{ n: "14", t: "dage venter Anthropic, før en ny model må hjælpe med at bygge den næste" }] }
  - { n: 2, anchor: "eu-ai-act-ban", signal: big, tracks: [general, europe], min: 1, source: official, number: "2. december", number_label: "gælder EU's forbud mod AI-værktøjer til falske nøgenbilleder fra", topic: law, why: "I USA sagsøger ofrene, når skaden er sket. I EU bliver det ulovligt at tilbyde selve værktøjet." }
  - { n: 3, anchor: "cursor-grok-build", signal: worth, tracks: [build], min: 1.5, source: official, number: "7. december", number_label: "bliver @Cursor til @Build i Slack, GitHub, Linear og Jira", topic: code, why: "Kodeværktøjer konkurrerer nu på, hvor let det er at forlade en rival, og dine indstillinger er det, der binder dig.", do: "Bruger du Cursor i Slack eller GitHub, så skriv @Build i stedet for @Cursor fra 7. december." }
  - { n: 4, anchor: "google-history-gemini", signal: worth, tracks: [general, build], min: 1.5, source: official, topic: security, why: "De fleste ændrer aldrig en indstilling, så standarden afgør, hvor dine data ender, og hvilken model der svarer.", do: "Søg efter gemini-2.5 i din kode, og test de nye modeller, især function calling." }
  - { n: 5, anchor: "mistral-clipstral", signal: worth, tracks: [build, europe], min: 1, source: official, topic: open, why: "En gratis model, man selv kan køre, lader et firma søge i sine billeder og videoer uden at sende dem til en sky." }
  - { n: 6, anchor: "ree-benchmark", signal: worth, tracks: [general], min: 1.5, source: official, number: "86 %", number_label: "af forskningsopgaverne slog den bedste agent eksperternes løsning", topic: research, why: "Agenterne opfandt ikke ny videnskab. De prøvede kendte tricks hurtigt, til ét passede, og det slog ofte et menneske." }
---

### 1. Anthropic og OpenAI beder begge om grænser for, hvor hurtigt AI må udvikle sig {#labs-pace-ai}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">2 min</span></p>
<div class="number"><b>6 uger</b><span>mindst, så længe udskyder Anthropic træningen af sin næste model</span></div>

<p class="short"><span>Kort fortalt</span>I mandags bad både Anthropic og OpenAI om grænser for, hvor hurtigt den mest kraftfulde AI må udvikle sig. Anthropic udskyder også sin næste model med mindst 6 uger.</p>

AI-firmaerne kappes normalt om at komme først. Deres advarsler om risiko har sjældent kostet dem noget, men denne gang betaler et af dem en pris. En bemærkning: Anthropic laver Claude, som skriver dette nyhedsbrev.

#### <span>1 af 2</span> Anthropic venter og beder om en fartgrænse
Anthropics topchef, Dario Amodei, skriver, at firmaet har udskudt den første store træningsrunde for sin næste model (se Forklaret nedenfor). Den flyttes fra november til januar. Tiden går til at beskytte modellens filer og sikre, at den opfører sig som tilsigtet, og over 100 ansatte flytter over til det arbejde. Ifølge Amodei skyldes udsættelsen ikke en hændelse.

Han beder også om love. Den ene er en "fartgrænse": en langt stærkere model må ikke hjælpe med at bygge den næste i 60 til 90 dage. Anthropic vil selv prøve med 14 dages ventetid først.

#### <span>2 af 2</span> OpenAI fortæller om en pause
Samme dag foreslog Sam Altman og Greg Brockman grænser for, hvor meget klogere end mennesker AI må blive. Hvert skridt op skal kræve bevis for, at sikkerheden er på plads. De fortalte også, at OpenAI i september satte træning og test af sine mest kraftfulde modeller på pause, "at a real competitive cost". De skriver ikke, om pausen er slut.

Fangsten: OpenAI giver ikke regeringerne nogen rolle, og Anthropics plan er frivillig, indtil der kommer love. Forskningsgruppen CivAI kalder begge ventetider "too fast" til at gøre en reel forskel.

<div class="why"><b>Derfor er det vigtigt</b><p>Hidtil var "sæt farten ned" noget, kritikerne sagde til firmaerne. Nu siger to af dem det selv, som racerhold, der beder om en fartgrænse på banen. Det åbne spørgsmål er, hvem der skal holde stopuret.</p></div>

Kilder: [darioamodei.com](https://www.darioamodei.com/post/we-must-pace-the-frontier-part-2) · <span class="tag tag-official">Officiel</span> · [openai.com](https://openai.com/index/people-must-remain-in-control-of-the-future/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Fra i morgen forbyder EU AI-værktøjer, der laver falske nøgenbilleder {#eu-ai-act-ban}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1 min</span></p>
<div class="number"><b>2. december</b><span>gælder EU's forbud mod AI-værktøjer til falske nøgenbilleder fra</span></div>

<p class="short"><span>Kort fortalt</span>Fra 2. december forbyder EU's AI-forordning AI-systemer, der laver seksuelle billeder af folk uden deres samtykke, eller billeder af seksuelt misbrug af børn.</p>

I lørdags skrev vi om to amerikanske delstater, der har sagsøgt SpaceX for seksuelle billeder lavet af Grok. I USA kræver det en retssag. I EU bliver det nu en regel.

Forbuddet kom i sommer med "AI Omnibus", en pakke ændringer til AI-forordningen. Europa-Kommissionen skriver, at det gælder fra 2. december 2026. Det omfatter AI-systemer, der laver materiale med seksuelt misbrug af børn og intime billeder uden samtykke (se deepfake i Forklaret nedenfor).

Future of Privacy Forum, en politisk tænketank, skriver, at en anden regel starter samme dag. Nogle AI-værktøjer, der allerede er på markedet, skal mærke det, de laver, som AI-lavet.

Fangsten: Kommissionen forklarer endnu ikke, hvordan forbuddet skal håndhæves, eller hvordan det rammer almindelige billedværktøjer.

<div class="why"><b>Derfor er det vigtigt</b><p>I USA sagsøger ofrene, når skaden er sket. I EU bliver det ulovligt at tilbyde selve værktøjet. Det er forskellen på at sagsøge en låsesmed efter et indbrud og at forbyde salg af hovednøgler.</p></div>

Kilder: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) · <span class="tag tag-official">Officiel</span> · [fpf.org](https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Cursor hedder nu Grok Build og lokker Claude Code-brugere til at skifte {#cursor-grok-build}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>7. december</b><span>bliver @Cursor til @Build i Slack, GitHub, Linear og Jira</span></div>

<p class="short"><span>Kort fortalt</span>SpaceX har omdøbt AI-kodeeditoren Cursor til Grok Build. Terminal-appen kan nu kopiere dine indstillinger fra Claude Code og fortsætte dine gamle sessioner.</p>

Cursor er en af de mest kendte AI-kodeeditorer. SpaceX, som også ejer xAI og Grok, købte den i august, og i mandags blev Cursor til desktop-appen Grok Build.

Ifølge firmaet virker editoren og dine sessioner som før. Terminal-appen kører nu Cursors agent-motor og understøtter også modeller fra Anthropic og Google. Så kommer den spidse del: /import-claude kopierer dine indstillinger fra Claude Code, og /resume-claude og /resume-codex fortsætter sessioner fra Claude Code eller OpenAI's Codex.

Fra 7. december skriver du @Build i stedet for @Cursor i Slack, GitHub, Linear og Jira. Scripts, der kalder `agent`, virker stadig.

Fangsten: opslaget siger intet om priser eller abonnementer, så betalende brugere ved endnu ikke, om noget ændrer sig.

<div class="why"><b>Derfor er det vigtigt</b><p>Kodeværktøjer konkurrerede før på funktioner. Nu konkurrerer de også på, hvor let det er at forlade en rival, som en telefonproducent, der flytter dine kontakter for dig. Dine indstillinger er det, der virkelig binder dig.</p></div>

<p class="todo"><b>Gør dette:</b> Bruger du Cursor i Slack eller GitHub, så skriv @Build i stedet for @Cursor fra 7. december.</p>

Kilde: [grok.com](https://grok.com/news/cursor-is-now-grok-build) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Google lader dig beholde søgehistorikken uden at træne AI, og flytter Gemini 2.5-brugere {#google-history-gemini}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Google lader dig snart forhindre, at dine søgninger træner firmaets AI, uden at du slår historikken fra. Og fra i dag får apps, der beder om Gemini 2.5, en nyere model.</p>

#### <span>1 af 2</span> En særskilt kontakt til AI-træning
I juli begyndte Google at træne sin AI på aktivitet i Søgning og andre tjenester. Den eneste vej ud var at slå søgehistorikken helt fra, skriver TechCrunch.

I mandags tilføjede Google en særskilt indstilling. Du kan beholde din historik og alligevel forhindre, at din fremtidige aktivitet i Søgning, Maps og Shopping træner AI. Den rulles ud i hele verden "over the coming months", og det er uklart, om gamle data er omfattet.

#### <span>2 af 2</span> Gemini 2.5 peger nu på nyere modeller
For udviklere er i dag den dag, Google satte i november. Kald til gemini-2.5-pro går nu til Gemini 3.8 Flash, og gemini-2.5-flash går til Gemini 3.5 Flash-Lite, til de nye modellers priser. Google nævner ændringer, der kan få kode til at fejle, for eksempel nye tjek af function calling (hvordan en model bruger værktøjer).

<div class="why"><b>Derfor er det vigtigt</b><p>Begge dele handler om standardvalg. De fleste ændrer aldrig en indstilling. Så det, der sker, når du ikke gør noget, afgør, hvor dine data ender, og hvilken model der svarer din app.</p></div>

<p class="todo"><b>Gør dette:</b> Søg efter gemini-2.5 i din kode, og test de nye modeller, især function calling.</p>

Kilder: [blog.google](https://blog.google/products-and-platforms/products/search/search-services-history-controls/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/) · <span class="tag tag-reported">Rapporteret</span> · [aistudio.google.com](https://aistudio.google.com/docs/changelog) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Mistrals gratis model lader dig søge i billeder og video med almindelige ord {#mistral-clipstral}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Mistrals nye åbne model lader dig søge i billeder og video ved at skrive en sætning, på mange sprog, på din egen server.</p>

For at finde "en hund på en strand" i et fotoarkiv laver en computer ord og billeder om til tal. Så vælger den det billede, der passer bedst. De fleste værktøjer, der gør det, kører i en andens sky.

I mandags udgav det franske firma Mistral Clipstral, en åben model til billeder, video og tekst. Den er gratis at bruge, også i firmaer, under Apache 2.0-licensen. Den kører på ét Nvidia H100- eller H200-grafikkort, så et firma kan have den på sine egne servere.

I Mistrals egne tests fandt den det rigtige billede først i 80,2 % af søgningerne. En lignende model fra Qwen klarede omkring 77,5 %.

Fangsten: tallene er Mistrals egne, og et grafikkort til datacentre er ikke en bærbar.

<div class="why"><b>Derfor er det vigtigt</b><p>At søge i et arkiv med billeder eller video betød før, at man sendte det til en skytjeneste. En gratis model, man selv kører, holder billederne i huset, og det betyder noget med EU's regler om privatliv.</p></div>

Kilder: [mistral.ai](https://mistral.ai/news/mistral-multimodal-embed/) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### AI-agenter slår eksperternes løsninger på de fleste opgaver i en ny forskningsprøve {#ree-benchmark}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>86 %</b><span>af forskningsopgaverne slog den bedste agent eksperternes løsning</span></div>

<p class="short"><span>Kort fortalt</span>I en ny test med 100 åbne forskningsproblemer slog de bedste AI-agenter for det meste en eksperts løsning. De gjorde det mest ved at bruge kendte metoder godt.</p>

De fleste AI-tests tjekker, om en agent kan svare på spørgsmål. De tjekker sjældent, om den kan forske, for rigtig forskning har ingen facitliste.

Et hold under ledelse af TokenWave AI har bygget REE med 100 problemer fra 23 fagområder. Hvert problem har en løsning, der virker, som udgangspunkt og et program, der giver point. En agent får 12 timer uden internet til at forbedre den, og resultatet sammenlignes med en eksperts løsning.

Claude Opus 5.5 slog eksperten på 86 % af opgaverne, og OpenAI's GPT-6.1 Sol på 81 %. Begge gik i gennemsnit forbi eksperterne efter omkring to timer. Men omkring halvdelen af de vindende metoder var standardmetoder tilpasset dataene, og de fleste af resten kombinerede kendte metoder.

Fangsten: kun problemer, et program kan give point, er med, og hver agent kørte én gang. Artiklen er en preprint, som ingen andre har tjekket endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>Agenterne opfandt ikke ny videnskab. De arbejdede som en utrættelig assistent, der prøver alle kendte tricks, til ét passer. Det alene slog ofte et menneskes løsning.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2611.34646) · <span class="tag tag-official">Officiel</span>
{: .sources}
