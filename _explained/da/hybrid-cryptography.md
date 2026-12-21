---
term: "Hybrid kryptering"
title: "Hvad er hybrid kryptering?"
summary: "Hvorfor firmaer låser data med en gammel og en ny metode på samme tid."
date: 2026-12-21
minutes: 2
other_lang_url: /explained/hybrid-cryptography/
read_more:
  - { label: "IETF: Hybrid nøgleudveksling i TLS 1.3 (engelsk)", url: "https://datatracker.ietf.org/doc/draft-ietf-tls-hybrid-design/" }
  - { label: "Microsoft: Accelerating the transition to stronger cryptography (engelsk)", url: "https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/" }
short: |
  Hybrid kryptering betyder, at man bruger to krypteringsmetoder på én gang, som regel en gammel, gennemtestet metode og en ny post-kvante-metode. Hemmeligheden er sikker, så længe mindst én af dem holder.

  Det er et sikkerhedsnet under skiftet til ny kryptering. Dukker der en fejl op i den nye metode, beskytter den gamle dig stadig, og omvendt.
---
Hybrid kryptering betyder, at man beskytter den samme hemmelighed med to (eller flere) metoder på samme tid, hver bygget på forskellig matematik.

I dag parrer man som regel en klassisk metode, fx elliptiske kurver, med en ny post-kvante-metode. Den klassiske er testet i årtier. Den nye skal kunne modstå kvantecomputere, men den er ung. Når man bruger begge, behøver man ikke satse alt på den ene.

> **Tænk på det sådan her:** Du sætter to forskellige låse på din dør fra to forskellige fabrikanter. En indbrudstyv, der lærer at dirke den ene, står stadig over for den anden. Du taber kun, hvis begge bliver brudt.

På internettet bruges det mest, når din browser og en sikker hjemmeside aftaler en nøgle. Din enhed og serveren kører begge metoder og blander de to resultater til én nøgle. Internettets standardorganisation IETF beskriver det for TLS 1.3, protokollen bag hængelåsen i din browser. Reglen er enkel: nøglen er sikker, så længe mindst én af metoderne ikke er brudt.

Prisen er lille. Beskederne bliver lidt større, og computeren arbejder lidt mere. Til gengæld kan firmaer skifte til nye metoder nu uden at stole helt på dem endnu. Microsoft bruger den metode i sit skift til post-kvante-kryptering og påpeger, at hybrider gør det lettere at udskifte en metode senere, når standarderne ændrer sig.

**Hvad betyder det for dig:** Du ser det sjældent, fordi browsere og apps klarer det i baggrunden. Men det er grunden til, at skiftet til ny kryptering kan ske hurtigt uden at gøre noget mindre sikkert. Svigter den ene lås, holder den anden stadig.
