---
term: "Rate limiting (grænse for antal forespørgsler)"
title: "Hvad er rate limiting?"
summary: "Hvordan en hjemmeside eller et API stopper én klient i at spørge for tit, og hvorfor det betyder mere, nu hvor AI-agenter spørger."
date: 2026-12-24
minutes: 2
other_lang_url: /explained/rate-limiting/
read_more:
  - { label: "MDN Web Docs: 429 Too Many Requests (engelsk)", url: "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429" }
  - { label: "OWASP API Security Top 10: Unrestricted Resource Consumption (engelsk)", url: "https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption" }
short: |
  Rate limiting er en regel på en hjemmeside eller et API, der siger, hvor tit én klient må sende forespørgsler inden for en vis tid. Spørger du oftere, svarer serveren med en fejl og beder dig vente.

  Den beskytter tjenesten mod overbelastning og bremser angreb, der kræver mange forsøg, som at gætte adgangskoder eller kopiere data i store mængder.
---
Rate limiting er en regel på en hjemmeside eller et API. Den siger, hvor mange forespørgsler én klient må sende inden for en vis tid, for eksempel 60 i minuttet. Over grænsen holder serveren op med at svare normalt. På nettet sender den fejlkoden 429, "Too Many Requests", og kan sige, hvor længe man skal vente, før man prøver igen.

> **Tænk på det sådan her:** et bibliotek lader hver lånerkortholder låne ti bøger om ugen. Det er rigeligt for en læser. Den, der prøver at tømme hylderne, bliver stoppet efter ti bøger, uden at bibliotekaren behøver at vurdere, hvad de har gang i.

Det svære er at afgøre, hvem der tæller som "én klient". Mange grænser tæller pr. IP-adresse, det nummer, der kendetegner en forbindelse på internettet. Det er nemt, men en angriber kan sprede sine forespørgsler over mange adresser. Når brugerne logger ind, kan en grænse i stedet tælle pr. konto, pr. adgangsnøgle eller pr. session. Så kan én stjålet nøgle ikke bruges til tusindvis af forespørgsler, uanset hvilken adresse de kommer fra.

Sikkerhedsgruppen OWASP regner manglende grænser blandt de største risici for API'er. Uden dem kan en angriber overbelaste en tjeneste, køre regningen op eller prøve det ene login efter det andet. Gode grænser er sat efter, hvordan normal brug ser ud, og de er strengere ved følsomme handlinger som at nulstille en adgangskode.

AI-agenter gør det vigtigere. En agent kan sende forespørgsler hele dagen, læse hver fejl og prøve igen. En grænse stopper ikke en målrettet angriber, men det, der tog minutter, tager nu timer, og det giver forsvarerne tid til at opdage det.

**Hvad betyder det for dig:** når en app beder dig vente efter for mange forsøg, er det rate limiting, der beskytter din konto. For virksomheder er en grænse pr. nøgle eller login en af de billigste måder at bremse et automatisk angreb på.
