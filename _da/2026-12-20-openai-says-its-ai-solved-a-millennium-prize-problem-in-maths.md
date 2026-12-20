---
title: "OpenAI siger, at dens AI har løst et af matematikkens millionproblemer"
summary: "OpenAI har lagt et AI-skrevet bevis for Birch og Swinnerton-Dyers formodning ud, et af seks åbne matematikproblemer med en præmie på 1 million dollar, men ingen eksperter har tjekket det endnu. Desuden: modstand mod Anthropics nye grænser for AI-forskning, en whistleblower om AI i amerikansk flyveledelse, en test der viser, at agent-softwaren betyder noget, GitHub finder gammel kryptering, Metas åbne Muse Glimmer 1.5, og en model der tager noter og lukker bogen."
date: 2026-12-20 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "birch-and-swinnerton-dyer-conjecture", from: 1, more: ["proof-assistant", "open-weight"] }
today:
  - { t: "OpenAI siger, at dens AI har bevist Birch og Swinnerton-Dyers formodning, et millionproblem.", why: "Alle, der er nysgerrige på, hvor langt AI-matematik er nået." }
  - { t: "Udviklere protesterer mod Anthropics grænser for AI-forskning med Claude.", why: "Folk, der bruger Claude til at bygge eller træne AI-modeller." }
  - { t: "En amerikansk flyveleder siger, at et AI-værktøj forvirrer kollegerne.", why: "Alle, der flyver, og alle, der bruger AI i kritisk arbejde." }
  - { t: "En test fra Hugging Face viser, at agent-softwaren ændrer prisen mere end scoren.", why: "Udviklere, der vælger en kodeagent til åbne modeller." }
  - { t: "GitHubs AI Scan finder nu svag og gammel kryptering i din kode.", why: "Teams, der forbereder sig på kvantesikker kryptering." }
