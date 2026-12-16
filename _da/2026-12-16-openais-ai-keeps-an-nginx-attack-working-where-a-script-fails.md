---
title: "En OpenAI-model holder et NGINX-angreb kørende, hvor et fast script giver op"
summary: "OpenAI har vist en model, der styrer et angreb på en kendt fejl i NGINX, mens det kører, og lykkes, hvor et fast script stopper. Desuden: Storbritannien pålægger Meta at holde konkurrerende AI-assistenter på WhatsApp, Googles Gemini Decision 2, Go's nye regler for AI-skrevet kode, penge og love til AI-revisorer, billeder lavet i browseren og en model, der lærer af sine forkerte svar."
date: 2026-12-16 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "exploit", from: 1, more: ["remote-code-execution", "ai-evaluation"] }
today:
  - { t: "En OpenAI-model holdt et angreb på en kendt NGINX-fejl i gang, hvor et script gav op.", why: "Alle, der kører en webserver eller vælger, hvad der skal opdateres først." }
  - { t: "Storbritannien har pålagt Meta at lade konkurrerende AI-assistenter blive på WhatsApp.", why: "WhatsApp-brugere og firmaer, der bygger AI-assistenter." }
  - { t: "Googles Gemini Decision 2 svarer på faste spørgsmål med tal i stedet for tekst.", why: "Udviklere, der sorterer, tjekker eller fordeler indhold." }
  - { t: "Go-projektet siger, at mennesker, ikke AI-værktøjer, står til ansvar for hver ændring.", why: "Alle, der sender AI-skrevet kode til open source." }
  - { t: "Goodfire har rejst 200 mio. dollar, og Anthropic vil have love, der sætter revisorer ind i laboratorierne.", why: "Alle, der følger, hvem der holder øje med AI-firmaerne." }
other_lang_url: /2026/12/16/
items:
  - { n: 1, anchor: "openai-nginx-live-exploit", signal: big, tracks: [general, build], min: 1.5, source: official, topic: security, why: "Et angreb, der før slog fejl for tit til at betyde noget, kan nu virke, så gamle fejl kan haste mere end deres score siger.", do: "Kører du NGINX med HTTP/2, så tjek, at du har version 1.31.9 eller 1.30.7 eller nyere.", steps: { title: "Sådan holder modellen angrebet i gang", list: ["Fejlen lader den læse serverens hukommelse", "Den sammenligner bytes med NGINX' kildekode", "Den vælger næste skridt ud fra det, den finder", "Den fortsætter, hvor et script ville stoppe"] } }
  - { n: 2, anchor: "cma-whatsapp-ai-agents", signal: big, tracks: [general, europe], min: 1, source: official, topic: law, why: "Ejeren af en chat-app kunne vælge, hvilke AI-hjælpere du møder der, og myndighederne siger nu fra." }
  - { n: 3, anchor: "gemini-decision-2", signal: worth, tracks: [build], min: 1, source: official, number: "79", number_label: "på Artificial Analysis' Decision Index, 13 point mere end før", topic: model, why: "En lav pris pr. ord betyder ikke altid en lav pris pr. opgave." }
  - { n: 4, anchor: "go-llm-policy", signal: worth, tracks: [build, general], min: 1, source: official, number: "30 %", number_label: "af tilfældige bidrag til Go bliver nu godtaget, halvt så mange som før", topic: code, why: "AI har gjort det billigt at skrive en ændring, men det koster stadig et menneskes tid at gennemgå den." }
  - { n: 5, anchor: "ai-auditors-money-law", signal: quick, tracks: [general], min: 1, source: reported, number: "2,1 mia. dollar", number_label: "er Goodfire værd ifølge Semafor; firmaet reviderer AI-modeller udefra", topic: money, why: "At tjekke AI-modeller udefra er ved at blive en forretning, og firmaerne vil have det skrevet ind i loven." }
  - { n: 6, anchor: "diffusers-js", signal: worth, tracks: [build, general, europe], min: 1, source: official, number: "3,6 GB", number_label: "skal hentes til den mindste billedmodel, kun første gang", topic: local, why: "Billeder med AI kræver ikke længere en konto eller en server, kun en browser og et godt grafikkort.", do: "Åbn Hugging Faces Diffusers.js-demo i Chrome eller Edge, og lav et billede på din egen maskine." }
  - { n: 7, anchor: "flex-wrong-attempts", signal: worth, tracks: [build, general], min: 1, source: official, number: "3,3 point", number_label: "flere løste opgaver på 8 forsøg end med friske, separate forsøg", topic: research, why: "En model kan blive bedre til en opgave uden ny træning, bare ved at styre væk fra sine egne fejl." }
