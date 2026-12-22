---
name: project-7amai-todo
description: "AKTIV to-do for 7am AI (adskilt fra Gainfully) - START HER: Nu / Venter på dato / Afventer Jespers valg / Jesper selv / Backlog. Historik i arkivet"
metadata:
  node_type: memory
  type: project
  originSessionId: 357a3ff8-508a-4843-b7a6-d890875d466e
  modified: 2026-12-22T22:45:06.697Z
---

# 7am AI: to-do (START HER, status opdateret 2026-12-22)

**Næste skridt (23/12):** (1) tjek at udkastet kom ca. 03:45 og mailen ca. 06:07 (RemoteTrigger list_runs, sent.log). (2) Læs udkastet 23/12 mod de nye rytmeregler (Nu, "Skabelonen kom tilbage"). (3) Derefter ugeudgaven.

Beslutninger og strategi: [[project-7amai]] (fuld strategi i `MitProjekt/7amai/STRATEGI.md`). Drift og ID'er: [[project-7amai-infra]]. Faldgruber: [[feedback-7amai-lessons]]. Handoff: [[7amai-last-session]].
Historik, mockup-links og byggedetaljer til og med 26/11: [[project-7amai-todo-arkiv]] (læs kun ved behov).
Gainfully har sin egen to-do ([[gainfully-todo-liste-status]]); bland dem ikke. Marketing (Bluesky/Threads) er sit eget projekt.

