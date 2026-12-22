---
version: alpha
name: 7am AI
colors:
  paper: "#F5F3EE"
  ink: "#1A1D24"
  mist: "#46526A"
  line: "#DEDAD2"
  band: "#0E1A33"
  sun: "#FF8A2A"
  field: "#FFFFFF"
  paper-dark: "#14161B"
  ink-dark: "#E6E8EC"
  mist-dark: "#A3AAB8"
  line-dark: "#2E323B"
typography:
  headline: { fontFamily: "Schibsted Grotesk", fontWeight: 800 }
  lead: { fontFamily: "Lexend", fontSize: 20px, fontWeight: 400 }
  body: { fontFamily: "Lexend", fontSize: 17px, fontWeight: 400, lineHeight: 1.6 }
  mail: { fontFamily: "Arial", fontSize: 16px, fontWeight: 400, lineHeight: 1.45 }
rounded: { sm: 6px }
components:
  button-primary: { backgroundColor: "{colors.sun}", textColor: "{colors.band}", rounded: "{rounded.sm}" }
---

# DESIGN.md: 7am AI

Godkendt af Jesper 15/12 (designrunde 3) og 22/12 (opstramning). Kilden til de præcise værdier er
`assets/style.css`; her står reglerne og hvorfor.

## Overview
En rolig morgenavis: papir, sort tekst og streger. Indholdet er produktet, så intet pynter ved siden af det.
Siden og mailen skal ligne samme produkt.

## Colors
- **Orange (`sun`) kun til handlingsknappen og læselinjen** (og solen i logo og top). Så ved man altid, hvad man kan trykke på.
- "Officiel", "Prøv det", links, datoer og etiketter er sorte eller grå (`ink`, `mist`).
- Tekst på orange er natblå. Hvid på orange kan ikke læses godt nok (2,35:1).
- Mørk tilstand har egne værdier for de samme roller, aldrig blå bag brødtekst.

## Typography
- Schibsted Grotesk til overskrifter, Lexend til læsning. Lexend er valgt for læseflowet (Jesper er ordblind).
- Tre vægte: 400 til læsning, 600 til små oplysninger, 800 til overskrifter. Indledningen er større, ikke fed.
- Ingen versaler og ingen kursiv.
- Mailen bruger Arial, fordi mailprogrammer ikke henter skrifter.

## Layout
- Én spalte. Tilmelding, tekst, lister og bund flugter.
- Tyk streg over en ny del, tynd streg mellem linjer i en liste.
- Datoer skrives som ord via `_includes/date.html`: "22. december 2026", "Dec 22, 2026".
- Forsiden viser dagens udgave og de 7 før den. Resten ligger på `/issues/` og `/da/udgaver/`.

## Shapes
Ingen kort og ingen piller. Kun knapper og felter har runde hjørner (6 px).

## Components
- **Historie:** linje med nummer, emne, vægt og minutter (Del til højre), overskrift, grafik, indledning, tekst, kilder.
- **Søjler:** samme længde skinne og tal i samme kolonne, ellers kan de ikke sammenlignes.
- **Mail:** hovedhistorien først, resten som nummererede links, så man er orienteret uden at scrolle. Kun tabeller og inline styles.

## Do's and Don'ts
- Gør: brug de eksisterende streger og vægte, før du laver noget nyt.
- Gør: tjek 375 px, lys og mørk, dansk og engelsk. Ingen vandret scroll.
- Undgå: hvide kort, farvede bokse, piller, talcirkler og små ikoner i lister.
- Undgå: ens ikon-og-tekst-kort, hero-tal med lille label, gradient-tekst, emoji som ikoner, dekorativ glas eller blur.
- Undgå: hele afsnit med fed.

## Prøv ændringer af
Skub til en gren, der hedder `design/...`. Så bygger `.github/workflows/preview.yml` siden uden at røre
7amai.com, og resultatet kan hentes med `gh run download`.
