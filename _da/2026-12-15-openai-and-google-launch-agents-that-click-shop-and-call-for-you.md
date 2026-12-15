---
title: "OpenAI og Google lancerer agenter, der klikker, handler og ringer for dig"
summary: "OpenAI's Skydive lader ChatGPT bruge din Mac omkring fem gange hurtigere end før, og Googles nye Gemini-agent handler, booker og ringer til virksomheder. Desuden: et Google-kodeværktøj, der slider på diske, npm sætter dato for risikable tokens, Perplexity og Oracle om AI-penge, en stærkere åben DeepSeek-model og AI-detektorer, der oftest mistænker de bedste opgaver."
date: 2026-12-15 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "latency", from: 1, more: ["computer-use", "open-weight"] }
today:
  - { t: "ChatGPT's Skydive bruger din Mac fem gange hurtigere, og Gemini har fået en agent, der ringer til butikker.", why: "Alle, der vil have AI til at gøre ting, ikke kun svare." }
  - { t: "En fejl i Googles kodeværktøj Antigravity skrev 287 GB til disken på få timer.", why: "Udviklere, der kører Antigravity på deres egen bærbare." }
  - { t: "npm lader tokens, der udgiver uden totrinslogin, udløbe senest 28. februar 2027.", why: "Alle, der udgiver JavaScript-pakker fra en byggeserver." }
  - { t: "Perplexity er vurderet til 35 mia. dollar, mens Oracle forsvarer sit dyre AI-byggeri.", why: "Alle, der følger, hvem der betaler for AI." }
other_lang_url: /2026/12/15/
items:
  - { n: 1, anchor: "skydive-gemini-agent", signal: big, tracks: [general, build, europe], min: 2, source: official, number: "2 minutter", number_label: "pr. testopgave for Skydive, ned fra 11", topic: agent, why: "En agent bliver værd at give arbejde, når den er hurtigere end at gøre opgaven selv.", bars: { title: "Minutter pr. opgave på testen OSWorld", rows: [{ l: "Før", v: 11, t: "11 min" }, { l: "Skydive", v: 2, t: "2 min", hl: true }] } }
  - { n: 2, anchor: "antigravity-disk-writes", signal: worth, tracks: [build], min: 1.5, source: official, number: "287 GB", number_label: "skrevet til disken på cirka 3,5 timer for en log på 25 MB", topic: code, why: "Agenter kører i timevis, så en lille dårlig vane i deres værktøjer kan slide på rigtig hardware.", do: "Bruger du Antigravity, så undgå lange, snakkesalige baggrundskommandoer, til Google har en rettelse." }
  - { n: 3, anchor: "npm-bypass-2fa", signal: worth, tracks: [build], min: 1.5, source: official, topic: security, why: "Kodeagenter installerer pakker hele dagen, så tjek før installationen betyder mere, når ingen læser listen.", do: "Tjek, om din byggeserver udgiver til npm med et bypass-2FA-token, og skift til trusted publishing før 28. februar." }
  - { n: 4, anchor: "perplexity-oracle-money", signal: quick, tracks: [general], min: 1, source: reported, topic: money, why: "Investorer betaler stadig for AI-produkter, folk bruger, men dem, der bygger datacentre, får sværere spørgsmål." }
  - { n: 5, anchor: "deepseek-flash-1214", signal: worth, tracks: [build, europe], min: 1, source: official, topic: open, why: "Firmaer, der ikke kan sende kode til en amerikansk cloud, kan selv køre en agentmodel tæt på toppen.", number: "61,1", number_label: "på Terminal-Bench 4.1, op fra 39,2 i oktober" }
  - { n: 6, anchor: "ai-detector-false-positives", signal: worth, tracks: [general], min: 1, source: official, number: "5,6 gange", number_label: "så ofte fejlagtigt mistænkt: de bedst bedømte opgaver mod de dårligste", topic: research, why: "En høj træfsikkerhed kan skjule, hvem der betaler for fejlene." }