## Nu
- [x] **Seriøst, professionelt udtryk: "Kildesporet" LIVE 23/12 kl. 00:25 (e7d3558; begge workers deployet).** Hvid/sort, blå kun til kilder og handlinger, Atkinson Hyperlegible Next, logo kun navnet (solen droppet). Regler i `DESIGN.md`. Afvist af Jesper: "hygge/vibe".
- [ ] **Efter Kildesporet:** (1) 23/12 morgen: kom mailen kl. 6, ser den rigtig ud i Gmail, og følger udkastet de nye skriveregler (nyhed i første sætning, ingen sammenligninger, højst 2 "Men")? (2) skift profilbillede på Bluesky og Threads til `assets/profile.png`. (3) spørg Jesper, om skriften er let nok at læse (ellers Lexend via `--font`). Derefter ugeudgaven.
- [x] **Opstramning af designet. LIVE 22/12, både side og mail (Jesper: "Byg det hele", "Ja, brug den").** Regler i `DESIGN.md`. Første rigtige udsendelse med ny mail: 23/12 kl. 6, tjek at den kom og ser rigtig ud. `assets/mail-icons/` må ikke slettes (gamle mails henter derfra). Ændringer prøves på en gren `design/...` (preview.yml bygger uden at røre 7amai.com).
- [x] **Afsendelse kl. 6 (Jesper 22/12, "enig"). LIVE 22/12.** Grund: dem, der møder kl. 7, skal have mailen før de tager afsted. Målt 13-22/12: udkast-routinen (cron `30 3` UTC) er færdig ca. 04:42 dansk tid, afsendelsen flyttes (cron `0 5,6` UTC -> `0 4,5`, timetjek 07 -> 06); udkastet flyttet senere til `30 2` UTC. Rører også guard.mjs ("Reviewed by Jesper" før kl. 6), alarmen 07:30 -> 06:30 i workeren, A0 sen afsendelse, i18n-tekster, how-we-work/metode, fanen "Sådan virker det", CLAUDE.md. Status 22/12: live (commits 2716040 + 77c363e, workers deployet). Ny one-liner valgt af Jesper: "7 minutes, before 7am" / "7 minutter, før kl. 7". Signatur "7am · 7 days · 7 minutes" og tidsstempel 07:00 beholdes. Rækkefølge: kl. 6 først, troværdighedsarbejdet bagefter. 375 px tjekket 22/12 (ingen vandret scroll; "before 7am" holdes nu samlet).
- [ ] **Ugeudgave søndag (Jesper 22/12; genåbner STRATEGI 7.1 "laves ikke").** De vigtigste historier fra ugens 7 udgaver, ingen ny research (Sonnet, billig på ugekvoten). Læseren vælger dagligt/ugentligt ved tilmelding (felt i workerens D1 + segment). Navn-forslag "The week in 7" / "Ugen på 7". Besluttet 22/12 (Jesper: enig, søndag, ja); STRATEGI 7.1 genåbnet (punkt 5 i features). Åbent: navn ("The week in 7" / "Ugen på 7"), design, om daglige læsere også får den, felt dagligt/ugentligt i workerens D1 + segment.
- [ ] **Troværdighed før LinkedIn (Jesper 16/12, valgte "troværdigheden først").** Audit 16/12 af /da/ og udgaven 16/12, tre fund: (1) intet menneske bag, (2) dansk der lyder oversat ("OpenAI's" skal være "OpenAIs", blandede ' og ’, "OpenAI's AI", engelske mærker "Build" på dansk side), (3) samme skabelon i hver historie (Fangsten/Derfor/analogi/mærke) + 7-tallet fire gange i toppen. **(1) LIVE 16/12 (b3d6594):** AI-mærkningen nævner "Jespers 10 regler" + link "Se reglerne"; forsiden "Lavet af Jesper. AI skriver efter hans 10 regler."; "Hvem står bag" + "De 10 regler" (læserversion) på /da/metode/ og /how-we-work/. Jesper: kun fornavn, hans rolle = har skrevet reglerne (ikke kilder, ikke læser udgaverne). **(2) LIVE 16/12 (aba5fdc):** STYLE.md "Dansk udgave" (overskrift fra bunden med før/efter, ingen "OpenAI's AI", genitivregel, "Det er som"/"It is like" højst 1 pr. udgave og sprog); readability.py tjekker genitiv, engelske labels og analogi-skabelon, og genkender nu danske filer ved relative stier (var en fejl: `danish` var altid falsk i routinen); _config kramdown smart_quotes lige apostrof; 3 genitiver + 3 overskrifter rettet. OBS: "OpenAI's" er KORREKT dansk (apostrof efter initialord), min audit tog fejl. Første prøve: udkast 17/12 (læs PR'ens rapport). Spor-labels skjult på siden med CSS (884f879, Jesper ja 16/12); routinen skriver dem stadig i markdown (til fravalg i fase 1). (3) idérunde 16/12 færdig (A form følger historien, B mindre er mere, C rytme + kritiker; noter i scratchpad, kan forsvinde) og skitser side om side: https://claude.ai/artifact/KdnEHQk26oHtbqVE8Pwbw2 (Nu, 1 Rytme anbefalet, 2 Form, 3 Prosa, forsidens top). Kritikerens fund: nøgletal (`.number`) er hero-tal med label = slop; "Vores bud"/"Redaktørens rækkefølge" foregiver et menneske = afvist. Forsidens one-liner er låst, så kun kicker og "kl. 7" ved tilmelding fjernes. **Jesper valgte 1 Rytme; LIVE 16/12 (d995ca0)**, tjekket live 375 px (ingen bokse, ingen vandret scroll, mærke i hovedlinjen, Kort nyt mindre, forsiden uden kicker/"kl. 7"). Routinen: STYLE "Rytme", INSTRUCTIONS, EDITORIAL 5, readability.py (Kort nyt højst 60 ord, ikke alle samme signal, ingen "Fangsten:"-label). NÆSTE: tjek udkastet 17/12 (fik routinen de nye RET-regler grønne, og ser det rigtigt ud?). Lys tilstand ikke set. "Gør dette:" står stadig i orange (sun-ink), lille rest. Oprindeligt (3): ens skelet Fangsten/Derfor/analogi/mærke i hver historie, 7-tallet fire gange i forsidens top, grafikbokse (trin/fliser) står stadig som bokse trods designrunde 3.
- [ ] **Skabelonen kom tilbage som "Men ..." (fundet og rettet 22/12, 298a4a1).** Talt i alle udgaver 1-22/12: historier med et afsnit, der starter med Men/But, var 0-1 pr. udgave til og med 16/12, derefter 3, 4, 3, 4, 5, 5 (17-22/12). Årsag: vores egen regel 16/12 foreslog "Men ..." i stedet for "Fangsten:", og INSTRUCTIONS' skabelon havde "But ..." som fast afsnit 3. 22/12 sluttede 5 af 6 Derfor med et billede; taxaen 19/12 var kopieret fra STYLE.md. Nu: højst 2 "Men"-afsnit (readability.py stopper), højst 2 sammenligninger pr. udgave (tælles af redaktørkontrollen i PR'en), eksemplerne i STYLE omskrevet. NÆSTE: læs udkastet 23/12 (linjen "Rytme:" i PR'en). Fast oplysningslinje ved Anthropic-historier: Jesper ja 22/12, sættes på af `_layouts/issue.html` (`claude_note`), kun på siden, ikke i mailen.
- [x] **Stabilitetsperioden er bestået: 1/12-22/12 alle 22 dage i sent.log (tjekket 22/12).** Tjekket 10/12 (sent.log, "Sendt"-commits, git log): 1/12-10/12 alle sendt, PR 46-55, ingen huller. Ugekvoten ramte IKKE 6-7/12 (prognosen fra 30/11 holdt ikke; planen er stadig Pro, ingen ekstra forbrug).
  - Risiko i weekenden 13-14/12: kl. ca. 22 den 10/12 var ugekvoten 56 % brugt efter ca. 3,6 dage (nulstilles man 14/12 kl. 08 dansk tid, efter routines). Samme tempo (ca. 15 %/dag) giver 100 % ca. sø 13/12, så 13/12 og især 14/12 kan falde ud. Under ca. 11 %/dag resten af ugen er nok til at holde.
  - Huller i alt siden 12/10: 14-16/11, 23/11, 29-30/11 = 6 dage.
  - 29-30/11 (ugegrænsen) og detaljer om stop-mønstret: se arkivet/handoff 30/11.

- [x] **15/12: kaffe-linjen valgt og lagt i i18n intro + welcome_text (begge sprog); se handoff 15/12. Næste: LinkedIn-tekst.** Baggrund: **"Historien der sælger 7am AI" (Jesper 10/12):** forside/velkomst siger kun fakta ("7 minutter, primærkilder"); Jesper vil have en historie, hvor læseren genkender sit besvær og ser lettelsen (ikke fakta). Læseren afgøres i idérunden. Idérunde startet 10/12 (Sonnet, 3 vinkler: A læseren først, B morgenritualet, C smerten skarpt). A, B og C færdige 10/12; noter i side-session-notes-mappen for session local_be208289 (`C:\Users\havnd\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_be208289-33c8-4d9b-945b-0a9260304569\7amai-historie-iderunde-AB.md` og `-C.md`). Alle tre fandt "den der bliver spurgt om AI kl. 9" som læser; stærke unikke: "Et brev med en bund" (B), "Vi lover ikke, at du bliver ekspert" (C), "Alle lover noget. Vi tæller, hvad der kom" (A, til LinkedIn). Næste: kritiker mod slop-listen, skitser side om side til Jesper, derefter mockup af forsidens top + velkomst + evt. LinkedIn-tekst (begge sprog).

## Venter på dato
- [ ] **ca. 2/12 (forfalden, ikke gjort pr. 10/12):** besøg fra "Mailen" på dashboardet. 25/11: 0 besøg 18-25/11 (før 12 besøg 16/10-17/11; ?ref=mail-links tjekket rigtige). Samtidig tilmeldte (26/11: 3, EN 3, DA 0, 1 afmeldt; uændret siden 11/11).
- [ ] **ca. 10/12:** Search Console: visninger/klik på de 5 nye danske Explained-sider (3ec253f, 26/11: datacenter, LLM, finjustering, AI-forordningen, AGI). Virker det: flere i samme stil (inferens, hallucination, RAG). AI-forordningssiden tjekkes igen, hvis Kommissionen flytter datoer.
- [ ] **LinkedIn-lanceringen. UDSAT AF JESPER 14/12** (lokal session, kom ikke med i skysessionen 15/12): "7am AI er ikke på det punkt, hvor det skal rigtigt ud"; meget af hjemmesiden virker for AI-agtig og stråler ikke troværdighed. Ingen lanceringer, før troværdigheden er løftet. 15/12: designrunde 3 "redaktionel", ny one-liner og kaffe-linjen er svaret på det; Jesper bad 15/12 om LinkedIn-teksten (begge sprog); skrevet 15/12 (lokal session; teksten står i handoff 15/12 aften): vinkel "Alle lover noget. Vi tæller, hvad der kom", tal fra promises.yml pr. 15/12 (7 løfter: 4 leveret, 1 delvist, 2 har tid; eksempler Kimi K3.1 Pro og Inkling 2 Small, Microsoft/Claude bevidst udeladt pga. Anthropic-balancen), åben om at den skrives med AI. Afventer Jespers rettelser. Om lanceringen nu må ske, afgør Jesper. One-lineren er skiftet 22/12 (nu "før kl. 7"); LinkedIn-teksten skal bruge den nye. Kriteriet 14 dage uden hul er opfyldt (1-15/12). Oprindeligt: **Efter 14 dage uden hul:** LinkedIn-lanceringen (Jesper poster én gang + 20-30 beskeder; tekster skrevet i marketing 11/11). BESLUTTET 24/11: venter til driften kører 100 %. Kriterium godkendt 25/11: 14 dage i træk uden hul. Ny dag 1 afhænger af valget om ugekvoten.
- [ ] **Første gang en udgave har `## Corrections`/`## Rettelser`:** tjek listen på /how-we-work/ (aldrig prøvet med en rigtig rettelse).
- [ ] **Første `late` i `_data/promises.yml`:** farven er kun testet kunstigt.

## Afventer Jespers valg
- [ ] **Ugekvoten (afgør stabiliteten, 30/11; 10/12: holdt uge 49, risiko 13-14/12):** Pro-planens ugekvote rækker ikke altid til 7 udgaver + lokale sessioner. Muligheder: Max-plan (Jesper overvejer), ekstra forbrug slået til, eller billigere udkast (fx færre/billigere specialister). 85 %-reglen i HQ er uændret (Jesper 24/11). Forbrugstal for lokale sessioner står i HQ-to-do'en.
- BESLUTTET 10/12 (Jesper): dag 1 for stabilitetsperioden = 1/12; dag 14 = 14/12, LinkedIn tidligst 15/12, hvis 11-14/12 sendes. Ugekvoten: intet køb nu (Jesper "ved ikke om nødvendigt"); forslag: tjek kvoten lør 13/12, over ca. 85 % = ekstra forbrug med lille loft.
- Sen afsendelse 30/11 blev ikke kørt (udløb samme dag). Sen afsendelse er stadig aldrig prøvet i drift.
- [x] **Synlig Anthropic-oplysning:** regel 6 på /how-we-work/ + fast linje i udgaverne (22/12). Balancereglen virker: 12-28/11 kun én Anthropic-lead (21/11).
- [ ] **Læsertest 23/10, forslag 2-5** (ikke bygget; detaljer i arkivet): 2 fagord-regel (engelsk fagterm + kort forklaring første gang), 3 præcision i redaktørkontrollen, 4 "Hvem skal vide det?"-linje, 5 analogier højst én sætning.

## Jesper selv
- [ ] **One-lineren i profilerne** (Bluesky, Threads, LinkedIn). Workeren med den nye bekræftelsesmail er deployet 15/12 (version 31d072b8). Ny one-liner 22/12 ("before 7am" / "før kl. 7"); profilerne har den gamle (kl. 7).
- [ ] **Search Console, "Ekskluderet af noindex" (9 sider, rapport 24/11):** klik på rækken og se, hvilke sider det er. Sitemap'et er rent (alle URL'er svarer 200 uden noindex, tjekket 24/11), så de 9 er nok velkomstsider, tynde emnesider eller gamle forside-varianter.
- [ ] **Alarm-mailen:** kom den kl. 07:30 den 29/11 og 30/11? (Første rigtige prøve; ikke set af Claude.)
- [ ] **Varemærketjek "7am"** (EUIPO, USPTO, IP Australia): "7am" er et australsk dagligt nyhedspodcast (Schwartz Media 2019, Solstice Media 2025). Ikke juridisk rådgivning.
- [ ] **5-sekunders-test:** vis forsiden til 5 personer, spørg "hvad er det her?".
- [ ] **Se sitet på telefonen** (fra 12/11 og 18/11): designrunde 2, solur, bred top. Sig til, hvis noget skal finjusteres.
- [ ] **Resend:** er open/click tracking slået fra for 7amai.com? (Fra 12/10; privatlivspolitikken lover det, aldrig bekræftet.)

