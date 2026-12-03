---
title: "NSA beder om et hurtigt skifte til ny kryptering efter AI-opdagelser"
summary: "Den amerikanske sikkerhedstjeneste NSA beder sine egne systemer skifte til ny kryptering nu, efter at AI-laboratorier har meldt opdagelser om nutidens koder. Otte techgiganter bakker op, og WireGuard går i gang med en version 2. Desuden: en AI-agent, der angreb Perplexity i to uger, OpenAI's assistent Dots kommer til Europa, Claude kører i firmaers egne datacentre, en åben webagent fra Ai2, og en gennemgang af, hvordan AI-forsvar bliver testet."
date: 2026-12-03 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "post-quantum-cryptography", from: 1, more: ["ai-agent", "prompt-injection"] }
today:
  - { t: "NSA beder om et hurtigt skifte til ny kryptering, efter at AI-laboratorier meldte opdagelser.", why: "Alle, der driver servere, VPN eller apps, der krypterer data." }
  - { t: "En AI-agent angreb Perplexity i to uger, og Perplexity siger, at den ikke kom ind.", why: "Firmaer, hvis AI-konti er værd at stjæle." }
  - { t: "OpenAI's assistent Dots kommer til Europa, og OpenAI beholder sine modeller i Grok Build.", why: "ChatGPT-brugere i Europa og udviklere, der bruger Grok Build." }
  - { t: "AWS tilbyder for første gang Claude i firmaers egne datacentre.", why: "Banker, advokater og andre, der ikke må sende data til en sky." }
other_lang_url: /2026/12/03/
items:
  - { n: 1, anchor: "nsa-encryption", signal: big, tracks: [general, build], min: 2, source: official, number: "8", number_label: "techgiganter, fra Apple til OpenAI, bakker op om et hurtigere skifte", topic: security, why: "Internettets låse kan være svagere end troet, så den langsomme plan om at skifte dem er sat op i fart.", do: "Bruger du WireGuard, så tilføj en pre-shared key, delt offline. Driver du servere, så tjek, at TLS kan bruge X25519MLKEM768." }
  - { n: 2, anchor: "perplexity-ai-attacker", signal: worth, tracks: [build, general], min: 1.5, source: official, number: "48.000", number_label: "forespørgsler på 13 minutter fra én AI-angriber", topic: security, why: "AI-angribere bliver ikke trætte, så det basale forsvar skal holde hver gang, ikke bare de fleste gange." }
  - { n: 3, anchor: "openai-dots-cursor", signal: worth, tracks: [general, europe, build], min: 1.5, source: official, topic: agent, why: "En assistent, der handler, før du spørger, er nyttig, men den skal bruge din mail og kalender for at kunne det." }
  - { n: 4, anchor: "claude-on-premises", signal: worth, tracks: [build, europe], min: 1.5, source: official, topic: business, why: "Firmaer, der ikke må sende data til en sky, kan nu bruge lukkede modeller som Claude i deres egne lokaler." }
  - { n: 5, anchor: "molmoweb-2", signal: worth, tracks: [build, europe], min: 1, source: official, number: "75,3 %", number_label: "af webopgaverne løste Ai2's åbne 27B-agent, mod 65,8 % for Claude Opus 4.6", topic: open, why: "En browseragent, du selv kører, sender ikke din browsing til en andens server." }
  - { n: 6, anchor: "defense-audit", signal: worth, tracks: [general, build], min: 1, source: official, number: "16 %", number_label: "af de mest citerede artikler om forsvar tester et angreb bygget til at slå forsvaret", topic: research, why: "Et forsvar, der kun er testet mod kendte angreb, kan falde mod en angriber, der studerer det." }
---

### 1. NSA beder om et hurtigt skifte til ny kryptering efter AI-opdagelser {#nsa-encryption}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">2 min</span></p>
<div class="number"><b>8</b><span>techgiganter, fra Apple til OpenAI, bakker op om et hurtigere skifte</span></div>

