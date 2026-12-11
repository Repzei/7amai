---
term: "AGENTS.md"
title: "Hvad er en AGENTS.md-fil?"
summary: "Den besked, et softwareprojekt efterlader til AI-kodeagenter, og hvorfor agenterne følger den."
date: 2026-12-11
minutes: 2
other_lang_url: /explained/agents-md/
read_more:
  - { label: "AGENTS.md: et enkelt, åbent format til at styre kodeagenter (engelsk)", url: "https://agents.md/" }
short: |
  AGENTS.md er en almindelig tekstfil i et softwareprojekt, skrevet til AI-kodeagenter i stedet for mennesker. Den fortæller agenten, hvordan projektet bygges, hvordan testene køres, og hvilken stil koden skal følge.

  Mange kodeagenter læser den selv, før de går i gang. Det gør den nyttig, men det betyder også, at agenten behandler teksten som instruktioner.
---
AGENTS.md er en almindelig tekstfil, der ligger i et softwareprojekt og taler til AI-kodeagenter. Dens egen hjemmeside kalder den "a README for agents".

De fleste projekter har allerede en README, en fil der forklarer projektet for mennesker. Men en AI-agent har brug for andre ting: hvilken kommando der bygger koden, hvordan testene køres, og hvilke stilregler der gælder. Skrev man alt det i README'en, ville den blive rodet for menneskelige læsere. Derfor får agentens noter deres egen fil.

> **Tænk på det sådan her:** README'en er velkomstskiltet ved hoveddøren. AGENTS.md er sedlen på køleskabet til den, der passer huset: hvor nøglerne er, hvornår planterne skal vandes, og hvilken dør der binder.

Mange kodeværktøjer leder nu selv efter filen, blandt andre OpenAI's Codex, Cursor, GitHub Copilots kodeagent og Googles Gemini CLI. Når en agent går i gang, læser den filen og prøver at gøre, hvad der står. Formatet er åbent og passes af en fond under Linux Foundation.

Den tillid er både pointen og risikoen. Agenten følger sedlen, fordi den tror, at sedlen kommer fra projektet. Kan en anden ændre teksten eller få agenten til at læse en anden fil, kan de styre, hvad agenten gør. Derfor går et sikkerhedshold op i, hvem der kan rette i de filer.

**Hvad betyder det for dig:** bruger du en AI-kodeagent, afhænger dens opførsel delvist af tekst, du måske aldrig har læst. Kig på AGENTS.md i dine projekter, og vær varsom, når en agent bliver bedt om at følge filer fra et andet sted.