---

### 1. En OpenAI-model holder et NGINX-angreb kørende, hvor et fast script giver op {#openai-nginx-live-exploit}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAI har vist en model, der styrer et angreb på en kendt fejl i NGINX, mens det kører. Den kom ind hver gang, hvor et fast angrebsscript stoppede.</p>

Ikke alle sikkerhedshuller bliver angrebet. Mange fejl er svære at lave et exploit til (se Forklaret), fordi et angreb skal ramme præcis det rigtige sted i hukommelsen. En travl server flytter rundt på tingene, så et fast script snubler tit og stopper.

OpenAI's Dave Aitel beskriver en test, der rokker ved det. Målet var en hukommelsesfejl i webserveren NGINX. F5, firmaet bag NGINX, har allerede udsendt rettelser i version 1.31.9 og 1.30.7. Fejlen lader en angriber læse stumper af serverens hukommelse. OpenAI's model GPT-6 Cyber læste de bytes, koblede dem til NGINX' kildekode og valgte næste skridt ud fra det, den så.

På en travl testserver fik modellen kode til at køre i hvert forsøg. Et almindeligt, fast angreb stoppede i hvert forsøg, de så.

Fangsten: OpenAI siger ikke, hvor mange forsøg det kørte, og ingen udefra har gentaget testen. Avanceret sikkerhedstest kræver særlig adgang fra OpenAI, og OpenAI opfordrer forsvarere til at bruge sådanne test, når de vurderer fejl.

<div class="why"><b>Derfor er det vigtigt</b><p>En indbrudstyv med en fast plan giver op ved første låste dør. En, der ser sig om og tilpasser sig, kommer ind. Når angreb kan tilpasse sig, kan fejl, der før slog fejl for tit til at betyde noget, også kræve hurtig opdatering.</p></div>

<p class="todo"><b>Gør dette:</b> Kører du NGINX med HTTP/2, så tjek, at du har version 1.31.9 eller 1.30.7 eller nyere.</p>

