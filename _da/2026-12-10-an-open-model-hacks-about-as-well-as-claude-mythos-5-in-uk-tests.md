---
title: "En åben model hacker næsten lige så godt som Claude Mythos 5 i britiske test"
summary: "Britiske testere fandt, at Kimi K3.1 Pro, en model alle kan hente, bryder ind i små testnetværk omtrent lige så godt som Anthropics Mythos 5. Desuden: HashiCorp sætter HCP Terraform på pause efter uautoriseret adgang, ChatGPT kan nu afslutte samtaler om vold, Nvidia lister nye risici, en amerikansk senator vil sætte datacentre på pause, tilføjelser der hjælper åbne modeller med agentværktøjer, og hvorfor stemmeagenter hører telefonnumre forkert."
date: 2026-12-10 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "cyber-range", from: 1, more: ["open-weight", "supply-chain-attack"] }
today:
  - { t: "Britiske testere fandt, at en åben model hacker små testnetværk omtrent lige så godt som Mythos 5.", why: "Alle, der driver et firmanetværk." }
  - { t: "HashiCorp har sat HCP Terraform på pause efter at have fundet uautoriseret adgang.", why: "Hold, der styrer deres cloud med HCP Terraform." }
  - { t: "ChatGPT kan nu advare, afslutte samtaler eller sætte konti på pause ved fiksering på vold.", why: "Alle, der bruger ChatGPT, og forældre til teenagere." }
  - { t: "Nvidias liste over forretningsrisici voksede fra 3 til 11, også opkøbet af Hugging Face.", why: "Alle, der følger chippene og værktøjerne bag AI." }
  - { t: "Senator Hawley vil have et års pause i byggeriet af nye AI-datacentre.", why: "Alle, der følger kampen om strøm og jord bag AI." }
other_lang_url: /2026/12/10/
items:
  - { n: 1, anchor: "kimi-cyber-ranges", signal: big, tracks: [general, build], min: 1.5, source: official, number: "42 dollar", number_label: "i gennemsnit pr. fuldt indbrud for Kimi, mislykkede forsøg ikke medregnet", topic: security, why: "Hackerevner, som kun de bedste lukkede modeller havde i juni, findes nu i en model, alle kan hente.", do: "Tjek, at jeres netværk har det grundlæggende på plads: opdateringer, stærke logins og antivirus." }
  - { n: 2, anchor: "hcp-terraform-suspended", signal: big, tracks: [build], min: 1, source: official, topic: security, why: "Den uautoriserede adgang nåede en tjeneste, kunderne bruger hver dag, og ikke kun fabrikken bag downloads.", do: "Følg HashiCorps statusopdateringer, lås Terraform-afhængigheder med lock-filer, og undgå automatiske opdateringer." }
  - { n: 3, anchor: "chatgpt-violence", signal: worth, tracks: [general], min: 1, source: official, topic: news, why: "ChatGPT reagerer nu på bekymrende mønstre over mange samtaler, ikke kun på ét dårligt spørgsmål." }
  - { n: 4, anchor: "nvidia-risks", signal: worth, tracks: [general, build], min: 1, source: reported, topic: chips, why: "Nvidia advarer nu om, at forsøg på at begrænse åbne modeller kan skade købet af Hugging Face.", bars: { title: "Risikofaktorer i Nvidias kvartalsrapport", max: 11, rows: [{ l: "Sidste kvartal", v: 3, t: "3" }, { l: "Nu", v: 11, t: "11", hl: true }] } }
  - { n: 5, anchor: "hawley-data-centers", signal: worth, tracks: [general], min: 1, source: reported, number: "1 ud af 9", number_label: "amerikanere støtter et datacenter i nærheden", topic: law, why: "Vreden over datacentre er rykket fra lokale borgermøder til det amerikanske senat." }
  - { n: 6, anchor: "harness-adapters", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "En lille tilføjelse kan lære en model ét værktøj, så en lokal model billigt bliver bedre til agentarbejde." }
  - { n: 7, anchor: "cekura-bench", signal: worth, tracks: [build, general], min: 1, source: official, topic: voice, why: "En stemmeagent kan lyde rigtig og alligevel sende det forkerte nummer videre til systemet bagved." }
