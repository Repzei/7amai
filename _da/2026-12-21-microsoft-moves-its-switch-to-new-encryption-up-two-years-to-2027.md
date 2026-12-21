---
title: "Microsoft rykker skiftet til ny kryptering to år frem, til 2027"
summary: "Microsoft vil flytte sine kritiske produkter over på ny kryptering, der er sværere at bryde, inden udgangen af 2027 i stedet for 2029, og peger på AI som grunden. Desuden: USA's senat stemmer for at spore AI-chips, en fejl viste fremmede titlerne på Gemini-chats, OpenAI-modeller programmerer en chip, de aldrig havde set, en stemme-AI der arbejder, mens den taler, en 27B-model i en fil på 6 GB, og hvornår kodeagenter bør rydde op i hukommelsen."
date: 2026-12-21 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "hybrid-cryptography", from: 1, more: ["quantization", "prompt-caching"] }
today:
  - { t: "Microsoft skifter sine kritiske produkter til ny kryptering i 2027 i stedet for 2029.", why: "Alle, der bruger Windows, Azure eller .NET." }
  - { t: "USA's senat har vedtaget en lov, der stopper de stærkeste AI-chips til Kina og sporer dem.", why: "Chipkøbere og alle, der lejer AI-computerkraft." }
  - { t: "En nu rettet fejl i Gemini lod fremmede se titlerne på andres chats.", why: "Alle, der fortæller en AI-chatbot private ting." }
  - { t: "OpenAI siger, at firmaets modeller lærte at programmere Etcheds nye AI-chip ud fra manualen.", why: "Alle, der er nysgerrige på, hvor hurtigt nye AI-chips kan indhente de store." }
  - { t: "Thinking Machines har lanceret en stemme-AI, der bliver ved med at tale, mens den arbejder.", why: "Folk, der hellere vil tale med en AI end skrive." }
other_lang_url: /2026/12/21/
items:
  - { n: 1, anchor: "microsoft-pqc-2027", signal: big, tracks: [general, build], min: 1.5, source: official, number: "2027", number_label: "Microsofts nye frist for ny kryptering, rykket frem fra 2029", topic: security, why: "Når firmaet bag Windows sætter tempoet op, følger en stor del af softwareverdenen med." }
  - { n: 2, anchor: "senate-chip-controls", signal: worth, tracks: [general], min: 1.5, source: reported, topic: chips, why: "En chip, der kan findes, er sværere at smugle, men flere tjek kan gøre AI-computerkraft langsommere at få." }
  - { n: 3, anchor: "gemini-chat-titles", signal: worth, tracks: [general], min: 1, source: official, topic: security, why: "En kort chattitel kan afsløre, hvad du var bekymret for, selv når selve chatten forbliver privat." }
  - { n: 4, anchor: "openai-etched-kernels", signal: worth, tracks: [build], min: 1, source: official, topic: chips, why: "Kan modeller skrive chipsoftware på en dag, kan nye chips blive klar til brug meget hurtigere." }
  - { n: 5, anchor: "inkling-interaction", signal: quick, tracks: [general], min: 0.5, source: official, topic: voice, why: "Stemmeassistenter nærmer sig en kollega, der kan lytte og arbejde på samme tid." }
  - { n: 6, anchor: "loyal-6gb", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "En stærk privat assistent kræver måske ikke længere en gaming-pc eller skyen." }
  - { n: 7, anchor: "lazysweep-context", signal: worth, tracks: [build], min: 1.5, source: official, topic: research, why: "Agenter, der rydder op i hukommelsen på det rigtige tidspunkt, er billigere at køre med samme resultat." }
---

### 1. Microsoft rykker skiftet til ny kryptering to år frem, til 2027 {#microsoft-pqc-2027}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>2027</b><span>Microsofts nye frist for ny kryptering, rykket frem fra 2029</span></div>

<p class="short"><span>Kort fortalt</span>Microsoft vil flytte sine kritiske produkter over på ny kryptering, der er sværere at bryde, inden udgangen af 2027. Det er to år tidligere end planlagt, og firmaet peger på AI som grunden.</p>

Næsten alt, hvad du gør på nettet, er beskyttet af kryptering. Det meste hviler på matematikproblemer, der er meget svære at løse. I årevis var den store bekymring en fremtidig kvantecomputer, der kunne løse dem, så firmaer skifter nu til nye metoder bygget på anden matematik.

I fredags rykkede Microsoft sin egen frist: firmaets kritiske produkter og tjenester skal skifte inden udgangen af 2027, ikke 2029. Grunden er nyt arbejde fra AI-laboratorier, der tyder på, at AI kan finde nye angreb på matematikken bag nutidens kryptering. Tidligere på måneden sagde OpenAI og Anthropic, at deres modeller havde fundet sådanne svage punkter.