---

### 1. OpenAI og Google lancerer agenter, der klikker, handler og ringer for dig {#skydive-gemini-agent}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">Europa</span><span class="track">2 min</span></p>
<div class="number"><b>2 minutter</b><span>pr. testopgave for Skydive, ned fra 11</span></div>

<p class="short"><span>Kort fortalt</span>OpenAI's nye Skydive lader ChatGPT bruge din Mac med stemmen, omkring fem gange hurtigere end før. Google har lanceret en Gemini-agent, der handler, booker og ringer til virksomheder for dig.</p>

AI, der bruger en computer for dig, er ikke nyt. Den kan klikke sig gennem apps og udfylde formularer. Men hvert klik venter, mens modellen kigger på skærmen og beslutter sig, en forsinkelse, der kaldes latency (se Forklaret). Derfor tog det ofte længere at se den arbejde end at gøre det selv.

#### <span>1 af 2</span> Skydive gør ChatGPT hurtig på din Mac
Skydive ligger i ChatGPT-appen til Mac. Du taler eller skriver, og den ser din skærm, klikker og skriver. På OSWorld, en kendt test af computeropgaver, tager en opgave nu cirka 2 minutter i stedet for 11. Ifølge OpenAI er træfsikkerheden omtrent den samme.

Den holder en pause, før den sender en besked eller sletter filer, og du tager over ved at flytte musen. OpenAI siger, at den ikke gemmer billeder, video eller lyd, mens du bruger den.

Fangsten: Den er kun til Pro- og Business Premium-brugere, og Pro-brugere i EU, Storbritannien og Schweiz må vente. Den billigste Pro-plan giver cirka 5 timer om ugen.

#### <span>2 af 2</span> Gemini får en agent, der booker og ringer
Google har tilføjet en Agent-fane i Gemini, skriver TechCrunch. Den arbejder med Gmail, Kalender og Drev, kan holde øje med et produkt og afgive ordrer. Den kan også ringe til virksomheder for at tjekke lager, spørge om priser og booke tider.

Den rulles ud i USA, Canada, Australien og Sydkorea, og flere lande følger næste år. TechCrunch påpeger, at Google nu har flere agenter med overlappende opgaver, og der er ingen test af, hvor godt denne virker.

<div class="why"><b>Derfor er det vigtigt</b><p>Skridtet fra AI, der svarer, til AI, der gør ting, afhænger af fart. En hjælper, der skal bruge 11 minutter, er en demo. En, der skal bruge 2, er noget, du måske giver rigtigt arbejde.</p></div>

