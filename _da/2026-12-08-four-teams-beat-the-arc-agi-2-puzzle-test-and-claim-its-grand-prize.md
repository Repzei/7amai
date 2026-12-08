---
title: "Fire hold slår puslespilstesten ARC-AGI-2 og vinder hovedpræmien"
summary: "Fire hold kom over 85 % på puslespilstesten ARC-AGI-2 med systemer uden internet og med begrænset regnekraft, så ARC Prize endelig udbetalte sin hovedpræmie. Desuden: OpenAI siger, at dets AI har modbevist en berømt matematisk formodning, en dommer lader ChatGPT-samtaler fra en sag om et skoleskyderi blive offentlige, Gemini-agenter kan få nye regler midt i en opgave, Cohere's åbne transskriptionsmodeller og sikrere værktøjskald for agenter."
date: 2026-12-08 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "test-set", from: 1, more: ["formal-verification", "word-error-rate"] }
today:
  - { t: "Fire hold kom over 85 % på puslespilstesten ARC-AGI-2 og vandt hovedpræmien.", why: "Alle, der følger med i, hvor hurtigt AI-test bliver slået." }
  - { t: "OpenAI siger, at dets AI har modbevist en berømt matematisk formodning, men kalder artiklerne rå forskningsdata.", why: "Alle, der undrer sig over, om AI kan lave rigtig forskning." }
  - { t: "En dommer lader ChatGPT-samtaler fra en retssag om et skoleskyderi blive offentlige.", why: "Alle, der går ud fra, at samtaler med en chatbot forbliver private." }
  - { t: "Gemini-agenter kan nu få nye regler og værktøjer midt i en opgave.", why: "Udviklere, der bygger agenter på Googles API." }
other_lang_url: /2026/12/08/
items:
  - { n: 1, anchor: "arc-prize-2026", signal: big, tracks: [build, general], min: 1.5, source: official, number: "91,25 %", number_label: "bedste resultat på ARC-AGI-2, op fra 24,03 % sidste år", topic: research, why: "Åbne systemer uden internet og med begrænset regnekraft løser nu opgaver, de ikke kunne for et år siden, så testene må blive sværere." }
  - { n: 2, anchor: "openai-exotic-spheres", signal: worth, tracks: [general], min: 1.5, source: official, topic: research, why: "AI kan nu skrive matematikartikler hurtigere, end eksperter kan tjekke dem, så tjekket bliver det egentlige arbejde." }
  - { n: 3, anchor: "chatgpt-logs-ruling", signal: worth, tracks: [general], min: 1.5, source: reported, topic: law, why: "Dine samtaler med en AI tæller måske ikke som private beskeder i en retssag." }
  - { n: 4, anchor: "gemini-system-input", signal: quick, tracks: [build], min: 1, source: official, topic: code, why: "Nye regler midt i en opgave betyder ikke længere, at man betaler for at behandle hele samtalen igen.", do: "Prøv trinnet system_input i forhåndsversionen af Interactions API med en Gemini 4-model." }
  - { n: 5, anchor: "cohere-transcribe-2", signal: worth, tracks: [build, general], min: 1, source: official, number: "4,39 %", number_label: "af de engelske ord forkert i snit: bedste åbne resultat, siger Cohere", topic: voice, why: "Præcis transskription på din egen maskine holder optagelser af møder og opkald væk fra andres servere.", do: "Hent Cohere Transcribe 2 Nano fra Hugging Face, og prøv den på en optagelse." }
  - { n: 6, anchor: "safe-tool-calls", signal: worth, tracks: [build], min: 1, source: official, number: "81", number_label: "spørgsmål til brugeren i stedet for 174, med lige så mange opgaver løst", topic: agent, why: "En agent, der tjekker reglerne, før den handler, og kun spørger, når den skal, er både sikrere og mindre irriterende." }
---

### 1. Fire hold slår puslespilstesten ARC-AGI-2 og vinder hovedpræmien {#arc-prize-2026}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>91,25 %</b><span>bedste resultat på ARC-AGI-2, op fra 24,03 % sidste år</span></div>

<p class="short"><span>Kort fortalt</span>Fire hold kom over 85 % på puslespilstesten ARC-AGI-2 med systemer, der kører uden internet, så ARC Prize udbetalte sin hovedpræmie. For et år siden fik det bedste bidrag 24,03 %.</p>

ARC-AGI-2 er en samling små puslespil med gitre. Du ser nogle få eksempler på, hvordan et mønster ændrer sig, og skal så tegne det manglende gitter. ARC Prize bruger testen til at stille et enkelt spørgsmål: Kan et AI-system finde en ny regel ud fra få eksempler?

I årevis var svaret for det meste nej. Sidste år var vinderens resultat på den hemmelige test 24,03 %. Arrangørerne lovede at holde hovedpræmien åben, til nogen kom over 85 % og udgav en løsning, alle kan køre. I år kom fire hold over den grænse. Det bedste, Yi-Chia Chen fra Fields Model, fik 91,25 % og vandt hovedpræmien på 275.000 dollar. Holdene arbejdede inden for Kaggles grænser for regnekraft og uden adgang til internettet, og alle gjorde deres løsninger til open source.