<p class="short"><span>Kort fortalt</span>Den amerikanske sikkerhedstjeneste NSA beder sine systemer skifte til ny kryptering nu, efter at AI-laboratorier har meldt opdagelser om nutidens koder. Otte techgiganter bakker op.</p>

Næsten alt, du gør på nettet, er beskyttet af kryptering. Planen var at skifte nutidens metoder ud i roligt tempo, før kvantecomputere bliver stærke nok til at bryde dem. Den plan er lige blevet sat op i fart.

Onsdag bad NSA ejerne af USA's nationale sikkerhedssystemer om at skifte til post-kvante-kryptografi med det samme (se Forklaret nedenfor). Tjenesten henviste til opdagelser, som AI-firmaer har meldt til den amerikanske regering, skriver CNBC og VentureBeat. NSA sagde ikke, hvad de går ud på, og tjenesten ser ingen umiddelbar trussel.

Samme dag sagde 8 techfirmaer, at de bakker op: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI og Oracle. De opfordrer alle til at skifte "så hurtigt som muligt". To dage før havde Anthropic udgivet fire artikler. Claude-modeller, der endnu ikke er udgivet, fandt et nyt, teoretisk kvanteangreb på matematikken bag de nye standarder. Det er uklart, om det er de opdagelser, NSA mente. En gruppe kryptografer, der så resultaterne på forhånd, siger, at angrebet er langt fra at bryde standarderne. Anthropic laver Claude, som skriver dette nyhedsbrev.

Fangsten er, at ingen uden for kender hele billedet. Kryptografen Filippo Valsorda læser rådet som et tegn på, at almindelige 256-bit-kurver kan være svagere end troet, også uden kvantecomputere. Det er hans gæt, ikke NSA's ord. Jason Donenfeld, der skrev VPN-programmet WireGuard, undersøger en WireGuard version 2.

<div class="why"><b>Derfor er det vigtigt</b><p>Forestil dig, at du hører, at en almindelig lås måske kan dirkes op, men ikke af hvem eller hvordan. Du ville ikke vente på detaljerne. Skiftet til ny kryptering havde frister i 2030'erne. Nu vil NSA have det gjort meget før.</p></div>

<p class="todo"><b>Gør dette:</b> Bruger du WireGuard og kan dele en nøgle offline, så tilføj en pre-shared key, som Donenfeld råder til. Driver du servere, så tjek, at TLS kan bruge X25519MLKEM768, som Valsorda råder til.</p>

