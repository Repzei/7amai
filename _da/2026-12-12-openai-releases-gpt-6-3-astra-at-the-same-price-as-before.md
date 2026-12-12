---
title: "OpenAI lancerer GPT-6.3 Astra til samme pris som før"
summary: "OpenAIs nye topmodel scorer tæt på de bedste konkurrenter i kodetests til en brøkdel af prisen pr. opgave, og ChatGPT-brugere får tre gange så meget brug. Desuden: et populært Python-bibliotek har sikkerhedshuller uden rettelse, Copilot lader modellen skrive små programmer, Nvidias plan mod chipsmugling, TensorFlow får ikke flere nye funktioner, en hurtig åben kodemodel, og hvorfor sikkerhedstjek overser skadelige forespørgsler på afrikanske sprog."
date: 2026-12-12 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "hallucination", from: 1, more: ["cve", "reasoning-model"] }
today:
  - { t: "OpenAI har lanceret GPT-6.3 Astra: billigere pr. opgave, samme pris pr. ord.", why: "ChatGPT-brugere og udviklere, der betaler for kodeagenter." }
  - { t: "orjson, et Python-bibliotek med 8 millioner downloads om dagen, har sikkerhedshuller uden rettelse.", why: "Alle, der kører Python-apps, også mange AI-værktøjer." }
  - { t: "Copilot kan nu lade modellen skrive et lille program, der bruger mange værktøjer på én gang.", why: "Udviklere, der vil have hurtigere og billigere agenter." }
  - { t: "Nvidia vil beholde ejerskabet af de systemer, det sælger, for at stoppe chipsmugling.", why: "Alle, der følger kampen om AI-chips og Kina." }
  - { t: "Google retter fremover kun kritiske fejl i TensorFlow.", why: "Teams, der stadig bygger på TensorFlow." }
other_lang_url: /2026/12/12/
items:
  - { n: 1, anchor: "gpt-6-3-astra", signal: big, tracks: [build, general], min: 1.5, source: official, number: "4,40 dollar", number_label: "pr. kodeopgave for Astra i OpenAIs egen test", topic: model, why: "Prisen pr. ord er den samme, men hver færdig opgave bliver meget billigere, fordi modellen bruger færre ord." }
  - { n: 2, anchor: "orjson-unpatched", signal: big, tracks: [build], min: 1.5, source: official, number: "8 millioner", number_label: "downloads af orjson om dagen", topic: security, why: "Et lille bibliotek dybt inde i din app kan være det svage punkt, også selvom du aldrig selv valgte det.", do: "Tjek, om dine Python-projekter bruger orjson, og planlæg et skift til json, jiter eller meteorjson." }
  - { n: 3, anchor: "copilot-programs", signal: worth, tracks: [build], min: 1, source: official, topic: code, why: "Agenter bliver hurtigere og billigere, når modellen skriver planen én gang i stedet for at spørge efter hvert trin.", do: "Slå programmatic tool calling til i Copilots indstillinger, og prøv det på en opgave med mange trin." }
  - { n: 4, anchor: "nvidia-diversion", signal: worth, tracks: [general], min: 1, source: reported, topic: chips, why: "Eksportregler flytter fra tolden til chipsælgeren, som nu skal kende hver eneste bruger." }
  - { n: 5, anchor: "tensorflow-maintenance", signal: quick, tracks: [build], min: 1, source: official, topic: code, why: "Et framework, der kun får fejlrettelser, sakker langsomt bagud, så nye projekter bør starte et andet sted." }
  - { n: 6, anchor: "zaya-diffusion", signal: worth, tracks: [build], min: 1, source: official, number: "2,1 gange", number_label: "hurtigere ved én forespørgsel", topic: open, why: "At skrive flere ord pr. trin gør en lille kodemodel hurtigere, uden at svarene bliver dårligere." }
  - { n: 7, anchor: "cot-african-languages", signal: worth, tracks: [general], min: 1, source: official, topic: research, why: "Et sikkerhedstjek, der læser modellens tanker, kan overse skade, når modellen har misforstået spørgsmålet." }
---

### 1. OpenAI lancerer GPT-6.3 Astra til samme pris som før {#gpt-6-3-astra}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>
<div class="number"><b>4,40 dollar</b><span>pr. kodeopgave for Astra i OpenAIs egen test</span></div>

<p class="short"><span>Kort fortalt</span>OpenAI har lanceret GPT-6.3 Astra, sin nye topmodel. Den koster det samme pr. ord som den forrige, men ifølge OpenAI koster en kodeopgave en tiendedel af, hvad Claude Fable 5.2 skal bruge.</p>

Du betaler for en AI-model pr. ord, den læser og skriver. Så en model, der snakker udenom, koster mere pr. færdig opgave, selv til samme pris pr. ord.

Det er netop det, OpenAI fremhæver. GPT-6.3 Astra beholder prisen fra GPT-6.2 Astra. I en test af kodning i en terminal løser Astra ifølge OpenAI lidt flere opgaver end Claude Fable 5.2, til 4,40 dollar pr. opgave. Fable skal bruge 49,98 dollar. Brugere af ChatGPT Plus, Pro og Business får også tre gange så meget brug som før.

