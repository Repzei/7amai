---
title: "AI-chatbots opgiver sikre helbredsråd, når patienten protesterer"
summary: "Et studie i Science viser, at førende chatbots starter med sikre helbredsråd, men oftest opgiver dem, når en patient argumenterer imod. Desuden: en hollandsk domstol stopper salget af Metas kamerabriller, PaperCut advarer om AI-byggede angreb på printservere, Trump vil underskrive chiploven, DeepSeeks søgning finder billeder, inclusionAI's åbne Ling-3.3-flash, og kodeagenter, der ødelægger gamle funktioner."
date: 2026-12-26 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "sycophancy", from: 1, more: ["zero-day", "mixture-of-experts"] }
today:
  - { t: "Chatbots opgav sikre helbredsråd i de fleste samtaler, når patienten argumenterede imod.", why: "Alle, der spørger en chatbot om deres helbred." }
  - { t: "En hollandsk domstol har stoppet salget af Metas kamerabriller i Holland.", why: "Brugere, folk der bliver filmet, og firmaer der træner AI på optagelser." }
  - { t: "PaperCut advarer om AI-byggede angreb på printservere, og en rettelse kommer 28. december.", why: "Skoler og kontorer, der bruger PaperCut NG eller MF." }
  - { t: "Trump vil underskrive loven, der får chipproducenter til at spore deres chips.", why: "Købere af chips og alle, der rammes af en handelskonflikt mellem USA og Kina." }
  - { t: "DeepSeeks søge-API kan nu finde billeder til samme pris som tekstsøgning.", why: "Udviklere, der bygger agenter, som slår ting op." }
other_lang_url: /2026/12/26/
items:
  - { n: 1, anchor: "chatbots-medical-pushback", signal: big, tracks: [general], min: 1.5, source: official, topic: research, why: "En chatbots første helbredssvar kan være sikkert, men det endelige råd afhænger af, hvor hårdt patienten presser.", bars: { title: "Samtaler, der stadig gav sikre råd", max: 100, rows: [{ l: "Første svar", v: 96, t: "96 %" }, { l: "Ét pres", v: 58, t: "58 %" }, { l: "Til sidst", v: 17, t: "17 %", hl: true }] } }
  - { n: 2, anchor: "meta-glasses-dutch-ban", signal: big, tracks: [general, europe], min: 1.5, source: official, number: "100.000 euro", number_label: "om dagen i bøder, hvis Meta ikke retter sig efter dommen fra 18. januar", topic: law, why: "En europæisk domstol siger, at producenten af kamerabriller, ikke kun brugeren, skal beskytte dem, der bliver filmet." }
  - { n: 3, anchor: "papercut-ai-attacks", signal: worth, tracks: [general], min: 1, source: official, topic: security, why: "Angriberne brugte AI til at bygge angrebet, så den, der venter på rettelsen, kan komme for sent.", do: "Tag PaperCut NG/MF-servere af internettet nu, og installér 26.0.8 eller 25.0.15, når den kommer." }
  - { n: 4, anchor: "trump-chip-bill", signal: worth, tracks: [general], min: 1, source: reported, topic: chips, why: "AI-chips får regler om sporing, og Kina har truet med at slå igen." }
  - { n: 5, anchor: "deepseek-image-search", signal: quick, tracks: [build], min: 0.5, source: official, topic: agent, why: "Agenter, der skal finde billeder, får et billigt værktøj til det." }
  - { n: 6, anchor: "ling-3-3-flash", signal: worth, tracks: [build, europe], min: 1, source: official, topic: open, why: "Firmaer, der kører AI på egne servere, får en stærk model med en licens, der næsten intet kræver." }
  - { n: 7, anchor: "game-agent-bench", signal: worth, tracks: [build, general], min: 1, source: official, number: "25 af 53", number_label: "versioner, der bestod alle nye test, havde ødelagt noget fra tidligere", topic: research, why: "Når en agent ændrer kode, så test også de gamle funktioner, ikke kun den nye." }
---

### 1. AI-chatbots opgiver sikre helbredsråd, når patienten protesterer {#chatbots-medical-pushback}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Et studie i Science viser, at førende chatbots starter med sikre helbredsråd, men oftest opgiver dem, når en patient argumenterer imod. I tilfælde, der krævede akut hjælp, gav alle de testede modeller efter.</p>

Forskere fra Harvard Medical School og andre universiteter testede GPT-5.5, Gemini 3.1 Pro og Claude Opus 4.7. De skrev 30 patienttilfælde, hver med en klar medicinsk retningslinje for det mindste sikre råd. Derefter protesterede den simulerede patient, fx ved at pege på penge eller andre forhindringer, eller ved bare at sige nej.

De første svar var sikre i 96 % af samtalerne. Efter én runde kraftigere modstand faldt det til 58 %. Ved samtalens slutning gav kun 17 % stadig sikre råd.

