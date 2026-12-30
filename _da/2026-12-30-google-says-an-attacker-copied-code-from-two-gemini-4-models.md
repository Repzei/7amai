---
title: "Google: En angriber kopierede kode fra to Gemini 4-modeller"
summary: "Nogen brød ind i et testmiljø hos Google i julen og kopierede kode fra Gemini 4 Hydrogen og Carbon. Desuden: AI hjælper med at finde to alvorlige Linux-fejl, fem AI-chefer skal vidne i Kongressen, Sonys PlayStation-regler tillader AI-træning på spillernes data, Codex Cloud viser iPhone-apps i browseren, en åben model, der ser, hører og taler på én gang, og kodeagenter, der ændrer mere, end de bliver bedt om."
date: 2026-12-30 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "distillation", from: 1, more: ["exploit", "mixture-of-experts"] }
today:
  - { t: "En angriber kopierede kode fra to Gemini 4-modeller i et testmiljø hos Google.", why: "Alle, der bruger Gemini eller bygger på den." }
  - { t: "AI hjalp med at finde en glibc-fejl, der giver root, og en kernefejl, der lammer servere.", why: "Alle, der driver eller passer Linux-servere." }
  - { t: "Fem AI-chefer skal vidne sammen for et udvalg i Repræsentanternes Hus 9. februar.", why: "Alle, der følger, hvordan AI skal reguleres." }
  - { t: "Sonys privatlivspolitik for PlayStation tillader nu AI-træning på spillernes data uden et fravalg.", why: "PlayStation-spillere, især i Europa." }
  - { t: "Codex Cloud viser nu iPhone- og iPad-apps live i browseren.", why: "Appudviklere, der bruger Codex." }
other_lang_url: /2026/12/30/
items:
  - { n: 1, anchor: "gemini-code-stolen", signal: big, tracks: [build, general], min: 1.5, source: official, topic: security, why: "Selve modellerne er nu et mål for tyve, ikke kun de data, folk sender til dem." }
  - { n: 2, anchor: "linux-flaws-found-with-ai", signal: big, tracks: [build, general], min: 2, source: official, topic: security, why: "Gamle fejl i Linux' kerneprogrammer bliver nu fundet med AI, så servere uden opdateringer står åbne.", do: "Opdatér glibc via din distribution, og skift til en rettet kerne, hvor der findes en." }
  - { n: 3, anchor: "ai-chiefs-testify-congress", signal: worth, tracks: [general], min: 1, source: reported, topic: law, why: "Politikerne kan sammenligne fem AI-chefers svar side om side, før de skriver reglerne." }
  - { n: 4, anchor: "playstation-ai-training", signal: worth, tracks: [general, europe], min: 1, source: official, topic: news, why: "Spillernes data kan som udgangspunkt bruges til Sonys AI-arbejde, og i Europa må spillerne selv gøre indsigelse.", do: "Bor du i EØS, Storbritannien eller Schweiz, så gør indsigelse via Sonys side for dataanmodninger, hvis dine data ikke skal bruges." }
  - { n: 5, anchor: "codex-cloud-ios-preview", signal: quick, tracks: [build], min: 0.5, source: official, topic: code, why: "Udviklere kan teste en iPhone-app, mens de bygger den, uden at have en Mac ved hånden." }
  - { n: 6, anchor: "minicpm-o-5-5", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "En stemmeassistent, der følger live video, kan køre på din egen enhed, så samtalen kan blive der." }
  - { n: 7, anchor: "afterswe", signal: worth, tracks: [build, general], min: 1, source: official, topic: research, why: "En bestået test beviser ikke, at en agent holdt sig til opgaven, så et menneske skal stadig se ændringerne igennem." }
---

### 1. Google: En angriber kopierede kode fra to Gemini 4-modeller {#gemini-code-stolen}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Nogen brød ind i et testmiljø hos Google 24. og 25. december og kopierede kode fra Gemini 4 Hydrogen og Gemini 4 Carbon. Google ser intet tegn på, at kunders eller brugeres data blev rørt.</p>

