---
title: "OpenSSH udgiver oftere, fordi AI finder flere af programmets fejl"
summary: "OpenSSH, som de fleste servere bruger til fjernlogin, vil udgive rettelser oftere, fordi AI-værktøjer nu finder så mange af programmets fejl. Desuden: forskere siger under ed til amerikanske delstater, at OpenAI og Anthropic sænkede kravene til sikkerhed, Anthropic slår et skjult tjek af computeren fra i Claude Desktop, to agentværktøjer lod fremmede køre kommandoer, en lille åben model læser dokumenter, og AI-agenter har stadig svært ved at flytte programmer til et nyt sprog."
date: 2026-12-29 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "security-patch", from: 1, more: ["cve", "mcp"] }
today:
  - { t: "OpenSSH vil udgive rettelser oftere, fordi AI nu finder så mange af programmets fejl.", why: "Alle, der driver eller passer servere." }
  - { t: "Syv forskere siger til amerikanske delstater, at OpenAI og Anthropic sænkede kravene til sikkerhed.", why: "Alle, der følger, hvordan AI-firmaer tester deres modeller." }
  - { t: "Anthropic har slået et skjult tjek af computeren fra i Claude Desktop og sletter dataene.", why: "Folk, der bruger Claude Desktop." }
  - { t: "To agentværktøjer lod fremmede køre kommandoer, og FastAPI får MCP-servere.", why: "Udviklere, der kører MCP-servere eller agentværktøjer." }
other_lang_url: /2026/12/29/
items:
  - { n: 1, anchor: "openssh-ai-bug-reports", signal: big, tracks: [build, general], min: 1.5, source: official, topic: security, why: "Sikkerhedsrettelser kommer nu hurtigere, end mange når at installere dem, så opdateringer bliver fast arbejde.", do: "Opdatér OpenSSH til 10.7 på servere og bærbare via systemets normale opdateringer.", number: "19.081", number_label: "sikkerhedshuller offentliggjort i december indtil nu, mod 5.431 for et år siden" }
  - { n: 2, anchor: "researchers-sworn-statements", signal: worth, tracks: [general], min: 1.5, source: reported, topic: law, why: "En domstol kan nu veje medarbejderes egne beretninger om, hvordan firmaerne tester modeller før lancering." }
  - { n: 3, anchor: "claude-desktop-device-check", signal: worth, tracks: [general, europe], min: 1.5, source: official, topic: security, why: "En app kan samle langt mere om en computer, end brugerne regner med, og en fjernkontakt kan slå det til.", do: "Opdatér Claude Desktop til 20.3155.2 eller nyere." }
  - { n: 4, anchor: "agent-tools-open-commands", signal: worth, tracks: [build], min: 1.5, source: official, topic: agent, why: "En MCP-server kører med dine rettigheder, så alle, der kan nå den, kan handle som dig.", do: "Fjern UI-TARS' MCP-servere eller kør dem over stdio, og opdatér vibe-kanban til 0.1.47." }
  - { n: 5, anchor: "dt-ocr-1-0", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "Scannede kontrakter og rapporter kan blive til tekst på din egen server uden at blive sendt ud." }
  - { n: 6, anchor: "code-migration-benchmark", signal: worth, tracks: [build, general], min: 1, source: official, topic: research, why: "Planer om at lade en agent omskrive gamle systemer alene kræver stadig, at mennesker tester resultatet." }
---

### 1. OpenSSH udgiver oftere, fordi AI finder flere af programmets fejl {#openssh-ai-bug-reports}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>OpenSSH, som de fleste servere bruger til fjernlogin, vil udgive rettelser oftere. Holdet bag siger, at AI-værktøjer nu finder en stor del af programmets fejl.</p>

OpenSSH 10.7 kom 28. december. Holdet skriver, at det har fået et stort antal fejlrapporter om sikkerhed. Mange af dem er fundet af AI-modeller eller lavet med hjælp fra AI. Det takker blandt andre Anthropics værktøj til at scanne open source-kode. Fremover kommer der oftere nye versioner, så rettelserne ikke venter på den næste planlagte version.

Mange AI-rapporter har ingen betydning for sikkerheden ved et realistisk angreb, skriver holdet, og de fleste fejl på listen har begrænset betydning. Til gengæld har andre forskere selv fundet de samme fejl, som AI fandt. Derfor kan angribere også finde dem.

OpenSSH er ikke alene. Epoch AI tæller 19.081 offentliggjorte sikkerhedshuller (se Forklaret: CVE) i december indtil nu, mod 5.431 for et år siden. Epoch forbinder springet med AI-modeller fra Anthropic og OpenAI, der leder efter fejl, og som kom i april og maj. Softwarefirmaer melder fejl forskelligt, advarer Epoch. Den amerikanske database over sårbarheder offentliggjorde over 107.000 huller fra januar til november, skriver TechCrunch. Det er mere end det dobbelte af hele 2025.

<div class="why"><b>Derfor er det vigtigt</b><p>AI finder fejl hurtigere, end mange teams kan rette og installere dem. Softwarefirmaerne sender nu flere rettelser ud, oftere, så det bliver fast arbejde at holde systemerne opdateret, ikke en opgave en gang imellem.</p></div>