Fangsten: Tre frontmodeller klarer allerede testene næsten fejlfrit, siger arrangørerne. Så nyheden er ikke, at AI kan løse opgaverne. Den er, at åbne systemer med begrænset regnekraft og uden internet nu også kan. Den nyere og sværere test, ARC-AGI-3, består af spil uden kendte regler. Dens hovedpræmie på 700.000 dollar er stadig ikke vundet, og ARC-AGI-4 er planlagt til starten af 2027.

<div class="why"><b>Derfor er det vigtigt</b><p>En test er kun nyttig, så længe den er svær. ARC-AGI-2 blev bygget til at drille AI. På omkring et år gik den fra 24,03 % til at blive løst af åben kode, alle kan køre. Det er som en opgavebog for eksperter, der ender i børneafdelingen: Testens skabere må nu blive ved med at skrive sværere bøger.</p></div>

Kilde: [arcprize.org](https://arcprize.org/blog/arc-prize-2026-results-analysis) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. OpenAI siger, at dets AI har modbevist en berømt formodning, endnu uden tjek {#openai-exotic-spheres}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAI har lagt seks AI-skrevne artikler ud, der hævder at modbevise den glatte Poincaré-formodning i fire dimensioner. OpenAI kalder selv artiklerne rå forskningsdata og advarer om, at nogle resultater kan have fejl.</p>

Poincaré-formodningen spørger, hvornår en form i virkeligheden er en kugle i forklædning. I fire dimensioner har én udgave været et åbent spørgsmål. Findes der "eksotiske" kugler, der ligner en kugle på afstand, men er anderledes i deres fine, glatte struktur?

Den 4. december lagde OpenAI seks manuskripter ud i sin offentlige samling af matematik. De siger, at svaret er ja, og at den slags eksotiske firedimensionale kugler findes. En unavngiven, ikke udgivet model fra OpenAI skrev dem. Et separat bevis i Lean, et program der tjekker matematik trin for trin, støtter hovedpåstanden (se formel verifikation under Forklaret). Det viser, at mindst én eksotisk kugle findes.

Der er to forbehold. Lean-beviset bruger et andet argument end artiklerne, så det tjekker ikke deres bredere resultater. Og OpenAI advarer selv om, at nogle af resultaterne uden Lean-bevis "could have issues". I oktober trak firmaet tre andre artikler tilbage efter en fortegnsfejl.

<div class="why"><b>Derfor er det vigtigt</b><p>En AI kan nu skrive en stak forskningsartikler på få dage, men eksperter skal stadig bruge uger eller måneder på at tjekke dem. Så er det tjekket, der bliver flaskehalsen. Et bevis, en maskine har tjekket, hjælper, men kun for netop det udsagn, det tjekker.</p></div>

Kilder: [github.com/openai/math (artikler)](https://github.com/openai/math/blob/main/history.md) · <span class="tag tag-official">Officiel</span> · [github.com/openai/math (om samlingen)](https://github.com/openai/math/blob/main/README.md) · <span class="tag tag-official">Officiel</span> · [github.com/openai/math (Lean-bevis)](https://github.com/openai/math/blob/main/lean/docs/381.md) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. En dommer lader ChatGPT-samtaler fra en retssag om et skoleskyderi blive offentlige {#chatgpt-logs-ruling}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>En amerikansk dommer har afvist OpenAI's ønske om at holde en gerningspersons ChatGPT-samtaler hemmelige i retssager om skoleskyderiet i Tumbler Ridge. OpenAI mener også, at sagerne bør afvises.</p>

I februar dræbte en gerningsperson otte mennesker på en skole i Tumbler Ridge i British Columbia i Canada. OpenAI havde lukket gerningspersonens ChatGPT-konto i juni 2025 efter samtaler om våbenvold. Medarbejdere diskuterede at sige det til politiet, men gjorde det ikke, og Sam Altman har siden sagt, at han er "deeply sorry". Nu sagsøger familier OpenAI.

OpenAI bad dommer Jacqueline Corley om at holde samtalerne hemmelige. En af grundene var en amerikansk lov, der beskytter gemte beskeder. Dommeren sagde, at OpenAI ikke havde vist, at loven dækker ChatGPT. Samtalerne kan nu blive offentlige, med små dele streget over. I en begæring om afvisning, der blev offentlig mandag, siger OpenAI, at firmaet ikke havde pligt til at advare politiet. Ifølge OpenAI afviste ChatGPT gerningspersonens beskeder over 1.800 gange.

Fangsten: Tallene kommer fra OpenAI's egen begæring. Afgørelsen om hemmeligholdelse siger heller ikke noget om, hvorvidt OpenAI havde ansvar for skyderiet.

<div class="why"><b>Derfor er det vigtigt</b><p>Mange taler med en chatbot, som var den en dagbog. Afgørelsen er et tidligt tegn på, at den slags samtaler måske ikke får samme beskyttelse som private beskeder i en retssag.</p></div>

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/07/openai-moves-to-dismiss-school-shooting-lawsuits-after-judge-rejects-bid-to-seal-chatgpt-conversations/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. Gemini-agenter kan nu få nye regler og værktøjer midt i en opgave {#gemini-system-input}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Googles Gemini API lader udviklere ændre en agents instruktioner og værktøjer midt i en samtale. Tidligere beskeder beholder den billigere pris fra cachen.</p>

En agent har ofte brug for andre regler, efterhånden som en opgave skrider frem. Før ødelagde nye instruktioner eller værktøjer cachen, så modellen skulle behandle hele samtalen igen.

Googles Interactions API har nu et trin, der hedder `system_input`. Det tilføjer nye instruktioner midt i en session, og den nyeste vinder, hvis to strider mod hinanden. Udviklere kan også tilføje eller fjerne værktøjer på samme måde. Tidligere beskeder beholder deres cache-pris, og trinnet koster ikke ekstra. Det er en offentlig forhåndsversion på alle Gemini 4-modeller.

Fangsten: Det virker kun for funktionsværktøjer, ikke MCP-værktøjer. Google siger også, at apps stadig skal tjekke hvert værktøjskald på deres egen server.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at give en medarbejder en ny seddel midt i vagten i stedet for at gennemgå hele dagen forfra.</p></div>

<p class="todo"><b>Prøv det:</b> Prøv trinnet system_input i forhåndsversionen af Interactions API med en Gemini 4-model.</p>

Kilde: [blog.google](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Cohere's åbne Transcribe 2 gør tale til tekst med færre fejl {#cohere-transcribe-2}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>4,39 %</b><span>af de engelske ord forkert i snit: bedste åbne resultat, siger Cohere</span></div>

<p class="short"><span>Kort fortalt</span>Cohere har udgivet to gratis modeller, der gør tale til tekst på 14 sprog. Den lille, Nano, er lavet til bærbare og andre beskedne maskiner.</p>

At gøre optagelser til tekst er et af de mest nyttige AI-job i hverdagen. Men mange gode værktøjer sender din lyd til en andens server.

Cohere's Transcribe 2 skriver i snit 4,39 % af de engelske ord forkert (se word error rate under Forklaret). Cohere siger, at det er det bedste resultat for en åben model på Hugging Face's rangliste, og bedre end OpenAI's Whisper. Cohere siger, at Nano-udgaven er lige så præcis som firmaets første model, men kun en fjerdedel så stor. Begge sætter tidsstempler på hvert ord og finder selv ud af sproget. Licensen Apache 2.0 tillader brug i firmaer.

Fangsten: Cohere har selv udvalgt og rapporteret resultaterne, og dansk er ikke blandt de 14 sprog.

<div class="why"><b>Derfor er det vigtigt</b><p>Møder, opkald og stemmenoter rummer ofte private detaljer. En model, der kører på din egen bærbare, holder dem dér.</p></div>

<p class="todo"><b>Prøv det:</b> Hent Cohere Transcribe 2 Nano fra Hugging Face, og prøv den på en optagelse.</p>

Kilde: [cohere.com](https://cohere.com/blog/transcribe-2) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### En agent, der tjekker reglerne, før den handler, stiller færre spørgsmål {#safe-tool-calls}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>81</b><span>spørgsmål til brugeren i stedet for 174, med lige så mange opgaver løst</span></div>

<p class="short"><span>Kort fortalt</span>Forskere viser, hvordan en AI-agent kan undgå at starte en handling, den ikke må gøre færdig. Den stiller også brugeren langt færre spørgsmål.</p>

En AI-agent i kundeservice kan begynde på en handling, før den ved, om reglerne tillader det. Eller den ved ikke, hvilken af to ting kunden mente. Så bryder den enten en regel eller bliver ved med at spørge.

Forskerne tjekker hvert ord i handlingen, mens agenten skriver den. Agenten må kun fortsætte, hvis handlingen kan ende sikkert, uanset hvad de manglende fakta viser sig at være. I 588 testopgaver prøvede en agent med dette tjek aldrig en forbudt handling. Den spurgte også kun, når de mulige betydninger førte til forskellige næste skridt. Det krævede 81 spørgsmål i stedet for 174, med lige så mange opgaver løst.

Fangsten: Hovedtesten brugte én lille model. En større model med 32 milliarder parametre prøvede ingen forbudte handlinger, heller ikke uden tjekket.

<div class="why"><b>Derfor er det vigtigt</b><p>En god ekspedient tjekker reglerne, før du får lovning på pengene tilbage, og spørger kun om det, der virkelig er brug for. Metoden giver små agenter den samme vane.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.06620) · <span class="tag tag-official">Officiel</span>
{: .sources}
