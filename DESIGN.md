---
version: alpha
name: 7am AI
colors:
  bg: "#FFFFFF"
  ink: "#14171A"
  mist: "#51585F"
  line: "#D9DDE2"
  accent: "#1F3FBF"
  on-accent: "#FFFFFF"
  bg-dark: "#111417"
  ink-dark: "#E8EAED"
  mist-dark: "#A2AAB3"
  line-dark: "#2C3238"
  accent-dark: "#9DB1FF"
  on-accent-dark: "#111417"
typography:
  headline: { fontFamily: "Atkinson Hyperlegible Next", fontWeight: 700 }
  lead: { fontFamily: "Atkinson Hyperlegible Next", fontSize: 20px, fontWeight: 400 }
  body: { fontFamily: "Atkinson Hyperlegible Next", fontSize: 18px, fontWeight: 400, lineHeight: 1.6 }
  meta: { fontFamily: "Atkinson Hyperlegible Next", fontSize: 15px, fontWeight: 400 }
  mail: { fontFamily: "Arial", fontSize: 16px, fontWeight: 400, lineHeight: 1.45 }
rounded: { sm: 4px }
components:
  button-primary: { backgroundColor: "{colors.accent}", textColor: "{colors.on-accent}", rounded: "{rounded.sm}" }
---

# DESIGN.md: 7am AI

Retningen "Kildesporet", valgt af Jesper 22/12-2026, fordi det gamle udtryk virkede som et hyggeprojekt.
Kilden til de præcise værdier er `assets/style.css`; her står reglerne og hvorfor.

## Overview
Et nøgternt nyhedsbrev, der viser sit løfte i stedet for at sige det: kilden står ved hver historie.
Dagens udgave er forsiden. Nyheden kommer før alt, der handler om 7am AI selv.
Siden og mailen skal ligne samme produkt.

## Colors
- **Blåt (`accent`) betyder kilde eller handling**, aldrig pynt. Så ved man altid, hvad man kan trykke på.
- Alt andet er sort, gråt og hvidt. Ingen flødefarve, orange eller sol.
- Mørk tilstand har egne værdier for de samme roller. Knappen er lyseblå med mørk tekst.

## Typography
- Atkinson Hyperlegible Next til alt. Den er tegnet, så bogstaver er lette at skelne (I, l og 1). Den er
  ikke dokumenteret bedre for ordblinde; synes Jesper, den er sværere at læse end Lexend, skiftes `--font`.
- Tre vægte: 400 til læsning, 600 til små oplysninger, 700 til overskrifter (800 kun i logoet).
- Små oplysninger har én størrelse, 15 px. Ingen versaler og ingen kursiv.
- Mailen bruger Arial, fordi mailprogrammer ikke henter skrifter.

## Layout
- Brede skærme: kildespalte på 200 px til venstre, tekst på højst 680 px til højre. Alt uden kilder flugter med teksten.
- Telefon: kilderne står lige under overskriften.
- Tyk streg over hovedhistorien og nye dele, tynd streg mellem historier.
- Datoer som ord med ugedag, og udgavenummer: "Tirsdag 22. december 2026", "Nr. 69" (`_includes/issue-no.html`).

## Shapes
Ingen kort og ingen piller. Kun knapper og felter har runde hjørner (4 px).

## Voice & Content Strategy
- Nyheden i første sætning, forbeholdet ved tallet, konsekvensen til sidst (`.agent/STYLE.md`).
- Ingen kaffe, ingen fornavn i toppen, ingen "hjælp os". Afsenderen er "7am AI"; udgiveren står i bunden.
- AI-mærkningen er kort, præcis og synlig før første historie, med link til metoden. Foregiv aldrig mennesker.

## Components
- **Logo:** kun navnet "7am AI" i vægt 800 (Jesper 23/12). Hvidt 7-tal på sort som faneikon og profilbillede;
  faneikonet vender farverne i mørk tilstand
  (`assets/favicon.svg`, `assets/profile.png`). Solen er droppet; i sort lignede den et nul ("70").
- **Historie:** "1. Emne" og minutter (Del til højre), overskrift, kilder, grafik, indledning, tekst.
- **Kilde:** domæne i blåt og mærket som ord ("officiel", "rapporteret", "ubekræftet"). Aldrig symboler:
  "officiel" betyder afsenderen selv, ikke at påstanden er bekræftet.
- **Søjler:** samme længde skinne og tal i samme kolonne, ellers kan de ikke sammenlignes.
- **Mail:** hovedhistorien først, resten som nummererede links med kilder. Overskrifterne i listen er understreget, så man kan se, at de er links (28/12). Kun tabeller og inline styles.

## Do's and Don'ts
- Gør: brug de eksisterende streger og vægte, før du laver noget nyt.
- Gør: tjek 375 px, lys og mørk, dansk og engelsk. Ingen vandret scroll.
- Undgå: salgstekst eller tilmelding før dagens nyhed.
- Undgå: kort, farvede bokse, piller, talcirkler og små ikoner i lister.
- Undgå: ens ikon-og-tekst-kort, hero-tal med lille label, gradient-tekst, emoji som ikoner, dekorativ glas eller blur.
- Undgå: tidsstrimmel over læsetiden. Historiernes afrundede minutter summer ikke til udgavens.
- Undgå: hele afsnit med fed.

## Prøv ændringer af
Skub til en gren, der hedder `design/...`. Så bygger `.github/workflows/preview.yml` siden uden at røre
7amai.com, og resultatet kan hentes med `gh run download`.
