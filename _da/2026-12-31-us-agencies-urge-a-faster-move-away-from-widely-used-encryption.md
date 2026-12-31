---
title: "Amerikanske myndigheder: Udbredt kryptering skal skiftes hurtigere ud"
summary: "USA's sikkerhedsmyndigheder har nævnt de krypteringsmetoder, der skal skiftes ud først, efter at AI-laboratorier fandt nye angreb, og NIST sætter en grænse for P-256 og Ed25519 ved udgangen af 2027. Desuden: nye AI-regler træder i kraft 1. januar i Danmark, New York, Colorado og Californien, SpaceX skal have trænet Grok på Claudes svar, GitHub flytter regningen for Copilots kodegennemgang, Alibabas Qwen-Image-3.5, et lokalt kreativt værksted fra Unsloth, og hvorfor én testkørsel tager fejl af agentændringer."
date: 2026-12-31 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "elliptic-curve-cryptography", from: 1, more: ["deepfake", "distillation"] }
today:
  - { t: "Amerikanske myndigheder har nævnt den kryptering, der skal skiftes først, og NIST sætter en frist i 2027.", why: "Firmaer med hjemmesider, apps eller gammelt udstyr." }
  - { t: "Nye AI-regler om deepfakes, store modeller og chatbots træder i kraft 1. januar.", why: "Folk i Danmark og firmaer, der betjener fire steder." }
  - { t: "Hold hos SpaceX trænede Grok på Claudes svar, skriver New York Times.", why: "Alle, der følger kampen mellem AI-laboratorierne." }
  - { t: "GitHub sender nu som standard regningen for Copilots kodegennemgang til organisationen.", why: "Administratorer af Copilot Business og Enterprise." }
  - { t: "Alibaba siger, at Qwen-Image-3.5 bevarer detaljerne over mere end 100 redigeringer.", why: "Folk, der redigerer billeder med AI." }
other_lang_url: /2026/12/31/
items:
  - { n: 1, anchor: "encryption-cutoff-2027", signal: big, tracks: [build, general], min: 2, source: official, number: "31. december 2027", number_label: "sidste dag, NIST tillader P-256 og Ed25519 til ny brug", topic: security, why: "Firmaer, der bruger metoderne, har nu en fast dato, og det tager lang tid at skifte kryptering.", do: "Find ud af, hvor jeres systemer bruger P-256, Ed25519, DSA eller RSA, og planlæg skiftet til NIST's post-kvante-metoder." }
  - { n: 2, anchor: "ai-rules-january-1", signal: big, tracks: [general, europe, build], min: 2, source: official, topic: law, why: "Folk får nye rettigheder mod AI-kopier af dem selv og mod chatbots, der lader som om, de er mennesker." }
  - { n: 3, anchor: "spacex-grok-claude", signal: worth, tracks: [general, build], min: 1.5, source: reported, topic: business, why: "Laboratorierne holder nu øje med, hvordan konkurrenter bruger deres modeller, og et forbud mod træning er svært at håndhæve." }
  - { n: 4, anchor: "copilot-review-billing", signal: quick, tracks: [build], min: 0.5, source: official, topic: price, why: "En organisations regning for Copilot kan vokse, uden at nogen har ændret en indstilling." }
  - { n: 5, anchor: "qwen-image-3-5", signal: quick, tracks: [build, general], min: 0.5, source: reported, topic: image, why: "Folk, der redigerer et billede i mange trin, kan prøve en model bygget til det via et API." }
  - { n: 6, anchor: "unsloth-creative-studio", signal: worth, tracks: [build, general, europe], min: 1, source: official, topic: local, why: "Billeder, video og stemmeklip kan laves på din egen pc, så prompts og billeder bliver der." }
  - { n: 7, anchor: "single-run-agent-tests", signal: worth, tracks: [build], min: 1.5, source: official, topic: research, why: "Én kørsel før og efter måler mest støj, så hold skal køre testen flere gange for hver opgavetype." }
---

### 1. Amerikanske myndigheder: Udbredt kryptering skal skiftes hurtigere ud {#encryption-cutoff-2027}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">2 min</span></p>
<div class="number"><b>31. december 2027</b><span>sidste dag, NIST tillader P-256 og Ed25519 til ny brug</span></div>