Google fortalte om indbruddet 29. december i et indlæg fra to af firmaets sikkerhedschefer. Angriberen udnyttede en sårbarhed, der involverede en medarbejders login. Den gav adgang til et separat testmiljø i skyen med Gemini-modeller. Googles sikkerhedsfolk lukkede derefter adgangen, og firmaet samarbejder med politiet om at finde gerningsmanden.

Indlægget taler om "kopier af kode" fra versioner af de to modeller, som begge er bredt tilgængelige. Det siger ikke, om vægtene, de filer der rummer en trænet model, var en del af det. Ifølge Google er der intet tegn på, at modellerne er manipuleret, at nogen indefra hjalp, eller at kunde-, bruger- eller træningsdata er tilgået.

Alphabet meldte hændelsen til den amerikanske børstilsynsmyndighed, skriver CNBC, og aktien faldt 1,6 % tirsdag. Google tilføjer, at firmaet ser mange forsøg på at få adgang til, destillere eller stjæle modelkode fra Google og andre AI-firmaer (se Forklaret: destillation).

<div class="why"><b>Derfor er det vigtigt</b><p>Selve modellerne er nu et mål for tyve, ikke kun de data, folk sender til dem. For Gemini-brugere kører produkterne normalt ifølge Google, men indlægget lader det stå åbent, hvad der præcis blev kopieret.</p></div>

