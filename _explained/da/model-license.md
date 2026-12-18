---
term: "Modellicens"
title: "Hvad er en modellicens?"
summary: "De regler, der følger med en AI-model, man kan hente, og hvorfor åbne vægte ikke altid betyder, at man må gøre, hvad man vil."
date: 2026-12-18
minutes: 2
other_lang_url: /explained/model-license/
read_more:
  - { label: "Hugging Face: Licenser på Hub (engelsk)", url: "https://huggingface.co/docs/hub/repositories-licenses" }
  - { label: "Open Source Initiative: Definitionen af open source-AI (engelsk)", url: "https://opensource.org/ai/open-source-ai-definition" }
short: |
  En modellicens er de regler, der følger med en AI-model, man kan hente. Den siger, hvem der må bruge modellen, til hvad, og på hvilke vilkår.

  Nogle licenser lader alle gøre næsten alt. Andre har grænser, fx for meget store firmaer eller for firmaer, der sælger modellen som en tjeneste.
---
En modellicens er de regler, der følger med en AI-model, man kan hente. Den fortæller, hvem der må bruge modellen, hvad de må bruge den til, og hvad de skal gøre til gengæld.

Når et firma udgiver åbne vægte, får du selve modellen som filer. Men filerne følger med en licens, og licensen bestemmer, hvad du må gøre med dem. På Hugging Face står licensens navn på modellens side, og hele teksten ligger i modellens filer.

> **Tænk på det sådan her:** At hente en model er som at få nøglerne til en lejlighed, du lejer. Nøglerne lukker dig ind, men lejekontrakten siger, om du må rive en væg ned eller fremleje et værelse.

Licenserne falder groft i to grupper. Almindelige open source-licenser som MIT og Apache 2.0 lader alle bruge, ændre og dele modellen til næsten ethvert formål. Open Source Initiative siger, at et helt åbent AI-system skal kunne bruges til ethvert formål uden at spørge om lov.

Mange firmaer skriver i stedet deres egen licens. Metas Llama-licenser, Googles vilkår for Gemma og Mistrals nye licens til Mistral 5 er eksempler. Nogle tager udgangspunkt i en åben licens som MIT og tilføjer grænser. En almindelig grænse er, at meget store firmaer, eller firmaer der sælger adgang til modellen som en tjeneste på nettet, skal lave en særskilt aftale. Andre forbyder bestemte former for brug.

Derfor diskuterer folk ordet "åben". En model kan have åbne vægte uden at være open source i streng forstand.

**Hvad betyder det for dig:** Bygger du et produkt på en model, du har hentet, så læs licensen, før du lancerer. Gratis for dig i dag betyder ikke altid gratis for dit firma, hvis det vokser, eller hvis du begynder at sælge adgang til modellen.
