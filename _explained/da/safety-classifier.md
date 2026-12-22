---
term: "Sikkerhedsklassifikator"
title: "Hvad er en sikkerhedsklassifikator?"
summary: "Den lille ekstra model, der læser din forespørgsel, før AI'en svarer, og hvorfor den nogle gange stopper det forkerte."
date: 2026-12-22
minutes: 2
other_lang_url: /explained/safety-classifier/
read_more:
  - { label: "Anthropic: Constitutional Classifiers", url: "https://www.anthropic.com/research/constitutional-classifiers" }
  - { label: "Google Machine Learning Crash Course: Thresholds and the confusion matrix", url: "https://developers.google.com/machine-learning/crash-course/classification/thresholding" }
short: |
  En sikkerhedsklassifikator er en separat, mindre model, der tjekker, hvad der går ind i en AI-model, og hvad der kommer ud. Den sorterer hver forespørgsel i en gruppe, fx "i orden" eller "muligvis skadelig".

  Havner en forespørgsel i den forkerte gruppe, kan systemet stoppe den eller sende den til en svagere model. Klassifikatorer tager fejl begge veje: De lukker noget skidt igennem og stopper noget harmløst.
---
En sikkerhedsklassifikator er en separat, mindre model, der sidder ved siden af en stor AI-model. Den læser det, du sender ind, og nogle gange det, AI'en skriver tilbage, og sorterer det i en gruppe, fx "i orden" eller "muligvis skadelig".

> **Tænk på det sådan her:** Et spamfilter i din mail. Det skriver ingen mails selv. Det afgør bare, hvilke beskeder der havner i indbakken, og hvilke der ryger i spam.

Klassifikation betyder ganske enkelt at forudsige, hvilken gruppe noget hører til. Klassifikatoren giver hver forespørgsel en score, og en grænse afgør, hvad der sker. Over grænsen tæller forespørgslen som risikabel.

Den grænse er et kompromis. Googles kursus i maskinlæring bruger spamfilteret til at forklare det. Sætter du grænsen højt, havner god mail sjældent i spam, men mere ægte spam slipper igennem. Sætter du den lavt, fanger du mere spam, men du mister også noget god mail. En sikkerhedsklassifikator har samme problem: Jo strengere, jo flere harmløse spørgsmål bliver stoppet.

Anthropic beskriver, hvordan firmaet træner den slags klassifikatorer. Det skriver en liste med regler om, hvad der er tilladt, og hvad der ikke er. Eksemplet er, at en opskrift på sennep er i orden, mens en opskrift på sennepsgas ikke er. En model laver så mange eksempler på spørgsmål og svar for hver gruppe, og klassifikatoren lærer af dem.

Hvad der sker efter et udslag, afhænger af firmaet. Forespørgslen kan blive stoppet, eller den kan blive sendt til en ældre og mindre dygtig model, med en besked til brugeren.

**Hvad betyder det for dig:** Når en AI siger nej eller giver et svagere svar, er det ikke altid hovedmodellen, der bestemmer. Ofte har en klassifikator truffet valget, og den kan tage fejl. Bliver et harmløst spørgsmål stoppet, så prøv at formulere det mere ligetil, og tjek, hvilken model der svarede.