<p class="short"><span>Kort fortalt</span>USA's sikkerhedsmyndigheder har nævnt de krypteringsmetoder, som firmaer skal skifte ud først, efter at AI-laboratorier fandt nye angreb. NIST tillader ikke P-256 og Ed25519 til ny brug efter 31. december 2027.</p>

NSA og andre amerikanske myndigheder udsendte en opfølgende erklæring 30. december. Den 2. december advarede de om, at førende AI-laboratorier havde fundet nye matematiske angreb på kryptering. Dengang koblede de ikke fundene til bestemte metoder. Nu nævner de de metoder, der er i fare. På listen står DSA, gamle former for Diffie-Hellman og parringsbaseret kryptografi. Der står også elliptiske kurver, der er mindre end P-384, fx P-256 og Ed25519 (se Forklaret). Nogle skal håndteres med det samme, og resten skal skiftes ud hurtigere end planlagt.

P-256 er meget udbredt på nettet, skriver TNW. Samme familie af metoder er med til at beskytte beskedapps, browsing, noget netbank og betalinger med kryptovaluta.

NIST, USA's standardiseringsorgan, satte samme dag datoer på skiftet. Efter 31. december 2027 må P-256 og Ed25519 kun bruges til at tjekke gamle signaturer, ikke til at beskytte noget nyt. RSA og de større kurver frarådes efter 2028. Efter 2032 vil NIST som hovedregel ikke tillade metoder, som en kvantecomputer kan bryde. NIST henviser til angreb, som amerikanske AI-laboratorier for nylig har afsløret.

Hverken myndighederne eller laboratorierne har beskrevet angrebene. OpenAI og Anthropic har sagt, at deres ikke-udgivne modeller fandt svaghederne, ifølge TNW. Embedsmænd siger til CyberScoop, at de ikke har set noget siden den første erklæring, der gør situationen "mere alvorlig".

<div class="why"><b>Derfor er det vigtigt</b><p>Firmaer, der bygger på disse metoder, har nu en fast dato, et år ude i fremtiden. Det tager lang tid at skifte kryptering, så firmaer med gammelt udstyr har mest at gøre og ingen tid at spilde.</p></div>

<p class="todo"><b>Gør dette:</b> Find ud af, hvor jeres systemer bruger P-256, Ed25519, DSA eller RSA, og planlæg skiftet til de post-kvante-metoder, som NIST godkendte i 2024.</p>