Kilder: [openai.com](https://openai.com/index/meet-skydive/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/14/googles-new-gemini-agent-takes-on-muse-and-instinct/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. En fejl i Googles kodeværktøj Antigravity skrev 287 GB til disken på få timer {#antigravity-disk-writes}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>287 GB</b><span>skrevet til disken på cirka 3,5 timer for en log på 25 MB</span></div>

<p class="short"><span>Kort fortalt</span>Googles kommandolinjeværktøj Antigravity, en kodeagent, skriver en hel logfil om cirka én gang i sekundet. En bruger målte 287 GB skrevet til disken på cirka 3,5 timer.</p>

SSD'en i din bærbare slides en lille smule, hver gang der skrives til den. Den er bygget til mange års normal brug, men en app, der skriver alt for meget, kan forkorte dens liv.

Det er, hvad brugere af Antigravitys kommandolinjeværktøj melder om. Når agenten kører en kommando i baggrunden, skriver værktøjet hele loggen forfra ved hver opdatering. Det burde kun tilføje de nye linjer til sidst. I den første melding blev en log på 25 MB til 287 GB skrevet på cirka 3,5 timer.

Siden da har brugere på Linux, macOS og Windows bekræftet det. En anden fandt årsagen: kode, der læser hele filen og skriver den forfra hver gang.

Fangsten: Det er brugernes egne målinger. Google har mærket fejlen og givet den til en udvikler, men der er ingen rettelse, cirka en måned efter den første melding.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at skrive hele siden i notesbogen af, hver gang du tilføjer en linje. Fint til en huskeseddel, men ikke til en log, der kører hele dagen. Agenter kører i timevis, så små dårlige vaner i deres værktøjer løber hurtigt op.</p></div>

<p class="todo"><b>Gør dette:</b> Bruger du Antigravity, så undgå lange, snakkesalige baggrundskommandoer, til Google har en rettelse.</p>

Kilde: [github.com/google-antigravity](https://github.com/google-antigravity/antigravity-cli/issues/1641) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. npm lader tokens, der udgiver pakker uden totrinslogin, udløbe {#npm-bypass-2fa}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>GitHub siger, at npm lader alle tokens, der udgiver pakker uden totrinslogin, udløbe, med 28. februar 2027 som mål. Firmaets pakkefirewall dækker nu også Python.</p>

#### <span>1 af 2</span> npm sætter en dato
Mange JavaScript-pakker udgives direkte fra en byggeserver. Tit bruger serveren et token, der springer det ekstra login-tjek over. Slipper sådan et token ud, kan den, der har det, udgive en ny version af pakken.

Nu lader npm alle den slags tokens, der kan udgive direkte, udløbe, med 28. februar 2027 som mål. Udviklere kan skifte til trusted publishing, hvor byggeserveren beviser, hvem den er, uden et gemt token. Eller de kan bruge staged publishing, hvor en person godkender hver udgivelse med totrinslogin.

#### <span>2 af 2</span> Python-pakker får en firewall
GitHubs pakkefirewall tjekker hver pakke mod et firmas regler, før den bliver installeret. Den kan blokere pakker med kendt malware eller alvorlige huller, eller pakker, der er for nye. Den dækkede allerede npm og dækker nu også PyPI, som gratis prøveversion til GitHub Enterprise Cloud.

<div class="why"><b>Derfor er det vigtigt</b><p>AI-kodeagenter installerer pakker hele dagen, ofte uden at nogen læser listen. Tjek, der ligger før installationen og ikke efter, betyder mere, når ingen kigger med.</p></div>

<p class="todo"><b>Gør dette:</b> Tjek, om din byggeserver udgiver til npm med et bypass-2FA-token, og skift til trusted publishing før 28. februar.</p>

Kilder: [github.blog (npm)](https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/) · <span class="tag tag-official">Officiel</span> · [github.blog (firewall)](https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Perplexity er vurderet til 35 mia. dollar, mens Oracle forsvarer sit AI-forbrug {#perplexity-oracle-money}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>AI-søgefirmaet Perplexity siger, at det har rejst penge til en værdi af 35 mia. dollar, med Nvidia blandt investorerne. Oracle siger, at dets kæmpe AI-byggeri er fuldt finansieret, men firmaet brændte penge af i sidste kvartal.</p>

#### <span>1 af 2</span> Perplexity
Perplexity er nu vurderet til 35 mia. dollar, skriver topchef Aravind Srinivas på LinkedIn. Det er op fra 20 mia. dollar i september 2025. Han sagde ikke, hvor mange penge firmaet har rejst, og han skrev, at det meste af det, firmaets AI har behandlet i år, var agentopgaver. TechCrunch påpeger, at alle tal kommer fra hans eget opslag.

#### <span>2 af 2</span> Oracle
Oracle bygger datacentre til OpenAI og andre. Salget steg 38 % i sidste kvartal, men firmaet brugte 24,4 mia. dollar mere, end det tjente ind. Oracle siger, at byggeriet er fuldt finansieret frem til 2030, blandt andet fordi kunder betaler forud eller selv leverer hardware.

<div class="why"><b>Derfor er det vigtigt</b><p>Investorer betaler stadig godt for AI-produkter, som folk bruger. Men de firmaer, der hælder beton i AI, får nu sværere spørgsmål om, hvem der betaler, og hvornår.</p></div>

Kilder: [techcrunch.com (Perplexity)](https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/) · <span class="tag tag-reported">Rapporteret</span> · [techcrunch.com (Oracle)](https://techcrunch.com/2026/12/14/oracle-thumbs-its-nose-at-ai-bears-says-its-fully-funded-through-2030-for-its-ai-build-out/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### DeepSeeks opdaterede åbne Flash-model når næsten GPT 6.2 Sol på agentopgaver {#deepseek-flash-1214}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>
<div class="number"><b>61,1</b><span>på Terminal-Bench 4.1, op fra 39,2 i oktober</span></div>

<p class="short"><span>Kort fortalt</span>DeepSeek har udgivet en ny version af sin åbne model V4.1 Flash, bygget til lange agentopgaver. På en kodetest i terminalen steg den fra 39,2 til 61,1.</p>

Åbne modeller er gratis at hente og køre. Men på agentarbejde, hvor en model bruger værktøjer i mange trin, har de som regel ligget bag de betalte.

DeepSeeks V4.1-Flash-1214 mindsker det hul. Den laver flere værktøjskald på én gang, så opgaver bliver hurtigere færdige, og den kan nu betjene en computer. På Terminal-Bench 4.1, en test af opgaver i en terminal, fik den 61,1, op fra 39,2 for oktober-versionen. Det er omtrent på niveau med OpenAI's GPT 6.2 Sol. Vægtene er gratis under MIT-licensen, og priserne i API'et er uændrede.

Fangsten: DeepSeek har selv kørt testene, og dens egen modelside siger, at den samlet set stadig ligger bag de bedste betalte modeller. Med 763 mia. parametre er den alt for stor til en almindelig bærbar.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som et kopipræparat, der virker næsten lige så godt som mærkevaren. Firmaer, der ikke kan sende deres kode til en amerikansk cloud, kan nu køre en agentmodel tæt på toppen på egne servere.</p></div>

Kilder: [huggingface.co](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) · <span class="tag tag-official">Officiel</span> · [api-docs.deepseek.com](https://api-docs.deepseek.com/updates/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### AI-detektorer mistænker oftest de bedste elevopgaver med urette {#ai-detector-false-positives}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>
<div class="number"><b>5,6 gange</b><span>så ofte fejlagtigt mistænkt: de bedst bedømte opgaver mod de dårligste</span></div>

<p class="short"><span>Kort fortalt</span>En undersøgelse af 44.861 elevopgaver viser, at AI-detektorer oftere mistænker menneskeskrevne opgaver med urette, jo bedre de er bedømt. De bedst bedømte blev mistænkt 5,6 gange så ofte som de dårligste.</p>

Mange skoler bruger værktøjer, der gætter på, om en tekst er skrevet af AI. De får ofte omkring 98 % i træfsikkerhed. Men når værktøjet tager fejl, rammer mistanken en elev, der ikke har gjort noget forkert.

To forskere, Muhammad Islam og Muhammad Yousaf Rehman, testede to detektorer på rigtige elevopgaver. En uafhængig bedømmer havde også givet hver opgave en karakter. Opgaver med den laveste karakter blev sjældent mistænkt ved en fejl. Opgaver med den højeste blev mistænkt 5,6 gange så ofte.

De mistænkte opgaver brugte flere formelle bindeord, men forfatterne siger, at de ikke kan bevise, at det er årsagen. De byggede også en simpel test, der kun tæller, hvor tit ord optræder, uden at vide, hvem der skrev teksten. Den fik en lidt højere træfsikkerhed end detektorerne.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en røgalarm, der har ret næsten hver gang, men mest går i gang i de reneste køkkener. En høj træfsikkerhed kan skjule, hvem der betaler for fejlene.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.17477) · <span class="tag tag-official">Officiel</span>
{: .sources}
