---
term: "Latency"
title: "Hvad er latency?"
summary: "Hvorfor et AI-svar eller en AI-handling kan føles langsom, selv på en hurtig forbindelse."
date: 2026-12-15
minutes: 2
other_lang_url: /explained/latency/
read_more:
  - { label: "OpenAI's dokumentation: Latency optimization (engelsk)", url: "https://developers.openai.com/api/docs/guides/latency-optimization" }
  - { label: "MDN: Understanding latency (engelsk)", url: "https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Understanding_latency" }
short: |
  Latency er ventetiden fra du beder om noget, til svaret kommer tilbage. På nettet er det den tid, en forespørgsel tager om at nå en server og komme tilbage.

  Med AI tæller også den tid, modellen bruger på at læse dit input og skrive svaret. Hvert ekstra trin efter hinanden giver endnu en ventetid.
---
Latency er tiden, fra du beder om noget, til svaret kommer tilbage. Det er en forsinkelse, ikke en fartgrænse.

På nettet er latency den tid, en forespørgsel tager om at nå en server og komme tilbage. Første besøg på en side er langsommere, fordi din computer og serveren først skal finde og hilse på hinanden.

> **Tænk på det sådan her:** Latency er, hvor længe du venter på, at tjeneren på restauranten kommer tilbage. Hvor meget mad der kan være på bakken, er båndbredde. En større bakke hjælper ikke, hvis hver tur til køkkenet er langsom.

AI lægger sine egne forsinkelser oven i nettets. En lang prompt tager tid at læse, før det første ord dukker op. Et langt svar tager tid at skrive. Det samme gør skjult tænkning, før svaret begynder. OpenAI's guide nævner endnu en årsag: hvert kald til en model eller et værktøj, der sker efter hinanden, giver endnu en ventetid.

Det sidste betyder mest for AI-agenter. En agent, der bruger en computer, kigger på skærmen, beslutter sig, klikker og kigger igen. Tager hver runde et par sekunder, tager en opgave med hundrede klik mange minutter. Det er kortere ventetid pr. runde, der får sådan en agent til at føles hurtig.

De almindelige løsninger følger af det. Brug en hurtigere model, bed om kortere svar, send mindre tekst, lav færre kald efter hinanden, og kør uafhængige trin samtidig. At vise svaret, mens det bliver skrevet, får også ventetiden til at føles kortere.

**Hvad betyder det for dig:** Når et AI-værktøj føles langsomt, er årsagen tit mange små ventetider i træk, ikke ét langsomt trin. Et værktøj, der skærer de ventetider ned, kan gøre en demo til noget, du faktisk bruger.