Kilder: [csrc.nist.gov](https://csrc.nist.gov/projects/crypto-transitions) · <span class="tag tag-official">Officiel</span> · [thenextweb.com](https://thenextweb.com/news/nsa-encryption-list-ai-p-256-nist-2027) · <span class="tag tag-reported">Rapporteret</span> · [cyberscoop.com](https://cyberscoop.com/federal-agencies-warn-mitigate-encryption-algorithms-post-quantum-immediately/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Nye AI-regler træder i kraft 1. januar i Danmark, New York, Colorado og Californien {#ai-rules-january-1}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">Build</span><span class="track">2 min</span></p>

<p class="short"><span>Kort fortalt</span>Fra i morgen kan danskere kræve, at deepfakes af dem bliver fjernet. I USA træder nye delstatsregler i kraft for de største modeludviklere og for chatbots.</p>

#### <span>1 af 3</span> Danmark: AI-kopier af en person kræver samtykke
Den nye danske lov træder i kraft 1. januar 2027. Det bliver ulovligt at dele digitale efterligninger af en virkelig persons ansigt eller stemme uden samtykke, og det samme gælder kunstneres optrædener. Sociale medier skal fjerne ulovlige efterligninger, når nogen anmelder dem. Loven er civilretlig, ikke strafferetlig, så man kan kræve fjernelse og erstatning, skriver Atak.dk. Satire og parodi er undtaget, og den, der deler en efterligning, skal bevise samtykket.

#### <span>2 af 3</span> New York: store modeludviklere skal indberette hændelser
New Yorks RAISE Act gælder for udviklere af frontiermodeller, altså modeller, der er trænet med mere regnekraft end en fast grænse i loven. De skal indberette alvorlige sikkerhedshændelser inden for 72 timer, og inden for 24 timer, hvis nogen snart kan blive dræbt eller kommer alvorligt til skade. Udviklere med en årlig omsætning over 500 millioner dollar skal desuden registrere sig hos delstatens finanstilsyn og offentliggøre en sikkerhedsplan.

#### <span>3 af 3</span> Colorado og Californien: chatbots skal sige, at de er AI
Colorados chatbotlov kræver, at brugerne får at vide, at de taler med AI. Udbyderne skal også vurdere brugernes alder, beskytte mindreårige og følge en plan, når nogen nævner selvskade. Californien kræver, at store firmaers kundeservicebots siger, at de ikke er mennesker, og at kunderne kan bede om et menneske. En overtrædelse i Colorado kan koste op til 20.000 dollar, skriver advokatfirmaet Alston & Bird.

<div class="why"><b>Derfor er det vigtigt</b><p>Folk får nye rettigheder mod AI-kopier af dem selv og mod chatbots, der lader som om, de er mennesker. Fra i morgen skal sociale medier reagere på danske anmeldelser, og store modeludviklere og chatbot-udbydere skal følge de amerikanske regler.</p></div>

Kilder: [kum.dk](https://kum.dk/aktuelt/nyheder/lov-om-beskyttelse-af-personlige-kendetegn-er-vedtaget) · <span class="tag tag-official">Officiel</span> · [atak.dk](https://www.atak.dk/artikler/deepfake-loven-er-vedtaget-det-kan-du-kraeve-hvis-du-bliver-efterlignet/) · <span class="tag tag-reported">Rapporteret</span> · [dfs.ny.gov](https://www.dfs.ny.gov/digit/Frontier-Developers) · <span class="tag tag-official">Officiel</span> · [leg.colorado.gov](https://leg.colorado.gov/bills/hb26-1263) · <span class="tag tag-official">Officiel</span> · [alston.com](https://www.alston.com/en/insights/publications/2026/12/ai-automated-decision-making-chatbot-regulations) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. SpaceX trænede Grok på Claudes svar, skriver New York Times {#spacex-grok-claude}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>I mere end et år trænede hold hos SpaceX til tider Grok på Claudes svar, selv om Anthropics vilkår forbyder det, skriver New York Times. Elon Musk kalder artiklen "halve sandheder og direkte løgne", men han afviser ikke træningen.</p>

Avisen har talt med mere end et dusin nuværende og tidligere ansatte hos SpaceX og læst interne notater, skriver The Decoder. Holdene sammenlignede Grok med Claude og brugte nogle gange Claudes svar som træningsdata. Det kaldes destillation (se Forklaret). Da Anthropic spærrede for det, brugte ingeniørerne private konti og andre udbydere. Efter klager fra Anthropics ledelse lukkede SpaceX de ansattes adgang til Claude. Ansatte hos Tesla og nogle ingeniører hos SpaceX fik den igen efter få dage, men Grok-holdet gjorde ikke, ifølge artiklen.

Musk skrev på X, at Grok trænes på omkring 130 billioner tokens. "Et mikroskopisk antal kodeeksempler fra Anthropic er ligegyldigt," tilføjede han. Han skrev også, at striden var løst på få dage, og at Tesla underskrev en langsigtet aftale med Anthropic i sidste uge. Parterne er også bundet sammen på anden vis, fordi Anthropic lejer regnekraft hos SpaceX.

<div class="why"><b>Derfor er det vigtigt</b><p>AI-laboratorierne holder nu øje med, hvordan konkurrenterne bruger deres modeller, også når de samtidig er forretningspartnere. Et forbud mod at træne på en models svar er svært at håndhæve, for de ansatte fandt i denne sag veje uden om spærringerne.</p></div>

Kilder: [the-decoder.com](https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/) · <span class="tag tag-reported">Rapporteret</span> · [siliconangle.com](https://siliconangle.com/2026/12/30/report-spacex-suspended-employees-access-to-anthropic-models-over-ai-distillation) · <span class="tag tag-reported">Rapporteret</span> · [finance.yahoo.com](https://finance.yahoo.com/technology/article/musk-reveals-long-term-tesla-deal-with-anthropic-after-report-spacex-secretly-used-its-ai-to-train-grok-185059921.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. GitHub sender nu regningen for Copilots kodegennemgang til organisationen {#copilot-review-billing}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">½ min</span></p>

Siden 30. december betaler den organisation, der ejer et repository, for Copilots kodegennemgang, når medlemmer med licens bruger den. Før gik det fra medlemmets egen kvote. Ændringen gælder Copilot Business og Enterprise, hvor intet valg var gemt. Administratorer kan vælge Member i Copilots politikindstillinger, så regningen ikke vokser ubemærket.

Kilde: [github.blog](https://blog.github.com/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 5. Alibaba: Ny billedmodel bevarer detaljerne over 100 redigeringer {#qwen-image-3-5}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">½ min</span></p>

Alibaba har udgivet Qwen-Image-3.5, der laver og redigerer billeder og kan tage op til 10 referencebilleder. Ifølge Alibaba bevarer den de urørte dele af billedet over mere end 100 redigeringer i træk, men ingen har testet det uafhængigt. Modellen kører kun via Alibabas API, så lange redigeringsforløb kan prøves dér, ikke på egen maskine.

Kilder: [the-decoder.com](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/) · <span class="tag tag-reported">Rapporteret</span> · [qwen.ai](https://qwen.ai/blog?id=qwen-image-3.5) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Unsloths lokale app laver nu billeder, video og lyd på din egen pc {#unsloth-creative-studio}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Unsloths desktop-app, der kører AI-modeller på brugerens egen computer, fik 30. december et Creative Studio. Det laver og redigerer billeder, video, musik og stemmer ét sted.</p>

Betaudgaven giver adgang til modeller som FLUX-3 og Qwen-Image-2.1 til billeder, LTX-2.5 til video og Kokoro til tale. Ifølge Unsloth er billedgenereringen også blevet meget hurtigere. Krea-2-Turbo laver nu et billede på omkring 15 sekunder på et AMD-grafikkort med 16 GB under Linux, mod 32 til 55 sekunder før. Nye installationer på Windows og Linux springer PyTorch over, et stort programbibliotek, indtil der er brug for det.

Appen tjekker nu de chatskabeloner, der følger med GGUF-modelfiler, før den kører dem. Hastighederne er Unsloths egne tal, og hver model har sin egen licens, så kommerciel brug afhænger af modellen.

<div class="why"><b>Derfor er det vigtigt</b><p>Billeder, video og stemmeklip kan nu laves på en pc med et grafikkort på 16 GB uden en skytjeneste. Prompts og billeder bliver på brugerens egen maskine.</p></div>

Kilde: [github.com/unslothai](https://github.com/unslothai/unsloth/releases/tag/v0.1.944-beta) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Én testkørsel af en AI-agent viser ofte en forskel, der ikke findes {#single-run-agent-tests}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>En ny undersøgelse viser, at én testkørsel før og efter ofte kalder en ændring, der intet gjorde, for en forbedring eller en forværring. Test af hver opgavetype for sig fangede de ægte forværringer langt bedre.</p>

Hold, der ændrer en agents prompt eller model, kører ofte en benchmark én gang før og én gang efter. Tanu Kansal har undersøgt, hvor pålideligt det er. Undersøgelsen brugte τ-bench 2.0, hvor agenter betjener kunder i en simuleret butik. En agent, en uændret kopi og 13 realistiske ændringer kørte hver ti gange.

Grænsen var 2 point. Med den kaldte en enkelt sammenligning 52 % til 73 % af de virkningsløse ændringer for en forbedring eller en forværring. En højere grænse gav færre falske alarmer, men overså de fleste små, ægte forbedringer. Samlede tal skjulte også forværringer, der kun ramte én type opgave. En metode, der tjekker hver opgavetype efter hver kørsel, klarede det bedre. I de største opgavetyper fangede den store, indplantede forværringer næsten hver gang. Én ændring hjalp endda den ene model og skadede den anden. Undersøgelsen er en preprint med én forfatter, og data og kode er offentlige.

<div class="why"><b>Derfor er det vigtigt</b><p>For agenter måler én benchmark-kørsel mest støj. Hold skal køre testen flere gange, delt op efter opgavetype, før de afgør, om en ændring hjalp eller skadede.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.45641) · <span class="tag tag-official">Officiel</span>
{: .sources}
