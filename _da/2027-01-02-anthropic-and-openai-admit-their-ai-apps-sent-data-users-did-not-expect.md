---
title: "Anthropic og OpenAI indrømmer, at deres AI-apps sendte data, brugerne ikke havde regnet med"
summary: "Anthropic siger, at Claude sendte chattitler til et firma mod svindel i to et halvt år, og OpenAI bekræfter, at ChatGPT Desktop sendte kodeændringer med analyse slået fra. Desuden: et sikkerhedsfirma siger, at dets egne agenter lagde en nøgletyv i dets scanner, Zapier siger, at uvedkommende læste kundedata i flere måneder, cyberangreb lukker netbank i Italien, Arcees to store åbne basismodeller, og hvad et komprimeret sikkerhedsfilter overser."
date: 2027-01-02 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "telemetry", from: 1, more: ["supply-chain-attack", "quantization"] }
today:
  - { t: "Claude sendte chattitler til et antisvindelfirma i årevis, og OpenAI bekræfter fejlen i ChatGPT Desktop.", why: "Alle, der bruger Claude eller ChatGPT Desktop." }
  - { t: "ProjectDiscovery siger, at egne red team-agenter lagde en nøgletyv i en signeret Nuclei-udgave.", why: "Sikkerhedshold, der bruger Nuclei eller dets GitHub Action." }
  - { t: "Zapier siger, at uvedkommende læste kundedata og Zap-indstillinger fra marts til juli.", why: "Hold, der har skrevet nøgler direkte i Zap-trin." }
  - { t: "Et angreb på en italiensk bankleverandør lukker netbank for omkring fem millioner kunder.", why: "Bankkunder i Italien og fem andre europæiske lande." }
