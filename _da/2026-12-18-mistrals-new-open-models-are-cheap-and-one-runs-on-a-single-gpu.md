---
title: "Mistral lancerer billige åbne modeller, og den ene kan køre på ét grafikkort"
summary: "Mistral har udgivet to åbne modeller, og en uafhængig testgruppe kalder den ene den bedste åbne model uden for Kina. Desuden: Googles stemme-AI, man kan afbryde, og en lukket sikkerhedsmodel, et læk i 1Password, en amerikansk plan om at slukke smuglede AI-chips, Cognition køber et sikkerhedsfirma, llama.cpp indstiller sig selv, og AI-hukommelse, der blander folk sammen."
date: 2026-12-18 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "model-license", from: 1, more: ["mixture-of-experts", "ai-memory"] }
today:
  - { t: "Mistral har udgivet to billige åbne modeller, og den mindste kan køre på ét grafikkort.", why: "Firmaer, der vil køre en stærk model på deres egen hardware." }
  - { t: "Google lancerer stemme-AI, man kan afbryde, og en sikkerhedsmodel kun til godkendte partnere.", why: "Alle, der taler med en assistent, og alle, der forsvarer netværk." }
  - { t: "En hjemmeside kunne læse gemte mailadresser fra 1Passwords autofyld uden et klik.", why: "Alle, der bruger 1Passwords udvidelse til browseren." }
  - { t: "USA vil have AI-chips til at slukke sig selv, hvis de smugles til Kina.", why: "Alle, der køber eller lejer AI-chips uden for USA." }
  - { t: "Cognition, firmaet bag kodeagenten Devin, har købt sikkerhedsfirmaet Zellic.", why: "Alle, der følger, hvor firmaerne bag kodeagenter er på vej hen." }
other_lang_url: /2026/12/18/
items:
  - { n: 1, anchor: "mistral-5-open-models", signal: big, tracks: [build, general, europe], min: 2, source: official, number: "40", number_label: "point hos Artificial Analysis, bedste åbne model uden for Kina", topic: open, why: "De stærkeste åbne modeller kom mest fra Kina. Nu får firmaer en fra Europa, som de selv kan køre.", do: "Prøv Mistral 5 Flash via OpenRouter eller Mistrals API, før du beslutter, om du vil køre den selv." }
  - { n: 2, anchor: "google-voice-titanium", signal: big, tracks: [build, general], min: 1.5, source: official, topic: voice, why: "Stemme-AI begynder at føles som et telefonopkald, og Google låser sin stærkeste hackermodel inde." }
  - { n: 3, anchor: "1password-autofill-leak", signal: worth, tracks: [general], min: 1, source: official, topic: security, why: "En side, du bare besøger, kunne finde din mailadresse uden et eneste klik.", do: "Opdatér 1Passwords udvidelse til 8.12.50.20 eller nyere, og slå mails og brugernavne fra i autofyld-forslagene.", steps: { title: "Sådan virker lækket", list: ["Siden skriver et gæt i et skjult felt", "1Passwords menu filtrerer de gemte ting", "Siden måler, om menuen stadig er der", "Er den det, er gættet rigtigt"] } }
  - { n: 4, anchor: "chips-kill-switch", signal: worth, tracks: [general], min: 1, source: reported, topic: chips, why: "Købere uden for USA skulle stole på, at deres chips ikke går i stå på grund af et forkert signal." }
  - { n: 5, anchor: "cognition-zellic", signal: quick, tracks: [general, build], min: 0.5, source: reported, topic: business, why: "Firmaer, der bygger kodeagenter, vil nu også sælge låsene." }
  - { n: 6, anchor: "llama-cpp-moe-cache-fit", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "Programmet klarer nu justeringen selv, så flere får en brugbar fart ud af den hardware, de har.", do: "Opdatér llama.cpp til build b13435 eller nyere, og tilføj --moe-cache-fit, når du indlæser en MoE-model." }
  - { n: 7, anchor: "memory-my-mom", signal: worth, tracks: [general, build], min: 1, source: official, topic: research, number: "39 af 120", number_label: "testsamtaler, hvor Graphiti blandede fakta sammen, mod 3 med navne", why: "En assistent, der gemmer fakta under den forkerte person, svarer sikkert og med de forkerte fakta." }
---

### 1. Mistral lancerer billige åbne modeller, og den ene kan køre på ét grafikkort {#mistral-5-open-models}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">2 min</span></p>
<div class="number"><b>40</b><span>point hos Artificial Analysis, bedste åbne model uden for Kina</span></div>

<p class="short"><span>Kort fortalt</span>Det franske AI-firma Mistral har udgivet to åbne modeller, Mistral 5 Nano og Flash. En uafhængig testgruppe kalder Flash den bedste åbne model bygget uden for Kina, og Nano kan køre på ét grafikkort.</p>

I oktober udgav Mistral Large 4, en model med 1 billion parametre. Den var stærk, men alt for stor til, at de fleste firmaer selv kunne køre den.

Torsdag lagde Mistral vægtene til Mistral 5 Nano og Mistral 5 Flash på Hugging Face. Begge er forhåndsudgaver, bygget sammen med NVIDIA.