other_lang_url: /2026/12/20/
items:
  - { n: 1, anchor: "openai-bsd-rank", signal: big, tracks: [general], min: 2, source: official, number: "1 million dollar", number_label: "i præmie for hvert millenniumproblem, hvis beviset holder", topic: research, why: "Holder beviset, flytter det langsomme i matematik sig fra at finde beviser til at tjekke dem." }
  - { n: 2, anchor: "anthropic-research-backlash", signal: worth, tracks: [build, general], min: 1.5, source: reported, topic: model, why: "Når ét firma bestemmer, hvad dets model må hjælpe med, sætter det regler for mange udvikleres arbejde." }
  - { n: 3, anchor: "faa-smart-whistleblower", signal: worth, tracks: [general], min: 1, source: reported, topic: news, why: "En AI-rådgiver hjælper kun, hvis folk stoler på den, og i flyveledelse koster mistillid tid." }
  - { n: 4, anchor: "harness-leaderboard", signal: worth, tracks: [build], min: 1, source: official, topic: agent, why: "Med samme model kan den billigste agent-software spare penge uden at give dårligere resultater." }
  - { n: 5, anchor: "github-ai-scan-crypto", signal: quick, tracks: [build], min: 0.5, source: official, topic: security, why: "At finde gammel kryptering er første skridt mod kvantesikker kode." }
  - { n: 6, anchor: "muse-glimmer-1-5", signal: worth, tracks: [build, europe], min: 1, source: official, topic: open, why: "En gratis model, der kører på en hjemmecomputer, kan nu lave rigtigt agentarbejde, så dine filer bliver hos dig." }
  - { n: 7, anchor: "closed-book-thinking", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Lange dokumenter bliver billigere at tænke over, når modellen holder op med at genlæse det, den ikke længere skal bruge." }
---

### 1. OpenAI siger, at dens AI har løst et af matematikkens millionproblemer {#openai-bsd-rank}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">2 min</span></p>
<div class="number"><b>1 million dollar</b><span>i præmie for hvert millenniumproblem, hvis beviset holder</span></div>

<p class="short"><span>Kort fortalt</span>OpenAI har lagt artikler ud, skrevet af firmaets AI, som hævder at bevise Birch og Swinnerton-Dyers formodning, et af de berømte millenniumproblemer. En computer har tjekket en del af beviset, men ingen matematiker har bekræftet det endnu.</p>

I 2000 udpegede Clay Mathematics Institute syv af matematikkens sværeste åbne problemer og satte 1 million dollar på hvert. Kun ét er løst siden. Birch og Swinnerton-Dyers formodning er et af de seks tilbage (se Forklaret). Den stiller et spørgsmål, der lyder enkelt: hvor mange løsninger i brøker har en bestemt slags kurve?

Lørdag lagde OpenAI fire nye artikler i sin offentlige samling af matematik. En unavngiven intern model har skrevet dem. Tilsammen hævder de formodningens hovedudsagn for alle kurver af den slags. OpenAI siger, at det løser problemet i den form, præmien kræver. Den officielle beskrivelse, skrevet af Andrew Wiles, stiller netop den del som præmieopgaven.

Det er den tredje store påstand på en uge. Den 13. december skrev vi om OpenAIs påståede bevis for Riemann-hypotesen, og dagen efter kom Beals formodning. OpenAI siger, at modellen fik omkring 4.000 opgaver og i gennemsnit tænkte i tre timer pr. resultat.

Men en påstand er ikke et bevis endnu. OpenAI har tjekket kernen af argumentet i Lean, et program, der efterprøver hvert skridt. Alligevel har vi ikke fundet noget eksternt tjek af de filer. OpenAI kalder selv artiklerne "rå forskningsdata" og skriver, at de utjekkede dele kan have fejl. Beviset dækker heller ikke en stærkere udgave af formodningen. Eksperter plejer at bruge måneder på at læse et bevis som dette.

<div class="why"><b>Derfor er det vigtigt</b><p>Matematikere formulerede formodningen allerede i begyndelsen af 1960'erne. Holder beviset, flytter det langsomme i matematik sig fra at finde beviser til at tjekke dem. Indtil eksperterne har læst det, er det en imponerende påstand.</p></div>

Kilder: [github.com/openai/math](https://github.com/openai/math/blob/main/history.md) · <span class="tag tag-official">Officiel</span> · [github.com/openai/math (README)](https://github.com/openai/math) · <span class="tag tag-official">Officiel</span> · [github.com/openai/math (Lean-omfang)](https://github.com/openai/math/blob/main/lean/docs/386.md) · <span class="tag tag-official">Officiel</span> · [claymath.org](https://www.claymath.org/millennium-problems/) · <span class="tag tag-official">Officiel</span> · [claymath.org (problemet ved Wiles)](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. Udviklere protesterer mod Anthropics nye grænser for AI-forskning {#anthropic-research-backlash}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Anthropics plan om at stoppe Claude i at hjælpe med, hvordan AI-modeller bygges, har mødt hård kritik. En udvikler har endda skrevet en gratis softwarelicens, der kun udelukker Anthropic.</p>

I går skrev vi, at Anthropics næste Opus-model vil afvise arbejde med, hvordan store AI-modeller trænes. Anthropic siger, at bedre træningstricks spreder sig hurtigt og kan hjælpe nogen med at bygge farlige modeller.

Mange udviklere købte den ikke. TechCrunch skriver, at en ingeniør talte 374 reaktioner på nettet, og 291 var imod beslutningen. Epic Games-chefen Tim Sweeney sagde, at det "absolut ikke" er en sikkerhedsfunktion. Andre påpeger, at Anthropics egne forskningsmodeller ikke har de samme grænser. Kritikere som den amerikanske embedsmand David Sacks kalder det en måde at holde konkurrenterne nede på.

En protest gik længere. En udvikler udgav MITNC, en udgave af den populære MIT-licens, som lader alle bruge koden undtagen Anthropic. Den har allerede 2.700 stjerner på GitHub. Men den er ikke open source efter den gængse definition, og forfatteren skriver, at den ikke er juridisk rådgivning.

<div class="why"><b>Derfor er det vigtigt</b><p>Når ét firma bestemmer, hvad dets model må hjælpe med, sætter det regler for tusindvis af udviklere på én gang. 7am AI skrives med Claude, så vi gengiver kritikken lige så ligeud, som vi ville for ethvert andet firma.</p></div>

Kilder: [techcrunch.com](https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/) · <span class="tag tag-reported">Rapporteret</span> · [github.com/the-shop/mitnc](https://github.com/the-shop/mitnc) · <span class="tag tag-official">Officiel</span> · [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. En amerikansk flyveleder siger, at et AI-værktøj forvirrer kollegerne {#faa-smart-whistleblower}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>En amerikansk flyveleder har fortalt Kongressen, at AI-værktøjet SMART giver råd, der strider mod lokale eksperters. Han siger, at det blev taget i brug for hurtigt.</p>

Flyveledelse er et af de job, hvor man er mest forsigtig med nye værktøjer. Derfor springer klagen i øjnene.

Flyvelederen Michael Rejent har sendt en whistleblower-indberetning til Kongressen. Den beskriver flere sager i efteråret, hvor SMARTs råd gik imod det, lokale eksperter sagde. Hans advokater siger, at værktøjet kan være nyttigt, men at det blev indført forhastet og giver ekstra arbejde. Samtidig vil chefen for luftfartsmyndigheden FAA lade AI overtage nogle opgaver, fx at holde øje med fly i stor højde.

Men indtil videre kender vi kun hans side. Historien kommer via NPR og The New York Times, og artiklen har intet svar fra FAA.

<div class="why"><b>Derfor er det vigtigt</b><p>En AI-rådgiver sparer kun tid, når folk stoler på den. Skal flyvelederne dobbelttjekke hvert forslag, giver værktøjet mere arbejde i stedet for mindre.</p></div>

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. En test fra Hugging Face viser, at agent-softwaren afgør prisen {#harness-leaderboard}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Hugging Face har testet 25 kodeagenter med de samme åbne modeller. De bedste scorede næsten ens, så den reelle forskel lå i pris og tid.</p>

En kodeagent består af to dele. Den ene er modellen, der tænker. Den anden er softwaren omkring den, som læser filer, kører kommandoer og vælger næste skridt. Den software kaldes en harness. De fleste tests sammenligner modeller, så det er svært at vide, hvor meget harnessen betyder.

Hugging Faces Harness Leaderboard måler netop det. Den kørte 25 harnesses med fem åbne modeller på to kodetests. De seks bedste løste mellem 51,7 % og 53,6 % af opgaverne, så de stod næsten lige. Blandt dem var LM Studios Bionic den billigste med 0,096 dollar pr. forsøg.

Men tallene kommer fra LM Studios eget indlæg om resultatet, og kun åbne modeller blev testet. Med en stærkere model kan rækkefølgen se anderledes ud.

<div class="why"><b>Derfor er det vigtigt</b><p>To biler med samme motor kan stadig bruge forskellig mængde brændstof. Når scorerne ligger så tæt, sparer den billigere agent-software penge uden at give dårligere resultater.</p></div>

Kilder: [lmstudio.ai](https://lmstudio.ai/blog/bionic-harness-leaderboard) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/spaces/harness-hub/harness-leaderboard) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 5. GitHubs AI Scan finder nu svag og gammel kryptering i din kode {#github-ai-scan-crypto}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">½ min</span></p>

GitHubs AI Scan advarer nu om svag kryptering og om ældre kryptering, der bør gennemgås før et skifte til kvantesikre metoder. Funktionen er i offentlig preview for offentlige repositories og betalende sikkerhedskunder. GitHub kalder den et udgangspunkt, ikke en komplet liste. Alligevel får teams et første kort over, hvad der skal skiftes ud.

Kilde: [github.blog](https://github.blog/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Metas åbne Muse Glimmer 1.5 er bygget til at køre på en hjemmecomputer {#muse-glimmer-1-5}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Meta har udgivet Muse Glimmer 1.5, en gratis model, der kan læse tekst, billeder og video. En komprimeret udgave er beregnet til hjemmecomputere med 24 eller 32 GB hukommelse.</p>

Små åbne modeller (se Forklaret) har været gode til chat, men svage som agenter. Den første Muse Glimmer fra august scorede kun 4,4 på DeepSWE, en svær test for kodeagenter.

Version 1.5 er et stort skridt. Meta siger, at den scorer 74,1 på samme test. Artificial Analysis, en uafhængig testgruppe, kalder den den bedste åbne model under 40 milliarder parametre. Den har licensen Apache 2.0, så firmaer må bruge den frit. Ollama tilføjede den lørdag.

Men 74,1 er Metas eget tal. Modellen skriver også mange flere tokens pr. opgave end før, så hvert job tager længere tid.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu har rigtigt agentarbejde mest krævet, at man betalte for en model i skyen. En gratis model, der klarer det på en hjemmecomputer, betyder, at din kode og dine filer kan blive på din egen maskine.</p></div>

Kilder: [huggingface.co](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/articles) · <span class="tag tag-reported">Rapporteret</span> · [github.com/ollama](https://github.com/ollama/ollama/releases) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### En model, der tager noter og lukker bogen, tænker hurtigere {#closed-book-thinking}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Forskere har lært AI-modeller at skrive de fakta ned, de skal bruge fra et langt dokument, og så holde op med at kigge i det. I deres test tog tænkningen en brøkdel af den sædvanlige tid.</p>

Når en AI-model ræsonnerer over et langt dokument, kigger den tilbage på hele dokumentet for hvert nyt ord, den skriver. Det gør lange rapporter, kontrakter og kodebaser langsomme og dyre, også efter at modellen har fundet det, den skal bruge.

Det har forskerne lavet om på. Modellen kopierer først de nyttige fakta over i korte noter. Så skjules dokumentet, og modellen kigger kun i sine noter. Træningen belønner modellen for at gemme det, svaret kræver. På den åbne model Qwen3.6-27B tog skrivetrinnet 0,17 gange så lang tid som almindelig tænkning. Præcisionen var den samme eller bedre, også på Googles Gemma 4.

Men tiden er beregnet, ikke målt med stopur på en rigtig server. Koden er offentlig, så andre kan teste den.

<div class="why"><b>Derfor er det vigtigt</b><p>En studerende, der tager gode noter, behøver ikke genlæse hele bogen til hvert spørgsmål. Lærer modellerne samme vane, bliver lange dokumenter meget billigere at arbejde med.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.28085) · <span class="tag tag-official">Officiel</span>
{: .sources}