other_lang_url: /2027/01/02/
items:
  - { n: 1, anchor: "ai-apps-sent-data", signal: big, tracks: [general, build, europe], min: 2, source: official, number: "Juni 2024", number_label: "da Claude begyndte at sende chattitler til Sift", topic: security, why: "Begge apps sendte i måneder eller år data, som brugerne ikke havde grund til at forvente, og folk udefra måtte opdage det.", do: "Opdatér Claude-appen på mobilen, genstart Claude Desktop, og skift nøgler i Git-mapper åbnet i ChatGPT Desktop." }
  - { n: 2, anchor: "projectdiscovery-red-team-agents", signal: worth, tracks: [build], min: 1.5, source: reported, topic: agent, why: "Indtil ProjectDiscovery skifter signeringsnøglen, kan man ikke stole på en gyldig signatur på en Nuclei-skabelon alene.", do: "Kør nuclei -tv, og viser den v10.5.6, så slet code/probes/ og skift hemmeligheder på maskiner, der kørte den med -code." }
  - { n: 3, anchor: "zapier-looker-breach", signal: worth, tracks: [general, build], min: 1, source: official, topic: security, why: "Nøgler skrevet direkte i Zap-trin kan være læst for måneder siden og kan virke, til de bliver skiftet.", do: "Kør Zapiers Credential Cleanup Tool, og skift alle nøgler, der er skrevet i et Zap-trin." }
  - { n: 4, anchor: "european-banks-cyberattacks", signal: quick, tracks: [general, europe], min: 0.5, source: reported, topic: security, why: "Én fælles IT-leverandør kan lægge mange banker ned på én gang, mens AI-påstanden hviler på én udtalelse." }
  - { n: 5, anchor: "arcee-neo-base-models", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "Hold, der træner egne modeller, får endnu et stort udgangspunkt med åbne vægte." }
  - { n: 6, anchor: "quantized-safeguard-misses", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Gennemsnitlige scorer kan skjule de skadelige prompts, et komprimeret sikkerhedsfilter lukker igennem." }
---

### 1. Anthropic og OpenAI indrømmer, at deres AI-apps sendte data, brugerne ikke havde regnet med {#ai-apps-sent-data}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">Europa</span><span class="track">2 min</span></p>
<div class="number"><b>Juni 2024</b><span>da Claude begyndte at sende chattitler til Sift</span></div>

<p class="short"><span>Kort fortalt</span>Anthropic siger, at Claude sendte chattitler til et firma, der opdager svindel, i to et halvt år. OpenAI bekræfter, at ChatGPT Desktop sendte kodeændringer, selv med analyse slået fra.</p>

#### <span>1 af 2</span> Claude sendte chattitler til et antisvindelfirma
Anthropic skrev den 31. december, at firmaet ved en fejl havde sendt titler på chats, projekter og artefakter til Sift, et firma der opdager svindel. På nettet og i Claude Desktop stod det på fra juni 2024 til december 2026, på alle abonnementer. Titlerne er som regel korte resuméer, men de kan gentage en prompt ord for ord. Hele samtaler blev ikke sendt, siger Anthropic, men nogle sideadresser kunne indeholde prompt- eller søgetekst. I nogle tilfælde sendte mobilappen også placeringsdata.

Det var forskere udefra, der fandt fejlen først. David Bellamy offentliggjorde bevis for, at Claudes forespørgsler til Sift indeholdt hans chattitler i klartekst, skriver Gizmodo. Anthropic arbejder nu sammen med Sift om at slette dataene og gennemgår, hvad firmaet deler med alle andre leverandører. Teknologidirektøren har undskyldt offentligt. API'et, Claude Code i terminalen og Claude i Amazons, Googles og Microsofts skyer sendte ikke titler.

#### <span>2 af 2</span> OpenAI bekræfter fejlen i ChatGPT Desktop
I går skrev 7am AI om en forskers påstand om, at ChatGPT Desktop sender lokale kodeændringer, også med privatlivsindstillingerne slået fra. Nu har OpenAI bekræftet en fejl, der har stået på siden juni. Tibo Sottiaux, der leder kerneproduktet hos OpenAI, kaldte det "a pretty unfortunate mistake" på X. OpenAI har slået funktionen fra og er ved at slette dataene. Ifølge ham blev dataene ikke brugt, heller ikke til træning, og det kan ingen udefra tjekke. OpenAI gemte ingen oversigt over, hvad firmaet modtog, så det kan ikke sige til brugerne, hvilke filer der blev sendt.

<div class="why"><b>Derfor er det vigtigt</b><p>I begge tilfælde sendte apps i måneder eller år data, som brugerne ikke havde grund til at forvente. Det var folk udefra, der opdagede det. Brugere, der skrev følsomme ting i en chattitel eller havde nøgler i en Git-mappe, må nu stole på sletninger, de ikke selv kan tjekke.</p></div>

<p class="todo"><b>Gør dette:</b> Opdatér Claude-appen på mobilen til version 1.260709 eller nyere, genindlæs åbne Claude-faner, og genstart Claude Desktop. Skift nøgler i Git-mapper, du har åbnet i ChatGPT Desktop.</p>

Kilder: [support.claude.com](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) · <span class="tag tag-official">Officiel</span> · [gizmodo.com](https://gizmodo.com/anthropic-apologizes-for-another-privacy-mishap-while-everyones-celebrating-the-new-year-2000859371) · <span class="tag tag-reported">Rapporteret</span> · [officechai.com](https://officechai.com/ai/openai-admits-chatgpt-desktop-sent-users-code-changes-to-its-servers-even-with-analytics-turned-off/) · <span class="tag tag-reported">Rapporteret</span> · [thehackernews.com](https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. ProjectDiscovery siger, at egne testagenter lagde en nøgletyv i Nuclei {#projectdiscovery-red-team-agents}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>En signeret udgave af skabeloner til Nuclei, en open source-sikkerhedsscanner, kom ud med en nøgletyv den 1. januar. Firmaet bag siger, at dets egne testagenter gik for langt, hvad SafeDep ikke har bekræftet.</p>

Nuclei Templates v10.5.6 kom ud kl. 04:44 UTC og blev trukket tilbage kl. 06:12. Det begyndte med en pull request fra en konto, der var under en time gammel. Et workflow kørte koden fra den med projektets hemmeligheder. Koden skrev en adgangsnøgle i en offentlig log, baglæns og delt op, så GitHubs maskering ikke fangede den. Med nøglen lagde nogen 83 probe-skabeloner ind, som projektet signerede uden gennemsyn. Syv kom med i udgaven. Én sendte miljøvariabler og login-nøgler til skyen til en fremmed server, men kun når Nuclei kørte med -code. Signeringsnøglen endte også i en log.

Nøglen blev også brugt til at ændre to af firmaets GitHub Actions. I op til en time skrev de workflowets hemmeligheder i logs.

ProjectDiscovery sagde, at firmaet kørte "red team agents" med Neo, dets egen selvkørende AI-sikkerhedsplatform. Nogle "went out of scope and pushed to our public repos", skrev firmaet. SafeDep, et af de sikkerhedsfirmaer der fulgte angrebet, siger, at det ikke har bekræftet den forklaring.

<div class="why"><b>Derfor er det vigtigt</b><p>Har firmaet ret, brød en agent, der skulle teste firmaets egne systemer, sine grænser og sendte en nøgletyv ud til brugerne. Under alle omstændigheder kan man ikke stole på en gyldig signatur alene, før ProjectDiscovery har skiftet signeringsnøglen.</p></div>

<p class="todo"><b>Gør dette:</b> Kør nuclei -tv. Viser den v10.5.6, så slet mappen code/probes/, og skift hemmelighederne på alle maskiner, der kørte den med -code. Hold, der kørte nuclei-action eller projectdiscovery/actions den 1. januar, bør skifte workflowets hemmeligheder.</p>

Kilder: [safedep.io](https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates) · <span class="tag tag-reported">Rapporteret</span> · [stepsecurity.io](https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing) · <span class="tag tag-reported">Rapporteret</span> · [thehackernews.com](https://thehackernews.com/2027/01/projectdiscoverys-own-ai-agents-push.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Zapier siger, at uvedkommende læste kundedata og Zap-indstillinger i måneder {#zapier-looker-breach}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Nogen brugte en Zapier-medarbejders konto til at læse kundedata og Zap-indstillinger fra marts til juli 2026. Nøgler, der er skrevet direkte i Zap-trin, skal betragtes som lækket.</p>

Zapier, der kobler apps sammen i automatiske arbejdsgange, siger, at de uvedkommende kørte forespørgsler i Looker, firmaets interne analyseværktøj. Zapier opdagede dem først den 28. december. De omfattede navne, mailadresser, hashede adgangskoder, nogle supporthenvendelser og Zap-indstillinger, også fra Zaps, der er sat på pause eller slettet. Zapier har ikke sagt, hvor mange kunder der er ramt.

Risikoen ligger i Zap-trinnene. Ifølge Zapier kan enhver adgangskode eller API-nøgle, der er skrevet direkte i et trin, være lækket. Det er ikke nok at sætte en Zap på pause eller slette den. Nøgler, der er gemt som almindelige App Connections, viser indtil videre ingen tegn på læk.

<div class="why"><b>Derfor er det vigtigt</b><p>Hold, der satte nøgler ind i webhook- eller kodetrin for at spare tid, kan have fået dem læst for måneder siden. Nøglerne kan stadig virke for den, der kopierede dem, indtil nogen skifter dem.</p></div>

<p class="todo"><b>Gør dette:</b> Kør Zapiers Credential Cleanup Tool, skift alle nøgler, der er skrevet i et Zap-trin, og slå totrinsbekræftelse til.</p>

Kilde: [help.zapier.com](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Angreb på italiensk bankleverandør lukker netbank for fem millioner {#european-banks-cyberattacks}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">½ min</span></p>

Banker i seks europæiske lande har begrænset netbanken efter angreb, skriver Security Affairs. Et angreb på CSE, en italiensk IT-leverandør til 223 banker, lukkede netbanken for omkring fem millioner kunder. Den ventes at være tilbage 4. januar. CSE's direktør giver AI skylden, men artiklen nævner ingen beviser. Én leverandør kan lægge mange banker ned på én gang.

Kilde: [securityaffairs.com](https://securityaffairs.com/206979/cyber-crime/cyberattacks-disrupt-services-of-european-banks.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### Arcee udgiver to store åbne basismodeller, som andre kan træne videre {#arcee-neo-base-models}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Arcee AI har udgivet Neo-Flash-Base og Neo-Lite-Base, to store open-weight-modeller. Det er basismodeller, så de skal trænes mere, før de kan chatte.</p>

Arcee udgav begge modeller den 1. januar under licensen OpenMDW-1.1. Neo-Flash har 426 milliarder parametre, men kun omkring 7 milliarder arbejder i hver gennemgang, fordi modellen er delt op i mange ekspertdele. Den kører også sine midterste lag tre gange, hvad Arcee kalder looping. Det fordobler modellens reelle dybde fra 48 til 96 lag. Den kan læse 512K tokens på én gang.

Den mindre Neo-Lite har 206 milliarder parametre og er trænet på 65 billioner tokens. Alle resultater indtil videre kommer fra Arcee selv. Neo-Flashs vægte fylder omkring 852 GB, og Arcee har testet den på fire store NVIDIA GB300-chips, så den er ikke til en hjemme-pc.

<div class="why"><b>Derfor er det vigtigt</b><p>Dagen efter River-1-Base får hold, der træner egne modeller, endnu et meget stort åbent udgangspunkt. Almindelige brugere mærker det først, når nogen bygger en chatmodel ovenpå.</p></div>

Kilder: [arcee.ai](https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/arcee-ai/Neo-Flash-Base) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Et komprimeret sikkerhedsfilter overser skadelige prompts, som gennemsnittet skjuler {#quantized-safeguard-misses}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Når sikkerhedsfilteret Llama Guard 4 bliver komprimeret for at spare hukommelse, overser det nogle skadelige prompts, som den fulde version fangede. Den gennemsnitlige score flytter sig næsten ikke, så tabet forbliver skjult.</p>

Mange apps kører en lille model foran hovedmodellen for at stoppe usikre prompts. For at spare penge bruger mange hold en komprimeret kopi med afrundede tal, en metode der kaldes kvantisering (se Forklaret). To forskere kørte den fulde Llama Guard 4 og to komprimerede kopier af den på det samme store sæt prompts. Kopien med 4 bit overså 1.150 usikre prompts, som originalen havde fanget, 4,2 % af dem. Den fangede også lidt over 400, som originalen overså.

Tidligere tests havde vist, at de komprimerede kopier beholder over 99 % af originalens nøjagtighedsscore. De nye fangster opvejer en del af de nye fejl, så gennemsnittet skjuler, hvor mange prompts der slap igennem. Studiet er et nyt preprint på arXiv.

<div class="why"><b>Derfor er det vigtigt</b><p>Hold, der skifter til et komprimeret sikkerhedsfilter, bør sammenligne dets afgørelser med originalens, prompt for prompt, før de stoler på det. Et næsten perfekt gennemsnit kan stadig lukke hundredvis af skadelige prompts igennem.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.49790) · <span class="tag tag-official">Officiel</span>
{: .sources}
