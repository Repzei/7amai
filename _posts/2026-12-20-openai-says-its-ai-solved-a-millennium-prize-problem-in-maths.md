---
title: "OpenAI says its AI solved a Millennium Prize problem in maths"
summary: "OpenAI posted an AI-written proof of the Birch and Swinnerton-Dyer conjecture, one of six open $1 million maths problems, but no expert has checked it yet. Also: a backlash against Anthropic's new limits on AI research, a whistleblower on AI in US air traffic, a test that shows the agent software matters, GitHub flags old encryption, Meta's open Muse Glimmer 1.5, and a model that takes notes and closes the book."
date: 2026-12-20 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "birch-and-swinnerton-dyer-conjecture", from: 1, more: ["proof-assistant", "open-weight"] }
today:
  - { t: "OpenAI says its AI proved the main part of a $1 million maths problem.", why: "Anyone curious how far AI maths has come." }
  - { t: "Developers push back on Anthropic's limits on AI research with Claude.", why: "People who use Claude to build or train AI models." }
  - { t: "A US air traffic controller says an AI tool confuses controllers.", why: "Anyone who flies, and anyone who brings AI into critical work." }
  - { t: "A Hugging Face test finds the best coding agents score alike but differ in cost.", why: "Developers who pick a coding agent for open models." }
  - { t: "GitHub's AI Scan now flags weak encryption and encryption to review for quantum safety.", why: "Teams planning for quantum-safe encryption." }
other_lang_url: /da/2026/12/20/
items:
  - { n: 1, anchor: "openai-bsd-rank", signal: big, tracks: [general], min: 2, source: official, number: "$1 million", number_label: "prize for each Millennium problem, if the proof holds", topic: research, why: "If experts accept it, the slow part of maths moves from finding proofs to checking them." }
  - { n: 2, anchor: "anthropic-research-backlash", signal: worth, tracks: [build, general], min: 1.5, source: reported, topic: model, why: "A company that limits what its model helps with sets rules for many developers' work." }
  - { n: 3, anchor: "faa-smart-whistleblower", signal: quick, tracks: [general], min: 0.5, source: reported, topic: news, why: "The push for AI in air traffic control now meets doubt from the people who use it." }
  - { n: 4, anchor: "harness-leaderboard", signal: worth, tracks: [build], min: 1, source: official, topic: agent, why: "When the best agents score almost the same, the cheapest one saves money without losing results." }
  - { n: 5, anchor: "github-ai-scan-crypto", signal: quick, tracks: [build], min: 0.5, source: official, topic: security, why: "Knowing where your encryption sits is the first step towards quantum-safe code." }
  - { n: 6, anchor: "muse-glimmer-1-5", signal: worth, tracks: [build, europe], min: 1, source: official, topic: open, why: "A free model that runs on a home computer can now do real agent work, so your files stay with you." }
  - { n: 7, anchor: "closed-book-thinking", signal: worth, tracks: [build], min: 1.5, source: official, topic: research, why: "Long documents get cheaper to reason over when the model stops rereading what it no longer needs." }
---

### 1. OpenAI says its AI solved a Millennium Prize problem in maths {#openai-bsd-rank}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">2 min</span></p>
<div class="number"><b>$1 million</b><span>prize for each Millennium problem, if the proof holds</span></div>

<p class="short"><span>The short version</span>OpenAI posted papers by its AI that claim a proof of the Birch and Swinnerton-Dyer conjecture, one of the famous Millennium Prize problems. Part of the proof is checked by computer, but no mathematician has confirmed it yet.</p>

In 2000, the Clay Mathematics Institute named seven of the hardest open problems in maths and put $1 million on each. Only one has been solved since. The Birch and Swinnerton-Dyer conjecture is one of the six left (see Explained). It asks a simple-sounding question: for a certain kind of curve, how many solutions in fractions are there?

This weekend, OpenAI added four new papers to its public maths collection. An unnamed internal model wrote them. Together they claim the main statement of the conjecture for every such curve. OpenAI says this settles the problem in the form the prize asks for. The prize's official description, written by Andrew Wiles, names that part as the problem.

It follows other big claims this month. On 13 December, we wrote about OpenAI's claimed proof of the Riemann hypothesis, and soon after it added Beal's conjecture. Across the whole collection, OpenAI says the model got about 4,000 problems and spent three hours of thinking per result on average.

But a claim is not a proof yet. OpenAI checked the main statement in Lean, a program that tests every step. Even so, we found no outside check of these files so far. OpenAI calls its papers "raw research data" and says unchecked parts "could have issues". The papers also leave out a stronger version of the conjecture, which predicts an exact number. Experts usually need months to read a proof like this.

<div class="why"><b>Why it matters</b><p>Mathematicians first stated this conjecture in the early 1960s. If the proof holds, the slow part of maths moves from finding proofs to checking them. Until experts have read it, it remains an impressive claim.</p></div>

