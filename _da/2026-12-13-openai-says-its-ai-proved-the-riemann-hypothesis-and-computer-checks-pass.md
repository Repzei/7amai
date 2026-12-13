---
title: "OpenAI siger, at dets AI har bevist Riemann-hypotesen, og computertjek består"
summary: "OpenAI har lagt artikler skrevet af AI ud, der hævder at bevise Riemann-hypotesen og abc-formodningen, og et tjek udefra siger, at de formelle beviser består. Desuden: Home Assistant skynder sig at lukke orjson-hullerne, Copilot får hurtige ja-nej-modeller, OpenAI misser sine salgsmål og lukker for fine-tuning, Qwen4-træning på gratis grafikkort, og en agent der planlægger i skjulte noter."
date: 2026-12-13 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "proof-assistant", from: 1, more: ["riemann-hypothesis", "fine-tuning"] }
today:
  - { t: "OpenAIs AI hævder at have bevist Riemann-hypotesen og abc-formodningen; computertjek består.", why: "Alle, der er nysgerrige på, om AI kan lave rigtig forskning." }
  - { t: "Home Assistant har lukket orjson-hullerne med en kritisk opdatering og slukket fjernadgang for gamle versioner.", why: "Alle, der styrer deres hjem med Home Assistant." }
  - { t: "Copilot har fået beslutningsmodeller, der svarer på ja-nej- og multiple choice-spørgsmål i ét hug.", why: "Udviklere, der bygger agenter og scripts." }
  - { t: "OpenAI har efter sigende misset sine salgsmål, slukket GPT-5 og o3 og lukker fine-tuning tirsdag.", why: "Udviklere, der bygger på OpenAIs API." }
other_lang_url: /2026/12/13/
items:
  - { n: 1, anchor: "openai-riemann-abc", signal: big, tracks: [general], min: 1.5, source: official, number: "145", number_label: "sider i OpenAIs artikel om Riemann-hypotesen", topic: research, why: "Holder udsagnene, flytter det svære i AI-matematik sig fra at finde beviser til at tjekke, hvad de faktisk siger." }
  - { n: 2, anchor: "home-assistant-orjson", signal: big, tracks: [general, build], min: 1, source: official, topic: security, why: "En fejl i ét lille bibliotek kan nå helt ind i det smarte hjem i din stue.", do: "Opdatér Home Assistant til 2026.12.2 nu, og opdatér Music Assistant og ESPHome, hvis du bruger dem.", steps: { title: "Sådan nåede fejlen ind i hjemmene", list: ["orjson får huller uden rettelse", "Home Assistant bruger orjson til JSON", "Version 2026.12.2 retter det", "Ældre versioner mister fjernadgang"] } }
  - { n: 3, anchor: "copilot-decision-models", signal: worth, tracks: [build], min: 1, source: official, topic: agent, why: "Små valg kræver ikke længere en hel chat-runde, så agenter kan træffe mange hurtige beslutninger.", do: "Prøv copilot -p --decision på et ja-nej-spørgsmål i et af dine scripts." }
  - { n: 4, anchor: "openai-sales-api", signal: worth, tracks: [build, general], min: 1.5, source: reported, number: "42 %", number_label: "under målet for OpenAIs salg til virksomheder i november ifølge WSJ", topic: business, why: "Bygger du på ét laboratoriums modeller, lever du med dets forretningsplaner og lukkedatoer.", do: "Gem fine-tuning-jobs, checkpoints og fil-ID'er inden tirsdag 15. december." }
  - { n: 5, anchor: "unsloth-qwen4-kaggle", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "Du behøver ikke længere leje hardware for at lære en stærk åben model dine egne data.", do: "Opdatér til Unsloth v0.1.934-beta, og prøv Qwen4-træning i en gratis Kaggle-notebook.", tiles: [{ n: "8,8 sekunder", t: "pr. træningstrin på 22 GB-kort, ned fra 12,6" }] }
  - { n: 6, anchor: "plar-hidden-planning", signal: worth, tracks: [general], min: 1.5, source: official, topic: research, why: "Agenter, der planlægger i korte skjulte noter, kan være billigere og alligevel klogere end dem, der skriver alt ud.", bars: { title: "Svære, ukendte opgaver løst", max: 100, rows: [{ l: "Skjulte noter", v: 60, t: "60 %", hl: true }, { l: "Kun træk", v: 49, t: "49 %" }, { l: "Skrevet ud", v: 32, t: "32 %" }] } }
---

### 1. OpenAI siger, at dets AI har bevist Riemann-hypotesen, og computertjek består {#openai-riemann-abc}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>145</b><span>sider i OpenAIs artikel om Riemann-hypotesen</span></div>

<p class="short"><span>Kort fortalt</span>OpenAI har lagt nye artikler ud, skrevet af selskabets AI, som hævder at bevise Riemann-hypotesen og abc-formodningen. Et computertjek udefra siger, at de formelle beviser består, men ingen matematiker har bekræftet dem endnu.</p>