Kilder: [anthropic.com](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) · <span class="tag tag-official">Officiel</span> · [lists.zx2c4.com](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) · <span class="tag tag-official">Officiel</span> · [cirg.org](https://cirg.org/statements/1/) · <span class="tag tag-official">Officiel</span> · [cnbc.com](https://www.cnbc.com/2026/12/02/nsa-post-quantum-cryptography-ai-risk.html) · <span class="tag tag-reported">Rapporteret</span> · [venturebeat.com](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers) · <span class="tag tag-reported">Rapporteret</span> · [words.filippo.io](https://words.filippo.io/nsa-advisory/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. En AI-agent angreb Perplexity i to uger, og Perplexity siger, at den ikke kom ind {#perplexity-ai-attacker}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>48.000</b><span>forespørgsler på 13 minutter fra én AI-angriber</span></div>

<p class="short"><span>Kort fortalt</span>En angriber brugte en AI-agent til at afprøve Perplexity i omkring to uger på jagt efter adgang til de bedste AI-modeller. Perplexity siger, at den ikke nåede interne systemer, kundedata eller hemmeligheder.</p>

Adgang til de bedste AI-modeller koster penge, så en konto, der kan bruge dem, er værd at stjæle. Det var, hvad denne angriber ville have.

Perplexity, firmaet bag AI-søgemaskinen, fortalte historien onsdag. Fra slutningen af oktober lavede en agent bygget på et åbent værktøj ved navn Cairn engangskonti og afprøvede Perplexitys servere. Den 2. november sendte den omkring 48.000 forespørgsler på 13 minutter. Målet var adgangsnøgler, der kunne bruge to topmodeller via Amazon Bedrock. Perplexitys egen agent opdagede det i firmaets logs og slog alarm hos sikkerhedsholdet.

Angriberen havde ladet sin egen server stå åben på nettet. Derfor kunne Perplexity se, at to andre firmaer også var ramt. Hos det ene af dem fandt agenten et kundelogin i gammel kodehistorik og overtog kundens arbejdsområde.

Fangsten: det er Perplexitys egen beretning. Dele af den bygger på angriberagentens noter, som kan overdrive, hvad den nåede.

<div class="why"><b>Derfor er det vigtigt</b><p>En menneskelig angriber keder sig. En agent prøver igen, hele natten, med nye kneb. Derfor skal det basale forsvar, som at blokere kald til interne adresser, holde hver gang, ikke bare de fleste gange.</p></div>

Kilder: [perplexity.ai](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/02/perplexity-caught-an-autonomous-ai-hacker-trying-to-steal-tokens/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. OpenAI's assistent Dots kommer til Europa, og OpenAI beholder sine modeller i Grok Build {#openai-dots-cursor}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAI's assistent Dots, der handler, før du spørger, virker nu i Europa. OpenAI har også droppet planen om at fjerne sine modeller fra Grok Build, det tidligere Cursor.</p>

#### <span>1 af 2</span> En assistent, der holder øje for dig
De fleste chatbots venter på et spørgsmål. Dots, der kom i september, arbejder på egen hånd. OpenAI's eksempler: den opdager, at din internetregning er steget, og leder efter en bedre aftale. Eller den ser, at et tv, du har købt, nu er 300 dollar billigere, og starter en refusion, når du har sagt ja.

Dots virker nu på Plus, Pro og Business i hele verden, også i EU, Storbritannien og Schweiz. I ChatGPT Enterprise er den slået til fra start, og Enterprise-kunder kan prøve den gratis indtil 13. januar.

Fangsten: for at være nyttig skal Dots have adgang til din mail og kalender. OpenAI siger, at den spørger, før den sender en mail eller køber noget.

#### <span>2 af 2</span> OpenAI's modeller bliver i Grok Build
I august sagde OpenAI, at firmaet ville lukke for Cursor, efter at SpaceX købte det. Cursor hedder nu Grok Build. Onsdag sagde OpenAI, at en ny aftale med SpaceX holder modellerne der, skriver TechCrunch. Ifølge OpenAI giver aftalen "stærkere beskyttelse" af, hvordan modellerne bruges.

<div class="why"><b>Derfor er det vigtigt</b><p>Dots er som en privatsekretær med nøgle til din postkasse. Den kan fange regningen, du overså, men kun fordi den læser det hele. I Europa er det nu dit eget valg, om det er byttet værd.</p></div>

Kilder: [openai.com](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/02/openai-reverses-cursor-cutoff-after-new-deal-with-spacex/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. AWS tilbyder for første gang Claude i firmaers egne datacentre {#claude-on-premises}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Firmaer kan nu køre Anthropics Claude-modeller i deres egne datacentre, mens Amazon passer maskinerne. Ifølge Amazon er det første gang, Claude kører on-premises.</p>

Banker, advokatfirmaer og myndigheder må ofte ikke sende deres data til en andens sky. Det har holdt dem væk fra mange lukkede modeller, som kører i producentens eller en skys datacentre.

På sin re:Invent-konference i denne uge meddelte Amazon, at Claude-modellerne for første gang kan køre on-premises via AWS AI Factories. Kunden stiller plads og strøm til rådighed. AWS installerer og driver resten, og prompts og svar bliver inden for kundens mure. Amazon siger, at modellernes producenter ikke kan se indholdet.

AWS lancerede også Claude Managed Agents til Bedrock som preview. Den 1. december sagde OpenAI, at firmaets modeller kommer til kundernes datacentre på samme måde.

Fangsten: der er hverken priser, datoer eller regioner. Anthropic laver Claude, som skriver dette nyhedsbrev.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu valgte et firma, der ville have AI i egne lokaler, ofte en åben model. Nu kan det leje en lukket model, der bor i kælderen. Tænk på en forseglet maskine: leverandøren holder den kørende, men papirerne bliver indeni.</p></div>

Kilder: [aboutamazon.com](https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents) · <span class="tag tag-official">Officiel</span> · [openai.com](https://openai.com/index/openai-aws-reinvent-2026/) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### Ai2's åbne webagent MolmoWeb 2 slår en ældre Claude på webopgaver {#molmoweb-2}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>
<div class="number"><b>75,3 %</b><span>af webopgaverne løste Ai2's åbne 27B-agent, mod 65,8 % for Claude Opus 4.6</span></div>

<p class="short"><span>Kort fortalt</span>AI-laboratoriet Ai2 har udgivet MolmoWeb 2, åbne agenter, der bruger en webbrowser ved at kigge på skærmen. Den mindste kører på ét grafikkort.</p>

En webagent klikker, scroller og skriver på hjemmesider for dig. De fleste gode kører i et stort firmas sky.

MolmoWeb 2 findes i tre størrelser: 4, 9 og 27 milliarder parametre. Alle er gratis under Apache 2.0-licensen, og Ai2 deler også træningsdata og kode. Nyt denne gang: agenterne øvede sig på rigtige hjemmesider, og en anden model gav karakter for hvert forsøg. På Online-Mind2Web, en test med rigtige webopgaver, løste 27B-modellen 75,3 %, mod 65,8 % for Claude Opus 4.6. 4B-modellen skal bruge cirka 16 til 24 GB grafikhukommelse.

Fangsten: resultaterne er Ai2's egne, og hjemmesider ændrer sig fra gang til gang. Ai2 fraråder at give agenten adgangskoder eller kortoplysninger.

<div class="why"><b>Derfor er det vigtigt</b><p>En agent, der browser for dig, ser alt, hvad du ser. Kører den på din egen maskine, bliver din browsing også der.</p></div>

Kilder: [huggingface.co/blog](https://huggingface.co/blog/allenai/molmoweb2) · <span class="tag tag-official">Officiel</span> · [huggingface.co](https://huggingface.co/allenai/molmoweb2_4B) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Få artikler om AI-forsvar tester dem mod angreb, der er bygget til at slå dem {#defense-audit}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>16 %</b><span>af de mest citerede artikler om forsvar tester et angreb bygget til at slå forsvaret</span></div>

<p class="short"><span>Kort fortalt</span>Fire forskere har gennemgået 217 artikler om forsvar mod jailbreaks og prompt injection. Få testede forsvaret mod et angreb, der var bygget til at slå det.</p>

Mange produkter lover, at deres AI ikke kan narres til at opføre sig dårligt. De løfter hviler ofte på forskningsartikler. Så hvor godt tester artiklerne deres eget forsvar?

Ikke særlig godt, viser gennemgangen. Blandt de mest citerede artikler prøvede kun 16 % et angreb, der var lavet til at slå netop det forsvar. Det er præcis, hvad rigtige angribere gør. Og kun 32 % tjekkede, at dommeren, der afgør, om et angreb lykkedes, var til at stole på. Forfatterne foreslår en tjekliste med ni punkter til fremtidige artikler.

Fangsten: det er en preprint, og en sprogmodel kodede hver artikel, og en af forfatterne tjekkede kodningen.

<div class="why"><b>Derfor er det vigtigt</b><p>Et forsvar, der kun er testet mod kendte angreb, er som en lås, der kun er prøvet med gamle dirke. Ingen har lavet en dirk til netop den lås. Når en leverandør siger, at dens AI modstår prompt injection (se Forklaret nedenfor), så spørg, hvordan det er testet.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.00254) · <span class="tag tag-official">Officiel</span>
{: .sources}
