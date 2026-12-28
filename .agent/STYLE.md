# 7am AI: stilguide

Målet: en travl fagperson ved efter første læsning, hvad der skete, hvor sikkert det er, og om det
kræver noget. Tonen er nøgtern: et professionelt nyhedsbrev, ikke en hyggelig blog (Jesper 22/12). Også læsere, der læser langsomt, er ordblinde eller læser på deres andetsprog.
Klogt indhold, enkelt sprog, og hver historie er en historie, ikke en liste. Læs denne fil før du
skriver (U4).

Ændret 19. okt. 2026 efter Jespers feedback: udgaverne føltes som "tilfældige sætninger sat
sammen", "So what" forklarede ikke noget, og tre historier om Claude stod hver for sig.

## Fortæl en historie, ikke en liste (det vigtigste)
Hver historie har én tråd, som læseren kan følge:
1. **Hvad skete der?** Nyheden står i første sætning, med de 1-3 vigtigste fakta. Aldrig en
   opvarmning ("Prisen på en ny model afgør ofte ...", "Mange bruger AI til ...").
2. **Hvad skal læseren vide for at forstå den?** Højst én sætning baggrund, og først efter nyheden.
3. **Hvad er forbeholdet?** Det ærlige forbehold (hvem målte, hvad mangler, hvem kan bruge det)
   står dér, hvor påstanden står, ikke i sit eget afsnit til sidst: "I OpenAIs egen test, som ingen
   har efterprøvet, ..." Aldrig under en label som "The catch:"/"Fangsten:".
4. **Derfor er det vigtigt:** konsekvensen (se nedenfor).

