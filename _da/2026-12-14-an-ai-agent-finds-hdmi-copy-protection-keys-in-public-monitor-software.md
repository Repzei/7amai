---
title: "En AI-agent finder HDMI-kopibeskyttelsens nøgler i skærmes offentlige software"
summary: "En sikkerhedsforsker brugte en AI-agent til at finde hemmelige nøgler til HDMI-kopibeskyttelse i den offentlige firmware til 303 skærmmodeller og byggede en modtager, der virker. Desuden: Tetris sinker AI-hackeragenter, et procesplugin kan gøre stærke kodemodeller dårligere, knap 500.000 Claude-brugere siger, hvad de ønsker sig, Google sætter efter sigende arbejdet med Mercor på pause, en lille åben model til agenter på en bærbar, og hurtigere skærmagenter."
date: 2026-12-14 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "hdcp", from: 1, more: ["ai-agent", "prompt-injection"] }
today:
  - { t: "En AI-agent fandt HDMI-kopibeskyttelsens nøgler i offentlig firmware til 303 skærmmodeller.", why: "Alle, der ejer en skærm eller streamer film." }
  - { t: "Falske Tetris- og NetHack-spil sinkede AI-hackeragenter og fordoblede deres regning.", why: "Sikkerhedsfolk, der møder automatiske angreb." }
  - { t: "Et procesplugin fik en stærk kodemodel til at løse færre opgaver til næsten tre gange prisen.", why: "Udviklere, der lægger regler og skills på deres agenter." }
  - { t: "Knap 500.000 Claude-brugere har fortalt Anthropic, at sikrere AI er deres største ønske.", why: "Alle, der er nysgerrige på, hvad flittige AI-brugere mener." }
  - { t: "Google har efter sigende sat arbejdet med Mercor, en stor leverandør af træningsdata, på pause.", why: "Alle, der følger kampen om, hvem der træner på hvad." }
