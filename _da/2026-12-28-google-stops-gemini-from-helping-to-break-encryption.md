---
title: "Google spærrer for Geminis hjælp til at bryde kryptering"
summary: "Googles nyeste Gemini-modeller afviser nu forespørgsler, der kan hjælpe med at bryde udbredt kryptering, mens arbejde med at forsvare systemer stadig er tilladt. Desuden: en ubuden gæst i Mistrals Vibe-sandkasser, Trump lader chiploven træde i kraft uden sin underskrift, Kinas udkast til en AI-lov får første behandling, GitHub stopper lækkede Anthropic-nøgler, inclusionAI fletter ti modeller sammen til én, og en billigere måde at teste AI-agenter på."
date: 2026-12-28 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "cryptanalysis", from: 1, more: ["post-quantum-cryptography", "least-privilege"] }
today:
  - { t: "Googles nyeste Gemini-modeller nægter nu at hjælpe med at bryde udbredt kryptering.", why: "Sikkerhedsfolk og udviklere, der arbejder med kryptering." }
  - { t: "En ubuden gæst kom i november ind i nogle af Mistrals Vibe-sandkasser.", why: "Alle, der brugte Vibe 3. eller 4. november." }
  - { t: "Trump lader chiploven blive til lov uden sin underskrift.", why: "Købere af chips og alle, der følger handlen mellem USA og Kina." }
  - { t: "Kinas udkast til en AI-lov med 81 paragraffer får første behandling.", why: "Udviklere og firmaer, der bruger kinesiske modeller." }
  - { t: "GitHub stopper nu commits, der indeholder Anthropic-loginnøgler.", why: "Udviklere, der har AI-nøgler tæt på deres kode." }
other_lang_url: /2026/12/28/
items:
  - { n: 1, anchor: "gemini-cryptanalysis-safeguards", signal: big, tracks: [build, general], min: 2, source: official, topic: security, why: "AI-laboratorier lukker nu hele forskningsfelter for alle brugere, og ærligt arbejde med kryptering kan blive afvist." }
  - { n: 2, anchor: "mistral-vibe-intrusion", signal: worth, tracks: [build, general, europe], min: 1.5, source: reported, topic: security, why: "En kodeagent i skyen har de samme nøgler som udvikleren, der bruger den.", do: "Brugte du Vibe 3. eller 4. november, så skift de nøgler, du brugte dér, og tjek dine ændringer på GitHub siden da." }
  - { n: 3, anchor: "chip-bill-no-signature", signal: worth, tracks: [general], min: 1, source: reported, topic: chips, why: "Grænserne for AI-chips til Kina går fra at være præsidentens valg til at være lov." }
  - { n: 4, anchor: "china-ai-law-first-reading", signal: quick, tracks: [general], min: 0.5, source: reported, topic: law, why: "Kinas AI-lov kan sætte regler for de kinesiske modeller, mange udviklere bruger." }
  - { n: 5, anchor: "github-anthropic-secret-scanning", signal: quick, tracks: [build], min: 0.5, source: official, topic: security, why: "En lækket AI-nøgle kan nu stoppes, før den når ud i repoet." }
  - { n: 6, anchor: "uni-merge-10in1", signal: worth, tracks: [build, europe], min: 1, source: official, topic: open, why: "Én samlet åben model kan klare flere finjusterede modellers opgaver på din egen server." }
  - { n: 7, anchor: "titrate-agent-evals", signal: worth, tracks: [build, general], min: 1, source: official, topic: research, why: "Billigere tests lader små teams selv tjekke, hvad agentfirmaerne lover." }
---

### 1. Google spærrer for Geminis hjælp til at bryde kryptering {#gemini-cryptanalysis-safeguards}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">2 min</span></p>

<p class="short"><span>Kort fortalt</span>Googles nyeste Gemini-modeller, Carbon og Neon, afviser nu forespørgsler, der kan hjælpe med at bryde udbredt kryptering. Arbejde, der beskytter systemer, som at skifte til post-kvante-kryptering, er stadig tilladt.</p>

Google DeepMind fortalte om spærringerne 27. december. De stopper forespørgsler om at bryde udbredte krypteringsmetoder eller svække den matematik, der gør dem svære at bryde. Det felt hedder kryptoanalyse (se Forklaret). Google vil også skrive det ind i sine regler for forbudt brug. Så står kryptering ved siden af de regler, firmaet allerede har om cyberangreb og om kemiske, biologiske og nukleare våben.

