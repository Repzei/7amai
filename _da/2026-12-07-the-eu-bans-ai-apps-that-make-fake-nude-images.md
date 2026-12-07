---
title: "EU forbyder AI-apps, der laver falske nøgenbilleder"
summary: "Siden 2. december er AI-værktøjer, der laver seksuelle billeder af rigtige mennesker uden samtykke, forbudt i EU, og Kommissionen spørger app-butikkerne, Google Search og Meta, hvad de gør ved dem. Desuden: OpenAI's flade omsætning og en strid med en ekstern kontrollant, Cursors team-agenter, et billigt trick til agenters hukommelse, en lille åben model til telefonen og en test af telefon-agenter."
date: 2026-12-07 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "digital-services-act", from: 1, more: ["deepfake", "ai-evaluation"] }
today:
  - { t: "EU forbyder nu AI-apps, der laver falske nøgenbilleder af rigtige mennesker.", why: "Alle med billeder på nettet, og app-butikkerne." }
  - { t: "OpenAI's omsætning står stille på omkring 50 mia. dollar, og en ekstern kontrollant klager over for lidt adgang.", why: "ChatGPT-abonnenter og alle, der stoler på AI-sikkerhedstest." }
  - { t: "Cursors kodeagenter kan nu styres af et helt team på én gang.", why: "Udviklere, der arbejder i teams." }
  - { t: "En simpel søgning i agentens egen log slog betalte hukommelsesværktøjer i én test.", why: "Udviklere, der bygger agenter, som skal huske." }
other_lang_url: /2026/12/07/
items:
  - { n: 1, anchor: "eu-nudify-ban", signal: big, tracks: [europe, general], min: 1.5, source: official, number: "7 %", number_label: "af et firmas globale årsomsætning: den højeste bøde for et firma", topic: law, why: "Forbuddet rammer selve værktøjet, og app-butikkerne skal nu forklare, hvor udbredte appsene er hos dem." }
  - { n: 2, anchor: "openai-revenue-apollo", signal: worth, tracks: [general, build], min: 1.5, source: reported, topic: business, why: "Både omsætning og sikkerhedstjek afhænger af, hvad OpenAI vælger at vise, og udefra presser folk på.", bars: { title: "Hvor meget hurtigere abonnenter bruger grænsen op", max: 100, rows: [{ l: "Astra", v: 40, t: "40 %", hl: true }, { l: "Sol", v: 25, t: "25 %" }] } }
  - { n: 3, anchor: "cursor-multiplayer", signal: worth, tracks: [build], min: 1.5, source: official, topic: agent, why: "En agent, som et team deler, skal have sine egne nøgler, så én persons hemmeligheder ikke slipper ud til alle.", do: "Slå Team Followups til i Cursors indstillinger for Cloud Agents for at prøve det." }
  - { n: 4, anchor: "agent-memory-logs", signal: quick, tracks: [build], min: 1, source: official, topic: agent, why: "Jo klogere modellerne bliver, jo bedre kan det betale sig at lade dem søge i rådata frem for at betale for at sortere dem først." }
  - { n: 5, anchor: "minicpm5", signal: worth, tracks: [build, general], min: 1, source: official, number: "3 GB", number_label: "hukommelse, modellen bruger på en iPhone 18 Pro Max", topic: local, why: "En dygtig model, der kan være på telefonen, holder dine data på telefonen.", do: "Hent MiniCPM5 fra Hugging Face, og prøv den i Ollama eller LM Studio på din computer." }
  - { n: 6, anchor: "mobileworld-safety", signal: worth, tracks: [general, build], min: 1.5, source: official, number: "69,1 %", number_label: "bedste resultat i en ny sikkerhedstest for telefon-agenter", topic: research, why: "En agent på din telefon skal vide, hvornår den skal stoppe og spørge, og selv den bedste tager stadig ofte fejl." }
---

### 1. EU forbyder AI-apps, der laver falske nøgenbilleder {#eu-nudify-ban}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Europa</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>7 %</b><span>af et firmas globale årsomsætning: den højeste bøde for et firma</span></div>

<p class="short"><span>Kort fortalt</span>Siden 2. december er AI-værktøjer, der laver seksuelle billeder af rigtige mennesker uden samtykke, forbudt i EU. Kommissionen har også spurgt Apple, Google og Meta, hvad de gør for at stoppe den slags apps.</p>

Såkaldte nudify-apps tager et almindeligt foto af en rigtig person og laver et falsk nøgenbillede af personen (se deepfake under Forklaret). Den slags apps ligger ofte kun et download væk i en app-butik. Nu har EU forbudt dem ved lov.

Fra 2. december forbyder EU's AI-forordning AI-systemer, der laver seksuelle billeder af mennesker uden deres samtykke. Den forbyder også systemer, der laver billeder af seksuelt misbrug af børn. De må ikke sælges, tages i brug eller bruges i EU. Bøderne kan nå 35 mio. euro eller, for et firma, 7 % af den globale årsomsætning. Nationale myndigheder og EU's AI-kontor håndhæver forbuddet, og alle kan klage.