Kilder: [openai.com](https://openai.com/index/dynamic-weird-machine-programming/) · <span class="tag tag-official">Officiel</span> · [nginx.org](https://nginx.org/en/security_advisories.html) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. Storbritannien pålægger Meta at holde konkurrerende AI-assistenter på WhatsApp {#cma-whatsapp-ai-agents}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Den britiske konkurrencemyndighed har pålagt Meta at lade konkurrerende AI-assistenter nå WhatsApp-brugere, mens sagen undersøges. Meta havde lukket dem ude.</p>

Mange bruger AI-hjælpere inde i WhatsApp. Men Meta har sin egen assistent, Muse. Metas regler forbyder også generelle chatbots på WhatsApp Business, den tjeneste firmaer bruger til at tale med kunder.

Den personlige AI-assistent Instinct sagde i sidste uge, at den måtte stoppe for WhatsApp-brugere efter 14. december. Samme dag gav Competition and Markets Authority (CMA) Meta midlertidige påbud. Konkurrerende assistenter skal kunne sende beskeder til britiske brugere på vilkår, der ikke er dårligere end dem, andre firmaer havde 8. december. Påbuddet skal beskytte konkurrencen, mens CMA undersøger sagen, og CMA kan ændre det.

Fangsten: det er en nødløsning, ikke en dom. CMA har ikke afgjort, om Meta har brudt loven. Meta siger, at der ikke er grund til, at CMA blander sig, fordi folk kan finde AI-assistenter i app-butikker og på hjemmesider.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som et storcenter, der åbner sin egen café og så smider de andre caféer ud af madområdet. Myndighederne er begyndt at sige nej til det.</p></div>

Kilder: [gov.uk](https://www.gov.uk/cma-cases/suspected-abuse-of-a-dominant-position-by-meta-in-relation-to-its-treatment-of-third-party-ai-assistants-and-agents-on-its-whatsapp-platform-in-the-uk) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/15/uks-cma-orders-whatsapp-to-allow-other-ai-agents-after-it-blocked-instinct/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Googles Gemini Decision 2 svarer på faste spørgsmål med tal, ikke tekst {#gemini-decision-2}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>79</b><span>på Artificial Analysis' Decision Index, 13 point mere end før</span></div>

<p class="short"><span>Kort fortalt</span>Google har udgivet Gemini Decision 2, en model, der ikke skriver tekst. Den læser en fil og svarer med, hvor sandsynligt hvert svar på dine spørgsmål er.</p>

Meget AI-arbejde handler ikke om at skrive. Det handler om at sortere: er mailen spam, bryder billedet reglerne, hvilket værktøj skal agenten bruge nu? En chatbot kan godt, men det går langsomt.

En beslutningsmodel springer skrivningen over. Du giver den tekst, billeder, lyd, video eller en PDF plus faste spørgsmål, og den giver en score for hver mulighed i ét skridt. Google siger, at Gemini Decision 2 svarer på 120 til 170 millisekunder. Den koster 0,10 dollar pr. million tokens (orddele) ind og intet for svaret. På Decision Index fra testfirmaet Artificial Analysis får den 79, 13 point mere end første version.

Fangsten: Google siger, at den deler førstepladsen, men Artificial Analysis har den på andenpladsen. Testfirmaets tal viser også, at den koster mere pr. opgave end de fleste konkurrenter i testen.

<div class="why"><b>Derfor er det vigtigt</b><p>En lav pris pr. ord betyder ikke altid en lav pris pr. opgave. Når du sorterer, er det tal, du skal sammenligne, hvad hver færdig beslutning koster.</p></div>

Kilder: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/decision-models/gemini-decision-2) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. Go-projektet siger, at mennesker, ikke AI-værktøjer, står til ansvar for hver ændring {#go-llm-policy}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>30 %</b><span>af tilfældige bidrag til Go bliver nu godtaget, halvt så mange som før</span></div>

<p class="short"><span>Kort fortalt</span>Holdet bag programmeringssproget Go har udgivet regler for AI-skrevne bidrag. Du skal tjekke og kunne forklare hver linje, og et AI-værktøj må aldrig stå som medforfatter.</p>

Open source-projekter er afhængige af folk, der gennemgår fremmedes kode. AI har gjort det billigt at sende en ændring, men ikke at gennemgå den.

Go's tal viser presset. Antallet af ændringer sendt til projektet er mere end fordoblet i forhold til de samme måneder sidste år. Ændringer fra tilfældige bidragydere er tredoblet, og kun 30 % bliver nu godtaget, halvt så mange som før.

Så Go-holdet har skrevet det ned. Bidragydere skal selv gennemgå alt, de sender, også fejlrapporter, og kunne forklare hver ændret linje. AI-værktøjer må ikke stå som medforfattere, fordi kun mennesker kan underskrive bidragsaftalen. Vedligeholderne må lukke ændringer, der bryder reglerne, uden at gennemgå dem, og gentagne syndere kan blive udelukket.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er blevet billigt at skrive en ændring, men det koster stadig et menneskes eftermiddag at læse den. Go lægger nu den regning tilbage hos afsenderen.</p></div>

Kilde: [go.dev](https://go.dev/blog/llm-era) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 5. AI-revisorer får 200 mio. dollar, og Anthropic vil have en lov {#ai-auditors-money-law}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>2,1 mia. dollar</b><span>er Goodfire værd ifølge Semafor; firmaet reviderer AI-modeller udefra</span></div>

<p class="short"><span>Kort fortalt</span>Goodfire, en startup, der reviderer AI-modeller inde i firmaerne, har rejst 200 mio. dollar. Samme dag bad Anthropic lovgiverne om at kræve sådanne revisorer hos alle store AI-firmaer.</p>

#### <span>1 af 2</span> Goodfire rejser penge
Goodfire arbejder inde i AI-firmaerne og håber at kunne opdage uønsket adfærd ved at læse en models indre signaler. OpenAI hyrede firmaet som en af sine eksterne revisorer i november. Runden værdisætter det til 2,1 mia. dollar, skriver Semafor ifølge TechCrunch.

#### <span>2 af 2</span> Anthropic vil have det i loven
Anthropic vil have love i 2027, der placerer uafhængige testere inde i de store AI-firmaer. Firmaet opstiller syv principper. Testerne skal have omtrent samme adgang som firmaets egne sikkerhedsfolk og offentliggøre, hvad de finder. Det er forslag, og ingen lovgiver har taget dem op endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>Før rettede firmaerne deres egne lektier. Nu bliver kontrol udefra en forretning, og firmaerne beder selv om, at det bliver et krav.</p></div>

Kilder: [techcrunch.com](https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/) · <span class="tag tag-reported">Rapporteret</span> · [anthropic.com](https://www.anthropic.com/news/policy-principles-embedded-evaluators) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Hugging Faces Diffusers.js laver billeder, video og musik i din browser {#diffusers-js}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1 min</span></p>
<div class="number"><b>3,6 GB</b><span>skal hentes til den mindste billedmodel, kun første gang</span></div>

<p class="short"><span>Kort fortalt</span>Hugging Face har udgivet Diffusers.js, der kører modeller til billeder, video og musik inde i din browser. Dine prompts bliver på din computer.</p>

De fleste AI-billedværktøjer kører på en andens server. Du skal have en konto, og dine prompts rejser til firmaet.

Diffusers.js kører modellerne på dit eget grafikkort gennem WebGPU, en funktion i browseren. Der er ingen server og ingen API-nøgle. Den understøtter otte modelfamilier til billeder, korte videoer og sange. Den mindste billedmodel fylder 3,6 GB at hente og gemmes efter første gang.

Fangsten: det er en forhåndsversion, og Chrome eller Edge virker bedst. Flere af modellerne må kun bruges ikke-kommercielt, så tjek licensen, før du bygger et produkt.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at have et fotolaboratorium i den bærbare i stedet for at sende filmen væk. Billeder med AI kræver ikke længere en konto eller en server, kun en browser og et godt grafikkort.</p></div>

<p class="todo"><b>Prøv det:</b> Åbn Hugging Faces Diffusers.js-demo i Chrome eller Edge, og lav et billede på din egen maskine.</p>

Kilder: [huggingface.co](https://huggingface.co/blog/diffusersjs) · <span class="tag tag-official">Officiel</span> · [demo](https://huggingface.co/spaces/webgpu-kernels/diffusers.js) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Et enkelt trick hjælper AI-modeller med at lære af deres forkerte svar {#flex-wrong-attempts}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>3,3 point</b><span>flere løste opgaver på 8 forsøg end med friske, separate forsøg</span></div>

<p class="short"><span>Kort fortalt</span>Forskere har fundet en måde at lade en model se sine mislykkede forsøg og styre væk fra dem. Den løser flere opgaver uden ny træning.</p>

Når en model svarer forkert på en svær opgave, er der to almindelige måder at prøve igen. Du kan spørge den forfra hver gang, hvilket giver varierede svar, men den lærer intet. Eller du kan vise den de mislykkede forsøg, men så gentager den ofte den samme forkerte idé.

Et hold forskere har kombineret de to. Deres metode, FLEx, kører begge måder side om side. Ved hvert ord sammenligner den, hvad de to måder ville skrive, og bruger forskellen til at styre modellen. Den kræver ingen ny træning.

På seks test og otte modeller løste FLEx 3,3 point flere opgaver på 8 forsøg end friske forsøg. Fangsten: det er en ny forhåndsartikel, og ingen udefra har tjekket den endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en elev, der læser sine overstregede svar og prøver en anden vej i stedet for at gentage fejlen. Modeller kan blive bedre til en opgave uden ny træning, kun ved at styre væk fra deres egne fejl.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.21487) · <span class="tag tag-official">Officiel</span>
{: .sources}
