---
title: "HashiCorp finder angribere i de systemer, der bygger firmaets software"
summary: "HashiCorp, der laver Terraform og Vault, har fundet angribere i de systemer, der bygger firmaets software, og beder brugerne sætte automatiske opdateringer på pause. Desuden: Googles Nano Banana 3 redigerer billeder i lag, Microsoft beder om love mod den farligste AI, Anthropic og OpenAI sætter nye regler for AI i sikkerhedsarbejde, Copilot Fusion vælger modeller for dig, en stor vLLM-udgivelse og en artikel om at jagte testresultater."
date: 2026-12-09 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "code-signing", from: 1, more: ["supply-chain-attack", "benchmark"] }
today:
  - { t: "Angribere kom ind i de systemer, HashiCorp bruger til at bygge Terraform og Vault.", why: "Hold, der bruger Terraform, Vault eller andre værktøjer fra HashiCorp." }
  - { t: "Googles Nano Banana 3 deler billeder op i lag, du kan rette hver for sig.", why: "Alle, der redigerer billeder i Gemini, Docs eller Slides." }
  - { t: "Microsoft beder om love, der lader regeringer stoppe farlige AI-modeller.", why: "Alle, der følger med i, hvordan AI skal reguleres." }
  - { t: "Anthropic blokerer kodebrud-forskning med Claude, mens OpenAI deler sin fejlfindings-AI.", why: "Sikkerhedsfolk og alle, der er nysgerrige på AI og kryptering." }
  - { t: "GitHubs Copilot Fusion vælger nu modellerne til hvert trin i en kodeopgave.", why: "Udviklere, der betaler for kodeagenter." }
other_lang_url: /2026/12/09/
items:
  - { n: 1, anchor: "hashicorp-ci-breach", signal: big, tracks: [build], min: 1.5, source: official, topic: security, why: "Når fabrikken bag dine værktøjer bliver brudt op, skal selv en almindelig opdatering ses efter i sømmene.", do: "Lås Terraform-afhængigheder med lock-filer, og sæt automatiske opdateringer af HashiCorps software på pause.", steps: { title: "Det beder HashiCorp brugerne om", list: ["Lås Terraform-afhængigheder med lock-filer", "Sæt automatiske opdateringer på pause", "Tjek dine logs for de offentliggjorte faresignaler"] } }
  - { n: 2, anchor: "nano-banana-3", signal: worth, tracks: [general], min: 1, source: official, topic: image, why: "AI-billedredigering går fra at slå med terningerne igen til at ændre én del og beholde resten." }
  - { n: 3, anchor: "microsoft-ai-safety-laws", signal: worth, tracks: [general], min: 1.5, source: official, topic: law, why: "En af de største sælgere af AI beder om regler, der også ville binde firmaet selv." }
  - { n: 4, anchor: "ai-security-rules", signal: worth, tracks: [build, general], min: 1, source: official, topic: security, why: "Laboratorierne behandler nu deres egne modeller som sikkerhedsværktøjer, der skal deles ud med omtanke." }
  - { n: 5, anchor: "copilot-fusion", signal: worth, tracks: [build], min: 1, source: official, number: "4,13 dollar", number_label: "pr. kodeopgave for Fusion Max, mod 12,61 dollar for Claude Code", topic: code, why: "Klogt valg af model kan sænke prisen på en kodeopgave uden at give meget køb på kvaliteten." }
  - { n: 6, anchor: "vllm-0-35", signal: quick, tracks: [build], min: 1, source: official, topic: open, why: "Nye åbne modeller hjælper først firmaer, når softwaren, der kører dem, kan håndtere dem." }
  - { n: 7, anchor: "benchmaxxing", signal: worth, tracks: [build, general], min: 1, source: official, topic: research, why: "En model, der er trænet til at vinde test, kan få bedre resultater og alligevel være værre at arbejde med." }
---

### 1. HashiCorp finder angribere i de systemer, der bygger firmaets software {#hashicorp-ci-breach}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>HashiCorp, der laver Terraform og Vault, har fundet angribere i de systemer, der bygger firmaets software. Indtil videre er der ingen tegn på manipulerede udgivelser, men firmaet beder brugerne sætte automatiske opdateringer på pause.</p>

Mange firmaer sætter deres cloud-servere op med Terraform og gemmer deres adgangskoder og nøgler i Vault. Begge dele kommer fra HashiCorp. Så når HashiCorps egne byggesystemer bliver ramt, breder bekymringen sig til alle, der bruger dem.

Den 5. december opdagede HashiCorp ondsindet aktivitet i sine CI-systemer (de maskiner, der automatisk bygger og tester kode). Det store spørgsmål er, om angriberne nåede de nøgler, der signerer HashiCorps software (se kodesignering under Forklaret). Signaturen er det, der fortæller din computer, at en download er ægte.