Begge er en mixture of experts, så kun en lille del af modellen arbejder på hvert token. Nano har 95 mia. parametre, men bruger kun 7 mia. ad gangen, så den kan være på ét grafikkort til datacentre.

Via Mistrals API koster Nano 0,30 dollar pr. million tokens ud, og Flash koster 0,60 dollar.

Artificial Analysis, en uafhængig testgruppe, giver Flash 40 point på sit indeks for intelligens. Det gør den til den bedste åbne model, der er udviklet uden for Kina. På Mistrals egen kodetest løser Flash 77 % af opgaverne, mod 60 % for Large 4.

Men licensen er ikke helt åben (se Forklaret). Firmaer med over 1 mia. dollar i årlig omsætning og firmaer, der sælger modellen som en hostet tjeneste, skal lave en særskilt aftale med Mistral. De fleste andre tal kommer også fra Mistrals egne grafer.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu kom de stærkeste åbne modeller mest fra kinesiske firmaer som DeepSeek, Qwen og GLM. Mistral siger, at Flash nu er på højde med deres nyeste modeller. Så får firmaer i Europa en stærk model tættere på, som de kan køre på deres egen hardware.</p></div>

<p class="todo"><b>Prøv det:</b> Prøv Mistral 5 Flash via OpenRouter eller Mistrals API, før du beslutter, om du vil køre den selv.</p>

