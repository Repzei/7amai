---
name: project-7amai-infra
description: "7am AI teknik og drift - repo, Jekyll/GitHub Pages, cloud-routine og miljø (ID'er), Resend, DNS hos Cloudflare (domæne registreret hos simply.com), og hvordan man ændrer det"
metadata:
  node_type: memory
  type: project
  originSessionId: 712fb2ba-fe1d-4c8d-8477-986d5aaa8322
  modified: 2026-11-23T21:05:23.051Z
---

# 7am AI: teknik og drift

Formål og beslutninger: [[project-7amai]]. Faldgruber: [[feedback-7amai-lessons]].

## Repo og side
- GitHub: `Repzei/7amai` (OFFENTLIGT, fordi GitHub Pages kun er gratis sådan). Commits med GitHub noreply-mail (`<id>+Repzei@users.noreply.github.com`), aldrig Gmail.
- Lokalt: `C:/Users/havnd/.claude/projects/MitProjekt/7amai`. Projektinstruktioner i `CLAUDE.md`, memory-kopi i `.claude-memory/`.
- Jekyll på GitHub Pages fra `main` (ingen build-script). **Engelsk hovedudgave** = `_posts/<dato>-<slug>.md` (URL `/<åååå>/<mm>/<dd>/`, feed `/feed.xml`). **Dansk** = samlingen `_da/` (URL `/da/...`, feed `/feed/da.xml`, forside `da/index.html`). Tekster pr. sprog i `_data/i18n.yml`. Front matter: `reviewed` (styrer AI-mærkning), `other_lang_url`, `items` (anker/signal/spor pr. historie). `_layouts/default.html` (SVG-logo, Google Fonts Schibsted Grotesk + Newsreader, style.css?v=byggetid mod cache) + `issue.html` (sticky horisont-læselinje, legend for kildemærker), `assets/style.css` (First Light-tokens, lys = morgen, mørk = nat), `assets/favicon.svg`, `assets/logo-mail.png` (96 px PNG til mails; Gmail viser ikke SVG). Plugins: jekyll-feed, jekyll-redirect-from (de to første danske udgaver sender videre fra deres gamle adresser).
- `_config.yml`: `url: https://7amai.com`, `baseurl: ""`, `future: true` (påkrævet), permalink `/:year/:month/:day/`, `exclude` README.md og CLAUDE.md.
- Domæne: købt hos simply.com. **DNS hos Cloudflare fra 2026-10-14** (zone Active; Email Routing privacy@ -> Gmail; 11 records inkl. rsend CNAME) (navneservere frida.ns.cloudflare.com + guss.ns.cloudflare.com; alle linjer "DNS only", ikke proxied, så GitHub Pages styrer HTTPS). Linjer (genskabt hos Cloudflare): A @ -> 185.199.108.153 / .109 / .110 / .111.153, CNAME www -> repzei.github.io, plus Resends DNS-linjer. HTTPS: Let's Encrypt via GitHub, fornyes automatisk, "Enforce HTTPS" slået til.

## Agenten
- `.agent/INSTRUCTIONS.md` = hele processen (læses af routinen hver gang; ret her for at ændre adfærd).
- `.agent/SOURCES.md` = kildeliste, `_layouts/email.html` + `mail/` = den endelige mail (bygget af Jekyll, hentes af `.agent/fetch-mail.sh`), `.agent/send-mail.mjs` = afsendelse via curl til Resend, `.agent/sent.log` = datoer der er sendt (idempotens: findes udgave men ikke i sent.log -> send kun).
- `.agent/guard.mjs`: konstant `SEND_TIME = '06:00'` (22/12; før 07:00), testet 05:59/06:01 vinter og sommer.
- Hukommelse: agenten læser de 5 seneste `_posts` (ingen gentagelser, "Opfølgning"-sektion).

## Cloud-routines og miljø
- **Udkast-model fra 2026-10-15: Opus 5.5** (Jesper valgte kvalitet frem for forbrug) med allowed_tools inkl. `Agent` til fire parallelle research-specialister. Afsendelse kører stadig Sonnet 5.5 (mekanisk).
- **Udkast:** "7am AI · udkast", id `trig_01UdzqNcTDciDH39dndFmm6U`, cron `30 2 * * *` UTC fra 2026-12-22 (04:30 sommer / 03:30 vinter; 2026-10-15 til 12-21: `30 3 * * *`; før: `0 4 * * *`). Kørslen tager ca. 12 min. INGEN udkast-mail fra 2026-10-15 (Jesper er sjældent oppe; godkender kun via PR). Research, EN + DA, PR på `issue/<dato>`.
- **Afsendelse:** "7am AI · afsendelse kl. 6", id `trig_01YSVgMBzR1gFKyWPqKPLgw4`, cron `0 4,5 * * *` UTC (alle 7 dage fra 2026-12-22; før `0 5,6 * * *`); agenten stopper straks, hvis klokken ikke er 06 dansk tid (rammer kl. 6 i både sommer- og vintertid). Afsendelsen starter ca. 7 min efter cron. PR merget af Jesper = `reviewed: true`; ellers merger agenten selv og udgaven er AI-mærket. Sender endelig mail, logger i sent.log.
- **Sen afsendelse (23/11):** "7am AI · SEN AFSENDELSE (manuel)", id `trig_01Q3PE3a3r5iq5tdubryGGxm`, deaktiveret, startes kun manuelt, når dagens udgave mangler, kl. 06 eller senere (INSTRUCTIONS A0). Kør udkastet først, hvis der ingen PR er. Workeren afviser dobbelt broadcast (D1-tabellen `sends`).
- **Alarm (23/11, flyttet 22/12):** cron `30 4,5 * * *` i `7amai-signup`, gør kun noget kl. 06 dansk tid (mail kl. 06:30; før 07:30); secret `ALERT_TO`. Dashboard 7amai-stats: "Sådan virker det" viser 04:30/06:00/06:30. Kører uden om Claude. Ugegrænsen (Pro) nulstilles mandag kl. 07 UTC og stopper ALLE routines, når den er brugt op.
- **Test:** "7am AI · TEST udkast (manuel)", id `trig_01AXHWRTQU7esucVQbPwfkSW`, deaktiveret; køres manuelt. Prompten med `DATO-OVERRIDE: ÅÅÅÅ-MM-DD` springer weekend/klokkeslæt over og sætter [TEST] i mailemner.
- Alle: Sonnet 5.5, ingen connectors (ryd dem efter hver create/update).
- Miljø: "7am-ai", id `env_01CanacjFNnL3tfRTKUqMifC` (separat fra Gainfully-agentens Default-miljø). Netværk **Full**. Env-variabler `NEWSLETTER_TO` (Jespers Gmail) og `NEWSLETTER_FROM` (`7am AI <brief@7amai.com>`). Resend-nøglen er en **network secret** (Bearer, host api.resend.com): proxyen sætter den på, agenten kan aldrig læse den.
- Ændr routinen med schedule-skill / RemoteTrigger (`update`, `run`, `list_runs`, `get_run_log`). Slet kun via claude.ai/code/routines.

## Resend
- Domæne 7amai.com verificeret (region Ireland, eu-west-1). API-nøgle "7am-ai-routine": kun Sending access, kun 7amai.com.