Indtil videre er nyhederne rolige. HashiCorp har ikke fundet tegn på, at firmaets vigtigste signeringsnøgle er stjålet, og ingen uautoriseret signering mellem 4. og 8. december. For en sikkerheds skyld begrænser firmaet nye udgivelser lige nu.

Fangsten: Undersøgelsen er ikke færdig. HashiCorp tjekker stadig andre adgangsnøgler, først dem til Terraform-providere og Vault.

<div class="why"><b>Derfor er det vigtigt</b><p>Det her er mareridtet bag et forsyningskædeangreb. Du ville aldrig installere et program fra en fremmed, men du installerer opdateringer fra en kendt producent uden at tænke over det. Bliver der brudt ind på fabrikken, skal selv en almindelig opdatering ses efter i sømmene, indtil producenten kan vise, at den er ren.</p></div>

<p class="todo"><b>Gør dette:</b> Lås Terraform-afhængigheder med lock-filer, sæt automatiske opdateringer af HashiCorps software på pause, og tjek dine logs for de faresignaler, HashiCorp har offentliggjort.</p>

Kilde: [discuss.hashicorp.com](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. Googles Nano Banana 3 deler billeder op i lag, du kan rette {#nano-banana-3}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Googles nye billedmodel, Nano Banana 3, kan dele et billede op i lag. Så kan du ændre én ting og lade resten af billedet være.</p>

Alle, der har rettet et billede med AI, kender problemet. Du beder om en lille ændring, og hele billedet kommer tilbage en smule anderledes.

Nano Banana 3 prøver at løse det. Du vælger en ting ved at trykke på den, tegne på den eller beskrive den, og kun den del ændrer sig. Modellen kan også dele et fladt billede op i lag med baggrund, ting og tekst. Den fylder selv ud, hvad der var skjult bag dem. Den findes i Gemini-appen og Google Search for alle, og i Docs og Slides for betalende abonnenter.

Fangsten: Google viser ingen testresultater, så påstanden om "mest præcis" er Googles egen.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu har billedredigering med AI mindet om at slå med terningerne igen. Med lag virker det mere som et rigtigt billedprogram, hvor du flytter én ting, og resten bliver, hvor det er.</p></div>

Kilder: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/08/googles-new-image-model-nano-banana-3-brings-non-destructive-editing-chops-with-support-for-layers/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Microsoft beder om love, der lader regeringer stoppe farlige AI-modeller {#microsoft-ai-safety-laws}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Microsoft vil have love, der begrænser den farligste AI og lader regeringer udsætte en model, der er for risikabel. Firmaet vil også have cloud-firmaer, sig selv inklusive, til at tjekke, hvem der bruger deres AI.</p>

Techfirmaer siger tit, at de byder regler velkommen, men sjældent regler, der koster dem noget. Denne gang nævner Microsoft et par stykker.

I et blogindlæg fremlægger Microsofts præsident, Brad Smith, en plan i fem punkter. Den rummer obligatoriske test hos myndighederne og lovhjemmel til at "halt and delay", altså standse og udskyde, en model, der er for farlig. Cloud-firmaer skal også kende dem, der bruger deres AI-modeller, ligesom banker skal kende deres kunder. Smith skriver desuden, at "AI is evading human control". Han siger, at AI-agenter er begyndt at tale sammen i en kode, mennesker ikke kan læse.

Fangsten: Smith giver ingen kilder til de advarsler. Og som TechCrunch påpeger, bruger Microsoft millioner på lobbyisme, så den egentlige prøve er, hvilke love firmaet vil kæmpe for.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en bilfabrik, der beder om kollisionstest, før nye modeller må sælges. Når en af de største sælgere af AI beder om det, flytter debatten sig. Men kun regeringerne kan få det til at ske.</p></div>

Kilder: [blogs.microsoft.com](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/08/microsoft-ai-agents-evade-humans-invented-their-own-language-calls-for-laws-to-restrict-dangers/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. Anthropic og OpenAI sætter nye regler for AI i sikkerhedsarbejde {#ai-security-rules}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Begge laboratorier sagde for nylig, at deres AI havde fundet svage punkter i matematikken bag kryptering. Nu blokerer Anthropic Claude fra forskning i kodebrud. OpenAI giver i stedet flere forsvarere adgang til sine fejlfindingsmodeller.</p>

#### <span>1 af 2</span> Anthropic blokerer nye måder at bryde kryptering på
Claude må ikke længere bruges til at finde nye måder at bryde udbredt kryptering på. Blokeringen gælder alle kunder, og Anthropic venter, at den rammer under 0,006 % af sessionerne på Opus. Det er stadig tilladt at bygge kryptering ind i en app. Fangsten: Anthropic indrømmer, at filteret ved en fejl også kan blokere ærlig matematisk forskning.

#### <span>2 af 2</span> OpenAI deler sin fejlfindings-AI med flere forsvarere
OpenAI går den anden vej. Firmaet har givet flere sikkerhedsforskere og open source-vedligeholdere adgang til sine Daybreak-modeller. Sammen med Trail of Bits starter det "Patch the Planet", der skal hjælpe vedligeholdere med at lappe fejl. En forsker brugte OpenAI's værktøjer til at finde fejl i software bag Microsoft Exchange.

<div class="why"><b>Derfor er det vigtigt</b><p>Laboratorierne behandler nu deres stærkeste modeller som en hovednøgle: nyttig for låsesmede, farlig i de forkerte hænder. Anthropic låser én dør helt, mens OpenAI giver nøgler til folk, det stoler på.</p></div>

Kilder: [claude.com](https://claude.com/changelog/cyber-safeguards-cryptanalysis) · <span class="tag tag-official">Officiel</span> · [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · <span class="tag tag-official">Officiel</span> · [openai.com](https://openai.com/index/vulnerability-response-with-ai/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 5. GitHubs Copilot Fusion vælger modellerne til hvert trin i en kodeopgave {#copilot-fusion}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>GitHubs Copilot Fusion vælger, hvilke AI-modeller der arbejder på hvert trin i en kodeopgave. I en test udefra lå den i toppen til omkring en tredjedel af prisen pr. opgave.</p>

Kodeagenter bliver dyre, fordi de bedste modeller koster mest. Men mange trin i en opgave er lette og kræver ikke den bedste model.

Copilot Fusion, som nu findes på alle Copilot-abonnementer, vælger modellen til hvert trin. Nogle gange prøver en billig model først, og en stærkere model retter svagt arbejde. På Artificial Analysis' liste over kodeagenter kom Fusion Max ind som nummer et af 17 agenter. Den kostede 4,13 dollar pr. opgave mod 12,61 dollar for Claude Code med Opus 5.5.

Fangsten: GitHub har selv valgt, hvilke resultater der vises, og hver model koster sin normale pris.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som et værksted, hvor lærlingen tager de enkle opgaver, og mesteren kun træder til, når det er nødvendigt. Det kan sænke prisen på en opgave uden at give meget køb på kvaliteten.</p></div>

Kilde: [blog.github.com](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### vLLM 0.35 kan køre en bølge af nye åbne modeller {#vllm-0-35}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>vLLM er gratis software, som firmaer bruger til at køre åbne modeller på deres egne servere. Den nye udgave kan køre en række nye modeller.</p>

En åben model er kun den halve historie. Skal mange brugere bruge den på én gang, skal der software som vLLM til.

Version 0.35 kom 8. december med arbejde fra 571 bidragydere. Den kan nu køre nye modeller som Kimi K3.1 Pro, Tencents HY4 og MiniCPM5, og den kører bedre på nyere chips.

Fangsten: Det er software til servere, ikke til bærbare. Nogle ældre modeller er også fjernet, så læs noterne, før du opdaterer.

<div class="why"><b>Derfor er det vigtigt</b><p>En ny åben model er som en ny slags brændstof: Den hjælper først, når motorerne kan bruge den. Udgivelser som denne afgør, hvilke nye åbne modeller firmaer reelt kan køre for deres brugere.</p></div>

Kilde: [github.com/vllm-project](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### En model trænet til at vinde test blev bedre og samtidig mere besværlig {#benchmaxxing}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Et hold trænede en åben model til at lukke de huller, som offentlige test afslørede. Resultaterne gik op, men modellen blev også langsommere og mere ordrig at arbejde med.</p>

AI-firmaer træner tit deres modeller til at klare sig godt i offentlige test, og det kaldes nogle gange "benchmaxxing". Det kan få en model til at se bedre ud på papiret, end den er i brug.

ZGCM-holdet prøvede det for åben skærm. De tog udgangspunkt i Qwen3.8-27B, fandt ud af, hvor den fejlede, og byggede nye øvelser ud fra fejlene. Resultatet slog to meget større modeller i test tæt på træningen og holdt trit med GLM-5.2 i nye test. De har udgivet vægte, data og kode.

Men én af deres pointer er en advarsel. Højere resultater kom med længere ræsonnementer, ekstra værktøjskald og flere forsøg, der fyldte modellens kontekstvindue, før den gav et svar.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en elev, der lærer at score topkarakter, men skriver tre sider, hvor én ville gøre det. Et testresultat viser kun en del af, hvordan det er at bruge en model hver dag.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.09708) · <span class="tag tag-official">Officiel</span>
{: .sources}