Sources: [github.com/openai/math](https://github.com/openai/math/blob/main/history.md) · <span class="tag tag-official">Official</span> · [github.com/openai/math (README)](https://github.com/openai/math) · <span class="tag tag-official">Official</span> · [github.com/openai/math (contents)](https://github.com/openai/math/blob/main/CONTENTS.md#family-386) · <span class="tag tag-official">Official</span> · [github.com/openai/math (Lean scope)](https://github.com/openai/math/blob/main/lean/docs/386.md) · <span class="tag tag-official">Official</span> · [claymath.org](https://www.claymath.org/millennium-problems/) · <span class="tag tag-official">Official</span> · [claymath.org (problem by Wiles)](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. Developers push back on Anthropic's new limits on AI research {#anthropic-research-backlash}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Anthropic's plan to stop Claude helping with how AI models are built met loud criticism. A developer even wrote a free software license that bans only Anthropic.</p>

Yesterday we wrote that Anthropic's next Opus model will refuse work on how large AI models are trained. Anthropic says better training tricks spread fast and could help build dangerous models.

Many developers did not buy it. TechCrunch reports that one engineer made an informal count of 374 responses online, and 291 were against the decision. Epic Games boss Tim Sweeney said it is "absolutely not a safety feature". Critics also point out that Anthropic's own research models have no such limits, which Anthropic confirms. US official David Sacks says Anthropic makes moves against rivals look like safety.

One protest went further. A developer published MITNC, a version of the popular MIT license that lets everyone use the code except Anthropic. It already has 2,700 stars on GitHub. But it is not open source by the usual definition, and the author says it is not legal advice.

<div class="why"><b>Why it matters</b><p>When one company decides what its model may help with, it sets rules for many developers at once. 7am AI is written with Claude, so we report the criticism as plainly as we would for any other firm.</p></div>

Sources: [techcrunch.com](https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/) · <span class="tag tag-reported">Reported</span> · [github.com/the-shop/mitnc](https://github.com/the-shop/mitnc) · <span class="tag tag-official">Official</span> · [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. A US air traffic controller says an AI tool leaves colleagues confused {#faa-smart-whistleblower}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">½ min</span></p>

US air traffic controller Michael Rejent filed a whistleblower report with Congress about an AI tool called SMART. He says its advice clashed with local experts several times this autumn, and calls it "hastily implemented". The head of the FAA wants AI to take over some tasks. So the push for AI in the tower now meets doubt from inside.

Source: [techcrunch.com](https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. A Hugging Face test finds the agent software changes the cost {#harness-leaderboard}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Hugging Face tested 25 coding agents with the same open models. The best ones scored almost the same, so the real difference was cost.</p>

A coding agent is two things. One is the model that thinks. The other is the software around it, which reads files, runs commands and picks the next step. That software is called a harness. Most tests compare models, so it is hard to know how much the harness adds.

Hugging Face's Harness Leaderboard looks at exactly that. It ran 25 harnesses with five open models on two coding tests. The top six solved between 51.7% and 53.6% of tasks, so they were almost tied. Among those six, LM Studio's own harness, Bionic, was the cheapest, at $0.096 per attempt.

But these figures come from LM Studio's own post about the result, and only open models were tested. With a stronger model, the ranking could change.

<div class="why"><b>Why it matters</b><p>Two cars with the same engine can still use different amounts of fuel. When the best agents score this close, picking the cheaper one saves money without losing results.</p></div>

Sources: [lmstudio.ai](https://lmstudio.ai/blog/bionic-harness-leaderboard) · <span class="tag tag-official">Official</span> · [huggingface.co](https://huggingface.co/spaces/harness-hub/harness-leaderboard) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. GitHub's AI Scan now flags encryption that needs a quantum-safe plan {#github-ai-scan-crypto}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">½ min</span></p>

GitHub's AI Scan now warns about weak encryption, and about older encryption to review before a move to quantum-safe methods. It is in public preview for public repositories and paying security customers, and scans use paid credits. GitHub calls it a starting point, not a full list. Still, teams get a first map.

Source: [github.blog](https://github.blog/changelog/2026-12-18-ai-scan-support-for-cryptographic-strength-and-pqc-migration-alerts-public-previ/) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Meta's open Muse Glimmer 1.5 is built to run on a home computer {#muse-glimmer-1-5}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Meta released Muse Glimmer 1.5, a free model that can read text, images and video. A compressed version is meant for home computers with 24 or 32 GB of memory.</p>

Small open models (see Explained) have been good at chat but weak as agents. The first Muse Glimmer scored just 4.4 on DeepSWE, a hard test for coding agents.

Version 1.5 is a big step. Meta says it scores 74.1 on the same test, on a higher effort setting. Artificial Analysis, an independent test group, calls it the best open model under 40 billion parameters. It uses the Apache 2.0 license, so companies may use it freely. Ollama added it on Saturday.

But the 74.1 is Meta's own number. Meta gives no score for the compressed version. The model also writes many more tokens per task than before.

<div class="why"><b>Why it matters</b><p>Until now, real agent work mostly meant paying for a cloud model. A free model that does it on a home computer means your code and files can stay on your own machine.</p></div>

Sources: [huggingface.co](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) · <span class="tag tag-official">Official</span> · [artificialanalysis.ai](https://artificialanalysis.ai/articles) · <span class="tag tag-reported">Reported</span> · [github.com/ollama](https://github.com/ollama/ollama/releases) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### A model that takes notes and closes the book could think much faster {#closed-book-thinking}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Researchers taught AI models to write down the facts they need from a long document and then stop looking at it. By their calculation, the thinking takes a fraction of the usual time.</p>

When an AI model reasons about a long document, every new word it writes looks back at the whole document. That makes long reports, contracts and codebases slow and costly, even after the model has found what it needs.

The researchers changed that. The model first copies the useful facts into short notes. Then the document is hidden, and the model only looks at its notes. Training rewards the model for keeping what the answer needs and for rereading the document less. On the open model Qwen3.6-27B, the calculated writing time was 0.17 times that of normal thinking. Accuracy stayed the same or got better, also on Google's Gemma 4.

But the time is calculated, not measured with a stopwatch on a real server. The code is public, so others can test it.

<div class="why"><b>Why it matters</b><p>A student who takes good notes does not need to reread the whole textbook for each question. If models learn the same habit, long documents get much cheaper to work with.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.28085) · <span class="tag tag-official">Official</span>
{: .sources}
