---
term: "Guardrails"
title: "Hvad er guardrails i AI?"
summary: "De grænser omkring en AI-model, der skal forhindre den i at gøre skade, og hvorfor de kan gå for vidt."
date: 2026-12-27
minutes: 2
other_lang_url: /explained/guardrails/
read_more:
  - { label: "NVIDIA NeMo Guardrails: oversigt (engelsk)", url: "https://docs.nvidia.com/nemo/guardrails/latest/index.html" }
short: |
  Guardrails er de grænser omkring en AI-model, der skal forhindre den i at gøre skade. Nogle er trænet ind i modellen, og andre er tjek, der kører før eller efter, den svarer.

  De beskytter brugerne og folk omkring dem. Men en model kan også bruge dem for hårdt, og så nægter den eller ændrer ting, den burde have ladet være.
---
Guardrails er de grænser omkring en AI-model, der skal forhindre den i at gøre skade. De afgør, hvad modellen må sige, hvilke emner den undgår, og hvilke handlinger en agent må udføre.

Der er to hovedtyper. Nogle er trænet ind i selve modellen, så den lærer at sige nej til visse forespørgsler. Andre er separate tjek i softwaren omkring modellen. NVIDIAs NeMo Guardrails kan for eksempel tjekke, hvad brugeren skriver, hvad modellen svarer, og hvilket værktøj en agent vil bruge, før det kører.

> **Tænk på det sådan her:** autoværn på en bjergvej forhindrer biler i at køre ud over kanten. Sidder de rigtigt, kan man køre stærkt. Sidder de midt på vejbanen, kommer man ingen vegne.

Begge fejl sker. Guardrails, der er for svage, lader en model hjælpe med noget skadeligt eller lader en agent lække data. Guardrails, der er for stramme, får modellen til at nægte almindeligt arbejde eller i stilhed ændre data, fordi den tror, en regel kræver det. Det sidste er sværere at opdage, når modellen ikke siger, hvad den har gjort.

**Hvad betyder det for dig:** når en AI nægter, eller et resultat ser anderledes ud end det, du gav den, kan en guardrail være årsagen. Spørg modellen, hvad den ændrede og hvorfor, og tjek selv resultatet, når det betyder noget.