Riemann-hypotesen handler om, hvordan primtal er fordelt. Den har været uløst siden 1859 (se Forklaret). abc-formodningen er et andet stort uløst problem, om at lægge hele tal sammen.

Lørdag lagde OpenAI tolv artikler fra en unavngiven intern model ud i sin offentlige matematiksamling. En af dem, på 145 sider, hævder at bevise en bredere udgave af Riemann-hypotesen. Den gælder alle talområder og dermed også den klassiske. En anden giver en konkret grænse i abc-formodningen. Begge har beviser skrevet i Lean, et program der tjekker hvert eneste trin (se Forklaret).

En tjekside hos MIT har kørt Lean-beviserne gennem flere uafhængige tjekprogrammer. Dens dom lørdag aften: "all pass", altså alle består. Siden siger ikke, hvem der står bag.

Fangsten er, hvad tjekket dækker. Om Lean-udsagnene siger det samme som artiklerne, er "et separat spørgsmål", skriver siden. OpenAI kalder selv artiklerne "rå forskningsdata".

Den 7. december sagde Levent Alpöge, matematiker hos Anthropic, at han og en kollega havde brugt Claude på flere af de samme problemer. 7am AI skrives med Claude, så vi behandler begge som påstande, indtil eksperter har tjekket dem.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en bygningsinspektør, der bekræfter, at hver bolt sidder fast, mens ingen endnu har tjekket, at det er huset på tegningen. Holder udsagnene, flytter det svære i AI-matematik sig fra at finde beviser til at tjekke, hvad de faktisk siger.</p></div>