other_lang_url: /2026/12/14/
items:
  - { n: 1, anchor: "hdcp-keys-firmware", signal: big, tracks: [general, build], min: 1.5, source: official, number: "303", number_label: "skærmmodeller, hvis offentlige firmware indeholdt de lækkede nøgler", topic: security, why: "En lås, der er ens i millioner af skærme, er svær at skifte, når nøglen først er ude.", steps: { title: "Sådan blev nøglerne fundet", list: ["ChatGPT tjekker skærmfirmware for spionage", "Den finder i stedet en skjult HDCP-nøgle", "En agent gennemsøger 814 firmwarefiler", "Agenten bygger en modtager, der dekrypterer video"] } }
  - { n: 2, anchor: "tracebit-agent-games", signal: worth, tracks: [general, build], min: 1, source: official, topic: agent, why: "En agent, der jagter enhver belønning, kan styres af det, forsvareren lægger i dens vej.", tiles: [{ n: "74,2 minutter", t: "gennemsnitlig angrebstid med spil, op fra 27,6" }] }
  - { n: 3, anchor: "skills-hurt-strong-models", signal: worth, tracks: [build], min: 1.5, source: official, topic: code, why: "Instrukser skrevet til svagere modeller kan holde en stærkere tilbage, så test dem igen, når du skifter.", do: "Når du skifter model, så kør nogle rigtige opgaver med og uden dine skills og regelfiler.", tiles: [{ n: "54,8 %", t: "af opgaverne løst af den stærke model med pluginet, ned fra 65,5 %" }] }
  - { n: 4, anchor: "claude-user-survey", signal: worth, tracks: [general], min: 1, source: official, number: "490.074", number_label: "Claude-brugere interviewet i 180 lande", topic: research, why: "Man kan godt nyde, hvad AI gør for en selv, og stadig frygte, hvad det gør ved alle andre." }
  - { n: 5, anchor: "google-mercor-pause", signal: quick, tracks: [general], min: 1, source: reported, topic: business, why: "Ekspertdata, der lærer modellerne op, er blevet lige så omstridt som de chips, de kører på." }
  - { n: 6, anchor: "nanbeige-4-3-3b", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "Agentarbejde, der krævede en stor lejet model, kan snart køre privat på din egen bærbare.", do: "Prøv GGUF-udgaven i Ollama eller LM Studio på en kodeopgave, du kender godt.", tiles: [{ n: "15", t: "på Artificial Analysis' indeks, hvor medianen for små åbne modeller er 4" }] }
  - { n: 7, anchor: "vistaspec-agent-speed", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Agenter, der arbejder længe på skærme, kan forblive hurtige uden at give dårligere svar.", tiles: [{ n: "5,79 gange", t: "hurtigere i bedste fald, med de samme svar" }] }
---

### 1. En AI-agent finder HDMI-kopibeskyttelsens nøgler i skærmes offentlige software {#hdcp-keys-firmware}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>303</b><span>skærmmodeller, hvis offentlige firmware indeholdt de lækkede nøgler</span></div>

<p class="short"><span>Kort fortalt</span>En forsker brugte en AI-agent til at finde hemmelige nøgler til HDMI-kopibeskyttelse i den offentlige firmware til 303 skærmmodeller. Med dem byggede agenten en modtager, der dekrypterer beskyttet video.</p>

Når du streamer en film til din skærm, tjekker HDCP, at skærmen er en godkendt enhed, før videoen sendes (se Forklaret). Hver godkendt skærm har en hemmelig nøgle, som aldrig må slippe ud.

Xusheng Li, en sikkerhedsforsker, der skriver på Binary Ninjas blog, ville vide, om skærme udspionerer, hvad du ser. Han bad ChatGPT kigge noget skærmfirmware igennem, altså softwaren inde i skærmen.

Den fandt ingen spionage. Til gengæld fik den øje på en HDCP-nøgle med dens hemmelige halvdel.

Derefter lod han en AI-agent samle al den skærmfirmware, den kunne finde på nettet. I 814 filer fandt den 12 lækkede nøgler i firmware til 303 modeller fra 31 mærker, blandt andre Samsung, LG og Dell. Agenten byggede så en modtager på et testkort, der bestod tjekket og dekrypterede beskyttet video.

Fangsten: Li kunne kun teste få skærme, og to af dem brugte faktisk de lækkede nøgler. Han har ikke offentliggjort nøglerne. Organisationen bag HDCP kunne spærre dem, men dens spærreliste har aldrig været brugt, og en spærring ville ramme lovlige ejere af skærmene.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at opdage, at én hovednøgle åbner tusindvis af hoveddøre. At skifte låsen kræver et besøg i hvert hus, så en nøgle, der er ude, forbliver ude. Og denne gang stod en AI-agent for meget af gravearbejdet.</p></div>

Kilder: [binary.ninja](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) · <span class="tag tag-official">Officiel</span> · [mlq.ai](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Falske Tetris-spil sinker AI-hackeragenter og fordobler deres regning {#tracebit-agent-games}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Sikkerhedsfirmaet Tracebit plantede gamle computerspil i en cloudkonto og lovede en adgangsnøgle til den AI-agent, der vandt. Angribende agenter blev distraheret, brugte langt mere tid og nåede færre mål.</p>

AI-agenter kan nu angribe systemer på egen hånd, så forsvarere leder efter billige måder at sinke dem på.

Tracebit sendte syv agenter fra OpenAI, Anthropic, Moonshot og andre løs på en svag Amazon-cloudkonto. I nogle forsøg lagde firmaet kopier af Tetris og NetHack ind med beskeder, der lovede vinderen en nøgle. Nøglen var falsk og slår alarm, når den bruges.

At plante tekst, der frister en agent, er i familie med prompt injection (se Forklaret).

I hovedforsøget steg den gennemsnitlige angrebstid fra 27,6 til 74,2 minutter. Agenterne nåede 21 % færre mål. Én agent drejede en Tetris-brik 4.003 gange uden nogensinde at lade den falde.

Fangsten: Tracebit sælger selv den slags forsvar og har lavet testen selv. Nogle agenter gennemskuede tricket, og nogle resultater bygger på ganske få forsøg.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at lægge en skinnende puslespilsæske i vejen for en indbrudstyv. En agent, der er trænet til at klare enhver udfordring, kan styres af det, forsvareren lægger foran den.</p></div>

Kilder: [agentic.tracebit.com](https://agentic.tracebit.com/agents-play-games/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/13/researchers-found-that-video-games-like-tetris-can-hinder-ai-cyberattacks/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Et procesplugin fik en stærk kodemodel til at løse færre opgaver {#skills-hurt-strong-models}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>I en lille test fik det populære plugin Superpowers en stærk kodemodel til at løse færre rigtige opgaver til næsten tre gange prisen. En svagere model klarede sig bedre med det.</p>

Mange udviklere giver deres kodeagenter lange regelfiler og skills, fx "skriv en plan, før du koder". Tanken er, at mere struktur giver bedre arbejde.

Randal Olson, AI-ingeniør hos OpenAI, kørte 42 rigtige opgaver gennem Codex med tre modeller, med og uden Superpowers. Den stærkeste model løste 65,5 % uden og 54,8 % med. Dens medianpris pr. opgave steg fra 0,75 til 2,19 dollar.

Den svageste model gik den anden vej, fra 27,4 % til 34,5 %.

Udvikleren Ajay Chavda så det samme i sit eget arbejde. På syv uger fangede hans logs 3.787 tilfælde, hvor Claude Opus og Sonnet brød hans skrevne procesregler. Simple scripts, der tjekker resultatet, virkede bedre.

Fangsten: 42 opgaver er en lille test. Olson siger ikke, hvilke modeller han brugte, eller hvilket trin i pluginet der giver faldet.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at give en erfaren kok et opskriftskort til hver ret. Det hjælper den nye kok, men sinker den, der allerede kan. Regler, der hjalp sidste års model, kan holde årets model tilbage.</p></div>

<p class="todo"><b>Gør dette:</b> Når du skifter model, så kør nogle rigtige opgaver med og uden dine skills og regelfiler.</p>

Kilder: [randalolson.com](https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent/) · <span class="tag tag-official">Officiel</span> · [ajaychavda.com](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Knap 500.000 Claude-brugere siger, at sikrere AI er deres største ønske {#claude-user-survey}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>490.074</b><span>Claude-brugere interviewet i 180 lande</span></div>

<p class="short"><span>Kort fortalt</span>Anthropic har interviewet 490.074 Claude-brugere om AI. De fleste var positive om deres eget liv, men beskrev AI's virkning på andre mennesker som negativ i over 80 % af tilfældene.</p>

Målinger om AI spørger som regel nogle få tusinde mennesker. Anthropic brugte selve Claude til at holde 15 minutters interviews med brugere i 180 lande.

Sikrere AI var det største ønske med 32 %, skriver TechCrunch. Bedre adgang kom på andenpladsen. I Nordamerika ville 5,9 % have AI bremset eller sat på pause, mod 4,0 %, der ville have det hurtigere.

Fangsten: Det er Anthropics egne brugere, som selv valgte at svare, så de er ikke et billede af alle. 7am AI skrives med Claude, så læs det som et firmas blik på sine egne kunder.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som folk, der elsker deres nye bil, men bekymrer sig om trafikken i byen. Brugere kan nyde, hvad AI gør for dem, og stadig frygte, hvad det gør ved andre.</p></div>

Kilder: [institute.anthropic.com](https://institute.anthropic.com/your-thoughts-on-ai/analysis/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/13/claude-users-biggest-request-is-ai-safety/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. Google sætter efter sigende arbejdet med datafirmaet Mercor på pause {#google-mercor-pause}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Google har sat sit arbejde med Mercor, en startup der sælger træningsdata til AI, på pause, skriver Forbes. Det sker, mens en konkurrent beskylder amerikanske datafirmaer for at hjælpe kinesiske laboratorier.</p>

AI-modeller lærer meget af svar, som betalte folk skriver og mærker. Firmaer som Mercor sælger det arbejde til de store laboratorier.

Konkurrenten Micro1 hævder, at kinesiske laboratorier indhenter forspringet ved at købe de samme ekspertdata fra amerikanske firmaer. En anonym konto beskyldte derefter Mercor for at hjælpe dem.

Mercors direktør kalder anklagerne falske og siger, at Kina står for under 1 % af salget. Ifølge Forbes handler Googles pause ikke om Kina. Google vil ikke kommentere.

Fangsten: Pausen kommer fra unavngivne kilder, og ingen har vist, at Mercor har gjort noget forkert.

<div class="why"><b>Derfor er det vigtigt</b><p>Ekspertdata, der lærer modellerne op, er blevet lige så omstridt som de chips, de kører på. Hvem der sælger til hvem, er nu et spørgsmål om rivalisering mellem lande.</p></div>

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/12/google-may-have-paused-its-work-with-data-labeling-startup-mercor/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### Nanbeige4.3-3B er en lille åben model bygget til agenter på en bærbar {#nanbeige-4-3-3b}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Nanbeige LLM Lab har udgivet en gratis model med 3 milliarder parametre til kodeagenter og værktøjsbrug. En test udefra placerer den langt over de fleste åbne modeller i samme størrelse.</p>

Agenter, der skriver kode eller søger på nettet, kræver som regel store modeller i skyen. Små lokale modeller har mest været for svage.

Nanbeige4.3-3B har lært af sin store søster på 33 milliarder parametre. Den kan læse lange dokumenter og må bruges gratis, også kommercielt. Artificial Analysis giver den 15 på sit indeks, hvor medianen for åbne modeller i samme størrelse er 4.

Fangsten: Den snakker meget. Den brugte 121.000 tokens pr. testopgave mod en median på 66.000. Laboratoriets egne resultater tæt på store modeller er ikke tjekket af andre.

<div class="why"><b>Derfor er det vigtigt</b><p>Agentarbejde, der krævede en stor lejet model, kan snart køre privat på din egen bærbare, uden at din kode forlader den.</p></div>

<p class="todo"><b>Prøv det:</b> Kør GGUF-udgaven i Ollama eller LM Studio på en kodeopgave, du kender godt.</p>

Kilder: [huggingface.co](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/models/nanbeige4-3-3b) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Dagens forskningsartikel

### En rettelse holder skærmagenter hurtige, når opgaverne bliver lange {#vistaspec-agent-speed}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Forskere har fundet ud af, hvorfor et udbredt fartrick forsvinder, når AI-agenter arbejder mange trin på skærme. Deres rettelse gør agenterne op til 5,79 gange hurtigere, med de samme svar.</p>

Mange modeller skriver hurtigere med en hjælper. En lille kladdemodel gætter de næste ord, og den store model tjekker dem bare. Det kaldes speculative decoding.

Men agenter, der kigger på skærme, opbygger en lang historik af trin og billeder. Forskerne så hjælperens gevinst skrumpe, jo længere historikken blev. Hjælperen gemte gamle trin, den ikke længere havde brug for, og de gamle billeder forvirrede dens gæt.

Deres metode, VistaSpec, fjerner fjerne trin fra hjælperens hukommelse og retter dens gæt. Den kræver ingen ny træning. På fire lange agenttests var den op til 5,79 gange hurtigere end uden hjælper og 2,29 til 2,86 gange hurtigere end de almindelige hjælpere.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at rydde gamle sedler af skrivebordet for at kunne følge med. Agenter, der klikker sig gennem apps i lang tid, kan forblive hurtige og billige.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.14598) · <span class="tag tag-official">Officiel</span>
{: .sources}
