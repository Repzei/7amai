---
name: project-7amai-todo
description: "AKTIV to-do for 7am AI (adskilt fra Gainfully) - START HER: Nu / Venter på dato / Afventer Jespers valg / Jesper selv / Backlog. Historik i arkivet"
metadata:
  node_type: memory
  type: project
  originSessionId: 357a3ff8-508a-4843-b7a6-d890875d466e
  modified: 2026-11-30T16:21:17.777Z
---

# 7am AI: to-do (START HER, ryddet op 2026-11-30)

Beslutninger og strategi: [[project-7amai]] (fuld strategi i `MitProjekt/7amai/STRATEGI.md`). Drift og ID'er: [[project-7amai-infra]]. Faldgruber: [[feedback-7amai-lessons]]. Handoff: [[7amai-last-session]].
Historik, mockup-links og byggedetaljer til og med 26/11: [[project-7amai-todo-arkiv]] (læs kun ved behov).
Gainfully har sin egen to-do ([[gainfully-todo-liste-status]]); bland dem ikke. Marketing (Bluesky/Threads) er sit eget projekt.

## Nu
- [ ] **Stabilitetsperioden brudt 29/11 (dag 5 af 14).** Tjekket 30/11 (routine-log + sent.log + PR'er): 25/11-28/11 sendt (PR 42-45, "Sendt"-commits). **29/11 og 30/11: ingen udgave.**
  - 29/11: udkastet stoppede kl. 04:34 dansk tid under research (specialisterne var færdige, intet skrevet) med "You've hit your weekly limit · resets Nov 30, 7am (UTC)". Intet gemt: ingen `issue/2026-11-29`-branch, fordi U5d først gemmer efter skrivningen. Afsendelsen 06:07 og 07:07 stoppede også.
  - 30/11: udkast 04:32 og afsendelse 06:08/07:08 stoppede efter 1 sek. (samme grænse; ugekvoten nulstilles mandag kl. 08 dansk tid, altså efter begge routines).
  - Prognosen fra 24-25/11 (100 % ca. lør 28/11 kl. 22-23) holdt. Huller i alt: 14-16/11, 23/11, 29-30/11 = 6 dage siden 12/10.
  - Med samme forbrug sker det igen ca. 6-7/12 og hver weekend, så 14-dages-kriteriet kan ikke nås uden en ændring (se Afventer Jespers valg).

## Venter på dato
- [ ] **ca. 2/12:** besøg fra "Mailen" på dashboardet. 25/11: 0 besøg 18-25/11 (før 12 besøg 16/10-17/11; ?ref=mail-links tjekket rigtige). Samtidig tilmeldte (26/11: 3, EN 3, DA 0, 1 afmeldt; uændret siden 11/11).
- [ ] **ca. 10/12:** Search Console: visninger/klik på de 5 nye danske Explained-sider (3ec253f, 26/11: datacenter, LLM, finjustering, AI-forordningen, AGI). Virker det: flere i samme stil (inferens, hallucination, RAG). AI-forordningssiden tjekkes igen, hvis Kommissionen flytter datoer.
- [ ] **Efter 14 dage uden hul:** LinkedIn-lanceringen (Jesper poster én gang + 20-30 beskeder; tekster skrevet i marketing 11/11). BESLUTTET 24/11: venter til driften kører 100 %. Kriterium godkendt 25/11: 14 dage i træk uden hul. Ny dag 1 afhænger af valget om ugekvoten.
- [ ] **Første gang en udgave har `## Corrections`/`## Rettelser`:** tjek listen på /how-we-work/ (aldrig prøvet med en rigtig rettelse).
- [ ] **Første `late` i `_data/promises.yml`:** farven er kun testet kunstigt.

## Afventer Jespers valg
- [ ] **Ugekvoten (afgør stabiliteten, 30/11):** Pro-planens ugekvote rækker ikke til 7 udgaver + lokale sessioner. Muligheder: Max-plan (Jesper overvejer), ekstra forbrug slået til, eller billigere udkast (fx færre/billigere specialister). 85 %-reglen i HQ er uændret (Jesper 24/11). Forbrugstal for lokale sessioner står i HQ-to-do'en.
- [ ] **Ny dag 1 for stabilitetsperioden** efter ændringen (fx dag 1 = 1/12 giver dag 14 = 14/12, men kun hvis kvoten er løst før 6/12).
- [ ] **Sen afsendelse 30/11?** Mulig i dag efter kl. 08 (A0: kun samme dag): kør "7am AI · udkast", derefter "SEN AFSENDELSE (manuel)". Ikke startet; aldrig prøvet i drift.
- [ ] **Synlig Anthropic-oplysning** på /how-we-work/ (fra 11/11), fx "7am AI skrives med Claude, lavet af Anthropic; derfor højst ...". Balancereglen virker: 12-28/11 kun én Anthropic-lead (21/11).
- [ ] **Læsertest 23/10, forslag 2-5** (ikke bygget; detaljer i arkivet): 2 fagord-regel (engelsk fagterm + kort forklaring første gang), 3 præcision i redaktørkontrollen, 4 "Hvem skal vide det?"-linje, 5 analogier højst én sætning.

## Jesper selv
- [ ] **Search Console, "Ekskluderet af noindex" (9 sider, rapport 24/11):** klik på rækken og se, hvilke sider det er. Sitemap'et er rent (alle URL'er svarer 200 uden noindex, tjekket 24/11), så de 9 er nok velkomstsider, tynde emnesider eller gamle forside-varianter.
- [ ] **Alarm-mailen:** kom den kl. 07:30 den 29/11 og 30/11? (Første rigtige prøve; ikke set af Claude.)
- [ ] **Varemærketjek "7am"** (EUIPO, USPTO, IP Australia): "7am" er et australsk dagligt nyhedspodcast (Schwartz Media 2019, Solstice Media 2025). Ikke juridisk rådgivning.
- [ ] **5-sekunders-test:** vis forsiden til 5 personer, spørg "hvad er det her?".
- [ ] **Se sitet på telefonen** (fra 12/11 og 18/11): designrunde 2, solur, bred top. Sig til, hvis noget skal finjusteres.
- [ ] **Resend:** er open/click tracking slået fra for 7amai.com? (Fra 12/10; privatlivspolitikken lover det, aldrig bekræftet.)

## Backlog
- [ ] Feedback uden tracking: 👍/👎 nederst i mail og udgave, anonym optælling pr. udgave i workeren (nævnes i privatlivspolitikken). Højeste langsigtede værdi (23/10).
- [ ] Henvisningsprogram (STRATEGI fase 1, fx "henvis 3, få et eksklusivt Explained-tema"); vent til flere læsere (23/10).
- [ ] "7am, wherever you are": udsendelse kl. 7 i læserens tidszone (fase 1).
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
