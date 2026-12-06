---
term: "Offentlig nøgle-kryptografi"
title: "Hvad er offentlig nøgle-kryptografi?"
summary: "Tricket med to nøgler, der lader fremmede på internettet tale i fortrolighed, og hvorfor det hviler på svær matematik."
date: 2026-12-06
minutes: 2
other_lang_url: /explained/public-key-cryptography/
read_more:
  - { label: "NIST-ordliste: public key cryptography (engelsk)", url: "https://csrc.nist.gov/glossary/term/public_key_cryptography" }
  - { label: "NIST: Post-Quantum Cryptography-projektet (engelsk)", url: "https://csrc.nist.gov/projects/post-quantum-cryptography" }
short: |
  Offentlig nøgle-kryptografi bruger to nøgler, der hører sammen. Den offentlige nøgle kan deles med alle. Den private nøgle holder ejeren hemmelig.

  Det, den ene nøgle låser, kan kun den anden åbne. Det virker også til signaturer: Den private nøgle underskriver, og alle med den offentlige nøgle kan tjekke underskriften. RSA og elliptisk kurve-kryptografi er de mest kendte former.
---
Offentlig nøgle-kryptografi holder data hemmelige eller beviser, hvem der sendte dem. Den bruger et par nøgler i stedet for én fælles adgangskode. Den kaldes også asymmetrisk kryptografi.

> **Tænk på det sådan her:** Du deler åbne hængelåse ud til alle, der beder om en. Alle kan klikke en lås fast på en kasse og sende den til dig, men kun du har nøglen, der åbner den.

De to nøgler hænger sammen gennem matematik. Den offentlige nøgle kan deles frit, fx af en hjemmeside. Den private nøgle forlader aldrig ejeren. Data, der er låst med den offentlige nøgle, kan kun åbnes med den private. Til signaturer virker det omvendt: Ejeren underskriver med den private nøgle, og alle kan tjekke underskriften med den offentlige.

Pointen er, at to fremmede kan blive enige om en hemmelighed uden at mødes først. Din browser bruger det, hver gang den åbner en sikker forbindelse til en hjemmeside. Efter det første håndtryk tager hurtigere metoder som regel over.

Det er kun sikkert, fordi ét skridt er meget svært. Ifølge den amerikanske standardorganisation NIST skal det være praktisk umuligt at regne den private nøgle ud fra den offentlige. RSA og elliptisk kurve-kryptografi, de mest kendte former, hviler hver på et matematisk problem, som almindelige computere ikke kan løse inden for nogen brugbar tid. En stor kvantecomputer ville kunne løse dem, og derfor er post-kvante-metoder på vej. Finder nogen en genvej i selve matematikken, bliver låsen svagere for alle på én gang.

**Hvad betyder det for dig:** Login, betalinger på nettet og private beskeder hviler alle på dette trick. Når eksperter siger, at en svaghed ligger "i matematikken", betyder det, at løsningen ikke er en hurtig opdatering, men et skifte til nye låse.