## Backlog
- [ ] Feedback uden tracking: 👍/👎 nederst i mail og udgave, anonym optælling pr. udgave i workeren (nævnes i privatlivspolitikken). Højeste langsigtede værdi (23/10).
- [ ] Henvisningsprogram (STRATEGI fase 1, fx "henvis 3, få et eksklusivt Explained-tema"); vent til flere læsere (23/10).
- [ ] "7am, wherever you are": udsendelse kl. 6 i læserens tidszone (fase 1; kl. 6 dansk tid fra 22/12).
- [ ] Ærlig læsetid: sammenlign dashboardets median-læsetid (scroll >= 90 %) med 200 ord/min og justér readability.py + issue.html med Jesper (fra 16/10; kræver flere læsere).
- [ ] Emne-label i item-meta på udgaven som link til emnesiden (idé 29/10).
- [ ] `_includes/mail-style.html` (Rettelser i mailen) har stadig versaler (12/11).
- [ ] Selvhostede skrifttyper i stedet for Google Fonts (sender IP til Google; står i privatlivspolitikken) (12/10).
- [ ] Gamle merged issue-branches 10-15/10 på origin kan slettes (findes stadig 30/11).
- [ ] Telefon-gimmick til soluret (skjult under 540 px), kun hvis Jesper beder om det (18/11).
- [ ] beehiiv revurderes ved ca. 1.000 læsere.
- Kendt valg: mangler den danske udgave, sendes den engelske heller ikke (21/10).
- Hører til marketing (ikke her): `reset --hard` i marketing ROUTINE.md:14 (24/11), one-lineren i Bluesky/Threads-profilerne (19/10).