Google peger på, hvor hurtigt feltet flytter sig. Brugen af AI i kryptoanalyse øger hurtigt risikoen for, at udbredt kryptering bliver brudt, skriver firmaet. 2. december bad NSA, CISA og Det Hvide Hus' kontor for cybersikkerhed om et hurtigere skifte til post-kvante-kryptering. Den er bygget til at modstå fremtidens kvantecomputere. Google skriver, at firmaet sammen med syv andre AI-laboratorier og internetfirmaer har lovet at støtte skiftet. Forskere hos Anthropic og OpenAI havde fundet svagheder i noget af den kryptering, der beskytter internettet, skriver TechCrunch. De sagde, at fejlene ikke var en umiddelbar trussel.

Forsvarsarbejde er stadig åbent. Gemini hjælper fortsat med at flytte kode over på post-kvante-kryptering, bruge krypteringsbiblioteker, gennemgå sikkerhed og tjekke matematiske beviser. Lærebogsstudier af kryptoanalyse er også tilladt. Google venter, at spærringen rammer et begrænset antal meget specifikke forespørgsler. Firmaet indrømmer, at filteret af og til kan afvise noget unødigt, og siger, at det arbejder på at få færre af den slags afvisninger. Indlægget nævner ingen særlig vej for forskere, der har brug for den spærrede hjælp.

Nogle kommentatorer sammenligner skridtet med Anthropics nylige grænser for at bruge Claude til AI-forskning, skriver TechCrunch.

<div class="why"><b>Derfor er det vigtigt</b><p>AI-laboratorierne spærrer ikke længere kun for åbenlyse angreb: de lukker nu hele forskningsfelter for alle brugere. Sikkerhedsfolk får en model, der hjælper dem med at forsvare sig, men ikke en, der tester, hvor stærk deres kryptering er. Ærligt arbejde kan også blive afvist en gang imellem.</p></div>

