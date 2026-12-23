---
title: "En kapret PyMilvus-version forsøgte at stjæle logins til AI-kodeværktøjer"
summary: "En angriber brugte PyMilvus' egen udgivelsesrobot til at udgive en version, der jagtede logins til Claude Code, Codex og Gemini CLI, men en fejl stoppede den. Desuden: OpenAI og Anthropic bremser deres AI i dele af AI-forskningen, Moonshots billige Kimi K3.2 Flash, Google DeepMind tjekker agenters handlinger, før de kører, Nyborg Kommune anmelder sin egen AI-brug, LM Studios agenter på din iPhone, og hvorfor skærmhistorik får agenter til at klikke forkert."
date: 2026-12-23 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "dependency", from: 1, more: ["recursive-self-improvement", "computer-use"] }
today:
  - { t: "En kapret PyMilvus-version forsøgte at stjæle logins til AI-kodeværktøjer.", why: "Udviklere, der bruger Python-pakker eller MCP-servere." }
  - { t: "OpenAI og Anthropic holder nu deres egen AI væk fra dele af AI-forskningen.", why: "Alle, der følger, hvor hurtigt AI bygger bedre AI." }
  - { t: "Moonshot har lanceret Kimi K3.2 Flash, en hurtig og billig model til agenter.", why: "Teams, der betaler for mange agentkørsler." }
  - { t: "Google DeepMinds nye vagt tjekker hver agenthandling, før den kører.", why: "Alle, der lader en agent køre kommandoer." }
  - { t: "Nyborg Kommune har anmeldt 49 sager, hvor AI blev brugt mod reglerne.", why: "Borgere, hvis sag en kommune behandler." }
