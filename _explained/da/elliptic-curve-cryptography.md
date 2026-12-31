---
term: "Elliptisk kurve-kryptografi"
title: "Hvad er elliptisk kurve-kryptografi?"
summary: "Matematikken bag mange sikre hjemmesider, apps og betalinger, og hvorfor den nu har en udløbsdato."
date: 2026-12-31
minutes: 2
other_lang_url: /explained/elliptic-curve-cryptography/
read_more:
  - { label: "Cloudflare: En (forholdsvis let forståelig) introduktion til elliptisk kurve-kryptografi (engelsk)", url: "https://blog.cloudflare.com/a-relatively-easy-to-understand-primer-on-elliptic-curve-cryptography/" }
  - { label: "NIST SP 800-186: parametre for elliptiske kurver (engelsk)", url: "https://csrc.nist.gov/pubs/sp/800/186/final" }
  - { label: "NIST: overgange i kryptografien (engelsk)", url: "https://csrc.nist.gov/projects/crypto-transitions" }
short: |
  Elliptisk kurve-kryptografi er en måde at låse og underskrive data på med et par nøgler: en hemmelig, du beholder, og en offentlig, du deler. Den bygger på en udregning, der er let at lave den ene vej og meget svær at regne baglæns.

  Den kræver meget kortere nøgler end den ældre metode RSA, så den er hurtig. P-256 og Ed25519 er to almindelige udgaver, som bruges overalt på nettet.
---
Elliptisk kurve-kryptografi er en familie af metoder til at holde data hemmelige og bevise, hvem der sendte dem. To computere kan blive enige om en hemmelighed uden at sende selve hemmeligheden. Hver bruger har en privat nøgle, som holdes skjult, og en offentlig nøgle, som alle må se.

Metoden bygger på punkter på en særlig slags kurve. Man kan kombinere to punkter og få et tredje. Man kan også gentage det skridt på ét punkt mange gange. Det er let at gå fremad: Start i et kendt punkt, og gentag skridtet. Det er meget svært at gå baglæns: Ser man kun start- og slutpunktet, kan man ikke regne ud, hvor mange skridt der blev taget. Antallet af skridt er den private nøgle, og slutpunktet er den offentlige.

> **Tænk på det sådan her:** en lang tur på et underligt billardbord. Alle kan følge reglerne og se, hvor kuglen ender efter en million stød. Men ser man kun, hvor kuglen stoppede, kan ingen se, hvor mange stød det tog.

Metoden kræver meget kortere nøgler end RSA, den ældre standard, for at være lige så stærk. Derfor er den hurtig og billig. Den bruges til at oprette sikre forbindelser til hjemmesider, til at underskrive beskeder og til at bevise ejerskab ved betalinger med kryptovaluta. P-256 og Ed25519 er to meget brugte udgaver.

Sikkerheden afhænger af, at ingen finder en genvej tilbage. En stor kvantecomputer vil kunne finde en, og i 2026 sagde amerikanske myndigheder, at AI-laboratorier havde fundet nye angreb på nogle af metoderne. NIST vil ikke længere tillade P-256 og Ed25519 til ny brug efter 2027.

**Hvad betyder det for dig:** Meget af det, der holder din browsing, dine beskeder og dine betalinger private, bygger på denne matematik. I de kommende år skifter dine programmer til nyere metoder, mest gennem almindelige opdateringer.