Kilder: [deepmind.google](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Mistral: En ubuden gæst kom ind i nogle af Vibes kodesandkasser {#mistral-vibe-intrusion}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>En ukendt part kom ind i nogle af de maskiner i skyen, hvor Mistrals agent Vibe kører kode. Kode fra GitHub, uploadede filer og adgangskoder, der lå dér, kan være blevet afsløret.</p>

Mistral skrev til de berørte brugere 24. december og bekræftede indbruddet over for AFP søndag, skriver Startup Fortune. En sandkasse er den midlertidige maskine i skyen, hvor agenten arbejder for brugeren. Kun sandkasser, der blev oprettet 3. og 4. november, blev ramt. Mistral siger, at firmaet har lukket den stjålne adgang, slukket de berørte maskiner og undersøgt sagen sammen med myndighederne.

Meget er stadig ukendt. Mistral har ikke sagt, hvor mange brugere der blev ramt, hvordan den ubudne gæst kom ind, eller hvad der blev kopieret. Firmaet kan ikke bekræfte præcis, hvilke data der lå i hver sandkasse, står der i mailen ifølge ActuIA. Ændringer, der allerede er skubbet til GitHub fra en sandkasse, bliver liggende, når adgangen er fjernet, påpeger ActuIA. Startup Fortune råder til testnøgler med få rettigheder fremover, en regel, der kaldes mindste privilegium (se Forklaret). Søndag stod sagen endnu ikke på Mistrals side med sikkerhedsadvarsler.

<div class="why"><b>Derfor er det vigtigt</b><p>Mistral har ikke sagt, hvornår firmaet opdagede indbruddet, men advarslen kom omkring syv uger efter. En kodeagent i skyen har de samme nøgler som sin udvikler, så et indbrud dér kan nå den kode og de konti.</p></div>

<p class="todo"><b>Gør dette:</b> Brugte du Vibe 3. eller 4. november, så skift de nøgler og adgangskoder, du brugte dér, og tjek dine ændringer på GitHub siden 3. november.</p>

Kilder: [startupfortune.com](https://startupfortune.com/mistral-ai-says-an-intruder-got-into-some-users-vibe-coding-sandboxes/) · <span class="tag tag-reported">Rapporteret</span> · [actuia.com](https://www.actuia.com/en/news/mistral-ai-warns-some-vibe-users-of-an-intrusion-in-early-november/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Trump lader chiploven træde i kraft uden sin underskrift {#chip-bill-no-signature}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Trump kalder nu loven, der begrænser salget af AI-chips til Kina, dårlig og farlig, men han vil ikke stoppe den. Han lader den blive til lov uden sin underskrift.</p>

Han skrev på Truth Social, at han nægter at skrive under, fordi loven gør alvorlig skade på forholdet til Kina, skriver CNBC. Et lovforslag bliver til lov, hvis præsidenten hverken skriver under eller nedlægger veto inden for 10 dage, efter at han har fået det. Denne lov forbyder salg af Nvidias avancerede Blackwell-chips til Kina. Den kræver også, at eksporterede chips kan tjekke, hvor de er, og regeringen skal give Kongressen besked, når den godkender visse chipsalg til Kina.

Kinas handelsministerium har truet med modtræk. Trump sagde til Wall Street Journal, at loven sandsynligvis kan føre til en handelskrig i stor skala.

<div class="why"><b>Derfor er det vigtigt</b><p>Grænserne for AI-chips til Kina går fra at være præsidentens valg til at være lov, og det er sværere for en præsident at løsne. Kinas svar afgør, om købere af chips andre steder også mærker det.</p></div>

Kilde: [cnbc.com](https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. Kinas udkast til en AI-lov med 81 paragraffer får første behandling {#china-ai-law-first-reading}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">½ min</span></p>

Kinas parlament begyndte mandag at behandle et udkast til en AI-lov, skriver CCTV. De 81 paragraffer handler om tilsyn i flere niveauer, sikkerhedsregler for en models hele levetid og ansvar for firmaer, der springer sikkerhedspligter over. Teksten er ikke offentlig. NPC Observer venter, at loven vedtages efter tre behandlinger, sandsynligvis inden udgangen af 2027. Intet ændres, før den er vedtaget.

Kilder: [chinanews.com.cn](https://www.chinanews.com.cn/gn/2026/12-28/10755805.shtml) · <span class="tag tag-reported">Rapporteret</span> · [npcobserver.com](https://npcobserver.com/2026/12/23/china-npc-ai-criminal-procedure-finance-pricing-teaher-highway-law/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. GitHub stopper nu commits med Anthropic-loginnøgler {#github-anthropic-secret-scanning}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">½ min</span></p>

GitHubs secret scanning finder nu Anthropics OAuth-tokens og klienthemmeligheder samt API-nøgler fra Baseten. Når push protection er slået til, bliver commits med Anthropic-hemmelighederne stoppet som standard. Det er gratis for offentlige repoer, mens private kræver GitHub Secret Protection. En lækket AI-nøgle kan nu stoppes, før den når ud i repoet.

Kilde: [github.blog](https://blog.github.com/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### inclusionAI fletter ti specialmodeller sammen til én åben model {#uni-merge-10in1}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>inclusionAI har samlet ti finjusterede udgaver af Qwen4-35B-A3B i én model uden at træne den igen. Den er gratis at bruge under Apache 2.0-licensen.</p>

De ti er finjusteret af forskellige hold til hver sin slags arbejde, fx agenter eller ræsonnering. Metoden, CalibFlow, fletter dem uden ekstra omkostninger, når modellen kører, siger forfatterne. I deres egne tests steg gennemsnittet på 19 benchmarks fra 75,13 for grundmodellen til 77,64. Den største fremgang var på en sikkerhedstest, SecEval, der gik fra 60,6 til 78,0. Ingen andre har tjekket tallene endnu.

Hele modellen fylder 105,9 GiB. En komprimeret 4-bit-udgave kan køre på ét grafikkort med 24 GB eller på en Mac, står der på modelsiden. En opslagstabel ligger så i den almindelige hukommelse.

<div class="why"><b>Derfor er det vigtigt</b><p>Teams med modeller på egne maskiner skifter ofte mellem flere finjusterede udgaver. En samlet model kan klare flere af de opgaver med én download og én server.</p></div>

Kilde: [huggingface.co](https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### En ny metode måler kodeagenter med omkring en femtedel af testen {#titrate-agent-evals}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Metoden Titrate giver en kodeagent en score på SWE-bench Verified med omkring en femtedel af opgaverne i gennemsnit. Som regel lander scoren inden for 4 point af en fuld kørsel.</p>

Det er langsomt og dyrt at teste en agent. Én fuld kørsel af SWE-bench Verified kan tage mere end et døgns maskintid, skriver artiklen. Med Titrate vælger den, der tester, hvor tæt scoren skal være. Metoden kører så én opgave ad gangen og stopper, når skønnet er tæt nok på. Den lærer, hvornår den skal stoppe, af tidligere agenter, hvis fulde resultater er kendt.

Med en margen på 4 point holdt Titrate sig inden for den for 91 til 97 % af agenterne på tværs af testene. Den stærkeste konkurrerende metode faldt helt ned til 73 %. Forfatterne arbejder på Singapore Management University, Shanghai Jiao Tong University og University of Alberta. Artiklen kom på arXiv 24. december.

<div class="why"><b>Derfor er det vigtigt</b><p>Billigere tests lader små teams og uafhængige testere selv tjekke, hvad agentfirmaerne lover. En score inden for 4 point er stadig ikke præcis, så tætte placeringer kræver stadig en fuld kørsel.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.40453) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Rettelser

Rettet 28. december, efter at mailen var sendt. I historien om [Kinas udkast til en AI-lov](https://7amai.com/da/2026/12/28/#china-ai-law-first-reading) stod der, at kinesiske modeller ikke får en ny lov før udgangen af 2027. Det var forkert. Kilden venter, at loven er vedtaget inden da, så den kan også komme tidligere.