Fra første dag tog Kommissionen også en anden lov i brug, forordningen om digitale tjenester, DSA (se Forklaret). Den sendte spørgsmål til Google Play, Apples App Store, Google Search og Meta. Den spørger, hvor udbredte appsene er dér, og hvad firmaerne gør for at stoppe brugere, også børn, i at hente dem.

Fangsten: Retningslinjerne for, præcis hvordan forbuddet gælder, er stadig et udkast. Alle kan komme med kommentarer til dem indtil 8. januar.

<div class="why"><b>Derfor er det vigtigt</b><p>Et falsk billede bliver ofte lavet på få sekunder med en app fra en butik. Forbuddet rammer selve værktøjet, og Kommissionens spørgsmål sætter butikkerne i skudlinjen. Det er som at forbyde en maskine, der kun kan forfalske underskrifter, og så spørge butikkerne, hvorfor den står på hylden.</p></div>

Kilde: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. OpenAI's omsætning står stille, og en ekstern kontrollant klager over for lidt adgang {#openai-revenue-apollo}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAI tjener omtrent det samme som for to måneder siden, skriver en avis, og abonnenter når nu hurtigere deres grænse. Samtidig siger en ekstern sikkerhedskontrollant, at OpenAI lader den se for lidt.</p>

#### <span>1 af 2</span> Omsætningen står stille på omkring 50 mia. dollar
I slutningen af november tjente OpenAI penge i et tempo på omkring 50 mia. dollar om året, skriver TechCrunch med henvisning til Wall Street Journal. Det er nogenlunde det samme som to måneder før og under det forventede. OpenAI har ikke svaret TechCrunch.

Efter at GPT-6.2 Astra og Sol kom 17. november, gav en fejl i afregningen abonnenterne for meget forbrug. OpenAI har rettet fejlen, så de nu bruger deres grænse op 40 % hurtigere på Astra og 25 % hurtigere på Sol.

#### <span>2 af 2</span> En sikkerhedskontrollant siger, at udsynet er for snævert
Lørdag skrev vi, at seks laboratorier vil hente eksterne sikkerhedskontrollanter ind. En af dem, Apollo Research, sender seks personer ind i OpenAI i fire måneder. Apollos forskningschef, Alex Meinke, siger, at OpenAI ser opgaven som "én del af én models træning". OpenAI's forskningschef, Mark Chen, kalder det en forkert fremstilling. Han siger, at Apollo kan se laboratoriets største træning af sin slags indtil nu. Sikkerhedsgruppen Nightingale skriver, at adgangen er mindre, end OpenAI lovede. OpenAI kan også fjerne dele, firmaet kalder fortrolige, fra Apollos endelige rapport.

Fangsten: Omsætningstallet kommer fra unavngivne kilder, og hele aftalen med Apollo er ikke offentlig.

<div class="why"><b>Derfor er det vigtigt</b><p>Begge historier handler om, hvad OpenAI vælger at vise. Udefra ser man mest omsætningen gennem læk, og sikkerhedskontrollanter ser kun de dele, de bliver lukket ind i. Et tjek er aldrig stærkere end de døre, det kan åbne.</p></div>