Afsenderen er "7am AI", aldrig "vi", "jeg" eller et fornavn. Intet billedsprog om nyheden ("et nyt
trick", "digtede tal"): skriv, hvad der skete ("opfandt tal").

## Rytme: ikke fem ens historier (Jesper 16/12)
En udgave må ikke ligne en formular, der er fyldt ud fem gange. Vægten følger `signal`:
- **Lead (historie 1, normalt `big`):** fuld: "Kort fortalt", 3-4 afsnit, evt. én grafik, Derfor,
  evt. "Gør dette". Her bruges ordene (ca. 300-400 ord).
- **`worth`:** "Kort fortalt" og højst 2-3 afsnit. Grafik kun, hvis tallet bærer historien.
- **`quick` (Kort nyt):** 2-3 sætninger, højst 60 ord brødtekst, ingen grafik og ingen
  "Derfor"-boks: den sidste sætning siger, hvad det betyder. Siden viser ikke "Kort fortalt" for
  Kort nyt, så første sætning skal selv sige nyheden.
- Hovedhistorierne har ikke alle samme signal (`readability.py` tjekker det). Typisk 1-2 `big`,
  1-2 `worth`, 1-2 `quick`.
- Siden viser ikke labelen "Derfor er det vigtigt"/"Why it matters" (den står stadig i markup, og
  mailen bruger `why`). Skriv derfor Derfor-afsnittet, så det kan læses som et almindeligt afsnit:
  start med konsekvensen, ikke med "Det er som".
- **Højst 2 historier pr. udgave må have et afsnit, der starter med forbeholdet** ("Men ...",
  "Dog ...", "Der er en hage", "But ...", "Still ..."). 17-22/12 sluttede op til 5 af 6 historier
  med et "Men ..."-afsnit, og så var skabelonen tilbage under et nyt navn. Byt ikke bare ordet ud:
  flyt forbeholdet hen til påstanden, eller lad det være historiens vinkel fra start.
  `readability.py` tjekker det.
- **Ingen hverdagssammenligninger i historierne** (Jesper 22/12: for hyggeligt). De hører kun til i
  Explained. 22/12 sluttede fem af seks historier med et billede (butik, røgalarm,
  fremvisningshus ...). Derfor-afsnittet skal sige konsekvensen direkte: hvem mærker det,
  og hvad ændrer sig for dem.
- Historierne må ikke alle åbne ens. "Mange/Alle/De fleste ..." som første ord højst én gang.
- Eksemplerne i denne fil viser princippet. Genbrug aldrig deres billeder eller formuleringer
  (taxaen herfra endte i udgaven 19/12).
- Nøgletal vises som en fed linje, ikke som et stort tal. Brug `number` kun, når tallet bærer
  historien; intet tal er bedre end et tvunget.

Sætningerne skal hænge sammen. Brug bindeord: "fordi", "så", "men", "derfor", "det betyder",
"til gengæld". Hvert afsnit bygger videre på det forrige. Korte sætninger er godt, men de må
aldrig blive en række løsrevne fakta. Læs historien højt i tankerne: lyder den som en person, der
forklarer noget, eller som en opslagstavle?

## De 10 regler
1. **"Kort fortalt" først.** Hver historie starter med én fed sætning (højst ca. 25 ord), der er
   det, læseren skal huske. Den kan stå alene.
2. **Korte sætninger, der hænger sammen.** Gennemsnit højst 16 ord, ingen over 25. Men brug
   bindeord, så det bliver en forklaring og ikke en liste.
3. **Hverdagsord.** "bruge" frem for "utilize", "billigere" frem for "more cost-effective".
   Forklar fagudtryk første gang i en kort parentes, eller lad Explained gøre det.
4. **Aktiv form.** "Google released Gemini 4" frem for "Gemini 4 was released by Google".
5. **Højst 3 tal pr. historie, og sæt dem i forhold:** "a tenth of what rivals charge", "twice
   as fast as last month". Et tal uden sammenligning siger læseren lidt.
6. **Udvælg hårdt.** Ikke alle fakta fra kilden skal med. Tag dem, der bærer tråden. Model-ID'er,
   licensnavne, priser pr. 1.000 kald og parameterantal hører kun med, hvis historien handler om
   dem. Resten står i kilden, som er linket.
7. **"Derfor er det vigtigt" siger konsekvensen.** Hvem berøres, og hvad ændrer sig for dem. 1-2
   sætninger, direkte og uden sammenligning. Gentag ikke det, historien allerede har sagt.
   Slutningen skal følge af kilden: "vedtages inden udgangen af 2027" betyder ikke "ingen ny lov før da"
   (fejl i udgaven 28/12). Gælder også den sidste sætning i Kort nyt.
8. **"Prøv det" / "Gør dette" kun når der er noget at gøre** (en frist, en konkret handling, et
   værktøj der kan prøves i dag). Ellers udelades linjen helt.
9. **Overskriften er en hel, kort sætning** med udsagnsord, højst ca. 12 ord, og den lover kun
   det, kilden siger.
10. **Ærlig usikkerhed, kort.** "DeepSeek ran the test itself, and nobody has checked it yet."

Forbudt (også i STRATEGI 1.4): hype ("game changer", "revolutionary", "groundbreaking"),
"in a world where", "let's dive in", udråbstegn, retoriske spørgsmål, fyldord ("basically",
"essentially", "simply", "ganske enkelt", "it's worth noting that"), og overdrivelser, kilden ikke bærer ("most of the
internet", "the first ever").

## Saml historier, der hører sammen
Flere nyheder fra samme firma eller om samme emne samme dag bliver ÉN historie med nummererede
dele (`#### <span>1 of 3</span> Titel`), så læseren ikke slutter én Claude-historie og starter en
ny. Fælles "Kort fortalt" øverst, hver del 1-2 korte afsnit, ét fælles "Derfor er det vigtigt"
(der hvor delene har noget til fælles), og "Gør dette" ved den del, det gælder.

## Før og efter (fra udgaven 18. oktober)

**Før** (tolv løsrevne fakta, intet aha):
> DeepSeek released DeepSeek-V4.1-Flash-1017 on 17 October. It is an update to its Flash model,
> and it already runs in DeepSeek's app, website and API. Anyone can download the weights from
> Hugging Face. They use the MIT license [...] The model reads up to 1 million tokens at once. [...]
> **So what:** If you pay for many coding-agent runs, test this model on your own tasks.

**Efter** (nyheden først, forbeholdet ved tallet, konsekvensen til sidst):
> **The short version:** A new open model from DeepSeek scores like the top models on a coding
> test, but each task costs cents instead of dollars.
>
> DeepSeek has updated its Flash model, and a coding task now costs just under $0.20. Rivals land at
> $2 or more. The figures come from DeepSeek's own test, which nobody has checked yet.
>
> The model scores a little above Claude Opus 5 on that test. Opus 5 is still ahead on most others.
> Agents pay for every word they read and write, so the cost per finished task is the real price.
>
> **Why it matters:** Teams that run many small agent jobs can test a cheaper model on their own
> tasks before they switch.

## Dagen på 60 sekunder (`today:` i front matter)
Én linje pr. hovedhistorie (også samlede historier), i samme rækkefølge: `t` er nyheden i én
sætning (højst ca. 15 ord), `why` er kun målgruppen ("Udviklere, der bruger Cursor."), fordi siden selv
sætter "Vigtigt for:" / "Matters to:" foran. Skriv ikke de ord i feltet, og skriv ikke en hel sætning. Boksen
vises kun på siden, ikke i mailen. Læseren skal kunne få hele dagen ud af boksen
alene. Ingen nye fakta, kun det, der står i historierne.

## Mailen (kort, Jesper 18. nov. 2026) og historierne på siden
Mailen skal kunne læses uden at scrolle og skal skabe trafik til siden. Den viser kun: hovedhistorien
(emne, overskrift, "Kort fortalt" med link, kilder og nøgletallet som en linje) og derefter de andre
historiers overskrifter som nummererede links til siden, hver med sin første kilde. "Derfor", "Gør dette", grafik og "Dagen på 60
sekunder" står kun på siden. Derfor:
- **Hver overskrift skal fortælle nyheden alene** (hvem gjorde hvad), for i mailen ser læseren kun
  den og kilden. Ingen teaser-overskrifter og ingen clickbait.
- Hovedhistoriens "Kort fortalt" skal give hele nyheden i 2 sætninger, og dens `number_label`
  skal være kort (højst ca. 12 ord), fordi den står på linje med tallet på første skærm.

Udgavesiden viser hver historie for sig: nummer · emne · minutter, overskrift,
nøgletal eller grafik, hele teksten. Disse felter skrives i historiens linje i `items:`
(alle historier, også Open source og Paper):
- `topic` (skal med): ét af `security`, `price`, `money`, `chips`, `voice`, `research`, `model`,
  `code`, `agent`, `law`, `open`, `local`, `business`, `image`, `news` (navnene i
  `_data/i18n.yml`). Vælg det, læseren genkender emnet på.
- `why` (skal med): den korte "Derfor", én sætning på højst ca. 20 ord (readability.py stopper ved 25).
  Kernen af "Derfor er det vigtigt" i almindeligt sprog, uden sammenligningen, hvis den kræver
  forklaring. Ingen nye fakta.
- `do` (kun når historien har "Gør dette"/"Prøv det"): samme handling i én kort sætning.
- `tracks`: giv også `general`, når nyheden betyder noget for folk, der ikke koder (priser og
  firmaer, der køber AI, sikkerhed for alle, der bruger en agent, nye ting man kan prøve uden at kode).

### Grafik på siden (valgfri)
Layoutet tegner grafikken i HTML med ægte tekst. Aldrig billeder med tekst: oplæsning skal kunne
læse den. Højst to grafikker pr. historie, oftest én,
og ingen grafik er bedre end en tvunget.
**Hård regel: hvert tal i grafikken står ordret i historiens tekst** (samme tal, skrevet som på
sproget). Aldrig udregnet, afrundet eller omsat: står der "halvdelen", må en søjle ikke vise 50 %.
`readability.py` melder fejl, hvis et tal i `items` ikke står i historien. Er der ingen tal, så
ingen søjler eller fliser.
- `bars` (søjler: før/nu eller en sammenligning), kun med mindst to tal med samme enhed og måling:
  `bars: { title: "Andel af Ripplings kodearbejde på OpenAI", max: 100, rows: [{ l: "Før", v: 16, t: "16 %" }, { l: "Nu", v: 52, t: "52 %", hl: true }] }`.
  `v` = tallet uden enhed, `t` = sådan det skrives på sproget, `max: 100` ved procenter (ellers
  måles mod det største tal), `hl: true` på den søjle, der er nyheden. 2-4 rækker, `l` højst ca.
  12 tegn. Når der er søjler, vises nøgletallet ikke for sig (søjlerne bærer tallene).
- `tiles` (talfliser), når historien har flere vigtige tal ud over nøgletallet:
  `tiles: [{ n: "80,9", t: "point på Terminal-Bench, mod 73,0 for Qwen" }]`. Nøgletallet
  (`number`) vises selv som første flise, så gentag det ikke. Højst 2 fliser.
- `steps` (trin-flow), når historien forklarer en proces i rækkefølge (et angreb, hvordan noget
  virker): `steps: { title: "Sådan virker angrebet", list: ["...", "...", "..."] }`. 2-4 trin,
  hvert højst ca. 10 ord, kun det historien fortæller.
Eksempel: udgaven 26. oktober 2026 (`_posts/2026-10-26-*.md` og `_da/2026-10-26-*.md`).

## Dansk udgave
- Naturligt dansk, som en dygtig dansk journalist ville skrive det. Ikke en oversættelse ord for ord.
- Samme regler og samme tråd. Labels: "Kort fortalt", "Derfor er det vigtigt", "Prøv det" /
  "Gør dette", dele `#### <span>1 af 3</span>`.
- Brug danske ord, når de findes og er naturlige ("pris", "gratis", "udvikler"), men behold de
  engelske fagudtryk, som danske udviklere selv bruger ("API", "open source", "token", "prompt").
- Æ, ø og å. Datoer som "1. december". Tal med punktum som tusindtalsseparator ("1.500 ord").
- **Overskriften skrives på dansk fra bunden**, ikke oversat fra den engelske. Spørg: hvad ville
  en dansk journalist skrive? Højst én genitiv i en overskrift. Før/efter (Jesper 16/12):
  - "GitLab dæmper de skjulte ordrer, det giver AI-kodeagenter" -> "GitLab dæmper skjulte instruktioner til AI-kodeagenter"
  - "OpenAI's AI holder et angreb på NGINX i gang, hvor et script giver op" -> "En OpenAI-model holder et NGINX-angreb kørende, hvor et fast script giver op"
  - "En AI-agent finder HDMI-kopibeskyttelsens nøgler i skærmes offentlige software" -> "En AI-agent finder HDMI-nøgler i offentlig skærmsoftware"
  - "Bedt om at rette fejlmarkerede data digtede AI-modeller oftest tallene" -> "AI-modeller finder på tal, når de skal rette fejl i data"
- Aldrig "OpenAI's AI" eller "dets AI": skriv "en OpenAI-model" eller modellens navn.
- Oversæt meningen, ikke ordene: "orders" til en AI er "instruktioner", ikke "ordrer";
  "stopped in every attempt they saw" er "slog fejl hver gang", ikke "stoppede i hvert forsøg, de så".
- Undgå vendinger, der lyder oversat (28/12): "en ubuden gæst" (intruder) er "uvedkommende" eller
  "hackere"; data eller adgangskoder er "lækket", ikke "afsløret" (exposed); "kan sandsynligvis"
  (could likely) er enten "kan" eller "vil sandsynligvis", alt efter hvad kilden siger.
- Genitiv: apostrof kun efter forkortelse, tal eller stort bogstav (EU's, Ai2's, OpenAI's), ellers
  bare s (Googles, Coheres, Hugging Faces, Claudes). `readability.py` tjekker det.
- Ingen "Det er som ..." (engelsk "It's like ...") i historierne ("Rytme").

## Paper of the day og Explained
- **Paper:** Samme tråd: hvad de fandt (ét tal, sat i forhold), hvilket problem det handler om, hvad
  de prøvede, og derfor er det vigtigt. Skriv som til en nysgerrig kollega uden forskerbaggrund. Ingen formler.
- **Explained:** Skriv til en klog person, der aldrig har arbejdet med AI. Start med, hvad det er,
  i én enkel sætning. Brug én hverdagssammenligning ("Think of it like this" / "Tænk på det sådan
  her"), der faktisk passer. Forklar hvordan det virker uden formler, og slut med "Why it matters
  to you" / "Hvad betyder det for dig". Mønster: `_explained/open-weight.md`.

## Tjek før du er færdig
Kør `python3 .agent/readability.py --fix` på begge udgaver (U6). Læs derefter hver historie højt i
tankerne: Står nyheden i første sætning? Siger "Derfor er det vigtigt" en konkret konsekvens? Står der noget, kilden ikke siger?
Og mailen: forstår man hver nyhed alene ud fra overskriften, og hovedhistorien ud fra overskrift, tal og "Kort fortalt"?
