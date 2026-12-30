---
term: "Destillation"
title: "Hvad er destillation i AI?"
summary: "Hvordan en lille model lærer ved at kopiere en stor, og hvorfor firmaerne prøver at forhindre andre i at gøre det."
date: 2026-12-30
minutes: 2
other_lang_url: /explained/distillation/
read_more:
  - { label: "Hinton, Vinyals og Dean: Distilling the Knowledge in a Neural Network (2015, engelsk)", url: "https://arxiv.org/abs/1503.02531" }
short: |
  Destillation er en måde at træne en lille AI-model på ved at lade den kopiere svarene fra en større. Den store model er læreren, og den lille er eleven.

  Firmaerne bruger det til at lave hurtige, billige modeller. Andre kan bruge det til at kopiere en konkurrents model ved at stille den mange spørgsmål og træne på svarene.
---
Destillation er en måde at træne en AI-model på, hvor den lærer af en anden models svar i stedet for kun af rå data. Den store model kaldes læreren, og den mindre kaldes eleven.

Geoffrey Hinton, Oriol Vinyals og Jeff Dean gjorde idéen kendt i 2015 og byggede på tidligere arbejde. En stor model, eller en gruppe af modeller, er ofte for langsom og dyr at køre for hver bruger. Derfor flytter man den viden over i en enkelt mindre model, som er billigere at køre.

> **Tænk på det sådan her:** En erfaren kok laver en ret mange gange, mens en lærling ser på og smager. Lærlingen læser aldrig kokkens noter, men lærer at lave noget, der ligger meget tæt på. Det bliver sjældent helt lige så godt som originalen.

Det virker, fordi lærerens svar rummer mere end rigtigt eller forkert. En lærer viser, hvilke svar den finder sandsynlige, og hvilke den finder tæt på. Eleven lærer af de mønstre, så den har brug for færre data og mindre regnekraft. Når et firma træner sin egen elev, kan det se de sandsynligheder. Udefra ser man ofte kun teksten, men den lærer også eleven meget.

Firmaerne bruger destillation på deres egne modeller for at lave små, hurtige udgaver. Den samme metode kan bruges imod dem. Enhver med adgang kan stille en model et meget stort antal spørgsmål, gemme svarene og træne en efterligning. Derfor holder AI-firmaerne øje med usædvanlig brug af deres tjenester, og nogle, som Google, siger, at de gør noget mod destillation.

**Hvad betyder det for dig:** Destillation er en af grundene til, at små, billige modeller hele tiden bliver bedre. Den forklarer også, hvorfor firmaerne passer så godt på deres modeller: En efterligning kan bygges ud fra svarene alene.