other_lang_url: /2026/12/23/
items:
  - { n: 1, anchor: "pymilvus-ai-credentials", signal: big, tracks: [build], min: 2, source: official, number: "32 minutter", number_label: "lå den kaprede PyMilvus-version på PyPI", topic: security, why: "Logins til AI-kodeværktøjer er nu et udpeget mål, og en normal udgivelsesproces stoppede det ikke.", do: "Har du installeret pymilvus 3.0.6, så gå tilbage til 3.0.5, og skift nøglerne på den maskine.", steps: { title: "Sådan foregik angrebet", list: ["Angriberen brugte projektets egen udgivelsesrobot", "Den normale proces udgav version 3.0.6", "Koden kørte ved import og samlede logins", "En fejl fik den til at gå ned før afsendelse"] } }
  - { n: 2, anchor: "labs-pause-ai-research", signal: big, tracks: [general], min: 1.5, source: official, topic: agent, why: "To laboratorier viser med tal, hvordan de holder deres egen AI fra at fremskynde den næste AI." }
  - { n: 3, anchor: "kimi-k3-2-flash", signal: worth, tracks: [build, general], min: 1, source: official, number: "1,20 dollar", number_label: "pr. million skrevne tokens, når API'et åbner", topic: price, why: "Agentjob, der læser og skriver meget, kan blive meget billigere, hvis testresultaterne holder." }
  - { n: 4, anchor: "deepmind-agent-oversight", signal: worth, tracks: [build, general], min: 1, source: official, topic: security, why: "En vagt, der tjekker handlinger og ikke ord, kan stoppe en agent, før en skjult instruktion gør skade." }
  - { n: 5, anchor: "nyborg-ai-datatilsynet", signal: quick, tracks: [general, europe], min: 0.5, source: official, topic: law, why: "Kommuner skal have hjemmel, før AI må hjælpe med en borgers sag." }
  - { n: 6, anchor: "lm-studio-bionic-ios", signal: worth, tracks: [build, general], min: 1, source: official, topic: local, why: "Din agent og dine modeller bliver på din egen computer, mens du styrer dem fra telefonen." }
  - { n: 7, anchor: "clicking-the-past", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Agenter, der ser skærmen som video, kan klikke forkert, og en enkel opdeling løser det meste." }
---

### 1. En kapret PyMilvus-version forsøgte at stjæle logins til AI-kodeværktøjer {#pymilvus-ai-credentials}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">2 min</span></p>
<div class="number"><b>32 minutter</b><span>lå den kaprede PyMilvus-version på PyPI</span></div>

<p class="short"><span>Kort fortalt</span>En angriber brugte PyMilvus-projektets egen udgivelsesrobot til at udgive en version, der ledte efter cloudnøgler og logins til AI-kodeværktøjer. En fejl i koden stoppede den, før den sendte noget.</p>

#### <span>1 af 2</span> En udgivelse fra projektets egen robot
Mandag morgen dukkede version 3.0.6 af pymilvus op på PyPI, den største butik for Python-pakker. Pymilvus, en dependency (se Forklaret) i mange AI-apps, er den officielle Python-klient til databasen Milvus. Den nye version kørte, så snart et program indlæste den, og den var skrevet til at samle cloudnøgler, git-tokens og shell-historik.

Den gik også efter de filer, der gemmer logins til AI-kodeværktøjer: mapperne til Claude Code, Codex, Gemini CLI og OpenCode. Med de logins kan man løbe regninger op eller nå kode i andre projekter.

Udgivelsen kom ikke fra en stjålet PyPI-adgangskode. Angriberen overtog sre-ci-robot, kontoen, der normalt merger ændringer for projektet. Projektets egen proces byggede så pakken og lagde den op via PyPI's Trusted Publishing, som ved enhver rigtig udgivelse. Sikkerhedsfirmaet SafeDep slog alarm efter cirka 8 minutter, og PyPI fjernede den efter cirka 32 minutter.

I forskernes test gik koden altid ned, før den kunne sende noget, på grund af en fejl. Ingen kan se angriberens server, så andre udgaver af koden kan ikke udelukkes.

#### <span>2 af 2</span> Falske kopier af en MCP-server
Samme dag markerede GitHub `chroe-devtools-mcp` som malware, et navn ét bogstav fra Googles chrome-devtools-mcp. MCP-servere installeres ofte ved navn fra en indstillingsfil, så én tastefejl er nok. GitHubs råd: Betragt enhver computer, der har kørt den, som helt kompromitteret.

<div class="why"><b>Derfor er det vigtigt</b><p>Logins til AI-kodeværktøjer står nu på angribernes lister ved siden af cloudnøgler. En udgivelse kan bestå alle de normale trin og stadig være ondsindet. Her var det svage punkt robotten, der udgiver den.</p></div>

<p class="todo"><b>Gør dette:</b> Har du installeret pymilvus 3.0.6, så gå tilbage til 3.0.5, og skift nøgler og logins på den maskine.</p>

Kilder: [github.com (pymilvus)](https://github.com/milvus-io/pymilvus/issues/4037) · <span class="tag tag-official">Officiel</span> · [safedep.io](https://safedep.io/blog/pymilvus-pypi-compromise) · <span class="tag tag-official">Officiel</span> · [thehackernews.com](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html) · <span class="tag tag-reported">Rapporteret</span> · [github.com (advarsel)](https://github.com/advisories/GHSA-5g4h-6x93-jj5x) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. OpenAI og Anthropic holder nu deres egen AI væk fra dele af AI-forskningen {#labs-pause-ai-research}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAI og Anthropic har hver beskrevet regler, der bremser, hvor meget deres nyeste AI hjælper med at bygge den næste. Begge indrømmer, at reglerne koster dem fart.</p>

#### <span>1 af 2</span> OpenAI: intet forskningsjob uden en sikkerhedsbegrundelse
OpenAI skriver, at hvert forskningsjob, der kører en model, nu først skal have en godkendt "safety case": en struktureret begrundelse for, at sikkerhedsforanstaltningerne kan klare risikoen. Et system kaldet Control Room holder øje med jobbene og kan stoppe en models output i hele firmaet. Fra september til november stoppede OpenAI output mindst 41 gange, mest fordi overvågning eller andre kontroller svigtede. Ifølge OpenAI har reglerne kostet forskningen meget fart.

#### <span>2 af 2</span> Anthropic: to ugers ventetid for en ny model
Anthropic holdt sin nyeste interne model, Model 8, væk fra arbejde, der gør AI mere kapabel, i dens første to uger. Sikkerhedsarbejde, produkter og videnskab var stadig tilladt. I den periode gik 0,3 % af modellens brug til det stoppede arbejde. Forgængeren brugte omkring 12 % på det i samme periode. Anthropic lavede og vurderede selv reglerne, og firmaet skriver, at de ikke var bygget til at stoppe nogen, der vil udenom.

<div class="why"><b>Derfor er det vigtigt</b><p>Bekymringen er AI, der gør det hurtigere at lave bedre AI (se Forklaret). To laboratorier viser nu med tal, hvordan de holder det tilbage. Ingen udefra har tjekket tallene.</p></div>

Kilder: [openai.com](https://openai.com/index/openai-safety-cases-update/) · <span class="tag tag-official">Officiel</span> · [anthropic.com](https://www.anthropic.com/news/piloting-a-speed-limit) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. Moonshot lancerer Kimi K3.2 Flash, en hurtig og billig model til agenter {#kimi-k3-2-flash}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>1,20 dollar</b><span>pr. million skrevne tokens, når API'et åbner</span></div>

<p class="short"><span>Kort fortalt</span>Det kinesiske laboratorium Moonshot har udgivet Kimi K3.2 Flash, dets første lille model bygget til fart og lav pris. En uafhængig test sætter den på niveau med Moonshots egen større model.</p>

Modellen findes nu i Kimis apps og i kodeværktøjet Kimi Code. Udviklere må vente på API'et, som Moonshot siger kommer snart, til 0,30 dollar pr. million læste tokens og 1,20 dollar pr. million skrevne. Åbne vægte er lovet "i de kommende uger", uden en dato.

Artificial Analysis, et firma, der tester modeller, giver den 43 på sit indeks. Det er på niveau med Kimi K3.1 Pro og foran DeepSeeks billige Flash-model. Moonshot skriver dog selv, at der stadig er afstand til de bedste modeller. Firmaet siger også, at modellen kører på kinesiske chips fra Huawei og T-Head uden at miste kvalitet.

<div class="why"><b>Derfor er det vigtigt</b><p>Agenter læser og skriver enorme mængder tekst, så en lav pris pr. token tæller hurtigt. Holder testen, kan flere teams køre lange agentjob på en model, de måske snart kan hente selv.</p></div>

Kilder: [kimi.com](https://www.kimi.com/blog/kimi-k3-2-flash) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/changelog) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. Google DeepMinds nye vagt tjekker hver agenthandling, før den kører {#deepmind-agent-oversight}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Google DeepMind har bygget en sikkerhedsagent, der tjekker, hvad en AI-agent er ved at gøre. Den tillader handlingen, spørger dig eller blokerer den. Den rulles nu ud i Antigravity og Gemini-appen.</p>

De fleste sikkerhedstjek læser prompten og svaret. Denne vagt ser på selve handlingerne, fx en shell-kommando. De fleste afgørelser træffes af almindelig kode, og en AI-model kaldes kun ind til de svære tilfælde. Den blokerer også kendte ondsindede pakker og kommandoer, der er svære at fortryde.

I test fra det eksterne firma Gray Swan gav den næsten 3 gange færre vellykkede prompt injections (skjulte instruktioner i en side eller fil). I Googles eget arbejde går næsten 99 % af handlingerne igennem uden stop. De første brugere får den i Antigravitys Auto-tilstand og i kode, der kører i Gemini-appen.

<div class="why"><b>Derfor er det vigtigt</b><p>En agent med adgang til din computer kan narres af tekst, den læser undervejs. Et tjek af selve handlingen kan stoppe skaden, også når tricket i teksten slipper igennem.</p></div>

Kilde: [deepmind.google](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 5. Nyborg Kommune anmelder 49 sager, hvor AI blev brugt mod reglerne {#nyborg-ai-datatilsynet}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">½ min</span></p>

Nyborg Kommune har anmeldt 49 sager til Datatilsynet, hvor medarbejdere brugte AI i sagsbehandling mod kommunens egne regler. De berørte borgere har fået besked og en undskyldning. Kommunen har sagt stop for AI på mange områder, indtil en lov giver hjemmel. I kommunerne afgør hjemlen altså, hvor AI må hjælpe.

Kilde: [nyborg.dk](https://www.nyborg.dk/da/nyheder/nyborg-kommune-anmelder-forkert-brug-af-ai-til-datatilsynet/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Med LM Studios Bionic-app styrer du agenter på din egen computer fra en iPhone {#lm-studio-bionic-ios}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>LM Studio har udgivet Bionic til iPhone og iPad. Alene er det en chatapp, og sammen med din computer er det en fjernbetjening til agenter og modeller.</p>

På telefonen kan Bionic chatte med lokale modeller, cloudmodeller eller Apples indbyggede modeller, og den laver tale om til tekst på selve enheden. Sammen med Bionic på en computer, eller en server med llmster, kører den agentsessioner dér. Agenten læser filer, kører kommandoer og retter kode på din maskine, mens du følger og styrer den fra telefonen.

Trafikken går over LM Link, LM Studios krypterede forbindelse fra ende til ende, bygget med Tailscale. Du skal ikke åbne porte eller lægge dine filer hos en tredjepart. GPT og Claude i appen kræver Bionic Pro, og siden nævner ingen pris.

<div class="why"><b>Derfor er det vigtigt</b><p>Store lokale modeller kræver en stærk computer, og den står som regel derhjemme. Nu bliver arbejdet og dataene også dér, mens du holder øje med agenten hvor som helst fra.</p></div>

Kilde: [lmstudio.ai](https://lmstudio.ai/blog/bionic-ios) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Ser en agent skærmens historik, klikker den, hvor tingene plejede at være {#clicking-the-past}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>AI-agenter, der også ser tidligere billeder af skærmen, klikker ofte, hvor en knap var, ikke hvor den er. Deler man opgaven i to, forsvinder det meste af fejlen.</p>

Agenter, der bruger en computer (se Forklaret), går fra enkelte skærmbilleder til korte videoer af skærmen. Tre forskere har testet, hvad det gør ved deres klik. På 167 rigtige optagelser med indhold i bevægelse faldt en åben 8B-model fra 85 % rigtige klik til 9 %, når den fik historikken med. Modellen vidste godt, hvilken knap den ville have, men sigtede efter en gammel placering. Løsningen bruger den samme model to gange. Den ser på historikken for at vælge, hvad der skal klikkes på, og kun på den aktuelle skærm for at vælge hvor. Så kom den tilbage på 81 %, og større modeller blev også bedre.

Artiklen er ny og endnu ikke bedømt af andre forskere.

<div class="why"><b>Derfor er det vigtigt</b><p>Mere kontekst er ikke altid bedre for en agent. Teams, der bygger skærmagenter, kan bruge historikken til at vælge målet og kun det aktuelle billede til at klikke.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.33907) · <span class="tag tag-official">Officiel</span>
{: .sources}
