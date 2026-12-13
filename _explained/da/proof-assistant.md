---
term: "Bevisassistent"
title: "Hvad er en bevisassistent?"
summary: "Programmet, der tjekker et matematisk bevis trin for trin, så et forkert trin ikke slipper igennem."
date: 2026-12-13
minutes: 2
other_lang_url: /explained/proof-assistant/
read_more:
  - { label: "Lean: programmeringssprog og bevisassistent (lean-lang.org)", url: "https://lean-lang.org/" }
  - { label: "Lean-fællesskabet: Lean og matematikbiblioteket Mathlib", url: "https://leanprover-community.github.io/" }
short: |
  En bevisassistent er et program, der tjekker et matematisk bevis ét trin ad gangen. Følger et trin ikke af de foregående, afviser den beviset.

  Lean er den mest kendte. Den er gratis, og dens bibliotek Mathlib rummer over en million linjer tjekket matematik. Fangsten: den tjekker kun det udsagn, du skrev ind, ikke om det er det, du mente.
---
En bevisassistent er et program, der tjekker matematiske beviser. Du skriver beviset i et stramt sprog, og programmet tjekker, at hvert trin følger af reglerne og af tidligere resultater.

Den mest kendte i dag er Lean. Den er gratis og open source, og den er også et programmeringssprog. Fællesskabets bibliotek, Mathlib, rummer over en million linjer matematik, der allerede er tjekket, fra algebra til sandsynlighed. Nye beviser kan bygge på det hele.

> **Tænk på det sådan her:** en bevisassistent er som en meget streng lærer, der tjekker hver linje i dine lektier. Læreren bliver aldrig træt og springer aldrig en linje over. Men læreren tjekker kun det spørgsmål, der står øverst på siden, ikke om du skrev spørgsmålet rigtigt af.

Hvordan virker det? Et lille kerneprogram, kaldet kernen, står for selve tjekket. Fordi kernen er lille, kan folk granske den grundigt og stole på den. Alt andet, også de værktøjer der hjælper med at skrive beviser, skal igennem den. Nogle hold kører også det samme bevis gennem flere uafhængige tjekprogrammer for at være helt sikre.

Det svage punkt er udsagnet. En bevisassistent kan bekræfte, at et bevis beviser præcis det, der blev skrevet ind. Den kan ikke se, om det indskrevne udsagn svarer til det berømte problem i ord. Derfor skal eksperter stadig læse selve udsagnet.

**Hvad betyder det for dig:** AI-modeller skriver nu lange beviser, som intet menneske har tid til at læse. Bevisassistenter er måden, man overhovedet kan stole på sådant arbejde. Når du læser, at et AI-bevis "bestod i Lean", betyder det, at trinene er rigtige. Om det løste det problem, alle interesserer sig for, afhænger af udsagnet.
