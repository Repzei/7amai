# Ugeudgaven (7am AI: Weekly / 7am AI: Ugen)

Søndagsmail til dem, der har valgt "kun søndag". Valgt af Jesper 26/12-2026: "Historier med status".
Den samler ugens syv udgaver (søndag til lørdag). **Ingen ny research, ingen nye kilder, ingen nye
påstande.** Alt, der står i ugeudgaven, står allerede i en af de syv udgaver.

Teksten ligger kun i front matter: `_weekly/<søndag>.md` (engelsk) og `_weekly/da/<søndag>.md` (dansk).
Siden og mailen bygges af Jekyll. Overskrifter og kilder hentes fra den oprindelige historie via
`date` + `anchor`, så skriv dem aldrig af. Brug den nyeste fil i `_weekly/` som skabelon.

## UGEUDKAST (lørdag kl. 10 dansk tid)
`<søndag>` er i morgen, `to` er i dag (lørdag), `from` er seks dage før `to`.

1. `git fetch -q origin && git checkout -q -B main origin/main`. Findes `_weekly/<søndag>.md` på main,
   eller en åben PR for `weekly/<søndag>`: stop.
2. Læs hele teksten i ugens udgaver på begge sprog. Mangler en dag, så brug dem, der er. Er der færre
   end fire udgaver: stop, og skriv det.
3. **Vælg op til fem historier** (hellere tre stærke end fem med fyld), i denne rækkefølge:
   1. `signal: big` før `worth`. `quick` kan kun stå under "Også i ugen".
   2. Den, der rammer flest uden for AI-udviklernes verden, vejer tungest.
   3. Ved lighed: den med en Official-kilde.
   Højst to historier om samme `topic`, og højst én om Anthropic/Claude (samme grund som INSTRUCTIONS U3).
4. **Skriv hver historie, så den kan forstås alene.** Læseren har ikke set de daglige udgaver.
   - `text`: højst to korte sætninger. Forbehold må ikke falde ud, når teksten bliver kortere.
   - `status`: én linje om, hvor sagen stod i den seneste udgave, der nævner den. Fx "Foreløbig afgørelse. Meta
     vil anke." eller "Kendes kun fra firmaets egen rapport." Kan noget have ændret sig, så skriv "pr. 26. december".
   - `days` i stedet for `text`: KUN når præcis samme sag (samme lov, produkt eller hændelse) stod i to
     eller flere udgaver og flyttede sig. Samme emne er ikke nok. Nævner udgaverne to navne, så
     antag, at det er to sager. Er du i tvivl, så brug `text`.
   - `title` kun, når originalens overskrift ikke passer til den del, du bruger. `only` viser kun kilder
     med den tekst i linket (til historier, hvor kun en del er relevant).
   - Påstå aldrig en tendens eller sammenhæng, som ingen udgave selv nævner.
5. `tools` ("Hvis du bruger"): 0-3 råd fra ugens "Gør dette", som stadig gælder. Er der ingen, så udelad listen.
6. `coming` ("Kommer"): 0-4 datoer efter `<søndag>`, som står i udgaverne. Omregn UTC til dansk tid i den
   danske (28/12 kl. 23 UTC er natten til 29/12).
7. `also` ("Også i ugen"): højst fem. `note`, når overskriften uden forbehold ville love for meget.
8. Ingen relative tider ("i går", "i denne uge", "i mandags"): de er forkerte om søndagen.
9. Kør `/tmp/wk-venv/bin/python .agent/weekly-check.py <søndag>`, og ret, til den melder OK. Tjekket bruger PyYAML:
   `python3 -m venv /tmp/wk-venv && /tmp/wk-venv/bin/pip install --quiet pyyaml` (kør det først).
10. **Kontrol:** lad en separat agent (Agent-værktøjet) sammenligne hver linje med den historie, den peger
    på, og melde alt, der ikke står dér, eller hvor et forbehold er tabt. Ret. Kildelinks genåbnes ikke:
    det skete i de daglige udgaver.
11. Commit på `weekly/<søndag>`, push, og opret PR med titlen `7am AI Weekly <søndag>: <titel>`. Skriv i
    PR'en: de valgte historier med begrundelse, de største fravalgte, og hvad kontrollen rettede.
    Merge den ikke.

## UGEAFSENDELSE (søndag, sidst i AFSENDELSE)
Kør først A0-A3 for den daglige udgave helt færdig. Fejler ugeudgaven, må det aldrig ramme den daglige.

1. Kun om søndagen (`TZ=Europe/Copenhagen date +%u` er 7). Står `<dato>` i `.agent/sent-weekly.log`: stop.
2. Find PR'en for `weekly/<dato>` (samme kald som A1). Lukket uden
   merge eller ingen PR: spring ugeudgaven over, og skriv det i den afsluttende besked.
3. Kør tjekket FØR merge: åben PR på dens gren (`git fetch -q origin && git checkout -q -B weekly/<dato> origin/weekly/<dato>`),
   merget PR på `main`. Samme venv og kommando som i punkt 9 ovenfor. Fejler det: merge og send intet.
   Er PR'en åben, så merge den (squash). Derefter `git checkout main && git pull`.
4. `bash .agent/fetch-mail.sh <dato> 600 weekly`. Exit 1: send intet.
5. `node .agent/broadcast.mjs weekly-en "$(cat /tmp/weekly-subject.txt)" /tmp/weekly.html /tmp/weekly.txt`
   `node .agent/broadcast.mjs weekly-da "$(cat /tmp/weekly-subject-da.txt)" /tmp/weekly-da.html /tmp/weekly-da.txt`
   Ingen fallback til redaktøren.
6. Lykkes den engelske: tilføj `<dato>` i `.agent/sent-weekly.log`, commit `Ugeudgave sendt <dato>`, push.
