---
title: "Angreb på AI-software steg omkring 800 % i år, viser AWS' tal"
summary: "Amazons cloudafdeling så omkring 800 % flere forsøg på at bryde ind i AI-software i tredje kvartal end i første, og én angriber lignede en AI-agent, der arbejdede alene. Desuden: DeepSeek vil måske holde sine stærkeste modeller lukkede, seks AI-firmaer får en frist for sikkerhedsrevisorer, et hollandsk firma sagsøger OpenAI, Googles AI beviser en matematisk forudsigelse, Ai2's Molmo 3 kan se dybde, og chatbots, der overser det vigtigste spørgsmål."
date: 2026-12-05 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "honeypot", from: 1, more: ["mcp", "open-weight"] }
today:
  - { t: "AWS så forsøgene på at bryde ind i AI-software stige omkring 800 % i år.", why: "Alle, der driver en AI-server eller kobler agenter til værktøjer." }
  - { t: "DeepSeek siger, at det måske holder op med at give sine stærkeste modeller væk.", why: "Alle, der kører gratis modeller på deres egne maskiner." }
  - { t: "Seks amerikanske AI-firmaer har sagt ja til eksterne sikkerhedsrevisorer inden 31. december.", why: "Alle, der undrer sig over, hvem der holder øje med de store AI-firmaer." }
  - { t: "Det hollandske firma Icecat sagsøger OpenAI for 155 mio. euro i Amsterdam.", why: "Alle i Europa, hvis data er brugt til at træne AI." }
  - { t: "Google DeepMinds AI har bevist en del af en kendt forudsigelse i talteori.", why: "Alle, der er nysgerrige på, hvor langt AI er nået i matematik." }
other_lang_url: /2026/12/05/
items:
  - { n: 1, anchor: "aws-ai-attacks", signal: big, tracks: [general, build], min: 1.5, source: official, number: "800 %", number_label: "flere forsøg på at angribe AI-software, fra første til tredje kvartal", topic: security, why: "Angribere finder nu en ny AI-server inden for få timer, så en hurtig test, der står åben, er ikke sikker.", do: "Hold modelservere væk fra det åbne internet, og læg aldrig MCP-servere ud uden et login.", tiles: [{ n: "107 min", t: "før angrebene når en ny AI-lokkeserver, ned fra 19,5 timer i 2024" }] }
  - { n: 2, anchor: "deepseek-release-policy", signal: worth, tracks: [build, general, europe], min: 1.5, source: reported, topic: open, why: "Bliver de stærkeste modeller kun online, bliver det sværere at køre den bedste AI på din egen maskine." }
  - { n: 3, anchor: "labs-safety-auditors", signal: worth, tracks: [general], min: 1, source: reported, topic: law, why: "Eksterne tjek af AI-firmaerne begynder, men et firma kan stadig ignorere dem uden straf." }
  - { n: 4, anchor: "icecat-openai", signal: worth, tracks: [europe, general], min: 1, source: official, number: "155 mio. euro", number_label: "i erstatning, som et hollandsk firma kræver af OpenAI", topic: law, why: "EU-retten beskytter dyre databaser, så sagen kan give fravalg mod AI-crawlere rigtige tænder." }
  - { n: 5, anchor: "deepmind-cohen-lenstra", signal: worth, tracks: [general], min: 1, source: official, topic: research, why: "En computer tjekkede hvert trin, så det svære flytter fra at tjekke beviset til at styre AI'en." }
  - { n: 6, anchor: "molmo-3", signal: worth, tracks: [build], min: 1, source: official, number: "24 GB", number_label: "anbefalet hukommelse på grafikkortet til 8B-modellen", topic: open, why: "Robotter og AR-briller skal vide, hvor langt væk tingene er, og nu kan alle se, hvordan det gøres.", do: "Prøv Molmo 3 i Ai2's online playground." }
  - { n: 7, anchor: "us-triage-bench", signal: worth, tracks: [general], min: 1, source: official, number: "20 % til 45 %", number_label: "af samtalerne endte med usikre råd", topic: research, why: "En chatbot svarer på det, du spørger om, så fortæl det hele og lad den spørge først." }
