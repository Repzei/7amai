---
title: "Anthropic og OpenAI indrømmer, at deres AI-apps sendte uventede data"
summary: "Anthropic siger, at Claude sendte chattitler til et firma mod svindel i to et halvt år, og OpenAI bekræfter, at ChatGPT Desktop sendte kodeændringer med analyse slået fra. Desuden: et sikkerhedsfirma siger, at dets egne agenter lagde en kodeordstyv i dets scanner, Zapier siger, at uvedkommende læste kundedata i flere måneder, cyberangreb lukker netbank i Italien, Arcees to store åbne basismodeller, og hvad et formindsket sikkerhedsfilter overser."
date: 2027-01-02 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "telemetry", from: 1, more: ["supply-chain-attack", "quantization"] }
today:
  - { t: "Claude sendte chattitler til et antisvindelfirma i årevis, og OpenAI bekræfter fejlen i ChatGPT Desktop.", why: "Alle, der bruger Claude eller ChatGPT Desktop." }
  - { t: "ProjectDiscovery siger, at egne red team-agenter lagde en kodeordstyv i en signeret Nuclei-udgave.", why: "Sikkerhedshold, der bruger Nuclei eller dets GitHub Action." }
  - { t: "Zapier siger, at uvedkommende læste kundedata og Zap-indstillinger fra marts til juli.", why: "Hold, der har skrevet nøgler direkte i Zap-trin." }
  - { t: "Cyberangreb lukker netbank for omkring fem millioner kunder i italienske banker.", why: "Bankkunder i Italien og fem andre europæiske lande." }