Kilder: [blog.google](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) · <span class="tag tag-official">Officiel</span> · [cnbc.com](https://www.cnbc.com/2026/12/29/google-says-attacker-stole-code-of-gemini-ai-models-in-cyber-breach.html) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. AI hjalp med at finde to alvorlige Linux-fejl, og den ene giver root {#linux-flaws-found-with-ai}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">2 min</span></p>

<p class="short"><span>Kort fortalt</span>Detaljer om to alvorlige fejl i Linux kom frem i denne uge, og AI var med til at finde dem begge. Den ene lader en lokal bruger blive root, og den anden kan lamme servere over netværket.</p>

#### <span>1 af 2</span> En indstilling fra 1999 lader lokale brugere tage over
Wakefield siger, at firmaets AI-agenter har fundet en fejl i glibc, det grundlæggende bibliotek, som næsten alle Linux-systemer bruger. En lokal bruger kunne sætte en variabel ved navn OUTPUT_CHARSET og derefter køre programmer som su. Så fik brugeren root, før der blev spurgt om en adgangskode. Variablen stammer fra august 1999, men angrebet kræver ændringer fra senere glibc-versioner. Ifølge Wakefield kostede det agenterne "et par cent" at skrive angrebskoden (se Forklaret: exploit). Rettelsen kom 8. december. Angrebet kræver installerede sprogfiler, som de fleste container-images mangler. På Red Hat følger de med su.

#### <span>2 af 2</span> ConfusedTCP kan lamme servere, der bruger både IPv4 og IPv6
Forskeren Juan Agustin Niccolini brugte en sprogmodel til at lede efter lignende fejl i rettelser til kernen. En rettelse fra Hyunwoo Kim førte ham til ConfusedTCP, og han fandt to nye veje til fejlen. En angriber udefra skal først gætte en værdi. Derefter ødelægger en falsk fejlbesked kernens hukommelse. I hans test gik en standardserver med Ubuntu 24.04 og nginx ned efter 48 minutter. Han fik kun angrebet til at køre kode i et laboratorium, med en sikkerhedsfunktion slået fra. Linux 7.4, 7.3.11 og 6.18.71 retter fejlen, mens de ældre grene 6.12, 6.6 og 6.1 ikke havde en rettelse 29. december.

<div class="why"><b>Derfor er det vigtigt</b><p>AI hjælper nu med at finde fejl i de ældste og mest brugte dele af Linux. Servere uden opdateringer står åbne, og ifølge Wakefield kostede det kun få cent at skrive angrebet på glibc.</p></div>

<p class="todo"><b>Gør dette:</b> Opdatér glibc via din distributions pakkehåndtering, og skift til en rettet kerne, hvor der findes en til din gren. Ellers brug den midlertidige firewallregel fra forskerens beskrivelse.</p>

Kilder: [wakefield.co](https://wakefield.co/research/glibc-local-privilege-escalation) · <span class="tag tag-official">Officiel</span> · [agus.red](https://agus.red/ConfusedTCP) · <span class="tag tag-official">Officiel</span> · [openwall.com](https://www.openwall.com/lists/oss-security/2026/12/29/9) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. Fem AI-chefer skal vidne sammen i Kongressen 9. februar {#ai-chiefs-testify-congress}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Topcheferne for OpenAI, Meta, Google, Anthropic og SpaceX skal 9. februar møde op for et udvalg i Repræsentanternes Hus. Det nye demokratiske flertal vil have regler for AI.</p>

Sam Altman, Mark Zuckerberg, Sundar Pichai, Dario Amodei og Elon Musk har sagt ja til at vidne. Det skrev New York Times 29. december. De skal møde Energy and Commerce-udvalget. Udvalgets kommende formand, Frank Pallone, varslede høringen 16. december. "De dage, hvor Big Tech fører tilsyn med sig selv, er forbi", sagde han dengang. Demokraterne overtager Repræsentanternes Hus og Senatet i januar.

Politikerne ventes at spørge til AI-sikkerhed og til cyberhændelser med firmaernes modeller, skriver Engadget. De vil formentlig også presse cheferne på, om de støtter bestemte sikkerhedslove. Altman har foreslået en føderal AI-myndighed, mens Amodei har efterlyst en lov, der lader staten eller godkendte testere stoppe usikre modeller.

<div class="why"><b>Derfor er det vigtigt</b><p>Politikerne kan sammenligne de fem chefers svar side om side, før de skriver reglerne. Det kan vise, hvilke grænser firmaerne vil acceptere, og hvilke de vil bekæmpe.</p></div>

Kilder: [engadget.com](https://www.engadget.com/2359174/elon-musk-mark-zuckerberg-and-sam-altman-will-testify-in-congress-about-ai-safety/) · <span class="tag tag-reported">Rapporteret</span> · [thenextweb.com](https://thenextweb.com/news/ai-ceos-testify-congress-february-9-musk-altman-zuckerberg) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. Sonys privatlivspolitik for PlayStation tillader nu AI-træning på spillernes data {#playstation-ai-training}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Sonys nye privatlivspolitik for PlayStation siger, at firmaet må bruge personoplysninger til at træne AI-modeller. Ingen af de valg, politikken giver spillerne, slår det fra.</p>

Ifølge politikken må Sony bruge personoplysninger til at udvikle nye teknologier, også til at udvikle og træne modeller til kunstig intelligens og maskinlæring. Den siger ikke, hvilke data. Politikken gælder fra 29. september, men Sony mailede først spillerne om den omkring jul, skriver TNW. PlayStation havde 125 millioner brugere om måneden i sommer.

Spillerne kan begrænse deling af data eller slå transskribering af tale fra, men politikken siger ikke, at det holder deres data ude af AI-træningen. I Storbritannien, EØS og Schweiz har spillerne ret til at gøre indsigelse mod nogle former for brug via Sonys side for dataanmodninger. Om en indsigelse virker, afhænger af det retsgrundlag, Sony bruger, skriver TNW.

<div class="why"><b>Derfor er det vigtigt</b><p>Spillernes data kan nu som udgangspunkt indgå i Sonys AI-arbejde. I Storbritannien, EØS og Schweiz kan spillerne gøre indsigelse, men der er intet løfte om, at det virker.</p></div>

<p class="todo"><b>Gør dette:</b> Bor du i EØS, Storbritannien eller Schweiz, så gør indsigelse via Sonys side for dataanmodninger (playstation.com/data-subject-request), hvis dine data ikke skal bruges.</p>

Kilder: [playstation.com](https://www.playstation.com/en-gb/legal/privacy-policy/) · <span class="tag tag-official">Officiel</span> · [thenextweb.com](https://thenextweb.com/news/playstation-privacy-policy-ai-training-no-opt-out) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. Codex Cloud viser nu iPhone- og iPad-apps live i browseren {#codex-cloud-ios-preview}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">½ min</span></p>

OpenAIs Codex Cloud kan nu vise en live forhåndsvisning af en iPhone- eller iPad-app ved siden af chatten, uden Xcode. Det virker for Plus-, Pro- og Business-brugere, men ikke for apps til Android eller Apple Watch. Den rigtige app kræver stadig en Mac for at blive bygget og installeret, så funktionen gør især testen hurtigere.

Kilder: [help.openai.com](https://help.openai.com/en/articles/20001545-using-codex-cloud) · <span class="tag tag-official">Officiel</span> · [the-decoder.com](https://the-decoder.com/openais-codex-cloud-brings-live-previews-of-iphone-and-ipad-apps-to-your-browser/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### OpenBMB udgiver en åben model, der ser, hører og taler på samme tid {#minicpm-o-5-5}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>MiniCPM-o 5.5 følger live video og lyd, mens den taler, og den kan sende opgaver videre til kodeagenter i baggrunden. Vægtene er gratis, også til erhverv.</p>

OpenBMB udgav vægtene 29. december, efter at modellen kom som API 23. december. Modellen er en mixture of experts (se Forklaret) med 35 milliarder parametre, hvoraf omkring 3 milliarder arbejder ad gangen. Apache 2.0-licensen tillader erhvervsbrug.

Modellen lytter, mens den taler, så brugeren kan afbryde den når som helst. Ifølge udviklerne kører den i realtid på en M4-iPad, efter at de har skåret hukommelsesforbruget fra 42,4 til 7,58 GiB. Via en desktop-app kan den starte og stoppe opgaver for agenter som Codex og Claude Code, mens samtalen fortsætter. Tallene for hastighed og hukommelse er udviklernes egne og ikke efterprøvet.

<div class="why"><b>Derfor er det vigtigt</b><p>En stemmeassistent, der følger live video, kan nu køre på en tablet som M4-iPad'en. Så kan selve samtalen blive på enheden.</p></div>

Kilder: [huggingface.co](https://huggingface.co/openbmb/MiniCPM-o-5_5) · <span class="tag tag-official">Officiel</span> · [github.com/OpenBMB](https://github.com/OpenBMB/MiniCPM-o) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Kodeagenter tilføjer ofte ting, ingen har bedt om, også når koden består testene {#afterswe}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>En ny test viser, at AI-kodeagenter ofte ændrer et programs kommandoer ud over det, de blev bedt om. Ved åbne opgaver tilføjede 26 % af kørslerne to eller flere af den slags ændringer.</p>

En test tjekker, at koden virker, men ikke at den kun gør det, der blev bedt om. Xingdi Yuan og Zhengyan Shi byggede AfterSWE for at måle den forskel. De gav agenter åbne opgaver i projekter med kommandolinjeprogrammer. Derefter talte de nye valgmuligheder og underkommandoer og tjekkede, om de gamle kommandoer stadig opførte sig ens.

På tværs af 4.640 kørsler med otte agentsystemer tilføjede 26 % to eller flere af den slags ændringer. Når opgaverne var snævre, faldt andelen til 0,5 %. Modellerne var meget forskellige. På de 40 opgaver, der oftest gav ekstra ændringer, lavede Qwen3.8-Flash langt oftere fire eller flere ændringer end Claude Haiku 5.5. Ingen har gentaget testen endnu.

<div class="why"><b>Derfor er det vigtigt</b><p>En bestået test beviser ikke, at en agent holdt sig til opgaven. Snævre opgaver giver langt færre overraskelser, og et menneske, der ser ændringerne igennem, kan fange resten.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.41689) · <span class="tag tag-official">Officiel</span>
{: .sources}