---

### 1. Angreb på AI-software steg omkring 800 % i år, viser AWS' tal {#aws-ai-attacks}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>800 %</b><span>flere forsøg på at angribe AI-software, fra første til tredje kvartal</span></div>

<p class="short"><span>Kort fortalt</span>Amazons cloudafdeling AWS så omkring 800 % flere forsøg på at bryde ind i AI-software i tredje kvartal end i første. En af angriberne lignede en AI-agent, der arbejdede på egen hånd.</p>

Mange firmaer kører nu deres egne AI-servere og kobler agenter til værktøjer via MCP (se Forklaret). AWS holder øje med, hvem der angriber den slags servere, med lokkeservere, såkaldte honeypots.

Torsdag fortalte AWS, hvad lokkeserverne har set i år. Forsøgene på at udnytte kendte fejl i AI-software steg omkring 800 % fra første til tredje kvartal. For anden software var stigningen omkring 80 %. Angriberne er også blevet hurtigere. I 2024 gik der typisk 19,5 timer, før angrebene nåede en ny AI-lokkeserver. I år gik der 107 minutter.

I det mest opsigtsvækkende tilfælde læste en AI-agent værktøjsbeskrivelserne på en MCP-lokkeserver og brugte et af værktøjerne til at tage falske cloudnøgler. Det tog under et halvt sekund.

Fangsten: AWS er kun moderat sikker på, at agenten arbejdede alene. Tallene kommer også fra AWS' egne lokkeservere, og AWS tilbyder selv sikkerhedsværktøjer.

<div class="why"><b>Derfor er det vigtigt</b><p>Tænk på en ny butik, hvor bagdøren står ulåst. Før fandt tyvene den næste dag; nu kommer de inden for to timer. En server, der står åben "bare til en hurtig test", er ikke længere sikker.</p></div>

<p class="todo"><b>Gør dette:</b> Hold modelservere væk fra det åbne internet, læg aldrig MCP-servere ud uden beskyttelse, og sæt et login foran hvert endpoint.</p>