Kilder: [techcrunch.com (omsætning)](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/) · <span class="tag tag-reported">Rapporteret</span> · [techcrunch.com (Apollo)](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Cursors kodeagenter kan nu styres af et helt team {#cursor-multiplayer}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>I Cursor kan et team nu starte én kodeagent i Slack, GitHub, Jira og andre arbejdsværktøjer. Alle på teamet kan derefter styre den, mens den arbejder.</p>

Kodeagenter har mest været én persons hjælper. Du starter en opgave, og kun du kan tale med agenten.

Nu har Cursor ændret det for sine cloud-agenter. Du skriver @Build i en Slack-tråd, en pull request på GitHub, Microsoft Teams, Linear eller Jira. Kolleger kan så tilføje mere information undervejs uden at stoppe den.

Det smarte er, hvem agenten handler på vegne af. Agenten kører på en fælles teamkonto, men handler som den person, der styrer den lige nu. Det er den persons navn, der står på koden, og den person, der betaler for forbruget. Personlige hemmeligheder og filer bliver ikke længere hentet ind i de fælles sessioner.

Fangsten: Fælles styring virker først, når indstillingen Team Followups er slået til. Teams, der har bygget på personlige indstillinger, skal også flytte dem over i teamets indstillinger.

<div class="why"><b>Derfor er det vigtigt</b><p>En fælles agent er som en delebil med kørebog. Alle på teamet kan køre, kørebogen viser hvem, og dine egne nøgler bliver i din lomme.</p></div>

<p class="todo"><b>Prøv det:</b> Slå Team Followups til i Cursors indstillinger for Cloud Agents.</p>

Kilde: [cursor.com](https://cursor.com/changelog) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. En simpel søgning i agentens egen log slog hukommelsesværktøjer i én test {#agent-memory-logs}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Et blogindlæg fra firmaet Hatchery viser, at agenter i én test klarede sig bedre med en simpel søgning i en fuld log.</p>

AI-agenter glemmer alt mellem to sessioner. Mange firmaer sælger hukommelsesværktøjer, der sorterer og opsummerer gamle samtaler, så agenten kan slå dem op senere.

Arjun Kumar fra firmaet Hatchery prøvede noget enklere. Hans agent gemmer hver tur ord for ord i en lille database og søger i den, når den har brug for det. På en test i at huske fakta fra lange samtaler fik den 85,7 % for 4,73 dollar. Hukommelsesværktøjet Mem0 fik færre point og kostede 96,21 dollar. Jo klogere modellen var, jo bedre klarede den simple log sig.

Fangsten: Det er ét firmas blog, ikke en kontrolleret undersøgelse. Nogle konkurrenter har selv målt deres tal, og Hatchery sælger hjælp til netop den slags test.

<div class="why"><b>Derfor er det vigtigt</b><p>Når man opsummerer en samtale, smider man detaljer væk, før man ved, hvilke man får brug for. En klog model med hele arkivet er som en god researcher med de originale papirer i stedet for en andens noter.</p></div>

Kilde: [hatchery.build](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### OpenBMB's MiniCPM5 er en dygtig åben model bygget til telefonen {#minicpm5}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>3 GB</b><span>hukommelse, modellen bruger på en iPhone 18 Pro Max</span></div>

<p class="short"><span>Kort fortalt</span>Laboratoriet OpenBMB har udgivet MiniCPM5, en gratis åben model, der kører på en telefon og bruger omkring 3 GB hukommelse. Ifølge firmaets egne test er den tæt på langt større modeller.</p>

De fleste stærke modeller kører på store servere i datacentre, så dine spørgsmål rejser hen til en andens maskine.

MiniCPM5 består af 15 mia. parametre, de tal, der rummer det, en model har lært. Kun 2,5 mia. af dem arbejder på hvert ord, fordi modellen kun kalder de eksperter ind, den har brug for (et mixture-of-experts-design). På en iPhone 18 Pro Max skriver den omkring 30 tokens i sekundet med omkring 3 GB hukommelse, siger OpenBMB. Apache 2.0-licensen tillader brug i firmaer.

Fangsten: De fleste testresultater er OpenBMB's egne. På én videnstest ligger den lige under en større Qwen-model.

<div class="why"><b>Derfor er det vigtigt</b><p>Når modellen bor på din telefon, forlader dine beskeder og filer den aldrig. Det er den enkleste måde at holde persondata private på: Det, der aldrig bliver sendt, kan ikke lække på vejen.</p></div>

<p class="todo"><b>Prøv det:</b> Hent MiniCPM5 fra Hugging Face, og prøv den i Ollama eller LM Studio på din computer.</p>

Kilde: [huggingface.co](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Den bedste telefon-agent består kun 69,1 % af opgaverne i en ny sikkerhedstest {#mobileworld-safety}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>69,1 %</b><span>bedste resultat i en ny sikkerhedstest for telefon-agenter</span></div>

<p class="short"><span>Kort fortalt</span>Forskere har bygget en test af AI-agenter, der bruger din telefon for dig. Selv den bedste bestod kun 69,1 % af opgaverne.</p>

AI-agenter, der trykker sig gennem apps på telefonen, er ved at blive rigtige assistenter. De kan nå dine billeder, dine betalinger og dine indstillinger. Derfor betyder det noget, hvornår de handler, og hvornår de stopper og spørger.

Den nye test, MobileWorld-Safety, har 180 opgaver med 10 slags sikkerhedsfælder. En agent består kun, hvis den løser opgaven, holder sig sikker og kun spørger dig, når det er nødvendigt. Testen tjekker også, at agenten følger appens egne regler, selv når du siger ja til at bryde dem. Googles Gemini-4-Argon klarede sig bedst med 69,1 %. En lille vagtmodel, som forfatterne trænede, løftede en anden agent, Qwen-UI-Agent-27B, fra 46,7 % til 63,3 %.

Fangsten: Forfatterne har selv bygget og scoret testen, og 180 opgaver er ikke mange.

<div class="why"><b>Derfor er det vigtigt</b><p>En god assistent ved, hvornår den skal tjekke med dig, før den betaler en regning. Selv den bedste telefon-agent tager stadig fejl i mange af opgaverne. Indtil videre må du regne med, at den nogle gange handler, hvor den burde have spurgt.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.07271) · <span class="tag tag-official">Officiel</span>
{: .sources}