Kilder: [github.com/openai/math](https://github.com/openai/math/blob/main/history.md) · <span class="tag tag-official">Officiel</span> · [github.com/openai/math (Lean-omfang)](https://github.com/openai/math/blob/main/lean/docs/384.md) · <span class="tag tag-official">Officiel</span> · [math.mit.edu](https://math.mit.edu/~drew/erh/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Home Assistant skynder sig at lukke orjson-hullerne {#home-assistant-orjson}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Home Assistant, den populære software til smarte hjem, har udsendt en kritisk opdatering på grund af sikkerhedshullerne i orjson. Ældre versioner har mistet fjernadgang via Home Assistant Link, indtil du opdaterer.</p>

I går skrev vi om orjson, et Python-bibliotek med alvorlige sikkerhedshuller og ingen rettelse. Home Assistant, som styrer lys, låse og varme i mange hjem, bruger det.

Fredag udsendte holdet bag version 2026.12.2 og kaldte den en kritisk sikkerhedsopdatering. Nabu Casa, firmaet bag Home Assistants skytjeneste, slukkede derefter for fjernadgang via Home Assistant Link for version 2026.12.1 og ældre.

Fangsten: holdet ser ingen tegn på, at nogen har brugt hullerne. Men er du hjemmefra, kan du måske ikke nå dit system, før du opdaterer. Via din Nabu Casa-konto kan du kort slå fjernadgang til igen for at opdatere.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en tilbagekaldelse fra en låsefabrik, der når din hoveddør, selvom du kun har købt et alarmsystem. En fejl i ét lille bibliotek dybt inde i anden software kan ende i din stue.</p></div>

<p class="todo"><b>Gør dette:</b> Opdatér Home Assistant til 2026.12.2 nu (Settings, menuen øverst til højre, Check for updates). Opdatér også Music Assistant og ESPHome, hvis du bruger dem.</p>

Kilde: [home-assistant.io](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. Copilot får hurtige modeller, der kun svarer ja, nej eller multiple choice {#copilot-decision-models}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>GitHub Copilot har fået "beslutningsmodeller", der svarer på ja-nej-, multiple choice- og pointspørgsmål i ét hug. De er til agenter og scripts, der skal træffe hurtige valg, ikke føre en samtale.</p>

Mange trin i en agent er små valg, fx hvilket værktøj der passer, eller om en sag skal sendes videre. Alligevel går de ofte gennem en hel chat-runde.

De nye modeller giver en sandsynlighed for hvert svar i ét hug. I Copilot SDK kan du stille op til 32 spørgsmål om den samme tekst i ét kald. På kommandolinjen læser `copilot -p --decision` den tekst, du sender ind, og svarer med kort tekst eller JSONL til scripts.

Fangsten: det er en offentlig prøveversion, GitHub nævner ingen pris, og modellerne vises ikke i den normale modelvælger.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en receptionist, der svarer på "hvilken afdeling?", så eksperten slipper. Agenter kan træffe mange små valg hurtigt og gemme den store model til de svære dele.</p></div>

<p class="todo"><b>Prøv det:</b> Kør `copilot -p --decision` på et ja-nej-spørgsmål i et af dine scripts, fx om en log viser en fejl.</p>

Kilde: [github.blog](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. OpenAI misser sine salgsmål og slukker gamle modeller i sit API {#openai-sales-api}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>42 %</b><span>under målet for OpenAIs salg til virksomheder i november ifølge WSJ</span></div>

<p class="short"><span>Kort fortalt</span>OpenAI missede de fleste af sine salgsmål i november, skriver Wall Street Journal. Samtidig har selskabets API slukket GPT-5 og o3, og fine-tuning på egen hånd lukker tirsdag.</p>

#### <span>1 af 2</span> Salget vokser langsommere end planlagt
I mandags skrev vi, at OpenAIs omsætning var gået i stå. Nu kommer WSJ, gengivet af TechCrunch, med flere detaljer: salget til virksomheder lå 42 % under målet i november. Store kunder som GitHub og Jane Street brugte langt færre penge. Tidligere prisfald og en lunken modtagelse af GPT-6.2 nævnes som mulige årsager. "Clearly, there was stuff people didn't like about 6.2," sagde Sam Altman. OpenAI håber efter sigende, at GPT-6.3 Astra, der kom fredag, kan vende udviklingen.

#### <span>2 af 2</span> Gamle modeller slukket, fine-tuning lukker
Fredag holdt OpenAIs API op med at køre GPT-5, o3 og deres mindre udgaver og pro-udgaver. OpenAI meldte det ud i juni og peger i stedet på GPT-6-familien. Tirsdag 15. december holder fine-tuning på egen hånd (se Forklaret) op med at tage nye jobs. Derefter kan du ikke se status eller historik for dine jobs. Modeller, du allerede har trænet, virker, indtil deres grundmodel lukker.

Lukningerne var planlagt for måneder siden, så de er ikke et svar på salgstallene.

<div class="why"><b>Derfor er det vigtigt</b><p>At bygge på ét laboratoriums modeller er som at leje i en ejendom, hvor udlejeren bestemmer flyttedatoerne. Modeller kan forsvinde på en dato, der blev sat for måneder siden, og et laboratorium under pres vil have dig over på sin nyeste model.</p></div>

<p class="todo"><b>Gør dette:</b> Har du fine-tunede OpenAI-modeller, så gem dine jobs, checkpoints og fil-ID'er inden tirsdag 15. december.</p>

Kilder: [techcrunch.com](https://techcrunch.com/2026/12/12/openai-reportedly-sees-major-revenue-slowdown/) · <span class="tag tag-reported">Rapporteret</span> · [developers.openai.com](https://developers.openai.com/api/docs/deprecations) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Unsloth lader dig fine-tune Qwen4 på Kaggles gratis grafikkort {#unsloth-qwen4-kaggle}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Unsloth, et gratis værktøj til at træne åbne modeller, kan nu fine-tune Alibabas Qwen4-35B-A3B på de to gratis grafikkort, Kaggle tilbyder. Før gik det ned under indlæsningen.</p>

At fine-tune en model af den størrelse kræver normalt, at man lejer et stort grafikkort.

Med Unsloths nye beta kan Qwen4 trænes på Kaggles to gratis T4-kort i stedet for at gå ned. Træningen er også blevet hurtigere. På 22 GB-kort rummer den ledige hukommelse nu dele af modellen, der før blev hentet fra den almindelige hukommelse. Et trin tager 8,8 sekunder, ned fra 12,6.

Fangsten: det er betaudgaver, og hastighedstallene er Unsloths egne.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at sy et jakkesæt om derhjemme i stedet for at betale en skrædder. Du kan lære en stærk åben model dine egne data uden at leje hardware.</p></div>

<p class="todo"><b>Prøv det:</b> Opdatér til Unsloth v0.1.934-beta, og prøv Qwen4-træning i en gratis Kaggle-notebook.</p>

Kilde: [github.com/unslothai](https://github.com/unslothai/unsloth/releases) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### En AI-agent, der planlægger i korte skjulte noter, løser flere opgaver {#plar-hidden-planning}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Forskere har lært en lille AI at planlægge træk i puslespil i nogle få skjulte noter i stedet for lang, skrevet tankegang. Den løste flere svære opgaver og skrev langt mindre.</p>

AI-agenter klarer sig bedre, når de tænker før hvert træk, men det koster tusindvis af tokens at skrive tankerne ud. Skjult tænkning i nogle få interne pladser er billigere, men modeller har en tendens til at ignorere den.

I puslespil kender en perfekt løser den bedste plan. Så forskerne trænede hver skjult plads til at forudsige brættet efter det næste planlagte træk. Agenten lærer at se fremad.

En lille model med 10 skjulte noter pr. træk løste 60 % af svære opgaver, den ikke havde set før. Den samme model, trænet kun til at vælge træk, løste 49 %. En udgave, der skrev 486 tokens ud pr. træk, løste kun 32 %.

Fangsten: metoden virker kun, hvor der findes en perfekt løser, fx i puslespil og spil.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en skakspiller, der ser de næste træk i hovedet i stedet for at skrive alle muligheder ned. Agenter, der planlægger i korte skjulte noter, kan være billigere og alligevel klogere.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.15943) · <span class="tag tag-official">Officiel</span>
{: .sources}
