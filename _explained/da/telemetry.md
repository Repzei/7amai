---
term: "Telemetri"
title: "Hvad er telemetri?"
summary: "De data, apps sender hjem om, hvordan de bliver brugt, og hvorfor indstillingerne ikke altid fortæller det hele."
date: 2027-01-02
minutes: 2
other_lang_url: /explained/telemetry/
read_more:
  - { label: "OpenTelemetry: What is OpenTelemetry? (engelsk)", url: "https://opentelemetry.io/docs/what-is-opentelemetry/" }
  - { label: "OpenTelemetry: Signals, om traces, metrics og logs (engelsk)", url: "https://opentelemetry.io/docs/concepts/signals/" }
short: |
  Telemetri er de data, en app eller en tjeneste sender tilbage til den, der har lavet den, om hvordan den kører, og hvordan den bliver brugt. Det kan være fejlrapporter, tidsmålinger, klik eller de sider, du åbner.

  Firmaerne bruger dataene til at finde fejl og se, hvad folk bruger. Problemet er, at dataene også kan indeholde personlige oplysninger, og at appens indstillinger ikke altid dækker alt, hvad den sender.
---
Telemetri er de data, en app eller en tjeneste sender hjem til sit firma om, hvordan den kører, og hvordan folk bruger den. Ordet betyder "måling på afstand".

> **Tænk på det sådan her:** En bil, der sender sin position, sin fart og sine advarselslamper til værkstedet, mens du kører. Værkstedet opdager fejl tidligt, men det får også at vide, hvor du har været.

Softwarefirmaer indsamler telemetri i tre hovedformer, som open source-projektet OpenTelemetry kalder signaler. Logs registrerer enkelte hændelser, fx "appen gik ned". Metrics er målinger, fx hvor lang tid en side tog om at indlæse. Traces følger én forespørgsel gennem alle dele af et system, så en udvikler kan se, hvor den gik langsomt eller fejlede.

Dataene er nyttige. De viser, hvilke fejl der rammer flest, og hvilke funktioner ingen bruger. Kontroller mod svindel bruger lignende data til at finde falske konti.

Risikoen ligger i det, der bliver hæftet på. En fejlrapport kan indeholde den tekst, du var ved at skrive. En sideadresse kan indeholde et søgeord. En AI-app kan tilføje en chattitel eller et stykke af din kode. De fleste apps har en knap, der slår analyse fra, men knappen dækker kun de dele af koden, som firmaet har koblet til den. En funktion, der glemmer at tjekke knappen, bliver ved med at sende.

**Hvad betyder det for dig:** Telemetri hjælper apps med at blive bedre, men det er også data om dig, der forlader din enhed. Indstillingerne viser, hvad et firma vil indsamle. Kun tjek udefra af, hvad appen faktisk sender, viser, hvad den gør.
