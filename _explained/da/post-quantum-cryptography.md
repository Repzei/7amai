---
term: "Post-kvante-kryptografi"
title: "Hvad er post-kvante-kryptografi?"
summary: "Hvorfor internettet skifter sine låse, og hvad de nye er bygget på."
date: 2026-12-03
minutes: 2
other_lang_url: /explained/post-quantum-cryptography/
read_more:
  - { label: "NIST: Post-Quantum Cryptography-projektet (engelsk)", url: "https://csrc.nist.gov/projects/post-quantum-cryptography" }
  - { label: "Cryptography Incident Review Group: vurdering af nye lattice-resultater (engelsk)", url: "https://cirg.org/statements/1/" }
short: |
  Post-kvante-kryptografi er ny kryptering, der skal være sikker, selv mod en stærk kvantecomputer. Nutidens almindelige metoder hviler på matematikproblemer, som sådan en maskine kunne løse.

  I 2024 udgav den amerikanske standardorganisation NIST de første tre standarder. Firmaer og myndigheder skifter nu til dem, ofte ved at bruge gamle og nye metoder sammen.
---
Post-kvante-kryptografi er kryptering, der er lavet til at være sikker, selv hvis nogen bygger en stærk kvantecomputer.

Hver gang du åbner en sikker hjemmeside eller en VPN, aftaler din enhed og serveren en hemmelig nøgle. Det meste af den aftale bruger metoder som RSA eller elliptiske kurver. De er sikre, fordi visse matematikproblemer er meget svære. Det gælder i hvert fald for almindelige computere. En stor nok kvantecomputer kunne løse de problemer, advarer NIST, og så kunne nutidens nøgler brydes.

> **Tænk på det sådan her:** Din hoveddør har en lås, som ingen almindelig dirk kan åbne. Nogen er ved at bygge en ny slags dirk, der måske kan åbne den om nogle år. Så du skifter til en anden lås nu, en som den nye dirk ikke passer til.

I august 2024 udgav den amerikanske standardorganisation NIST de første tre post-kvante-standarder. To af dem, ML-KEM til at aftale nøgler og ML-DSA til digitale signaturer, hviler på en type matematikproblem, der kaldes lattices (gitre). Den tredje, SLH-DSA, hviler på hashfunktioner. NIST vil fjerne de gamle, sårbare metoder fra sine standarder senest i 2035 og siger, at systemer med høj risiko bør skifte meget før.

Eksperter anbefaler ofte en hybrid: brug en gammel og en ny metode på samme tid. Så skal en angriber bryde begge. De råder også til at bygge systemer, så en metode hurtigt kan skiftes ud. Ny forskning, også forskning lavet med AI, bliver nemlig ved med at teste, hvor svære de her matematikproblemer i virkeligheden er. I slutningen af 2026 fandt forskning med hjælp fra AI et nyt kvanteangreb på lattice-matematikken. Eksperter siger, at det er langt fra at bryde standarderne.

**Hvad betyder det for dig:** Du vil for det meste ikke opdage skiftet, fordi browsere, telefoner og apps klarer det i opdateringer. Men driver du servere, VPN eller software, der signerer filer, er skiftet dit ansvar, og fristerne rykker nærmere.