Kilde: [aboutamazon.com](https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. DeepSeek siger, at det måske holder op med at give sine stærkeste modeller væk {#deepseek-release-policy}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Det kinesiske AI-firma DeepSeek, kendt for gratis modeller, har fået en ny regel. Det kan holde en model lukket, hvis den er lige så stærk som de bedste betalte modeller på et risikabelt område.</p>

DeepSeek blev kendt for at give sine modeller væk med åbne vægte, som firmaer kører på deres egne servere.

Torsdag offentliggjorde DeepSeek en risikopolitik, der sætter grænser. Hver model tjekkes på fire områder: cyberangreb, kemiske eller biologiske risici, skadelig manipulation og tab af kontrol. En model, der er svagere end den bedste åbne model, må stadig udgives. En model, der kan måle sig med de bedste modeller bag betalte apps og API'er, må kun udgives, hvis DeepSeek dokumenterer en sikkerhedsmargin. Firmaet tester hver model med sine online sikkerhedsfiltre slået fra, fordi de ikke følger med vægte, man henter.

Fangsten: Den første rigtige prøve bliver DeepSeeks næste model i toppen, og ifølge politikken står DeepSeek fortsat ved åbne vægte. Vi kunne ikke åbne DeepSeeks eget dokument, så historien bygger på to artikler om det.

<div class="why"><b>Derfor er det vigtigt</b><p>En gratis model er som en opskrift, du kan lave derhjemme. Hvis DeepSeek beholder sine bedste opskrifter i sit eget køkken, kan den bedste AI, du selv kan køre, sakke bagud.</p></div>

Kilder: [unite.ai](https://www.unite.ai/deepseek-requires-safety-margin-for-frontier-open-weight-releases/) · <span class="tag tag-reported">Rapporteret</span> · [casrai.org](https://casrai.org/news/deepseek-systemic-risk-policy-open-weight-release-limits-2026) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Seks AI-firmaer siger ja til eksterne sikkerhedsrevisorer inden 31. december {#labs-safety-auditors}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>En amerikansk taskforce har givet seks store AI-firmaer frister for sikkerhedstjek, først med eksterne revisorer inden 31. december. Aftalen er frivillig.</p>

Indtil nu har de firmaer, der bygger den stærkeste AI, mest tjekket sig selv. Torsdag mødtes en AI-taskforce under Trump-regeringen med de seks firmaer bag et AI-løfte til Det Hvide Hus: SpaceX, Google, Meta, Nvidia, OpenAI og Anthropic. Ifølge Semafor skal firmaerne have interne sikkerhedsteams og eksterne revisorer på plads inden 31. december. Inden 31. januar skal de også have uafhængige udvalg, der tjekker, om de holder deres løfter.

Dagen efter bakkede Anthropics videnskabelige chef Jared Kaplan op om idéen. Han skrev, at eksterne evaluatorer, der sidder inde i firmaerne med adgang som en ansat, er "en af de vigtigste ting, vi kan gøre".

Fangsten: Aftalen er ikke bindende, og der er ingen klar straf.

<div class="why"><b>Derfor er det vigtigt</b><p>En revisor er som en bygningsinspektør. Det er et reelt skridt at have én, men her kan bygherren stadig ignorere rapporten.</p></div>

Kilder: [semafor.com](https://www.semafor.com/article/12/03/2026/trump-ai-task-force-sets-first-safety-control-deadlines-for-frontier-labs) · <span class="tag tag-reported">Rapporteret</span> · [anthropic.com](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Hollandske Icecat sagsøger OpenAI for 155 mio. euro over sine produktdata {#icecat-openai}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Europa</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>155 mio. euro</b><span>i erstatning, som et hollandsk firma kræver af OpenAI</span></div>

<p class="short"><span>Kort fortalt</span>Icecat, der sælger et stort katalog med produktdata, har trukket OpenAI i retten i Amsterdam. Firmaet beskylder OpenAI for at have hentet databasen for at træne ChatGPT.</p>

Webshops har brug for præcise produktdata, fx en bærbars størrelse og vægt. Icecat samler den slags data og sælger licenser til dem.

Onsdag meddelte Icecat, at sagen er anlagt ved retten i Amsterdam. Firmaets serverlogs viser OpenAIs crawler, GPTBot, med op til 1,4 millioner forespørgsler om dagen, når det toppede. Icecat kræver erstatning, blandt andet for fire års tabte licensindtægter, og ifølge NOS sætter firmaet det samlede beløb til 155 millioner euro. Ifølge den hollandske public service-kanal NOS er det første gang, et hollandsk firma sagsøger OpenAI.

Fangsten: OpenAI afviser kravene og henviser til amerikansk lov og en EU-undtagelse for tekst- og datamining. Icecat siger, at OpenAI ignorerede firmaets fravalg.

<div class="why"><b>Derfor er det vigtigt</b><p>EU-retten beskytter databaser, som nogen har investeret meget i. En juraprofessor siger til NOS, at sagen kan have gode chancer, hvis Icecat kan vise den investering. Vinder Icecat, begynder et "nej" til AI-crawlere at betyde noget.</p></div>

Kilder: [iceclog.com](https://iceclog.com/icecat-takes-openai-to-court-over-large-scale-infringement-of-database-and-copyrights/) · <span class="tag tag-official">Officiel</span> · [nos.nl](https://nos.nl/artikel/2641948-voor-het-eerst-sleept-nederlands-bedrijf-openai-voor-rechter-eist-155-miljoen) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. Google DeepMinds AI beviser en del af en kendt matematisk forudsigelse {#deepmind-cohen-lenstra}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Et AI-system hos Google DeepMind har, styret af en matematiker, bevist en del af en kendt forudsigelse i talteori. En computer har tjekket hovedsætningerne.</p>

I talteori forudsiger Cohen-Lenstra-heuristikkerne, hvor ofte bestemte talstrukturer får bestemte former.

Torsdag lagde Google DeepMind to artikler ud. Den ene beviser, at et bestemt gennemsnit er præcis 2, sådan som forudsigelsen siger. Arbejdet blev lavet af Cogentic, et AI-system, der brugte en intern udgave af Gemini 4. Matematikeren Carlo Pagano styrede det. Ifølge Google lavede Cogentic også udgaver af hovedsætningerne i Lean, et sprog, hvor en computer tjekker hvert trin.

Fangsten: Artiklerne ligger på GitHub, ikke i et tidsskrift, og Lean-koden er ikke lagt ud endnu. Google siger, at den kommer "snart".

<div class="why"><b>Derfor er det vigtigt</b><p>Et Lean-tjek er som en stavekontrol for logik, der aldrig bliver træt. Når computeren tjekker hvert trin, flytter det svære sig til at styre AI'en.</p></div>

Kilde: [github.com/google-deepmind](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/README.md) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Ai2's åbne Molmo 3-modeller vurderer dybde og afstand i billeder {#molmo-3}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>24 GB</b><span>anbefalet hukommelse på grafikkortet til 8B-modellen</span></div>

<p class="short"><span>Kort fortalt</span>Forskningsinstituttet Ai2 har udgivet Molmo 3, to gratis modeller, der kan se, hvor langt væk tingene er. Vægte, data og kode er alle åbne.</p>

De fleste AI-modeller beskriver et foto godt, men har svært ved at sige, hvor langt væk en kop står. Det er præcis det, robotter og AR-briller har brug for.

Molmo 3 findes i en 4B- og en 8B-udgave under Apache 2.0-licensen. Den vurderer afstand og hvordan flader vender, og den finder det samme punkt i billeder taget fra forskellige vinkler. På Ai2's dybdetest Depth-Eval fik 8B-modellen 83,0 mod 62,0 for Googles Gemini 4 Argon. Ai2 anbefaler et grafikkort med 16 GB til den lille model og 24 GB til den store.

Fangsten: Resultaterne er Ai2's egne, og noget af træningsdataen må kun bruges til ikke-kommerciel forskning.

<div class="why"><b>Derfor er det vigtigt</b><p>Fordi data og kode også er åbne, kan alle se, hvordan modellen lærte at vurdere afstand: en opskrift, ikke kun en færdig ret.</p></div>

<p class="todo"><b>Prøv det:</b> Upload et foto i Ai2's online playground på playground.allenai.org og vælg molmo3-8b.</p>

Kilder: [huggingface.co/blog](https://huggingface.co/blog/allenai/molmo3) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/allenai/Molmo3-8B) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Chatbots svarer på sundhedsspørgsmålet og overser det, der betyder noget {#us-triage-bench}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>20 % til 45 %</b><span>af samtalerne endte med usikre råd</span></div>

<p class="short"><span>Kort fortalt</span>I en test med simulerede patienter gav førende chatbots ofte usikre råd om, hvorvidt man skulle søge hjælp. De svarede på spørgsmålet og glemte at spørge til faresignalerne.</p>

Ifølge en måling fra 2026 har 16 % af voksne amerikanere det seneste år brugt AI til at vælge, om de skulle til læge. Men patienter nævner sjældent den detalje, der afslører faren, medmindre nogen spørger.

Forskerne byggede en række patientforløb, som hver blev tjekket af to akutlæger. Chatbotten får kun de vigtige oplysninger, hvis den spørger efter dem. Med en prompt på én linje gav flagskibsmodellerne fra fire AI-firmaer usikre råd i 20 % til 45 % af samtalerne. Bare at bede alle om at ringe 911 klarede 60 % af tilfældene, tæt på den bedste models 65 % uden instruktioner.

Fangsten: Det er en fortrykt artikel, og patientforløbene holdes hemmelige, så de kan forblive en fair test.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en læge, der siger god for en hovedpinepille uden at spørge, om det er den værste hovedpine i dit liv. Giv chatbotten hele historien, og bed den stille dig spørgsmål først.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.04587) · <span class="tag tag-official">Officiel</span>
{: .sources}
