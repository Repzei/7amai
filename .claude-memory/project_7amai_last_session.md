---
name: 7amai-last-session
description: "7am AI HANDOFF fra seneste session - hvad blev lavet, valg Jesper traf, faldgruber, hvor vi starter. Laes lige efter 7am AI's to-do"
metadata:
  node_type: memory
  type: project
  originSessionId: b8e3a230-7b07-4e90-9530-645548d14765
  modified: 2026-12-22T12:52:31.765Z
---

# 7am AI: handoff (seneste: 22. dec. 2026)

Detaljer i [[project-7amai-todo]]; gammel historik i [[project-7amai-todo-arkiv]]. Overskriv denne fil ved hver sessions afslutning.

## Lavet (22-23/12, aften): nyt design "Kildesporet" LIVE 23/12 kl. 00:25
- Hvid/sort, blå kun til kilder og handlinger, Atkinson Hyperlegible Next, kildespalte, dagens udgave er forsiden. Næste trin står i to-do'en.
- Fælde: Liquid-includes tager ikke `chunks[1]` som parameter (assign først). kramdown laver `--flag` til en tankestreg (slået fra i _config) og springer ankre over, der starter med et tal.
- Tjek lokalt: preview.yml-artefakt + Playwright fra hero-prototype med `channel: msedge`. Fjern beacon-kaldet i kopien, så statistikken ikke forurenes.

## Lavet (22/12, lokal session)
- Afsendelse flyttet fra kl. 7 til kl. 6 dansk tid (commits 2716040 + 77c363e, workers deployet). Routine `0 4,5` UTC, udkast `30 2` UTC, guard SEND_TIME 06:00 (testet vinter og sommer), alarm 06:30, dashboard "Sådan virker det" opdateret.
- Ny one-liner (Jesper valgte): EN "Daily AI news, every story sourced. 7 minutes, before 7am." DA "Dagens AI-nyheder med kilden ved hver historie. 7 minutter, før kl. 7." Live i i18n, _config, velkomstsider, how-we-work/metode, og.png, README. Tjekket på 7amai.com og /da/.
- Ugeudgave søndag besluttet (Jesper). STRATEGI 7.1 "laves ikke" genåbnet, punkt 5 i features. Ikke startet.

## Jespers valg
- Kl. 6 først, troværdighedsarbejdet bagefter.
- One-liner "before 7am" / "før kl. 7".
- Signaturen "7am · 7 days · 7 minutes" og tidsstemplet 07:00 på udgaver beholdes. Navnet bliver.
- Ugeudgave søndag: læseren vælger dagligt/ugentligt. Navn, design og om daglige læsere også får den er ikke besluttet.

## Faldgruber
- routines-cron er UTC, og afsendelsen rammer to gange; kun timen 06 dansk tid gør noget. Hvis udkastet flyttes igen, skal dashboard, CLAUDE.md og INSTRUCTIONS følge med.
- One-lineren er tjekket på 375 px 22/12 (EN og DA, mørk tilstand).

## Hvor næste session starter
1. 23/12: tjek at udkastet kom ca. 03:45 og mailen ca. 06:07 (RemoteTrigger list_runs, sent.log).
2. Derefter troværdighedsarbejdet (Nu) eller ugeudgaven; Jesper vælger.