Kilder: [mistral.ai](https://mistral.ai/news/mistral-5/) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) · <span class="tag tag-official">Officiel</span> · [artificialanalysis.ai](https://artificialanalysis.ai/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Google lancerer stemme-AI, man kan afbryde, og en lukket sikkerhedsmodel {#google-voice-titanium}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Google har udgivet to stemmemodeller, der kan klare at blive afbrudt, lidt som et menneske i telefonen. Google har også lanceret Gemini Titanium, en sikkerhedsmodel, som kun godkendte partnere må bruge.</p>

#### <span>1 af 2</span> Stemme-AI, der lytter, mens den taler
De fleste stemmeassistenter skiftes til at tale. Du taler, den venter, og så svarer den, så hvis du afbryder, går den tit i stå. Googles nye Gemini Live Duplex 1 lytter, ser live video og taler på samme tid. Den kan reagere, mens du afbryder, men den virker bedst på engelsk.

Søstermodellen Gemini Live 1 er lavet til stemmeagenter på mere end 70 sprog. På en test af opgaver løst med stemmen klarer den 88,0 %, op fra 79,2 % for den tidligere model. Udviklere kan bruge begge i dag, og Live 1 er på vej ud i Gemini-appen på telefoner.

#### <span>2 af 2</span> En sikkerhedsmodel bag lås og slå
Gemini Titanium finder og lukker sikkerhedshuller. I en tidlig test brugte fem forskere den til at melde mere end 100 zero-days, huller ingen kendte til, på 48 timer. Google giver den kun til godkendte partnere, fx dem, der driver kritisk infrastruktur, og allierede regeringer.

Men alle resultaterne kommer fra Google og partnerne, og ingen udefra har tjekket dem.

<div class="why"><b>Derfor er det vigtigt</b><p>At tale med en AI begynder at føles som et rigtigt telefonopkald, med afbrydelser og det hele. Samtidig låser Google sin stærkeste sikkerhedsmodel inde, for en model, der finder et hul, kan også bryde ind gennem det.</p></div>

Kilder: [blog.google (stemme)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) · <span class="tag tag-official">Officiel</span> · [blog.google (Titanium)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. En hjemmeside kunne læse gemte mailadresser fra 1Passwords autofyld {#1password-autofill-leak}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Forskere har vist, at en hjemmeside kunne læse navne, kortcifre og mailadresser fra 1Passwords menu til autofyld. 1Password har lukket det meste, men mailadresser lækker stadig med standardindstillingerne.</p>

En password manager skal kun udfylde dine oplysninger, når du beder om det. Forskere fra sikkerhedsfirmaet Terra fandt en vej uden om i 1Passwords udvidelse til browseren, mens boksen er låst op.

Siden kan ikke læse menuen, men den kan måle dens størrelse. Så skriver den gæt i et skjult felt, og menuen filtrerer de gemte ting efter gættet. Bliver menuen stående, er gættet rigtigt.

På deres testboks fik forskerne en hel mailadresse ud på under 30 sekunder.

1Password lukkede lækket af kort 1. december og af navne 15. december. Men firmaet valgte at beholde matchningen på mailadresser, så de lækker stadig, medmindre du slår det fra.

<div class="why"><b>Derfor er det vigtigt</b><p>Lækket kræver intet klik. En side, du bare besøger, kunne finde ud af, hvilken mailadresse du bruger. Det er præcis det, en password manager skal beskytte.</p></div>

<p class="todo"><b>Gør dette:</b> Opdatér 1Passwords udvidelse til 8.12.50.20 eller nyere. Slå derefter "Show emails and usernames in autofill suggestions" fra under Settings, Autofill & save.</p>

Kilde: [terra.security](https://www.terra.security/blog/1leak-1password-autofill-leak) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. USA vil have AI-chips til at slukke sig selv, hvis de smugles til Kina {#chips-kill-switch}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>USA's handelsminister, Howard Lutnick, siger, at chipproducenter skal bygge software ind, der slukker AI-chips med eksportforbud, hvis de havner i Kina. Han venter reglen inden for en måned.</p>

USA forbyder salg af sine stærkeste AI-chips til Kina, men smuglere får dem derhen alligevel. Ved en høring i Senatet torsdag indrømmede Lutnick, at hans ministerium ikke kan stoppe det hele. Derfor vil han have chipproducenter som Nvidia til at bære mere af byrden.

Nvidia har allerede frivillig software, der viser, hvor firmaets chips er. Men at vide, hvor en chip er, er noget andet end at slukke den, skriver TechCrunch. Chippene er dyre, så en fejlagtig slukning vil koste meget.

<div class="why"><b>Derfor er det vigtigt</b><p>En chip, som en regering kan slukke på afstand, er et andet produkt. Købere uden for USA skulle stole på, at deres hardware ikke går i stå på grund af et forkert signal.</p></div>

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. Cognition, firmaet bag kodeagenten Devin, køber sikkerhedsfirmaet Zellic {#cognition-zellic}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">½ min</span></p>

<p class="short"><span>Kort fortalt</span>Cognition, firmaet bag kodeagenten Devin, har købt sikkerhedsfirmaet Zellic.</p>

Cognition har købt Zellic, firmaets andet sikkerhedskøb på under to måneder, uden at sige, hvad det kostede. Medstifteren siger, at AI gør angreb billigere endnu hurtigere, end den gør forsvar billigere. Firmaer, der bygger kodeagenter, vil nu også sælge låsene.

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/16/cognition-acquires-zellic-its-second-cyber-acquisition-in-as-many-months/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### llama.cpp kan nu selv vælge indstillinger til store modeller på dit grafikkort {#llama-cpp-moe-cache-fit}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>En ny funktion i llama.cpp vælger indstillingerne, når store mixture-of-experts-modeller skal køre på en almindelig pc. I én test blev farten mere end fordoblet.</p>

Modeller som Mistral 5 Nano er for store til et grafikkort derhjemme. Det gratis program llama.cpp kan dele dem op: De dele, der er i brug, ligger på grafikkortet, og resten venter i den almindelige hukommelse. Men det virker kun godt med de rigtige indstillinger, og dem finder man ved at prøve sig frem.

Den nye funktion --moe-cache-fit, der kom torsdag i build b13435, vælger indstillingerne for dig. Ifølge udvikleren kan en ujusteret opsætning køre 1,8 til 3,1 gange langsommere end en justeret. En tester så Gemma 4 gå fra 64 til 158 tokens i sekundet.

Men omhyggelig justering i hånden kan stadig slå den, og på nogle maskiner er gevinsten lille.

<div class="why"><b>Derfor er det vigtigt</b><p>At køre en stor model derhjemme krævede før en aften med at skrue på indstillinger. Nu klarer programmet det selv, så flere får en brugbar fart ud af den hardware, de allerede har.</p></div>

<p class="todo"><b>Prøv det:</b> Opdatér llama.cpp til build b13435 eller nyere, og tilføj --moe-cache-fit, når du indlæser en MoE-model.</p>

Kilder: [github.com/ggml-org (pull request)](https://github.com/ggml-org/llama.cpp/pull/34318) · <span class="tag tag-official">Officiel</span> · [github.com/ggml-org (udgivelser)](https://github.com/ggml-org/llama.cpp/releases) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### AI-hukommelse blander tit "min bror" sammen med en andens {#memory-my-mom}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>39 af 120</b><span>testsamtaler, hvor Graphiti blandede fakta sammen, mod 3 med navne</span></div>

<p class="short"><span>Kort fortalt</span>Hukommelsessystemer til AI-assistenter gemmer tit fakta under den forkerte person, når folk siger "min bror" i stedet for et navn. Et nyt studie har målt, hvor tit.</p>

Mange assistenter husker nu fakta om dig mellem samtalerne (se Forklaret). Men "min mor" er en anden person, alt efter hvem der taler.

En forsker skrev 120 testsamtaler mellem to personer, hvor hver for eksempel nævner sin egen bror. De samme fakta blev også skrevet med navne, som "Kiras bror". Derefter gemte tre open source-systemer til hukommelse dem.

Med "min bror" blandede Graphiti fakta sammen eller gemte dem forkert i 39 af de 120 samtaler. Med navne skete det i 3. Cognee og Mem0 lavede også flere fejl, men færre.

Men navneudgaven ændrer mere end ét ord, påpeger forfatteren, og artiklen er en ny preprint.

<div class="why"><b>Derfor er det vigtigt</b><p>En assistent, der gemmer fakta under den forkerte person, svarer sikkert og med de forkerte fakta. Jo mere vi lader AI huske for os, jo mere betyder de stille forvekslinger.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.25673) · <span class="tag tag-official">Officiel</span>
{: .sources}
