---
name: feedback-7amai-lessons
description: "Faldgruber fundet under opsætningen af 7am AI (cloud-routines, network secrets, Jekyll, GitHub Pages-certifikat) - gælder også fremtidige cloud-agenter"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e46f3b18-5cc3-4f90-9572-4af7f0591899
  modified: 2026-11-11T21:07:48.457Z
---

Lærdomme fra 7am AI ([[project-7amai]], [[project-7amai-infra]]). De fleste gælder alle Claude cloud-routines, også Gainfully-indholdsagenten.

**Why:** Hver af dem kostede en fejlet testkørsel eller en ødelagt side, før årsagen blev fundet.

**How to apply:** Tjek listen, før en ny cloud-agent eller statisk side sættes op, og når en routine fejler.

1. **Network secrets virker kun gennem proxyen.** Nodes indbyggede `fetch` ignorerer `HTTPS_PROXY` og går uden om proxyen, så nøglen kommer aldrig med (Resend svarede 401 "Missing API Key"). Brug `curl` (eller `NODE_USE_ENV_PROXY=1`) til kald, der skal have en network secret.
2. **Trusted-netværk blokerer almindelige hjemmesider** (cloud-sandboxen kunne ikke nå gainfully.app eller nyhedssider). Agenter der læser nettet, skal have et miljø med **Full** eller **Custom** netværk.
3. **Network secrets kan kun tilføjes, når et miljø redigeres**, ikke ved oprettelse. Kun i web-udgaven (claude.ai/code -> klik miljønavnet over inputfeltet -> Edit -> Add secret), ikke i desktop-appen, fordi miljøer hører til cloud-sessioner. Felter: Name (unikt, ellers er Add grå), Allowed websites (host), Custom header (fx Authorization + prefix Bearer + value = kun nøglen).
4. **Routines får automatisk Google Drive og Claude Docs koblet på** ved oprettelse via API, selv med `mcp_connections: []`. Ryd dem bagefter med `update` + `clear_mcp_connections: true` (eller giv kun de nødvendige).
5. **`grep -P` med unicode (`\x{2014}`) virker ikke i sandboxen** ("code point too large"). Tjek em/en dash med python: `t.count(chr(0x2014))`.
6. **Jekyll skjuler fremtidigt daterede indlæg.** En udgave dateret 07:00, bygget 06:30, kræver `future: true` i `_config.yml`.
7. **GitHub Pages-certifikatet startes ikke, hvis custom domain sættes før DNS er synlig overalt.** Fix: når DNS svarer på 8.8.8.8 og 1.1.1.1, fjern og sæt `cname` igen via API (`PUT repos/<repo>/pages` med `{"cname":null}` og så domænet). Certifikatet kom inden for et minut. Derefter `https_enforced=true`.
8. **Offentligt repo = offentlige commits.** Brug GitHub noreply-mail som git-identitet, og læg aldrig modtager-mail eller nøgler i repoet (de ligger i cloud-miljøet).
9. **Kørsler efter midnat dansk tid laver næste dags udgave** (agenten bruger `TZ=Europe/Copenhagen`). En manuel test efter 00:00 "bruger" dagens udgave, og morgenkørslen springer så over.
10. **GitHub GraphQL er blokeret i cloud-sandboxen** (HTTP 403). `gh pr create/list/merge` bruger GraphQL og fejler; brug REST via `gh api repos/<owner>/<repo>/pulls...` (opret, find med `?state=all&head=<owner>:<branch>`, merge med `PUT .../pulls/<nr>/merge`).
11. **Wrangler laver `.wrangler/cache/` i worker-mappen med konto-ID og kontonavn (indeholder Jespers Gmail).** I et offentligt repo: tilføj `.wrangler/` til .gitignore FØR første `wrangler deploy`. Skete 2026-10-12 i commit b262f3b (fjernet i 81bd8bd, ligger stadig i historikken). På Windows: brug `npx.cmd` (PowerShell blokerer `npx.ps1`).
12. **DNSSEC før navneserver-skift.** Er zonen DNSSEC-signeret hos den gamle udbyder (simply.com viser "Zonen er DNSSEC-signeret"), så slå DNSSEC fra og vent DS-postens TTL ud (7amai.com: 24 t) FØR navneserverne skiftes. Ellers afviser validerende resolvere domænet (side, mail og tilmelding nede). Tjek med DoH: `cloudflare-dns.com/dns-query?name=<domæne>&type=DS`.
13. **Lad aldrig AI'en bygge HTML i hånden ud fra byggeklodser, når Jekyll kan.** Mailen 21/10 mistede afsnittene under `#### <span>1 of 2</span>`, fordi agenten læste linjen under overskriften som en del af den; kramdown gjorde det rigtigt. Nu bygger Jekyll mailen (`/mail/en/`). Generelt: generér output deterministisk fra samme kilde, og lad AI'en kun hente og sende.
14. **GitHub Pages: `site.github.build_revision` virker** (SHA'en for buildet) og kan bruges til at vente på, at en bestemt commit er bygget. Pages-CDN'en har `max-age=600`, men en ny build blev set med det samme med `?v=<tilfældig>`. Ingen Ruby lokalt (Windows): test Liquid ved at pushe sider, der ikke er linket (noindex, `sitemap: false`), og tjek `gh api repos/Repzei/7amai/pages/builds/latest`. Liquid-tip: konstanter med både ' og " laves med `{% capture %}`.
15. **Krøllede parenteser i en Liquid-streng får Pages-buildet til at fejle** (`{{ x | replace: "{n}", y }}` -> "Variable was not properly terminated"). Brug en pladsholder uden `{}` (fx `%n`). Et fejlet build lader den forrige udgave af siden stå live, men indtil fejlen er rettet, fejler alle senere builds (også routinens udgave), så tjek `gh run list --limit 1` efter hvert push. Sket 2/11, rettet efter 5 min.
16. **Agenten er part i sagen: Claude skriver om Anthropic.** 13 af 31 leads (5 af 6 i træk) handlede om Anthropic/Claude, uden at nogen opdagede det før 11/11. Årsagen var interessekonflikten, og Anthropic stod også først i SOURCES og i specialisternes opgaver. Rettet med en hård kontrol i `readability.py` (højst 1 hovedhistorie, lead højst 2 af 7, tæller kun når navnet står blandt overskriftens første 3 ord), ikke kun med en tekst i prompten. Kør nye regler bagud mod alle gamle udgaver før commit. Det fandt to falske positiver: Claude brugt som målestok og dansk genitiv "Anthropics".
17. **Tre Liquid-fælder på Pages** (supplerer 14, sås 12/11): filter-argumenter kan ikke være kæder (`replace_first: a, b | append: c` virker ikke), brug `capture`. `capitalize` sænker resten af ordet ("AWS" bliver "Aws"), brug `slice: 0 | upcase` + resten. Indhold fra en anden samling (`main.content` fra `_explained`) er urenderet markdown, når udgaverne bygges, brug `| markdownify` (Forklaret stod som rå "**" og ">" på alle udgaver til 12/11).
18. **Designpræferencer til 7am AI's sider (Jesper er ordblind, 12/11):** Lexend som skrift, ingen versaler, ingen kursiv og ingen bevægelse, der forstyrrer læsningen (den bevægende sol blev en 3 px streg). Tjek nye designforslag mod listen, før de vises. Mailen forbliver Arial.
19. **Kramdown laver smart quotes i brødtekst, men ikke i titler fra front matter** (16/12), så ' og ’ stod på samme side. Rettet med `kramdown: smart_quotes: "apos,apos,ldquo,rdquo"` i `_config.yml`. Nye typografiske tegn tjekkes både i brødtekst og front matter.
20. **AI-skrevet indhold må ikke foregive et menneske** (16/12): "Vores bud:" og "Redaktørens rækkefølge" blev afvist af kritikeren. Nye skabeloner køres mod slop-listen før brug (hero-tal med lille label stod i 5 af 7 historier).
