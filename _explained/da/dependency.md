---
term: "Dependency (afhængighed)"
title: "Hvad er en dependency i software?"
summary: "Hvorfor næsten alle programmer er bygget af andres kode, og hvad det betyder, når én del bliver dårlig."
date: 2026-12-23
minutes: 2
other_lang_url: /explained/dependency/
read_more:
  - { label: "npm Docs: dependencies i en package.json-fil (engelsk)", url: "https://docs.npmjs.com/specifying-dependencies-and-devdependencies-in-a-package-json-file" }
  - { label: "GitHub Docs: om dependency graph (engelsk)", url: "https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph" }
short: |
  En dependency er et stykke kode, som en anden har skrevet, og som dit program skal bruge for at virke. Udviklere skriver dem på en liste, og et værktøj henter dem fra en offentlig butik som PyPI eller npm.

  Hver af de dele kan selv have brug for andre dele. Så et lille projekt kan trække hundredvis af pakker med sig, og udvikleren har kun læst ganske få af dem.
---
En dependency, på dansk en afhængighed, er et stykke kode, som en anden har skrevet, og som dit program skal bruge for at virke. Næsten ingen skriver alt selv. Skal programmet læse en fil, tale med en database eller tegne en graf, bruger udviklere en færdig pakke.

Listen over pakker står i en fil i projektet, fx `package.json` til JavaScript eller `requirements.txt` til Python. Når en udvikler installerer projektet, læser et værktøj som npm eller pip listen og henter hver pakke fra en offentlig butik. Listen tillader ofte nyere versioner, så værktøjet kan hente en version, der kom ud i går.

> **Tænk på det sådan her:** En kok, der laver suppe, dyrker ikke selv grøntsagerne eller laver bouillonterningerne. Kokken køber dem. Kommer der noget dårligt i én omgang terninger på fabrikken, rammer det hver suppe, der er lavet med dem. Kokken har ikke gjort noget forkert.

Pakker har også deres egne afhængigheder. Et program, der bruger ti pakker, kan i virkeligheden trække hundredvis med sig, fordi hver af de ti har brug for andre. GitHub kalder de indirekte for transitive afhængigheder. Få udviklere har set på mere end en håndfuld af dem.

Derfor er afhængigheder populære hos angribere. Kan de få ondsindet kode ind i én populær pakke, når den alle, der installerer den version. Ofte kører koden, i det øjeblik et program indlæser pakken, før nogen opdager det.

**Hvad betyder det for dig:** Det meste af koden i de apps, du bruger, er ikke skrevet af firmaet bag dem. Bliver en populær pakke kapret, er løsningen som regel at gå tilbage til den sidste gode version og skifte de nøgler, den dårlige kunne nå.
