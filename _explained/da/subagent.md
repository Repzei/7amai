---
term: "Subagent"
title: "Hvad er en subagent?"
summary: "Hvorfor en AI-agent giver dele af en opgave til hjælpere, og hvorfor det gør billige, hurtige modeller vigtigere."
date: 2026-12-19
minutes: 2
other_lang_url: /explained/subagent/
read_more:
  - { label: "Claude Code Docs: Create custom subagents (engelsk)", url: "https://code.claude.com/docs/en/sub-agents" }
short: |
  En subagent er en hjælper, som en AI-agent starter for at klare én del af en opgave. Den arbejder for sig selv og sender kun et kort resumé tilbage.

  Flere subagenter kan arbejde på samme tid, og hver kan bruge en mindre og billigere model. Det holder hovedagenten fokuseret og regningen lavere.
---
En subagent er en hjælper, som en AI-agent starter for at klare én del af en større opgave. Den kan fx søge i filer eller tjekke en hjemmeside.

En AI-agent kan kun have en vis mængde tekst foran sig ad gangen, sit context window. Læser den selv hundrede filer, bliver vinduet fyldt med ting, den aldrig får brug for igen. Derfor giver hovedagenten i stedet opgaven til en subagent. Subagenten starter forfra, får sine egne instruktioner og værktøjer, gør arbejdet og sender kun et kort resumé tilbage.

> **Tænk på det sådan her:** en projektleder læser ikke selv hver rapport. Hun beder tre kolleger om at læse hver deres bunke og komme tilbage med én side. Så har hun hovedet frit til beslutningerne, og de tre bunker bliver læst samtidig.

Fordi hver subagent arbejder for sig selv, kan flere køre på samme tid. Et kodeværktøj kan fx kigge på tre dele af et program på én gang. Hver subagent kan også bruge en anden model. En lille, hurtig model er ofte nok til at læse og søge, mens hovedagenten bruger en stærkere til de svære valg.

Det koster dog noget. Hver subagent læser og skriver tokens, så mange hjælpere kan stadig give en stor regning. Og når resuméerne kommer tilbage, fylder de i hovedagentens vindue.

**Hvad betyder det for dig:** subagenter er grunden til, at AI-firmaerne nu konkurrerer hårdt på små, billige modeller. Når én opgave bliver til mange små, afgør hjælpermodellens pris og fart en stor del af, hvad hele opgaven koster.