---

### 1. En åben model hacker næsten lige så godt som Claude Mythos 5 i britiske test {#kimi-cyber-ranges}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>Kort fortalt</span>Britiske testere fandt, at Kimi K3.1 Pro, en model alle kan hente, bryder ind i små testnetværk omtrent lige så godt som Anthropics Mythos 5. Mythos 5 kom i juni, så de åbne modeller indhentede den på få måneder.</p>

De stærkeste AI-modeller er nu gode til at hacke. Et laboratorium kan stoppe misbrug af en model, det selv kører på sine servere. Men når en model først er frigivet åbent, kan dens sikkerhedsspærringer fjernes, og den kan ikke kaldes tilbage, påpeger AISI.

Det britiske AI Security Institute (AISI) byggede tre øvelsesnetværk, såkaldte cyber ranges (se Forklaret). På det første brød Kimi K3.1 Pro fra Moonshot helt ind i 3 ud af 10 forsøg, og Mythos 5 i 2 ud af 10. På det andet og sværere lykkedes det for Kimi én gang.

Kimis fire fulde indbrud kostede omkring 42 dollar stykket i gennemsnit, når mislykkede forsøg ikke tælles med. Den afviste heller aldrig en opgave.

Fangsten: Med kun 10 til 12 forsøg pr. netværk kan AISI ikke udelukke mindre forskelle mellem de to. Ingen forsvarere holdt øje med netværkene, og Mythos 5 blev testet med sine sikkerhedsspærringer slået fra. På det sværeste netværk kom ingen af de to igennem, men det gjorde OpenAIs GPT-6 Astra-modeller.

<div class="why"><b>Derfor er det vigtigt</b><p>Tænk på en evne til at dirke låse op, som kun få låsesmede havde i juni. Nu kan alle hente den, og ingen kan kalde den tilbage. Derfor betyder det grundlæggende mere, for AISI's testnetværk fulgte kun almindelige basisråd.</p></div>

<p class="todo"><b>Gør dette:</b> Tjek, at jeres firmanetværk har det grundlæggende på plads: opdateringer, stærke logins og antivirus, der virker.</p>

