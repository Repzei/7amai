---
term: "Hallucination"
title: "Hvad er en AI-hallucination?"
summary: "Hvorfor AI-modeller nogle gange siger noget forkert med fuld overbevisning, og hvorfor tests kan gøre det værre."
date: 2026-12-12
minutes: 2
other_lang_url: /explained/hallucination/
read_more:
  - { label: "OpenAI: Why language models hallucinate (engelsk)", url: "https://openai.com/index/why-language-models-hallucinate/" }
short: |
  En hallucination er, når en AI-model siger noget forkert, som om det var sandt. Den lyver ikke med vilje. Den giver det svar, der lyder mest sandsynligt, også når den ikke ved det.

  En del af grunden er måden, modeller bliver testet på. Mange tests tæller kun rigtige svar, så et gæt scorer bedre end "det ved jeg ikke".
---
En hallucination er, når en AI-model giver et svar, der lyder rigtigt, men er forkert, og siger det med fuld overbevisning. Det kan være en opdigtet dato, et citat, ingen har sagt, eller en kilde, der ikke findes.

En sprogmodel skriver ved at vælge de ord, der sandsynligvis kommer bagefter. Den har ingen indbygget fornemmelse af "det her ved jeg ikke". Så når den mangler fakta, kan den stadig skrive noget, der lyder som et svar.

> **Tænk på det sådan her:** en elev til en multiple choice-prøve, der ikke kender svaret. Et blankt svar giver nul point, mens et gæt måske er rigtigt. Så eleven gætter, og over mange spørgsmål ser gætteriet bedre ud på resultattavlen.

OpenAI mener, at det er en stor del af problemet. Mange tests tæller kun rigtige svar. En model, der gætter, kan så slå en model, der ærligt siger, at den er usikker. Nogle nyere tests giver derfor strafpoint for sikre, forkerte svar og regner "det ved jeg ikke" for bedre end et forkert gæt.

Derfor måler testere udefra nu, hvor ofte en model finder på noget i stedet for at sige, at den ikke ved det. To modeller kan være lige kloge på papiret og alligevel være meget forskellige på det punkt.

**Hvad betyder det for dig:** Et AI-svar, der lyder sikkert, er ikke bevis for, at det er rigtigt. Tjek fakta, der betyder noget, som tal, navne, citater og kilder, mod en kilde, du stoler på.