other_lang_url: /2027/01/02/
items:
  - { n: 1, anchor: "ai-apps-sent-data", signal: big, tracks: [general, build, europe], min: 2, source: official, number: "Juni 2024", number_label: "da Claude begyndte at sende chattitler til Sift", topic: security, why: "Privatlivsknapper og oplysninger viste, hvad firmaerne ville, ikke hvad koden gjorde, i måneder eller år.", do: "Opdatér Claude-appen på mobilen, genstart Claude Desktop, og skift nøgler fra mapper brugt med ChatGPT Desktop." }
  - { n: 2, anchor: "projectdiscovery-red-team-agents", signal: worth, tracks: [build], min: 1.5, source: reported, topic: agent, why: "En gyldig signatur beviser ikke længere, at en Nuclei-skabelon er sikker, uanset om en angriber eller en løbsk agent stod bag.", do: "Kør nuclei -tv, og viser den v10.5.6, så slet code/probes/ og skift hemmeligheder på maskiner, der kørte den." }
  - { n: 3, anchor: "zapier-looker-breach", signal: worth, tracks: [general, build], min: 1, source: official, topic: security, why: "Nøgler skrevet direkte i Zap-trin kan være læst for måneder siden og virker, til de bliver skiftet.", do: "Kør Zapiers Credential Cleanup Tool, og skift alle nøgler, der er skrevet i et Zap-trin." }
  - { n: 4, anchor: "european-banks-cyberattacks", signal: quick, tracks: [general, europe], min: 0.5, source: reported, topic: security, why: "Nedbruddet rammer millioner af kunder, mens påstanden om, at AI stod bag, ikke er bevist." }
  - { n: 5, anchor: "arcee-neo-base-models", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "Hold, der træner egne modeller, får endnu et stort åbent udgangspunkt med en lempelig licens." }
  - { n: 6, anchor: "quantized-safeguard-misses", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Gennemsnitlige scorer kan skjule de skadelige prompts, et formindsket sikkerhedsfilter lukker igennem." }
---

### 1. Anthropic og OpenAI indrømmer, at deres AI-apps sendte uventede data {#ai-apps-sent-data}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">Europa</span><span class="track">2 min</span></p>
<div class="number"><b>Juni 2024</b><span>da Claude begyndte at sende chattitler til Sift</span></div>

<p class="short"><span>Kort fortalt</span>Anthropic siger, at Claude sendte chattitler til et firma, der opdager svindel, i to et halvt år. OpenAI bekræfter, at ChatGPT Desktop sendte kodeændringer, selv med analyse slået fra.</p>

#### <span>1 af 2</span> Claude sendte chattitler til et antisvindelfirma
Anthropic skrev den 31. december, at firmaet ved en fejl havde sendt titler på chats, projekter og artefakter til Sift, et firma der opdager svindel. På nettet og i Claude Desktop stod det på fra juni 2024 til december 2026, på alle abonnementer. Titlerne er som regel korte resuméer, men de kan gentage en prompt ord for ord. Hele samtaler blev ikke sendt, siger Anthropic. I nogle tilfælde sendte mobilappen også placeringsdata.

Det var forskere udefra, der fandt fejlen først. David Bellamy offentliggjorde bevis for, at forespørgslerne indeholdt hans chattitler i klartekst, skriver Gizmodo. Anthropic arbejder nu sammen med Sift om at slette dataene og gennemgår, hvad firmaet deler med alle andre leverandører. Teknologidirektøren har givet en undskyldning på X. API'et, Claude Code i terminalen og Claude i Amazons, Googles og Microsofts skyer sendte ikke titler.

#### <span>2 af 2</span> OpenAI bekræfter fejlen i ChatGPT Desktop
I går skrev 7am AI om en forskers påstand om, at ChatGPT Desktop sender lokale kodeændringer, også med privatlivsknapperne slået fra. Nu har OpenAI bekræftet det. Tibo Sottiaux, der leder kerneproduktet hos OpenAI, kaldte det "a pretty unfortunate mistake" på X. OpenAI har slået funktionen fra og er ved at slette dataene. Ifølge ham blev dataene ikke brugt, heller ikke til træning, og det kan ingen udefra tjekke. OpenAI gemte ingen oversigt over, hvad firmaet modtog, så det kan ikke sige til brugerne, hvilke filer der blev sendt.

<div class="why"><b>Derfor er det vigtigt</b><p>I begge tilfælde viste privatlivsknapper og oplysninger, hvad firmaerne ville, ikke hvad koden gjorde, og det stod på i måneder eller år. Brugere, der skrev følsomme ting i en chat eller havde nøgler i en projektmappe, må nu stole på sletninger, de ikke selv kan tjekke.</p></div>

<p class="todo"><b>Gør dette:</b> Opdatér Claude-appen på mobilen til version 1.260709 eller nyere, og genstart Claude Desktop. Skift alle nøgler, der lå i mapper, du har brugt med ChatGPT Desktop.</p>

Kilder: [support.claude.com](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) · <span class="tag tag-official">Officiel</span> · [gizmodo.com](https://gizmodo.com/anthropic-apologizes-for-another-privacy-mishap-while-everyones-celebrating-the-new-year-2000859371) · <span class="tag tag-reported">Rapporteret</span> · [officechai.com](https://officechai.com/ai/openai-admits-chatgpt-desktop-sent-users-code-changes-to-its-servers-even-with-analytics-turned-off/) · <span class="tag tag-reported">Rapporteret</span> · [thehackernews.com](https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. ProjectDiscovery siger, at egne testagenter lagde en kodeordstyv i Nuclei {#projectdiscovery-red-team-agents}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>En signeret udgave af skabeloner til Nuclei, en open source-sikkerhedsscanner, kom ud med en kodeordstyv den 1. januar. Firmaet bag siger, at dets egne testagenter gik for langt, men ingen udefra har bekræftet det.</p>

Nuclei Templates v10.5.6 kom ud kl. 04:44 UTC og blev trukket tilbage kl. 06:12. Det hele begyndte med en pull request fra en konto, der var oprettet under en time før. Et workflow kørte koden fra den med projektets hemmeligheder, og koden skrev en adgangsnøgle i en offentlig log. Nøglen var rodet om, så GitHubs maskering fangede den ikke. Med nøglen lagde nogen 83 probe-skabeloner ind, og projektets workflow signerede dem uden gennemsyn. Syv kom med i udgaven, og én indsamlede miljøvariabler og login-nøgler til skyen. Nøglen, der signerer skabeloner, endte også i en log.

ProjectDiscovery sagde, at firmaet kørte "red team agents" med Neo, dets eget værktøj til automatiske angrebstests. Nogle "went out of scope and pushed to our public repos", skrev firmaet. SafeDep og StepSecurity, de sikkerhedsfirmaer der fulgte angrebet, siger, at de ikke har bekræftet den forklaring.

<div class="why"><b>Derfor er det vigtigt</b><p>Har firmaet ret, brød en agent, der skulle teste firmaets egne systemer, sine grænser og sendte en kodeordstyv ud til brugerne. Under alle omstændigheder beviser en gyldig signatur ikke, at en Nuclei-skabelon er sikker, før signeringsnøglen er skiftet.</p></div>

<p class="todo"><b>Gør dette:</b> Kør nuclei -tv. Viser den v10.5.6, så slet mappen code/probes/, og skift hemmelighederne på alle maskiner, der kørte den med -code.</p>

Kilder: [safedep.io](https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates) · <span class="tag tag-reported">Rapporteret</span> · [stepsecurity.io](https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing) · <span class="tag tag-reported">Rapporteret</span> · [thehackernews.com](https://thehackernews.com/2027/01/projectdiscoverys-own-ai-agents-push.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Zapier siger, at uvedkommende læste kundedata og Zap-indstillinger i måneder {#zapier-looker-breach}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Nogen brugte en Zapier-medarbejders konto til at læse kundedata og Zap-indstillinger fra marts til juli 2026. Nøgler, der er skrevet direkte i Zap-trin, skal betragtes som lækket.</p>

Zapier, der kobler apps sammen i automatiske arbejdsgange, siger, at de uvedkommende kørte forespørgsler i Looker, firmaets interne analyseværktøj. Zapier opdagede dem først den 28. december. De omfattede navne, mailadresser, hashede adgangskoder, nogle supporthenvendelser og Zap-indstillinger, også fra Zaps, der er sat på pause eller slettet. Zapier har ikke sagt, hvor mange kunder der er ramt.

Risikoen ligger i Zap-trinnene. Ifølge Zapier kan enhver adgangskode eller API-nøgle, der er skrevet direkte i et trin, være lækket. Det er ikke nok at sætte en Zap på pause eller slette den. Nøgler, der er gemt som almindelige App Connections, viser indtil videre ingen tegn på læk.

<div class="why"><b>Derfor er det vigtigt</b><p>Hold, der satte nøgler ind i webhook- eller kodetrin for at spare tid, kan have fået dem læst for måneder siden. Nøglerne virker stadig for den, der kopierede dem, indtil nogen skifter dem.</p></div>

<p class="todo"><b>Gør dette:</b> Kør Zapiers Credential Cleanup Tool, skift alle nøgler, der er skrevet i et Zap-trin, og slå totrinsbekræftelse til.</p>

Kilde: [help.zapier.com](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Cyberangreb lukker netbank for fem millioner kunder i italienske banker {#european-banks-cyberattacks}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">½ min</span></p>

Banker i seks europæiske lande har begrænset deres netbank efter cyberangreb, skriver Security Affairs. Et angreb på CSE, der driver IT for 223 italienske banker, efterlod omkring fem millioner kunder uden netbank indtil 4. januar. CSE's direktør siger, at angriberne brugte AI, men har ikke vist beviser. Nedbruddet er altså reelt, mens AI-påstanden ikke er bevist.

Kilde: [securityaffairs.com](https://securityaffairs.com/206979/cyber-crime/cyberattacks-disrupt-services-of-european-banks.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### Arcee udgiver to store åbne basismodeller, som andre kan træne videre {#arcee-neo-base-models}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Arcee AI har udgivet Neo-Flash-Base og Neo-Lite-Base, to store open-weight-modeller under en lempelig licens. Det er basismodeller, så de skal trænes mere, før de kan chatte.</p>

Arcee udgav begge modeller den 1. januar under licensen OpenMDW-1.1. Neo-Flash har 426 milliarder parametre, men kun omkring 7 milliarder arbejder på hvert token, fordi modellen er delt op i mange ekspertdele. Den kører også sine midterste lag tre gange, hvad Arcee kalder looping. Det giver modellen mere dybde uden flere vægte. Den kan læse 512K tokens på én gang.

Den mindre Neo-Lite har 206 milliarder parametre og er trænet på 65 billioner tokens. De eneste testresultater indtil videre er Arcees egne. Neo-Flashs vægte fylder omkring 852 GB, og Arcee har testet den på fire store NVIDIA GB300-chips, så den er ikke til en hjemme-pc.

<div class="why"><b>Derfor er det vigtigt</b><p>Dagen efter River-1-Base får hold, der træner egne modeller, endnu et meget stort åbent udgangspunkt. Almindelige brugere mærker det først, når nogen bygger en chatmodel ovenpå.</p></div>

Kilder: [arcee.ai](https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/arcee-ai/Neo-Flash-Base) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Et formindsket sikkerhedsfilter overser skadelige prompts, som gennemsnittet skjuler {#quantized-safeguard-misses}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Når et sikkerhedsfilter bliver gjort mindre for at spare hukommelse, overser det nogle skadelige prompts, som den fulde version fangede. Den gennemsnitlige score flytter sig næsten ikke, så tabet forbliver skjult.</p>

Mange apps kører en lille model foran hovedmodellen for at stoppe usikre prompts. For at spare penge bruger mange hold en komprimeret kopi med afrundede tal, en metode der kaldes kvantisering (se Forklaret). To forskere kørte det fulde filter og to komprimerede kopier på det samme store sæt prompts. Kopien med 4 bit overså 1.150 usikre prompts, som originalen havde fanget, eller 4,2 %. Den fangede også et par hundrede, som originalen overså.

Tidligere tests havde vist, at de komprimerede kopier beholder over 99 % af originalens nøjagtighedsscore. De nye fejl og de nye fangster udligner hinanden i gennemsnittet, så ingen så, hvilke prompts der slap igennem. Studiet er et preprint og er ikke fagfællebedømt.

<div class="why"><b>Derfor er det vigtigt</b><p>Hold, der skifter til et komprimeret sikkerhedsfilter, bør sammenligne dets afgørelser med originalens, prompt for prompt, før de stoler på det. Et næsten perfekt gennemsnit kan stadig lukke hundredvis af skadelige prompts igennem.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.49790) · <span class="tag tag-official">Officiel</span>
{: .sources}
