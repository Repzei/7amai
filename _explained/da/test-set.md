---
term: "Testsæt"
title: "Hvad er et testsæt?"
summary: "Hvorfor AI-test holder nogle opgaver hemmelige, og hvorfor selv hemmelige test bliver slidt."
date: 2026-12-08
minutes: 2
other_lang_url: /explained/test-set/
read_more:
  - { label: "Google Machine Learning Crash Course: Dividing the original dataset (engelsk)", url: "https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets" }
short: |
  Et testsæt er en bunke eksempler, der holdes adskilt fra alt det, en model lærer af. Det bruges til sidst til at tjekke, hvor godt modellen klarer noget, den aldrig har set.

  Slipper testen ind i træningen, eller bruges den igen og igen, begynder resultatet at måle hukommelse i stedet for evner.
---
Et testsæt er en bunke eksempler, som en model aldrig lærer af. Det holdes til side og bruges til sidst til at tjekke, hvor godt modellen virkelig virker.

Når man bygger en AI-model, deler man sine data op. Træningssættet er det, modellen lærer af. Et valideringssæt bruges undervejs til at justere den. Testsættet gemmes til det sidste tjek. Googles kursus i maskinlæring siger det enkelt: Det er et stærkere bevis at teste på andre eksempler end dem, modellen har trænet på.

> **Tænk på det sådan her:** En lærer, der deler eksamensopgaverne ud som lektier, lærer intet af eksamen. Karaktererne betyder kun noget, hvis opgaverne er nye for eleverne.

Derfor holder store AI-test som ARC Prize et hemmeligt sæt opgaver, som ingen udefra kan se. Deltagerne kan øve sig på offentlige opgaver, men det resultat, der tæller, kommer fra de skjulte.

Selv en skjult test bliver slidt. Hver gang folk tjekker deres arbejde mod den samme test og justerer deres system, passer det lidt bedre til netop den test. Med tiden siger resultatet mere om testen end om evnen. Derfor bliver testens skabere ved med at tilføje nye eksempler og bygger en gang imellem en helt ny test.

**Hvad betyder det for dig:** Når et firma praler af et højt resultat på en test, så spørg, om testen var skjult for AI'en. Et resultat på opgaver, modellen måske har set før, er som en elevs karakter til en eksamen, eleven allerede havde læst.
