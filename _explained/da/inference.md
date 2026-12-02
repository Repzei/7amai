---
term: "Inference"
title: "Hvad er inference?"
summary: "Trinnet, hvor en færdigtrænet AI-model bliver brugt til at svare, og hvorfor det er den del, du betaler for."
date: 2026-12-02
minutes: 2
other_lang_url: /explained/inference/
read_more:
  - { label: "Google Machine Learning Crash Course: Static vs. dynamic inference (engelsk)", url: "https://developers.google.com/machine-learning/crash-course/production-ml-systems/static-vs-dynamic-inference" }
  - { label: "Hugging Face: Inference Providers (engelsk)", url: "https://huggingface.co/docs/inference-providers/index" }
short: |
  Inference er, når en færdigtrænet AI-model bliver sat i arbejde. Du sender den et spørgsmål, og den laver et svar. Træningen sker, før modellen bliver udgivet. Inference sker, hver gang nogen bruger modellen.

  Derfor er det inference, du betaler for pr. token, og derfor betyder hastighed noget. En model, der svarer hurtigere eller på billigere chips, gør hver opgave billigere.
---
Inference er trinnet, hvor en færdigtrænet AI-model bliver brugt. Du giver den noget nyt, og den regner et svar ud. Googles kursus i maskinlæring definerer det som at lave forudsigelser med en trænet model på eksempler uden facit. Det er nye data, hvor ingen har givet svaret.

En AI-model går gennem to faser. Først bliver den trænet. Det er langsomt og dyrt, og det sker én eller få gange. Derefter bliver den brugt, igen og igen, af alle, der spørger den om noget. Den anden fase er inference.

> **Tænk på det sådan her:** træning er en kok, der lærer at lave mad. Inference er kokken, der laver din aftensmad. Læringen tog år og skete én gang. Middagene laves hver aften, én tallerken ad gangen, og hver af dem koster tid og råvarer.

For en sprogmodel betyder inference, at den læser din prompt og derefter skriver svaret ét token ad gangen. Hvert token kræver mange beregninger på en chip. Derfor angives hastigheden tit i tokens pr. sekund og prisen i dollar pr. million tokens.

Inference kan køre mange steder. Et laboratorium kan køre den i sin egen sky og tage betaling for hver forespørgsel. Et firma kan leje den hos en cloud-tjeneste. Eller med en åben model kan det køre modellen på sine egne servere, eller endda på en bærbar, hvis modellen er lille nok. Hvor inference kører, afgør, hvem der ser dine data.

**Hvad betyder det for dig:** næsten alle AI-priser, du ser, er priser for inference. Når et firma siger, at dets model er hurtigere eller billigere at køre, handler det om inference. Og når et firma vil holde sine data private, er spørgsmålet, hvor inference sker.
