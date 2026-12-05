---
term: "Honeypot"
title: "Hvad er en honeypot?"
summary: "En lokkecomputer eller -fil, der skal tiltrække angribere, så forsvarerne kan se, hvad de gør."
date: 2026-12-05
minutes: 2
other_lang_url: /explained/honeypot/
read_more:
  - { label: "NIST-ordliste: honeypot (engelsk)", url: "https://csrc.nist.gov/glossary/term/honeypot" }
short: |
  En honeypot er en lokkemad: en computer, server eller fil, der ser ægte og fristende ud, men kun findes for at blive angrebet. Ingen rigtige brugere har brug for den, så alle, der rører den, er mistænkelige.

  Forsvarere bruger honeypots til at lære, hvilke angreb der er populære, hvor hurtigt angribere finder nye mål, og hvilke værktøjer de bruger.
---
En honeypot er et lokkesystem, der skal tiltrække angribere. Den amerikanske standardorganisation NIST beskriver det som et system, der er lavet til at virke tiltrækkende på indtrængere, ligesom honning tiltrækker bjørne.

> **Tænk på det sådan her:** En honeypot er et falsk butiksvindue med falske smykker og kameraer overalt. Der er intet af værdi at stjæle, men hver tyv, der prøver, lærer butikken et nyt trick.

En honeypot kan være en hel server, en falsk login-side eller en enkelt fil med falske adgangskoder. Den har ingen rigtige brugere. Det er netop det, der gør den nyttig: Almindelig trafik skjuler ikke angrebene, for ethvert besøg er allerede et faresignal.

Sikkerhedsteams kører ofte mange honeypots på én gang, spredt ud over internettet. Så kan de tælle, hvor tit hver slags software bliver angrebet, hvor hurtigt en ny server bliver fundet, og hvilke fejl angriberne prøver først. Nogle honeypots lader nu, som om de er AI-servere eller værktøjsservere til AI-agenter, for at se, hvem der går efter dem.

Der er grænser. En honeypot ser kun de angribere, der finder den, og en forsigtig angriber kan opdage lokkemaden og holde sig væk. Tallene viser derfor tendenser, ikke hele billedet.

**Hvad betyder det for dig:** Når et sikkerhedsfirma siger, at angreb på en bestemt slags software stiger, kommer tallene ofte fra honeypots. De viser, hvad der sker med en server, der bare står på internettet, og det er en god grund til at holde testservere lukkede.