Microsoft vil bruge hybrid kryptering (se Forklaret). En gammel og en ny metode arbejder sammen, så dine data er sikre, selv hvis den ene bliver brudt. Arbejdet starter i SymCrypt, krypteringsbiblioteket i Windows, Azure Linux og .NET.

Men ingen uden for laboratorierne har set AI-fundene, så det er svært at vurdere, hvor presserende det egentlig er. Microsoft har heller ikke sagt, hvilke produkter der tæller som kritiske. Firmaet lover en plan og en køreplan i slutningen af januar.

<div class="why"><b>Derfor er det vigtigt</b><p>Når firmaet bag Windows ændrer sin tidsplan, følger en stor del af softwareverdenen med, fordi så mange programmer bruger dets kryptering. At skifte tidligt svarer til at skifte låsene, når man har hørt, at en almindelig lås kan dirkes op. Man venter ikke på at se det ske.</p></div>

Kilder: [microsoft.com](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/) · <span class="tag tag-official">Officiel</span> · [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · <span class="tag tag-official">Officiel</span> · [cyberscoop.com](https://cyberscoop.com/microsoft-accelerates-post-quantum-cryptography-2027-linux-foundation/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. USA's senat stemmer for at stoppe de stærkeste AI-chips til Kina og spore chips {#senate-chip-controls}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>USA's senat har vedtaget en lov, der forbyder de stærkeste AI-chips til lande som Kina og får firmaer til at tjekke, hvor chipsene er. Repræsentanternes Hus skal stadig stemme.</p>

Kraftige AI-chips er svære at holde styr på, når de først er solgt. Den 3. december sagde Nvidias topchef, Jensen Huang, til senatorerne, at det er "næsten umuligt" at vide, hvem der i sidste ende bruger dem. Siden har en skandale om en Nvidia-kunde, der mistænkes for at flytte chips til Kina, øget presset.

Tidligt søndag vedtog Senatet en pakke chiplove uden en eneste indsigelse, skriver CNBC. Den vil stoppe de stærkeste AI-chips til lande som Kina og Iran. Den kræver også, at avancerede chips kan stedfæstes.

Nvidia strammer allerede op. I dokumenter, CNBC har set, beder firmaet udbydere af AI-cloud om at tjekke deres kunders kunder. En chipforhandler anslår, at det nu tager 12 måneder at købe en lille klynge servere, mod 8 før.

Men loven er ikke vedtaget endnu. De samme regler skulle have været en del af den årlige forsvarslov, som faldt. Repræsentanternes Hus kan tage den op allerede i denne uge.

<div class="why"><b>Derfor er det vigtigt</b><p>En chip med stedfæstelse virker lidt som en telefon med "find min enhed". Sælgeren kan se, hvis den dukker op et sted, den ikke burde være. For alle, der lejer AI-computerkraft, kan flere tjek betyde langsommere adgang.</p></div>

Kilder: [cnbc.com](https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html) · <span class="tag tag-reported">Rapporteret</span> · [techcrunch.com](https://techcrunch.com/2026/12/20/us-senate-passes-new-chip-export-controls/) · <span class="tag tag-reported">Rapporteret</span> · [cnbc.com (Nvidia)](https://www.cnbc.com/2026/12/18/nvidia-ai-cloud-compliance.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. En fejl lod fremmede se titlerne på andres Gemini-chats {#gemini-chat-titles}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>En sikkerhedsforsker opdagede, at alle kunne læse titlerne på andres Gemini-chats uden at logge ind. Google rettede fejlen i november og betalte en dusør på 31.337 dollar.</p>

Gemini giver hver chat en kort titel. Den titel kan sige meget, fordi den opsummerer, hvad du spurgte om.

Forskeren fandt ud af, at Geminis tjeneste til live-opdateringer sendte titlerne til alle, der spurgte på den rigtige måde. Det krævede ingen Google-konto og intet link, bare fire forespørgsler på nettet. Strømmen viste titler og chat-ID'er fra andre brugere, men ikke spørgsmålene eller Geminis svar.

Forskeren meldte fejlen den 7. september, og Google markerede den som rettet den 19. november. Detaljerne kom ud i lørdags. Men vi har kun forskerens beretning, og den siger ikke, om andre har brugt hullet.

<div class="why"><b>Derfor er det vigtigt</b><p>Selv når selve chatten forbliver privat, kan en titel afsløre, hvad du var bekymret for. Fejlen er rettet, så du skal ikke gøre noget. Den viser, at også delene omkring en AI-app kan lække.</p></div>

Kilde: [paul.koeck.dev](https://paul.koeck.dev/writeups/gemini-chat-titles) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. OpenAI-modeller lærte at programmere en ny AI-chip ud fra manualen {#openai-etched-kernels}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAI siger, at firmaets modeller skrev hurtig software til Etcheds nye AI-chip ud fra manualen. Et af programmerne nåede 97 % af chippens topfart på 28 timer.</p>

Alle AI-chips har brug for kernels: små programmer, finjusteret i hånden, der laver den tunge matematik. En ny chip er først nyttig, når nogen har skrevet dem til den.

OpenAI har arbejdet sammen med Etched, der er ved at gøre sit første chipsystem klar til masseproduktion. Etcheds design var ikke med i modellernes træningsdata, så de lærte af dokumentationen og af at måle deres egen kode. En kernel, bygget fra bunden, nåede 97 % af chippens anslåede topfart på 28 timer. For en stor DeepSeek-model under høj belastning gjorde modellerne den 116 % hurtigere end en version, der allerede var optimeret.

Men det er OpenAI's egne "tidlige resultater", og ingen udefra har gentaget dem. Koden er ikke offentlig.

<div class="why"><b>Derfor er det vigtigt</b><p>Hver ny chip må vente på den her software, før nogen kan bruge den. Kan modeller skrive den på en dag, kan nye chips blive klar meget hurtigere, og nye chipproducenter kan hurtigere indhente de store.</p></div>

Kilde: [openai.com](https://openai.com/index/faster-inference-with-etched/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 5. Thinking Machines lancerer en stemme-AI, der bliver ved med at tale, mens den arbejder {#inkling-interaction}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">½ min</span></p>

Thinking Machines har lanceret Inkling Interaction, en stemme-AI, der følger dit kamera eller din skærm og løser opgaver, mens du taler. Den begynder at svare efter cirka et halvt sekund. Voksne i USA kan prøve den gratis, 15 sessioner om dagen. Stemmeassistenter nærmer sig en kollega, der lytter og arbejder på samme tid.

Kilde: [thinkingmachines.ai](https://thinkingmachines.ai/news/inkling-interaction/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### En åben 27B-model fylder nu kun 6 GB og passer til en bærbar {#loyal-6gb}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Loyal 6GB presser en åben model med 27 milliarder parametre ned i en fil på cirka 6 GB, lille nok til en almindelig bærbar. Ifølge udviklerne scorer den endda højere end originalen.</p>

Gode lokale modeller er store. Qwen3.8-27B, en populær åben model, kræver i sin normale form mere hukommelse, end de fleste bærbare har.

LoyalAI har skrumpet den med en ekstrem form for kvantisering (se Forklaret). De fleste af dens tal gemmes som bare -1, 0 eller 1, så filen er 8,7 gange mindre. I test af at følge instruktioner og bruge værktøjer er den lige så god som originalen eller bedre. Den har Apache 2.0-licensen, så alle må bruge den.

Men tallene er LoyalAI's egne, og det er det første checkpoint af en model, der stadig trænes. Den kræver også en rettet udgave af llama.cpp, så den kan endnu ikke installeres med et enkelt klik.

<div class="why"><b>Derfor er det vigtigt</b><p>Kan en model af den størrelse køre godt på 6 GB, kræver en stærk privat assistent ikke længere en gaming-pc eller skyen. Dine chats og filer kan blive på din egen maskine.</p></div>

Kilde: [huggingface.co](https://huggingface.co/LoyalAI/loyal-6gb) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Kodeagenter sparer penge ved at rydde sjældnere op i hukommelsen {#lazysweep-context}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>En ny artikel viser, hvornår en AI-agent bør smide gammel, ubrugelig tekst ud af hukommelsen. Gør den det på det rigtige tidspunkt, falder prisen uden dårligere resultater.</p>

En kodeagent genlæser hele samtalen, med alle filer og testresultater, hver gang den gør noget. Prompt caching (se Forklaret) gør det billigere, fordi tekst, modellen allerede har læst, koster meget mindre anden gang.

Det skaber en fælde. Når en agent sletter et gammelt værktøjsresultat, skal alt efter det læses igen til fuld pris. Rydder den op for tit, betaler du for genlæsning. For sjældent, og du betaler for død tekst.

Forskerne behandler det som valget mellem at leje og at købe. Deres regel, LazySweep, markerer død tekst med det samme. Den fejer den først ud, når prisen for at beholde den er vokset til prisen for en oprydning. På tværs af 7.215 optagne sessioner lå den inden for 6,8 % af den bedst mulige plan. I live-test med kode løste den cirka lige så mange opgaver som oprydning med det samme. Den kostede 1,6 til 2,3 gange så meget for input.

Men live-testen var lille, med fem kørsler, og koden er ikke linket endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>Du lejer ski, indtil lejen svarer til prisen på et par, og så køber du. Agenter, der følger samme regel for deres hukommelse, er billigere at køre med samme resultat.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.28038) · <span class="tag tag-official">Officiel</span>
{: .sources}