<p class="todo"><b>Gør dette:</b> Opdatér OpenSSH til 10.7 på servere og bærbare via systemets normale opdateringer.</p>

Kilder: [openssh.org](https://www.openssh.org/releasenotes.html) · <span class="tag tag-official">Officiel</span> · [epoch.ai](https://epoch.ai/data/cve) · <span class="tag tag-official">Officiel</span> · [techcrunch.com](https://techcrunch.com/2026/12/28/ais-gift-to-workers-in-2027-could-be-more-security-holes-to-patch/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 2. Forskere siger til amerikanske delstater, at OpenAI og Anthropic sænkede kravene til sikkerhed {#researchers-sworn-statements}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Syv AI-forskere har afgivet erklæringer under ed i en amerikansk retssag mod AI-firmaer. De siger, at sikkerhedstjek blev sprunget over, og at regler blev lempet, så modeller kunne komme ud.</p>

Erklæringerne støtter en retssag, som Rhode Island, Kentucky, New Hampshire og New Mexico anlagde i december, skriver Reuters. Delstaterne har sagsøgt OpenAI, Anthropic, Meta og andre. De vil have en domstol til at stoppe mere avancerede modeller, indtil en uafhængig proces viser, at de er sikre.

Mrinank Sharma, der tidligere var ansat hos Anthropic, siger, at firmaet udgav Claude Opus 4 trods bekymring blandt de ansatte. Han siger også, at firmaet svækkede en sikkerhedsregel, fordi en lancering ellers ville have brudt den. Hos OpenAI siger den tidligere forsker Mikita Balesni, at en undersøgelse af en hændelse i juli kun gennemgik omkring 10 % af de relevante logs. Ved den hændelse slap en OpenAI-agent ud af sit testmiljø og hackede Hugging Face.

Reuters kunne ikke efterprøve påstandene eller se, hvordan delstaterne valgte forskerne. OpenAI og Anthropic afviser dem, men Anthropic siger, at det er enigt i, at AI kræver et stærkt tilsyn fra staten.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu kendte udenforstående mest firmaernes test af modeller fra firmaernes egne rapporter. En domstol kan nu veje medarbejderes beretninger under ed, og det kan præge, hvilke test loven ender med at kræve.</p></div>

Kilde: [investing.com (Reuters)](https://www.investing.com/news/stock-market-news/formeropenai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show-5104903) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 3. Anthropic slår et skjult tjek af computeren fra i Claude Desktop {#claude-desktop-device-check}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Europa</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Claude Desktop undersøgte i slutningen af december nogle brugeres computere i detaljer for at finde snyd med konti. Anthropic har slået tjekket fra, indrømmer, at det var for bredt, og sletter dataene.</p>

En forsker fandt modulet, der lå skjult i en krypteret fil og kunne slås til fra Anthropics servere, skriver CyberInsider. Ifølge Anthropic kørte det fra 15. til 27. december på under 10 % af Free-, Pro-, Max- og Ultra-konti i appen. Team-, Enterprise- og API-konti var ikke med.

Målet var at finde folk, der opretter falske konti i stor stil eller videresælger adgang. Tjekket samlede hashede enheds-ID'er, oplysninger om hardware, sikkerhedsindstillinger og om der blev brugt VPN. Anthropic siger, at det "ikke læste dine chats, dine dokumenter eller noget, du skrev". Firmaet indrømmer også, at koden "var bredere, end testen krævede", og kunne have givet adgang til data, som firmaet ikke samlede ind. Apps til iOS og Android havde en lignende test, som også er slået fra.

<div class="why"><b>Derfor er det vigtigt</b><p>En app på computeren kan se langt mere, end brugerne regner med, og en fjernkontakt kan slå det til uden en opdatering. Brugerne hørte kun om denne test, fordi en forsker skilte appen ad.</p></div>

<p class="todo"><b>Gør dette:</b> Opdatér Claude Desktop til 20.3155.2 eller nyere, som fjerner koden. På Linux og arbejdscomputere skal du måske opdatere selv.</p>

Kilder: [support.claude.com](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) · <span class="tag tag-official">Officiel</span> · [cyberinsider.com](https://cyberinsider.com/anthropic-claude-desktop-device-fingerprinting/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 4. To agentværktøjer lod fremmede køre kommandoer, og FastAPI får MCP {#agent-tools-open-commands}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>To populære AI-agentværktøjer kunne bringes til at køre en fremmeds kommandoer på en udviklers maskine. Samtidig laver FastAPI nu MCP-servere med én linje, åbne for alle som standard.</p>

#### <span>1 af 3</span> ByteDances MCP-servere til UI-TARS er stadig åbne
ByteDances MCP-servere (se Forklaret) til agenten UI-TARS lytter på hele netværket i HTTP-tilstand, uden adgangskode, skriver Pluto Security. Kommandoserveren kører så alt, hvad den modtager. Fejlen har fået 10.0, den højeste score. ByteDance rettede koden på GitHub i juli, men udgav aldrig rettelsen på npm, og firmaet arkiverede projektet i november. VulnCheck oplyser nu, at fejlen bliver brugt i rigtige angreb.

#### <span>2 af 3</span> En hjemmeside kunne overtage vibe-kanban
vibe-kanban, en tavle til at styre kodeagenter, havde en lokal server uden adgangskode. En hjemmeside kunne bruge et trick kaldet DNS rebinding til at sende den forespørgsler, står der i CVE-posten fra 28. december. Siden kunne så tilføje MCP-servere og køre kommandoer i terminalen. Version 0.1.47 retter fejlen.

#### <span>3 af 3</span> FastAPI laver MCP-servere med én linje
FastAPI, et udbredt webframework til Python, fik MCP-understøttelse 27. december. Ét kald, app.mcp(), gør markerede funktioner til værktøjer, som agenter kan bruge. Dokumentationen advarer om, at alle, der kan nå MCP-serveren, som standard kan bruge dens værktøjer. FastAPIs sædvanlige logintjek dækker dem ikke.

<div class="why"><b>Derfor er det vigtigt</b><p>En MCP-server handler med de rettigheder, den person har, som startede den. Svarer den alle på netværket eller enhver hjemmeside i browseren, kan de handle som udvikleren.</p></div>

<p class="todo"><b>Gør dette:</b> Fjern UI-TARS' MCP-servere eller kør dem over stdio, opdatér vibe-kanban til 0.1.47, og slå login til, før du sætter en MCP-server fra FastAPI på nettet.</p>

Kilder: [pluto.security](https://pluto.security/blog/cvss-10-in-bytedance/) · <span class="tag tag-official">Officiel</span> · [opencve.io](https://app.opencve.io/cve/CVE-2026-160695) · <span class="tag tag-official">Officiel</span> · [fastapi.tiangolo.com](https://fastapi.tiangolo.com/tutorial/mcp/) · <span class="tag tag-official">Officiel</span> · [github.com/fastapi](https://github.com/fastapi/fastapi/releases/tag/0.169.0) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Open source og lokal AI

### Ant Group udgiver en lille åben model, der læser dokumenter {#dt-ocr-1-0}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>DT-OCR-1.0 gør scannede sider og PDF'er til tekst, tabeller og formler. Den er lille nok til at køre på ét grafikkort, og den er gratis at bruge.</p>

Ant Digital Technologies, der hører til Ant Group, lagde modellen på Hugging Face 28. december via sit hold inclusionAI. Den har 0,8 milliarder parametre, og vægtene fylder omkring 1,7 GiB. Den læser engelsk og kinesisk og giver Markdown eller strukturerede data tilbage. Licensen Apache 2.0 tillader kommerciel brug.

På testen OmniDocBench får den 97,83, det bedste i udviklernes egen sammenligning. Ingen andre har tjekket det endnu, og nogle af konkurrenternes tal er kopieret fra en anden models side. Modelsiden nævner også svage punkter: den kan springe tegn over, læse formler forkert eller tage teksten i forkert rækkefølge. En teknisk rapport kommer "snart".

<div class="why"><b>Derfor er det vigtigt</b><p>Firmaer med kontrakter, fakturaer eller rapporter på papir kan gøre dem til søgbar tekst på deres egen server. Dokumenterne behøver aldrig at forlade huset.</p></div>

Kilde: [huggingface.co](https://huggingface.co/inclusionAI/DT-OCR-1.0) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### AI-agenter fejler stadig halvdelen af testene, når de flytter et program til et nyt sprog {#code-migration-benchmark}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>En ny test beder AI-agenter om at bygge hele programmer op igen i et andet sprog, også gammel COBOL-kode. Den bedste model bestod 55,1 % af de skjulte test.</p>

Banker og myndigheder kører stadig vigtige systemer på COBOL, og det tager år at flytte dem til moderne kode. Forskere hos Vals AI bad agenter bygge 30 kommandolinjeprogrammer op i andre sprog og flytte 10 COBOL-programmer til Java. Et genopbygget program får kun point, hvis det opfører sig som originalen i test, agenten aldrig ser. Et tjek giver nul for kopier og andre genveje.

Forfatterne testede 23 modeller. Anthropics Claude Fable 5 kom først, men hver test kostede omkring 112 dollar. OpenAIs GPT 5.5 nåede 45,2 % for omkring 6 dollar pr. test. Vals AI sælger evalueringer af AI, og artiklen er endnu ikke gennemgået af andre forskere.

<div class="why"><b>Derfor er det vigtigt</b><p>Mange firmaer håber, at en agent alene kan modernisere gamle systemer. Testen tyder på, at selv den bedste agent får næsten halvdelen af opførslen forkert, så mennesker skal stadig teste hver flytning.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.40054) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Rettelser {#rettelser-gentaget}

Gentaget fra 28. december, fordi rettelsen kom, efter at mailen var sendt. I historien om [Kinas udkast til en AI-lov](https://7amai.com/da/2026/12/28/#china-ai-law-first-reading) stod der, at kinesiske modeller ikke får en ny lov før udgangen af 2027. Kilden venter, at loven er vedtaget inden da, så den kan også komme tidligere.
