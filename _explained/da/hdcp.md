---
term: "HDCP"
title: "Hvad er HDCP?"
summary: "Det skjulte håndtryk, der afgør, om din skærm må vise en beskyttet film."
date: 2026-12-14
minutes: 2
other_lang_url: /explained/hdcp/
read_more:
  - { label: "Digital Content Protection: HDCP-specifikationer (engelsk)", url: "https://www.digital-cp.com/hdcp-specifications" }
  - { label: "Binary Ninja: Breaking HDCP 2.x, del 1 (engelsk)", url: "https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html" }
short: |
  HDCP er kopibeskyttelse af kablet mellem en enhed og en skærm, fx HDMI eller DisplayPort. Den forhindrer, at nogen aflytter kablet for at kopiere film, tv og musik.

  Før beskyttet video sendes, tjekker den sendende enhed, at skærmen er godkendt. Hver godkendt skærm har en hemmelig nøgle, der beviser det. Lækker nøglen, kan alle bygge en falsk skærm, der består tjekket.
---
HDCP er kopibeskyttelse af kablet mellem en enhed og en skærm. Intel udviklede den til at beskytte film, tv-serier og musik på vej gennem digitale kabler som HDMI og DisplayPort.

> **Tænk på det sådan her:** en dørmand til en lukket fest. Før du kommer ind, viser du et medlemskort, og dørmanden tjekker, at det er ægte. Kun medlemmer ser showet.

Når din bærbare, spillekonsol eller streamingboks vil sende beskyttet video, laver den først et hurtigt håndtryk med skærmen. Skærmen viser et certifikat, en slags digitalt id-kort. Derefter beviser den, at den har den hemmelige nøgle, der hører til id'et.

Kun hvis begge tjek består, sendes videoen. Den rejser krypteret i kablet, så det ikke nytter at aflytte ledningen.

Derfor må den hemmelige nøgle aldrig forlade skærmen. Lækker den, kan alle bygge en boks, der lader som om, den er en godkendt skærm, og modtager videoen ukrypteret.

Organisationen kan spærre et lækket id med en signeret liste, som enhederne tjekker. Men en spærring har en pris: Alle lovlige skærme med samme id ville også holde op med at vise beskyttet video. En sikkerhedsforsker fandt i december 2026 ud af, at listen for HDCP 2.x aldrig havde spærret et eneste id.

**Hvad betyder det for dig:** HDCP er grunden til, at en gammel skærm eller adapter nogle gange nægter at afspille en film. Når nøglerne lækker, bliver låsen svagere for alle. Din egen skærm virker fortsat, medmindre dens nøgle bliver spærret.
