---
term: "Fortræning (pre-training)"
title: "Hvad er fortræning (pre-training) af en AI-model?"
summary: "Fortræning er den første og største træningsrunde, hvor en sprogmodel lærer af enorme mængder tekst. Her er, hvad der sker, og hvorfor det koster så meget."
date: 2026-12-01
minutes: 2
other_lang_url: /explained/pre-training/
read_more:
  - { label: "Hugging Face LLM Course: How do Transformers work? (engelsk)", url: "https://huggingface.co/learn/llm-course/chapter1/4" }
short: |
  Fortræning (pre-training) er den første og største træningsrunde for en AI-model. Modellen starter med tilfældige indstillinger og lærer af enorme mængder tekst, uden at mennesker mærker noget op.

  Den tager mest tid, flest penge og mest regnekraft. Finjustering kommer bagefter og kræver langt færre data. Når et firma udskyder fortræningen, udskyder det hele den næste model.
---
Fortræning (på engelsk pre-training) er den første og største træningsrunde for en AI-model. Hugging Face beskriver det som at træne en model fra bunden: indstillingerne starter tilfældigt, og modellen ved ingenting i forvejen.

> **Tænk på det sådan her:** et barn, der læser et helt bibliotek, før skolen begynder. Ingen forklarer hver bog. Barnet opfanger bare ord, fakta og mønstre, fordi det læser så meget.

En sprogmodel lærer ved at gætte. Den læser et stykke tekst, gætter det næste ord, ser det rigtige ord og justerer sine indstillinger en lille smule. Det gør den igen og igen på en enorm mængde tekst. Ingen mennesker behøver at mærke noget op, for teksten indeholder selv svaret. Fagfolk kalder det selvovervåget læring.

Det er den dyre del. Hugging Face skriver, at det kræver meget tid og regnekraft. Derfor planlægger firmaerne deres store træningsrunder lang tid i forvejen.

Efter fortræningen ved modellen meget, men den er endnu ikke en hjælpsom assistent. Derfor får den mere træning, kaldet finjustering, på et langt mindre sæt eksempler. Det lærer den at følge instruktioner, føre en samtale og afvise skadelige ønsker. Finjustering kræver langt færre data for at give gode resultater.

**Hvad betyder det for dig:** når et firma siger, at det udskyder fortræningen, udskyder det starten på sin næste model, ikke en lille opdatering. Alt det andet, som sikkerhedstests, finjustering og udgivelse, kommer bagefter. Så en forsinkelse her skubber hele rækken.
