---
term: "Kodesignering"
title: "Hvad er kodesignering?"
summary: "Hvordan din computer kan se, at en download virkelig kommer fra producenten og ikke er ændret undervejs."
date: 2026-12-09
minutes: 2
other_lang_url: /explained/code-signing/
read_more:
  - { label: "Sigstore: Overview (engelsk)", url: "https://docs.sigstore.dev/about/overview/" }
short: |
  Kodesignering sætter en digital signatur på et program eller en opdatering. Signaturen viser, hvem der har lavet softwaren, og at ingen har ændret den, siden den blev signeret.

  Din computer tjekker signaturen, før den stoler på filen. Derfor er nøglerne til signering noget af det mest værdifulde, et softwarefirma ejer.
---
Kodesignering sætter en digital signatur på et stykke software, fx et program, en opdatering eller en pakke. Signaturen viser to ting: hvem der har lavet det, og at ingen har ændret det siden.

> **Tænk på det sådan her:** et laksegl på et brev. Seglet viser, hvem der har sendt det, og et brudt segl viser, at nogen har åbnet det undervejs.

Det virker med et par nøgler (se offentlig nøgle-kryptografi). Producenten holder en privat nøgle hemmelig og bruger den til at signere filen. Alle andre får den tilhørende offentlige nøgle. Med den kan din computer tjekke, at signaturen passer til filen og kommer fra den rigtige producent. Er bare én byte i filen ændret, fejler tjekket.

Det åbne projekt Sigstore nævner de angreb, signering hjælper imod. Angribere kan lægge en pakke op med et navn, der ligner et rigtigt. De kan bryde ind på den side, der har downloads. Eller de kan ændre softwaren, efter den er udgivet. En gyldig signatur viser, at filen kom fra den forventede kilde og ikke er ændret efter signeringen.

Det svage punkt er den private nøgle. Stjæler angribere den, kan de signere deres egen skadelige kode, så den ser ægte ud. Derfor stiller et indbrud hos et softwarefirma ét spørgsmål først: Nåede angriberne nøglerne til signering?

**Hvad betyder det for dig:** Det meste af tiden arbejder signering stille i baggrunden, når du installerer apps og opdateringer. Men den er kun så sikker som producentens nøgler. Når et firma melder om indbrud, så se efter, om nøglerne til signering er berørt.