Kilde: [aisi.gov.uk](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 2. HashiCorp sætter HCP Terraform på pause efter uautoriseret adgang {#hcp-terraform-suspended}
<p class="item-meta"><span class="signal signal-big">Stor nyhed</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>HashiCorp har fundet uautoriseret adgang i HCP Terraform, firmaets cloud-tjeneste til at styre servere, og har sat tjenesten på pause. Værktøjerne, kunderne selv driver, er ikke ramt.</p>

I går skrev vi om ondsindet aktivitet i de systemer, der bygger HashiCorps software. Onsdag fandt HashiCorp så "uautoriseret adgang" i HCP Terraform, den hostede udgave af Terraform, som mange hold bruger hver dag. For at begrænse skaden har HashiCorp sat tjenesten på pause.

Produkter, man selv driver, som Vault, Terraform og Consul, er ikke ramt. HashiCorp siger også, at versionerne på firmaets officielle downloadside er ægte.

Fangsten: HashiCorp har ikke sagt, hvad der blev tilgået. Firmaet lover at give kunderne besked, hvis deres data er ramt.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu handlede bekymringen om fabrikken, der laver de filer, man henter. Nu er nogen kommet ind i en tjeneste, kunderne logger ind på hver dag. Det er lidt som at opdage, at tyven ikke kun var ved lageret, men også i butikken.</p></div>

<p class="todo"><b>Gør dette:</b> Bruger jeres hold HCP Terraform, så følg HashiCorps statusopdateringer. Bliv ved med at låse Terraform-afhængigheder med lock-filer, hent kun providere fra officielle kanaler, og undgå automatiske opdateringer af HashiCorps software indtil videre.</p>

Kilde: [discuss.hashicorp.com](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 3. ChatGPT kan nu afslutte samtaler og sætte konti på pause på grund af vold {#chatgpt-violence}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>OpenAI giver ChatGPT nye skridt over for brugere, der virker fikseret på vold. Det er en advarsel, en afsluttet samtale eller 24 timers pause. Forældre til tilknyttede teenagekonti kan få besked.</p>

Indtil nu sagde ChatGPT for det meste nej til et dårligt spørgsmål og gik videre. Det overser en person, der vender tilbage til den samme mørke idé, samtale efter samtale.

Derfor holder ChatGPT nu øje med mønstre. Den kan vise en advarsel eller afslutte en samtale, og så mister brugeren adgangen til den samtale. Fortsætter bekymringen, sætter OpenAI kontoen på pause i 24 timer. Bare at tale om vold udløser det ikke.

I de første test sendte konti med de nye skridt 43 % færre beskeder, der antydede fare for andre.

Fangsten: Det er OpenAIs egne tidlige tal. OpenAI indrømmer også, at ingen teknologi pålideligt kan forudsige, hvem der vil gøre skade.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en bartender, der stopper med at servere for én gæst i stedet for bare at afvise én drink. ChatGPT reagerer nu på, hvad en person gør over mange samtaler, ikke kun på ét dårligt spørgsmål.</p></div>

Kilde: [openai.com](https://openai.com/index/violence-interventions-in-chatgpt/) · <span class="tag tag-official">Officiel</span>
{: .sources}

### 4. Nvidias liste over forretningsrisici vokser fra 3 til 11 {#nvidia-risks}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Nvidia har indsendt sin forsinkede kvartalsrapport, og listen over risici voksede fra 3 til 11. En af de nye risici er det planlagte køb af Hugging Face.</p>

Meget af nutidens AI kører på Nvidias chips. Så når Nvidia skriver ned, hvad der kan gå galt, bør hele AI-branchen lytte.

Rapporten kom onsdag, efter en forsinkelse. Nvidia gentager, at firmaets interne økonomiske kontroller "ikke længere bør stoles på". Firmaet kan heller ikke længere sælge sine H200-chips til Kina, efter at have tjent 2,4 milliarder dollar på dem dér.

For første gang advarer Nvidia også om open source. Det ventende køb af Hugging Face til 12,93 milliarder dollar kan tage skade, hvis regeringer begrænser åbne modeller. Og Nvidia skriver, at andre lobbyer for netop det.

Fangsten: En risikoliste skrives af jurister for at dække alt. Ikke alle risici bliver til noget.

<div class="why"><b>Derfor er det vigtigt</b><p>Nvidia betaler 12,93 milliarder dollar for Hugging Face, et samlingssted for åbne modeller. Når firmaet advarer om, at begrænsninger af åbne modeller kan skade købet, viser det, hvor mange penge der står på modeller, alle kan hente.</p></div>

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/09/nvidia-just-issued-a-slew-of-new-warnings-about-problems-with-its-business/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

### 5. En amerikansk senator vil have et års pause på nye AI-datacentre {#hawley-data-centers}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Den republikanske senator Josh Hawley har foreslået et års stop for at bygge og udvide AI-datacentre. Projekter kan stadig gå videre, hvis de opfylder betingelser, fx at de selv betaler hele deres strømregning.</p>

AI kræver enorme datacentre, men få vil have et lige ved siden af. I en måling fra University of Massachusetts Amherst støttede kun 1 ud af 9 amerikanere et datacenter i nærheden.

Med lovforslaget Moratorium on AI Data Centers Act når den vrede nu senatet. Et datacenter kan stadig bygges, hvis det opfylder fem betingelser. Blandt dem skal det betale alle sine forsyningsudgifter og lade lokalsamfundet få et ord med. Jordejere, der bliver eksproprieret, skal have 150 % af markedsværdien.

Fangsten: Det er én senators forslag, og TechCrunch nævner ingen medforslagsstillere. Mange i Hawleys eget parti er uenige med ham.

<div class="why"><b>Derfor er det vigtigt</b><p>Indtil nu var kampene om datacentre mest lokale, ét borgermøde ad gangen. Et forslag i senatet, og det første fra en republikaner, viser, at vreden er rykket et niveau op.</p></div>

Kilde: [techcrunch.com](https://techcrunch.com/2026/12/09/senator-hawley-introduces-a-data-center-moratorium-bill-the-first-from-a-republican/) · <span class="tag tag-reported">Rapporteret</span>
{: .sources}

## Open source og lokal AI

### Små tilføjelser lærer en lokal model at bruge ét agentværktøj bedre {#harness-adapters}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Europa</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>Hugging Face har udgivet små tilføjelser, der træner en model, man kan hente, til ét bestemt agentværktøj. Med en af dem løste modellen klart flere kodeopgaver.</p>

Kodeagenter kører inde i et program, en såkaldt harness, der giver modellen dens værktøjer. Hver harness virker lidt forskelligt, og en model kan snuble i den, den ikke er trænet til.

Hugging Faces svar er en "harness adapter": et lille sæt ekstra vægte, der lægges oven på en model. Holdet lavede seks til Inkling 2 Mini, en model du kan hente og køre selv.

Med adapteren til Pi-harnessen løste modellen 70,8 % af opgaverne i en terminaltest, op fra 56,2 %. Nogle adaptere findes som GGUF-filer, så du kan køre dem på din egen maskine.

Fangsten: Hugging Face har selv kørt testene. Adaptere til Qwen4 er kun lovet "snart".

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som at give en dygtig chauffør en kort lektion i én bestemt bil. En lille tilføjelse kan gøre en lokal model meget bedre til agentarbejde, uden at man skal træne en ny model.</p></div>

Kilde: [huggingface.co/blog](https://huggingface.co/blog/harness-adapters-for-all) · <span class="tag tag-official">Officiel</span>
{: .sources}

## Dagens forskningsartikel

### Stemmeagenter sender ofte det forkerte telefonnummer efter en kort pause {#cekura-bench}
<p class="item-meta"><span class="signal signal-worth">Værd at vide</span><span class="track">Build</span><span class="track">Generelt</span><span class="track">1 min</span></p>

<p class="short"><span>Kort fortalt</span>En ny test ringede tusindvis af rigtige opkald til AI-stemmeagenter. Når den, der ringede, holdt 3 sekunders pause midt i et telefonnummer, sendte agenten ofte det forkerte nummer videre.</p>

Flere firmaer lader AI-stemmeagenter tage telefonen. De lyder flydende, men at lyde rigtig er ikke det samme som at gøre det rigtige.

Cekura-holdet ringede 2.952 rigtige opkald til stemmeagenter i 11 forskellige opsætninger med talemodeller. De, der ringede, hostede, afbrød eller blev stille på bestemte tidspunkter.

En kort pause gjorde reel skade. Når den, der ringede, stoppede i 3 sekunder midt i et telefonnummer, sendte 16 ud af 36 opkald et andet nummer til opslagssystemet. Og i en streng Medicare-opgave godkendte en AI-dommer de fleste fejlslagne opkald. Kun et tjek af systemets registreringer fangede fejlene.

Fangsten: Agenterne brugte attrapsystemer, ikke rigtige klinikker.

<div class="why"><b>Derfor er det vigtigt</b><p>Det er som en receptionist, der smiler og nikker, men skriver det forkerte nummer ned. Lytter man kun til samtalen, lyder alt fint. Man skal tjekke, hvad der faktisk blev tastet ind.</p></div>

Kilde: [arxiv.org](https://arxiv.org/abs/2612.12131) · <span class="tag tag-official">Officiel</span>
{: .sources}
