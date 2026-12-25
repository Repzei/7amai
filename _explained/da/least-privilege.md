---
term: "Mindste privilegium (least privilege)"
title: "Hvad er mindste privilegium?"
summary: "Sikkerhedsreglen om, at hver person og hvert program kun får den adgang, det har brug for, og hvorfor den begrænser skaden ved et indbrud."
date: 2026-12-25
minutes: 2
other_lang_url: /explained/least-privilege/
read_more:
  - { label: "NIST-ordliste: least privilege (engelsk)", url: "https://csrc.nist.gov/glossary/term/least_privilege" }
short: |
  Mindste privilegium (på engelsk least privilege) er en grundregel i it-sikkerhed: hver bruger og hvert program, der handler for en bruger, får kun den adgang, opgaven kræver. Intet mere.

  Reglen forhindrer ikke et indbrud. Den begrænser, hvad en angriber kan nå, når vedkommende først er inde, for et stjålet login kan kun åbne det, login'et måtte åbne.
---
Mindste privilegium er en sikkerhedsregel: hver person og hvert program får den mindste adgang, der skal til for at gøre arbejdet. Det amerikanske standardiseringsorgan NIST beskriver det som at begrænse adgangen til det minimum, opgaven kræver.

I praksis bliver adgang ofte givet på den nemme måde. En ny servicekonto (et login, som software bruger, ikke et menneske) får brede rettigheder, så intet går i stykker. Med tiden samler folk og programmer flere rettigheder, end de bruger.

> **Tænk på det sådan her:** rengøringsfolkene får en nøgle til kontorerne, ikke til pengeskabet. Bliver nøglen væk, er kontorerne i fare, men pengeskabet er ikke.

Reglen betyder mest, når noget går galt. Angribere kommer sjældent ind ad hoveddøren med fuld magt. De stjæler ét login, ét token eller én nøgle og ser så, hvor langt den rækker. Kunne login'et kun klare én lille opgave, får angriberen ikke meget. Kunne det læse alle hemmeligheder i systemet, kan ét stjålet login åbne det hele.

Derfor deler sikkerhedsfolk rettighederne op. Én nøgle læser, en anden skriver. Et program, der sender mails, kan ikke læse kundedatabasen. Rettigheder, der ikke bruges længere, bliver fjernet, og nøgler kan sættes til at udløbe.

AI-agenter gør reglen mere presserende. En agent, der kører kommandoer for dig, bruger din adgang. Giv den kun de mapper, nøgler og værktøjer, opgaven kræver, så kan en fejl eller en kapret agent gøre mindre skade.

**Hvad betyder det for dig:** når et værktøj eller en agent beder om adgang, så giv den den smalleste nøgle, der virker. En nøgle til ét projekt er sikrere end én til alle.