## Færdigt (kort; detaljer i arkivet)
- 8-12/10: prototype, domæne, strategi, identitet First Light (v9), første udgave 12/10.
- 12-14/10: tilmelding (worker, velkomst, privatlivspolitik), DNS til Cloudflare + privacy@, sitemap i Search Console, dashboard + beacon.
- 15-21/10: broadcast til tilmeldte, redaktørkontrol + guard-hook, Explained, historiestil, ærlig læsetid, one-liner, mailen bygges af Jekyll.
- 26-29/10: visuel mail, delingsbillede pr. udgave, Bluesky/Threads som kilder, "Tillid, man kan se" (videresend/del, /how-we-work/, rettelsesliste).
- 2-6/11: emnesider, "Seen in the news", danske søgeord, "Shipped or not?", rettelser@/brief@.
- 10-12/11: sitemap uden noindex, Anthropic-balance, vejen ud (valgt: LinkedIn), udgavesiden som mailen + designrunde 2.
- 18/11: kort mail uden scroll, læsbar baggrund, lys/mørk-knap, solur.
- 23-26/11: sikkerhedsnet for ugegrænsen (U5d, alarm 07:30, sen afsendelse, dobbeltspærre), `checkout -B`, Pillow via venv, laboratorie-biologi ud, dashboard tæller besøg >= 10 sek., 5 danske Explained-sider.
- Lukket ved oprydningen 30/11 (tjekket mod repo/git/memory): Anthropic-TJEK 12-14/11 (kun 21/11 er Anthropic-lead 12-28/11); Inkling 2 Small `delivered` 12/11 i promises.yml; delingsbillede 28/10 findes EN+DA; afsendelse 22/10 i sent.log; skridt 5 (næste skridt valgt 26/11); Bluesky-måling (2 besøg i alt pr. 25/11); forside-noindex 21/10 (afløst af noindex-punktet under Jesper selv); "Næste skridt" 1-5 fra 12/10 og dashboard-delpunkterne 14/10 (alt live); TJEK 16/10, 22/10, 27/10 (afløst af senere drift og kort mail 18/11); overvågning af afsendelsen (alarm 23/11); emnesider + Shipped (live 2-4/11); 503 på ukendte adresser (9 af 9 gav 404 24/11).
- 22/12: afsendelse kl. 6 (udkast en time tidligere, cron `30 2` UTC), one-liner "før kl. 7" live (EN/DA), guard SEND_TIME 06:00, alarm 06:30.