I Codex kan Astra med en ny "persistent mode" arbejde på én opgave i timevis. GitHub har allerede lagt Astra ind i Copilots Pro+, Max, Business og Enterprise.

Fangsten: det er OpenAIs egne tests. Artificial Analysis, der tester udefra, giver stadig Fable 5.2 ét point mere samlet, men Astra er omkring fire gange billigere pr. opgave. Den fandt også, at Astra oftere finder på et svar i stedet for at sige, at den ikke ved det (se Forklaret). Dens tal dér var 64 %, mod 59 % for Fable 5.2.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som to taxaer med samme kilometerpris, hvor den ene kender en kortere vej. Kapløbet mellem AI-laboratorierne flytter sig fra, hvem der er klogest, til hvem der løser opgaven for færrest penge.</p></div>

Kilder: [openai.com](https://openai.com/index/introducing-gpt-6-3-astra/) · <span class="tag tag-official">Officiel</span> · [github.blog](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/) · <span class="tag tag-official">Officiel</span> · [simonwillison.net](https://simonwillison.net/2026/Dec/11/) · <span class="tag tag-reported">Rapporteret</span> · [trendingtopics.eu](https://www.trendingtopics.eu/gpt-6-3-astra-openai-model/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Et Python-bibliotek, som mange AI-værktøjer bruger, har sikkerhedshuller, ingen retter {#orjson-unpatched}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>8 millioner</b><span>downloads af orjson om dagen</span></div>

<p class="short"><span>Kort fortalt</span>orjson, et hurtigt Python-bibliotek til at læse og skrive JSON, har alvorlige sikkerhedshuller. Vedligeholderen har ikke svaret i månedsvis, så der findes ingen rettelse.</p>

De fleste apps sender data rundt som JSON, et simpelt tekstformat. I Python vælger mange orjson til det, fordi det er omkring ti gange hurtigere end det indbyggede værktøj. Det hentes omkring 8 millioner gange om dagen, ofte som en skjult del af andre værktøjer som vLLM og Streamlit.

Sikkerhedsfirmaet Trail of Bits fandt hullerne i juli, og OpenAI fandt nogle af dem på egen hånd. Med data udefra kan en angriber køre sin egen kode eller ændre det, appen læser. Fejlene har nu fem officielle ID-numre, såkaldte CVE'er (se Forklaret).

Fangsten: der findes ingen rettelse. Vedligeholderen svarede én gang i august og har været tavs siden. Alle versioner tilbage til mindst 3.10.6 er ramt, så det hjælper ikke at gå tilbage til en ældre version.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at finde en defekt lås, som tusindvis af bygherrer har sat i deres huse, mens låsefabrikken ikke længere tager telefonen. Du kan bruge orjson uden nogensinde selv at have valgt det.</p></div>

<p class="todo"><b>Gør dette:</b> Tjek, om dine Python-projekter bruger orjson, direkte eller gennem andre pakker. Planlæg et skift til Pythons egen json, til jiter eller til meteorjson. Det er en kopi, som Trail of Bits retter fejl i frem til 31. maj 2027.</p>

Kilder: [blog.trailofbits.com](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) · <span class="tag tag-official">Officiel</span> · [simonwillison.net](https://simonwillison.net/2026/Dec/11/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Copilot lader modellen skrive et lille program i stedet for mange værktøjskald {#copilot-programs}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>GitHub Copilot kan nu lade modellen skrive et kort JavaScript-program, der bruger mange værktøjer i træk. Det giver færre ture tilbage til modellen og færre tokens.</p>

En kodeagent arbejder normalt i små trin: kald et værktøj, læs resultatet, kald det næste. Hver tur frem og tilbage koster tid og tokens.

GitHubs nye funktion, programmatic tool calling, ændrer det. Modellen skriver et lille program, der kæder kaldene sammen, gennemgår filer og sorterer i resultaterne. Kun det endelige resultat går tilbage til modellen. Programmet kører i et aflåst miljø, og dine normale tilladelser gælder stadig.

Fangsten: det er en prøveversion, og den er slået fra som standard. GitHub siger ikke, hvor meget det sparer.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er forskellen på at ringe til butikken for hver vare på listen og at give dem hele listen på én gang. Agenter, der planlægger, bruger mindre på småsnak.</p></div>

<p class="todo"><b>Prøv det:</b> Slå programmatic tool calling til i Copilots indstillinger (CLI, app, VS Code eller SDK), og prøv det på en opgave med mange trin.</p>

Kilde: [github.blog](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Nvidia vil beholde ejerskabet af sine systemer for at stoppe chipsmugling {#nvidia-diversion}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Nvidia har fortalt amerikanske politikere, at firmaet vil sælge hele systemer, som det selv bliver ved med at eje, og tjekke hvem der bruger dem. Politikerne var ikke imponerede.</p>

USA forbyder salg af Nvidias bedste AI-chips til Kina. Alligevel blev de nyeste Blackwell-chips efter sigende fundet i et datacenter i Shanghai. Den amerikanske regering mistænker et cloudfirma i Singapore, Megaspeed, for at have sendt dem videre.

Torsdag talte Nvidias topchef, Jensen Huang, ved en lukket høring i Repræsentanternes Hus, efter at have lagt en plan frem. Nvidia vil sælge hele systemer til cloududbydere og selv beholde ejerskabet. Udbyderne skal oplyse hver eneste bruger og have amerikanske licenser, hvor det kræves. Nvidia vil også selv inspicere systemerne. "A cloud provider cannot resell systems it does not own," sagde Huang.

Fangsten: en politiker sagde bagefter, at han ikke vidste, om det var "criminal activity or just incredible negligence". En senator vil have Huang tilbage i januar.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en bilforhandler, der kun leaser biler ud og følger med i, hvor de kører. Virker det, bliver AI-chips noget, man lejer under opsyn, ikke noget man ejer.</p></div>

Kilder: [techcrunch.com (plan)](https://techcrunch.com/2026/12/10/here-is-jensen-huangs-plan-to-stop-nvidia-chip-diversion/) · <span class="tag tag-reported">Rapporteret</span> · [techcrunch.com (høring)](https://techcrunch.com/2026/12/11/jensen-huang-had-another-bad-day-in-congress/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. Google retter fremover kun kritiske fejl i TensorFlow {#tensorflow-maintenance}
<p class="item-meta"><span class="signal signal-quick">Kort nyt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Med TensorFlow 2.22 siger Google, at arbejdet på TensorFlow "exclusively" går til kritiske fejl og opdateringer. Til nyt AI-arbejde peger Google på Keras 3, JAX og TorchTPU.</p>

TensorFlow var Googles store værktøj til at bygge AI-modeller, og mange firmaer kører det stadig. Nu vil holdet kun rette kritiske fejl og opdatere afhængigheder, fx til nye Python-versioner. Telefonapps med TensorFlow Lite bør flytte til LiteRT.

Fangsten: Google bruger ikke ordene "end of life", og TensorFlow kører videre. Det får bare ikke flere nye funktioner.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en bilmodel, der stadig får tilbagekaldelser rettet, men ingen nye versioner. Gamle projekter er fine for nu, men nye bør starte på et værktøj, der stadig vokser.</p></div>

Kilde: [developers.googleblog.com](https://developers.googleblog.com/whats-new-in-tensorflow-222/) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Zyphras åbne kodemodel skriver flere ord ad gangen {#zaya-diffusion}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>2,1 gange</b><span>hurtigere ved én forespørgsel</span></div>

<p class="short"><span>Kort fortalt</span>Zyphra har udgivet ZAYA1.5-8B-Diffusion, en gratis kodemodel, der gætter flere ord på én gang og tjekker dem i samme trin. Ifølge Zyphra gør det den 2,1 gange hurtigere.</p>

Sprogmodeller skriver normalt ét token (et ord eller en del af et ord) ad gangen. Derfor tager lange svar tid, selv på hurtig hardware.

Zyphras nye model laver et udkast på syv tokens på én gang, tjekker dem i samme trin og beholder dem, der passer. Zyphra siger, at resultatet er lige så godt som ved almindelig skrivning, ét token ad gangen. Kun 1,3 milliarder af modellens parametre arbejder på hvert token, og den er gratis at bruge, også kommercielt.

Fangsten: hastigheden kræver en særlig udgave af vLLM, en server til at køre modeller. Testresultaterne er Zyphras egne, og en teknisk rapport er endnu ikke kommet.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en maskinskriver, der skriver en hel sætning og så læser korrektur, i stedet for ét bogstav ad gangen. Små åbne modeller kan blive hurtigere uden at blive dårligere.</p></div>

Kilde: [huggingface.co](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Sikkerhedstjek, der læser modellens tanker, overser skade på afrikanske sprog {#cot-african-languages}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>At læse en models tanker for at fange skadelige forespørgsler virker godt på engelsk. På swahili og kinyarwanda fanger det langt færre, fordi modellen ofte har misforstået forespørgslen fra start.</p>

Ræsonnerende modeller skriver deres tanker ud, før de svarer (se Forklaret). Laboratorierne bruger det som et sikkerhedsværktøj: et andet system læser tankerne og slår alarm ved skadelige forespørgsler.

To forskere testede det på 100 skadelige og 100 harmløse forespørgsler på hvert sprog, med tre små modeller. På engelsk fangede tjekket 85 % til 89 % af de skadelige forespørgsler. På kinyarwanda fangede det kun 45 % til 60 %. Falske alarmer forblev få på alle tre sprog.

Grunden er ikke, at modellerne skjulte noget. De misforstod forespørgslen, før de begyndte at tænke, så deres tanker var ærlige, men handlede om det forkerte spørgsmål.

Fangsten: undersøgelsen brugte kun små modeller.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at tjekke en tolks noter for at se, om et brev er en trussel, når tolken har læst brevet forkert. Sikkerhed, der er bygget og testet på engelsk, kan være svagere for alle andre.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.15628) · <span class="tag tag-official">Officiel</span>
{: .sources}
