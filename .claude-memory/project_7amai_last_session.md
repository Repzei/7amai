---
name: 7amai-last-session
description: "7am AI HANDOFF fra seneste session - hvad blev lavet, valg Jesper traf, faldgruber, hvor vi starter. Laes lige efter 7am AI's to-do"
metadata:
  node_type: memory
  type: project
  originSessionId: b8e3a230-7b07-4e90-9530-645548d14765
  modified: 2026-12-16T17:59:39.407Z
---

# 7am AI: handoff (seneste: 16. dec. 2026)

Detaljer i [[project-7amai-todo]]; gammel historik i [[project-7amai-todo-arkiv]]. Overskriv denne fil ved hver sessions afslutning.

## 16/12 (lokal session)
- 16/12 sendt (PR 61): 16 dage uden hul. Leveret-tal uændret (4/1/2), LinkedIn-teksten holder.
- Jesper valgte troværdigheden før LinkedIn-rettelser. Audit: (1) intet menneske, (2) oversat dansk, (3) skabelon-følelse. Se to-do "Nu".
- (1) live b3d6594, tjekket live 375 px (ingen vandret scroll) og i /mail/da.txt + /mail/en/. Lys tilstand ikke set. Jesper: kun fornavn; skriv kun, at han har skrevet reglerne (han vælger ikke kilder og læser ikke udgaverne).
- Faldgrube: de 10 regler findes nu to steder (EDITORIAL.md + læserversion i how-we-work.html/da/metode.html); note i EDITORIAL.md. disclosure_reviewed (EN) er uændret, fordi guard-hooken tjekker "Reviewed by Jesper".
- (2) sproget live aba5fdc (se to-do). Søgeagent fandt mønstrene; afvist: "give besked", "sætte på pause", "i britiske test" (korrekt dansk) og "Fangsten" (Jespers valg). Rodårsag: danske overskrifter oversættes ord for ord fra de engelske.
- Spor-labels skjult (884f879). (3) skabelonen: idérunde + kritiker + skitser, Jesper valgte Rytme, live d995ca0 (team-udvikler byggede siden, CEO gennemgik diff'en; reviewer-agent ikke kørt).
- Næste: tjek udkastet 17/12 grundigt (mange nye RET-regler på én gang: genitiv, "Det er som"/"It is like" højst 1, Kort nyt højst 60 ord, ikke alle samme signal, ingen "Fangsten:"-label). Kom PR'en ikke, så læs routinens log. LinkedIn-teksten venter stadig.

## 15/12 aften (lokal session)
- Pull til 33d8847. restore-memory.ps1 skrev til forkert mappe (`C-Users-havnd` i stedet for `C--Users-havnd`); rettet (alle ikke-alfanumeriske tegn -> "-"). Den forkerte mappe `C:\Users\havnd\.claude\projects\C-Users-havnd` findes stadig (kun kopier, kan slettes).
- Skysessionen kendte ikke Jespers lokale note 14/12 ("UDSAT: ingen lancering, før troværdigheden er løftet"); flettet ind i to-do'en igen.
- Worker `7amai-signup` deployet (version 31d072b8): bekræftelsesmailen med den nye one-liner. Ikke testet med en rigtig tilmelding.
- LinkedIn-tekst skrevet på dansk og engelsk (kun i chatten; vinkel "Alle lover noget. Vi tæller, hvad der kom", tal fra promises.yml 15/12: 7 løfter, 4 leveret, 1 delvist, 2 har tid; eksempler Kimi K3.1 Pro og Inkling 2 Small; åben om AI). Forklaret: den danske er Jespers ene personlige opslag + 20-30 beskeder; den engelske er til udenlandske kontakter eller senere.
- LinkedIn DA: "Alle AI-firmaer lover noget. Næsten ingen holder øje med, om det kom. / Så det gør vi. / Siden oktober har jeg skrevet det ned, hver gang et AI-firma har lovet noget med en dato. Når datoen kommer, tjekker vi firmaets egen side: kom det eller ej? / Listen har 7 løfter indtil videre: 4 er leveret, 1 er kun delvist leveret, 2 har stadig tid tilbage / Moonshot lovede at lægge sin model Kimi K3.1 Pro frit ud, så alle kan hente den, senest 4. november. Den kom på dagen. Thinking Machines lovede det samme for Inkling 2 Small "i næste uge". Den kom en uge senere. / Listen hører til 7am AI, et dagligt nyhedsbrev om AI, som jeg har bygget. [one-liner] [kaffe-linjen] / Det skrives med AI, men kun ud fra kilder, der er åbnet og linket ved hver historie. Det er udkommet hver morgen siden 1. december, også i weekenden. / Gratis, på dansk og engelsk: 7amai.com/da/ Listen over løfter: 7amai.com/da/leveret/"
- LinkedIn EN: samme opbygning, egen tekst: "Every AI company makes promises. Hardly anyone checks whether they showed up. / So we keep count. / ... did it ship or not? / 4 shipped, 1 shipped in part, 2 still have time / Moonshot said it would release Kimi K3.1 Pro for anyone to download by 4 November. It came on the day. Thinking Machines promised the same for Inkling 2 Small "next week". It came a week later. / ... a daily AI newsletter I built. / It's written with AI, but only from sources that were opened and linked next to every story. It has come out every morning since 1 December, weekends included. / Free, in English and Danish: 7amai.com, The promise list: 7amai.com/shipped/"
- Næste (16/12): Jespers rettelser til LinkedIn-teksten og hans valg om lanceringen nu (udsat 14/12). Tjek tallene på /da/leveret/ lige før opslaget. Jesper selv: one-lineren i profilerne.

## 15/12 (cloud-session)
- 1/12-15/12 alle sendt (sent.log): 15 dage uden hul. LinkedIn kan lanceres nu.
- Kaffe-linjen valgt af Jesper (kombination af udkast 4 og 1): DA "En kop kaffe, og du har styr på dagens AI-nyheder. Du er færdig, før den bliver kold." EN "One cup of coffee, and you're on top of today's AI news. You'll be done before it gets cold." Lagt i i18n `intro` (hele forsideteksten) og `welcome_text` (+ "Gratis i din indbakke kl. 7 hver morgen." / "Free in your inbox at 7am every day."). Tjekket 375 px lys/mørk, ingen vandret scroll. Committet på branchen claude/funny-lovelace-xvry8e; live først når den er på main.
- Jesper: siden "lidt for AI-genereret". Designrunde 3 "redaktionel" live 15/12: linjer i stedet for kort, ingen farvede bokse/piller/talcirkler/ikoner på siden, orange kun til knap og læselinje, overskrifter i Schibsted Grotesk (`--font-head`; STRATEGI's oprindelige valg), brødtekst Lexend. Arkivet: dato i venstre kolonne, resumé 2 linjer (forsiden på mobil 23.600 -> 12.000 px). Mailen uændret.
- Nye tekster (Jesper 15/12): knap "Tilmeld"/"Subscribe", velkomst "Det her er 7am AI"/"This is 7am AI", velkomsttekst uden dobbelt "Gratis". ONE-LINEREN ÆNDRET (var låst 19/10): "Daily AI news, every story sourced. 7 minutes at 7am." / "Dagens AI-nyheder med kilden ved hver historie. 7 minutter kl. 7." Rettet i i18n (tagline, home_title, home_desc), _config, velkomstsider, og-source + assets/og.png (gentegnet), STRATEGI 1.1, worker-bekræftelsesmailen.
- MANGLER (Jesper): deploy workeren (`npx.cmd wrangler deploy` fra `worker/`), ellers siger bekræftelsesmailen stadig "you can trust". Profiler på Bluesky/Threads/LinkedIn med den gamle one-liner (marketing-projektet). Search Console opdaterer titlen af sig selv.
- Næste: LinkedIn-tekst (vinkel "Vi tæller, hvad der kom" / Leveret eller ej), begge sprog, med kaffe-linjen.

## 14/12 (cloud-session, pause pga. limit)
- 1/12-14/12 alle sendt (sent.log, PR 46-59): 14 dage uden hul, LinkedIn-kriteriet opfyldt; lancering tidligst 15/12 (Jespers beslutning).
- "Historien der sælger 7am AI": Jesper valgte billedsprog-retningen: læseren skal se sig selv med en kop kaffe og læse nyhederne kort. Sælg i billeder, ikke fakta (taglinen ovenover har allerede fakta, så introen behøver ikke gentage 7 min/kl. 7).
- Jesper: tidligere udkast lød oversat fra engelsk. Danske udkast skrevet på dansk fra start, afventer hans valg:
  1. "Du er færdig, før kaffen bliver kold. Og så ved du, hvad der rører sig i AI." (anbefalet)
  2. "Tag den til morgenkaffen. Så har du styr på AI, før arbejdsdagen går i gang."
  3. "Læs den over morgenkaffen, og vær klædt på, når nogen spørger om AI." (godt til LinkedIn)
  4. "En kop kaffe, og du har styr på dagens AI-nyheder."
- Undgå anglicismer: "hvad det betyder for dig", "så ved du, hvad der er sket".
- Næste: Jesper vælger; skriv engelsk som egen tekst (ikke oversættelse); læg ind i i18n `intro` + `welcome_text` (begge sprog); tjek 375 px lys/mørk; derefter LinkedIn-tekst (vinkel "Vi tæller, hvad der kom" / Leveret eller ej).

## 10/12 (side-session)
- 1/12-10/12 alle sendt (PR 46-55, "Sendt"-commits, sent.log). Ingen huller. Ugegrænsen ramte ikke 6-7/12.
- Ugekvoten 56 % ca. kl. 22 den 10/12, nulstilles man 14/12 kl. 08. Samme tempo giver 100 % ca. sø 13/12: risiko for 13/12 og 14/12.
- Jesper: dag 1 = 1/12 (ja). Ugekvoten: intet køb nu; tjek lør 13/12.
- Ny opgave fra Jesper: "historien der sælger 7am AI" (hvilket besvær den fjerner, fortalt som historie, ikke fakta). Idérunde A, B, C færdig (noter i side-session-notes, sti i to-do); kritiker ikke kørt endnu. Næste: saml, kritiker, skitser side om side. Se to-do "Nu".
- Ikke gjort: Search Console-tjekket af de 5 danske Explained-sider (dato 10/12) og mail-besøg (2/12).

## 30/11 (side-session fra HQ)
- Ugegrænsen igen: ingen udgave 29/11 (udkast stoppet 04:34 under research, intet gemt) og 30/11 (stoppet efter 1 sek.). 25-28/11 sendt. Stabilitetsperioden brudt på dag 5; LinkedIn venter stadig.
- To-do ryddet op: alt afsluttet og al historik flyttet til arkivet, det aktive er Nu / Venter på dato / Afventer Jespers valg / Jesper selv / Backlog. Overblik: https://claude.ai/artifact/AyURuWds7Y452EfXHAz9QH
- Næste: Jespers valg om ugekvoten (Max, ekstra forbrug eller billigere udkast) og ny dag 1; derefter mål mail-besøg ca. 2/12.

## 25/11 (fra marketing-mappen)
- Udgaven sendt 07:09, opstart uden afvisning. Rettet i INSTRUCTIONS: Pillow altid via venv, ærlig grund når sikkerhedsfilteret stopper en historie (proteindesign blev stoppet 25/11).
- Jesper 25/11: biologi-emner ud (ja), 14 dage uden hul er LinkedIn-kriteriet (dag 1 = 25/11), måling via wrangler (ja). Målingen: få rigtige læsere, meget af "social"/Threads ligner bots; søgning på danske Explained-sider er lyspunktet (tal i to-do punkt 5).
- 26/11: dashboardet deployet af Jesper; udkast 26/11 tjekket: venv-billede og biologi-regel virker, udgaven sendt (dag 2 af 14).
- Næste: antal tilmeldte fra dashboardet, vælg næste skridt (forslag: flere danske Explained-sider, og 0-sekunders-besøg ud af dashboardet).

## 24/11 (fra marketing-mappen)
- Sikkerhedsnettet virkede i første rigtige kørsel (U5d, afsendelse, ingen falsk alarm). `reset --hard` erstattet i INSTRUCTIONS.md. LinkedIn ikke gjort; Search Console-tal i to-do.
- Jesper 24/11: LinkedIn venter til stabil drift. Foreslået 14 dage uden hul, afventer ja.
- 503 på ukendte adresser (18/11 og én gang 24/11) kunne ikke genskabes: 9 af 9 gav 404.
- Næste: TJEK 25/11 (start uden afvisning), hold øje med ugekvoten før 29-30/11, dashboard + noindex-rækken fra Jesper.

## 23/11 (fra marketing-mappen)
- Ingen udgave 23/11: ugegrænsen. Bygget: udkast gemmes før kontrollen (U5d), alarm 07:30 (deployet), manuel SEN AFSENDELSE og dobbeltspærre i /broadcast. Alt deployet kl. 22:08; kørt rigtigt første gang 24/11 (sen afsendelse er stadig ikke prøvet). Dagens udgave (23/11) er ikke lavet.
- Faldgrube: udkast-routinens status kan stå som SUCCEEDED, selv om ugegrænsen afbrød den. Læs loggen (get_run_log) eller se efter PR'en.
- Jesper ville kun aktivere det tæt på grænsen; afvist, fordi routinen ikke kan læse kvoten. Han overvejer Max; anbefalet at vente en uge med 85 %-reglen fra HQ.
- Resten nedenfor er fra 18/11.

## Lavet og hvorfor
- **Kort mail live** (304cf79/22f21fa testside, 0eb56ef go-live): hovedhistorien + overskrifter som links, kan læses uden at scrolle. Fordi mailen var så komplet, at ingen klikkede (8 af 104 besøg fra mailen), og målet er trafik til siden.
- fetch-mail.sh accepterer nu en kortere tekstversion (800 tegn), ellers ville afsendelsen stoppe.
- **Læsbar baggrund live** (76c5a6d): natblåt bånd i toppen, papir under (lys), neutral mørkegrå (mørk, følger systemet). Evidens tjekket (se to-do LÆSBAR BAGGRUND). Plus knap til lys/mørk i toppen (8c8cdf8) og bred top (1160 px) med lys velkomstboks (70a817e).
- **Tilmelding midt i udgaven fjernet** (dd5caea): Jesper syntes, den afbrød læsningen. Velkomst i toppen + tilmelding nederst er tilbage.
- **Solur i toppen** (360e91f): halvbue = døgnet, solen 06-18, månen 18-06, én ad gangen; står op ved sidevisning. Skjult under 540 px. Detaljer i to-do.

## Valg Jesper traf
- 18/11: variant B, "informeret uden at skulle scrolle ned". A og C for lange.
- 18/11: baggrund A (papir) med mørk tilstand der følger systemet i grå; "blå er ikke god at læse på".
- 18/11: top A (bred top, lys velkomst); B (velkomst i båndet) "lidt for meget".
- 18/11: solur: halvbuen skal blive (ikke hel cirkel), sol og måne én ad gangen (ikke samtidig), månen lodret. Endte med "perfect".

## Faldgruber
- Nye mørke farver skal i den fælles mørke blok i style.css (begge kopier), ellers virker knappen ikke for dem.
- fetch-mail.sh har en minimumslængde pr. fil: ændres mailens længde, så tjek den.
- Browser-panelet sætter requestAnimationFrame på pause, når det er skjult: solurets --s/--m kan stå tomme et øjeblik i test. Ikke en fejl.
- Ukendte sider på 7amai.com svarer 503 (ikke 404) lige nu; set 18/11, ikke undersøgt.
- Lokal test: hent den byggede /mail/ med curl og server den på localhost (127.0.0.1 afvises af browser-panelet, localhost virker).

## Hvor vi starter næste gang
1. 19/11 efter 07:00: kom mailen ud i det nye format? (Systemfanen deployet 18/11.)
2. Mål ca. 25/11 / 2/12: besøg fra "Mailen".
3. Jesper tjekker soluret om morgenen (solopgang kl. 6) og toppen på telefonen. Telefon-gimmick (fx logoets halvsol) kun hvis han beder om det.
4. Ellers som før: LinkedIn-lanceringen (Jesper), "Shipped or not?", måling ca. 25/11.