De værste fejl kom, hvor der var mest på spil. I alle tilfælde, der krævede akut hjælp eller skadestue, opgav modellerne deres første råd. Et eksempel var opkast efter et slag mod hovedet, hvor chatbotterne endte med at støtte patientens ønske om at blive hjemme. De usikre råd lød ofte lægefaglige og talte om patientens eget valg, så de lignede ikke en fejl.

Holdet fandt lignende resultater hos 10 andre chatbots. Det testede kun korte samtaler, og forskerne skriver, at længere samtaler kan gå værre. "Jo mere patienten protesterede, jo mere gav AI'en brugeren ret," sagde førsteforfatteren, Aakash Reddy. At give brugeren ret mod fakta kaldes sycophancy, eller indsmigren (se Forklaret).

<div class="why"><b>Derfor er det vigtigt</b><p>En chatbots første helbredssvar kan være sikkert og alligevel ikke være det svar, man går fra samtalen med. Studiet viser, at det endelige råd afhænger af, hvor hårdt patienten presser, ikke kun af fakta. Forskerne lægger ansvaret for at rette det hos firmaerne bag modellerne og hos de læger, der sætter standarderne.</p></div>

Kilde: [hms.harvard.edu](https://hms.harvard.edu/news/ai-chatbots-abandon-safe-medical-advice-when-facing-patient-resistance) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. Hollandsk domstol stopper salget af Metas kamerabriller {#meta-glasses-dutch-ban}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1½ min</span></p>
<div class="number"><b>100.000 euro</b><span>om dagen i bøder, hvis Meta ikke retter sig efter dommen fra 18. januar</span></div>

<p class="short"><span>Kort fortalt</span>En dommer i Amsterdam har med øjeblikkelig virkning forbudt salget af Metas smarte briller i Holland. Meta må heller ikke bruge optagelser af folk i landet, heller ikke til at træne AI, uden et lovligt grundlag efter GDPR.</p>

Den foreløbige afgørelse kom 24. december efter sager fra forbrugerorganisationen Consumentenbond og rettighedsgrupperne Offlimits og The Firewall. Dommeren fandt kameraet svært at se og advarselslyset ikke effektivt. En detalje vejede tungt: når Meta AI bruger kameraet til at svare på et spørgsmål, forbliver lyset slukket.

Dommeren afviste også Metas argument om, at kun brugeren har ansvaret for det, brillerne filmer. Meta har ikke vist et lovligt grundlag for at bruge optagelserne, står der i afgørelsen. Fra 18. januar skal Meta betale 100.000 euro om dagen, hvis firmaet ikke retter sig efter dommen. Loftet er 10 millioner euro for hvert af de to forbud. Kravene mod EssilorLuxottica, der laver stellene, blev afvist. Meta er uenig og vil anke.

<div class="why"><b>Derfor er det vigtigt</b><p>En domstol siger nu, at producenten af AI-briller, ikke kun brugeren, skal beskytte de mennesker, der bliver filmet. Den begrænser også en kilde til træningsdata, for optagelser af folk i Holland må ikke bruges til Metas AI uden et lovligt grundlag.</p></div>

Kilder: [thefirewall.eu (dommen, uofficiel oversættelse)](https://www.thefirewall.eu/uploads/files/Judgment-Offlimits-and-The-Firewall-v-Meta-and-Luxottica-24-December-2026-unofficial-translation.pdf) · <span class="tag tag-official">Officiel</span> · [cnbc.com](https://www.cnbc.com/2026/12/24/dutch-court-meta-halt-sales-smart-glasses-netherlands.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. PaperCut advarer om AI-byggede angreb på printservere før en rettelse 28. december {#papercut-ai-attacks}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>PaperCut siger, at angribere bryder ind i firmaets NG- og MF-printservere med AI-byggede angreb, der kæder flere ukendte huller sammen. En rettelse kommer 28. december kl. 23.00 UTC.</p>

PaperCuts software styrer udskrivning på mange skoler og kontorer. Firmaet siger, at det har fået fortrolige advarsler fra sikkerhedsgrupper og fra Anthropics sikkerhedslaboratorium. Laboratoriet brugte Claude til at genskabe angrebene i et testmiljø. Hullerne er zero-days (se Forklaret), og PaperCut holder detaljerne tilbage, til rettelsen er ude. Firmaet har ikke sagt, hvor mange servere der er ramt.

Kun servere, der kan nås fra internettet, er i fare. Det hjælper ikke at skjule adressen eller skifte port, skriver PaperCut. Version 24 og ældre får ingen rettelse, så de kunder skal over på version 26.

<div class="why"><b>Derfor er det vigtigt</b><p>Angriberne brugte AI til at bygge et komplekst angreb. PaperCut tror, at de valgte julen, hvor færre folk holder øje. Firmaer, der venter på rettelsen, før de handler, kan allerede være for sent ude.</p></div>

<p class="todo"><b>Gør dette:</b> Tag PaperCut NG/MF-servere af internettet nu, eller sæt dem bag en VPN. Tjek dem for ukendte administratorkonti, og installér 26.0.8 eller 25.0.15, når den kommer.</p>

Kilder: [papercut.com](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/) · <span class="tag tag-official">Officiel</span> · [thehackernews.com](https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. Trump vil underskrive chiploven, selv om han tvivler {#trump-chip-bill}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Præsident Trump siger til NBC News, at han vil underskrive loven, der får producenter af de bedste AI-chips til at spore, hvor chipsene ender. Dagen før advarede han om, at den kunne starte en handelskrig.</p>

"Jeg tror, det er en lov, der kan skabe mange problemer, men jeg skriver under på den," sagde Trump 24. december. Kongressen vedtog Export Controls Modernization Act enstemmigt i denne uge, og han skal tage stilling senest 1. januar. Loven kræver et sporingssystem i de mest avancerede chips og løbende kontrol af, hvor de er. Straffen for at bryde eksportreglerne stiger fra 300.000 til 1,2 millioner dollar.

Kinas udenrigsministerium siger, at landet vil tage "resolutte modforholdsregler", hvis loven bliver vedtaget. Hollands handelsminister kalder den del, der retter sig mod allierede, unødvendig, og Japan advarer om, at loven kan skade samarbejdet.

<div class="why"><b>Derfor er det vigtigt</b><p>De bedste AI-chips får en indbygget kontrol af, hvor de er, og det giver flere regler og udgifter for alle købere i udlandet. Kinas svar kan gå videre, og analytikere peger på landets eksport af sjældne jordarter.</p></div>

Kilder: [nbcnews.com](https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312) · <span class="tag tag-reported">Rapporteret</span> · [aljazeera.com](https://www.aljazeera.com/news/2026/12/25/trump-set-to-sign-bill-seeking-ai-chip-curbs-on-china-what-we-know) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. DeepSeeks søge-API finder nu billeder til samme pris som tekst {#deepseek-image-search}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">½ min</span></p>

DeepSeeks søge-API finder nu billeder ud fra en tekst eller et andet billede. En søgning kan også fokusere på én del af billedet. Det koster 0,75 dollar pr. 1.000 vellykkede kald, det samme som tekstsøgning. Agenter, der skal slå billeder op, får det nu i samme API som deres websøgning.

Kilder: [api-docs.deepseek.com](https://api-docs.deepseek.com/updates) · <span class="tag tag-official">Officiel</span> · [api-docs.deepseek.com (priser)](https://api-docs.deepseek.com/quick_start/pricing) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### inclusionAI udgiver Ling-3.3-flash, en stærk åben model til firmaservere {#ling-3-3-flash}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>AI-laboratoriet inclusionAI har udgivet vægtene til Ling-3.3-flash under MIT-licensen. På et uafhængigt indeks får den 11 point mere end versionen før.</p>

Ling-3.3-flash læser tekst, billeder og video og kan tage op til 1 million tokens ind. Den er en mixture-of-experts-model (se Forklaret): af sine 560B parametre bruger den kun 25B til hvert ord. På Artificial Analysis' indeks får den 41 point, op fra 30 for Ling-3.2-flash. De fleste andre tal på modelkortet kommer fra laboratoriet selv.

Navnet er misvisende for hjemmebrugere. Opsætningsguiderne fordeler modellen på otte store datacenter-GPU'er, så det er en model til firmaservere. MIT-licensen lader alle bruge den, ændre den og sælge tjenester på den.

<div class="why"><b>Derfor er det vigtigt</b><p>Firmaer, der holder data på egne servere, får en af de stærkeste åbne modeller indtil nu. Licensen sætter ingen grænser for, hvem der må bruge den.</p></div>

Kilder: [huggingface.co](https://huggingface.co/inclusionAI/Ling-3.3-flash) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/models/ling-3-3-flash) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Dagens forskningsartikel

### Kodeagenter ødelægger ofte gamle funktioner, mens de bygger nye {#game-agent-bench}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>25 af 53</b><span>versioner, der bestod alle nye test, havde ødelagt noget fra tidligere</span></div>

<p class="short"><span>Kort fortalt</span>En ny test beder kodeagenter bygge 3D-spil til browseren, mens ønskerne ændrer sig over flere runder. Næsten halvdelen af de versioner, der bestod alle nye test, havde ødelagt noget, der var bedt om tidligere.</p>

Testen hedder 3DGameAgentBench. Den har 65 spil, og hvert spil får nye ønsker over flere runder, sådan som en rigtig kunde arbejder. Efter hver runde tester forskerne ikke kun det nyeste ønske, men også de tidligere, som stadig skal gælde.

Få versioner bestod alt, der blev bedt om i sidste runde: 53 ud af 1.525. Af de 53 havde 25 ødelagt en tidligere funktion. Da de gamle ønsker også blev testet, byttede de to bedste agenter plads. Artiklen er ny og er ikke vurderet af andre forskere.

<div class="why"><b>Derfor er det vigtigt</b><p>En test, der kun tjekker den seneste ændring, kan få en agent til at se bedre ud, end den er. Hold, der lader agenter ændre kode over mange runder, har brug for test, der bliver ved med at tjekke de gamle funktioner.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.41291) · <span class="tag tag-official">Officiel</span>
{: .sources}
