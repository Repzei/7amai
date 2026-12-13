---
title: "OpenAI says its AI proved the Riemann hypothesis, and computer checks pass"
summary: "OpenAI posted AI-written papers that claim proofs of the Riemann hypothesis and the abc conjecture, and an outside computer check says the formal proofs pass. Also: Home Assistant rushes a fix for the orjson holes, Copilot gets fast yes-or-no models, OpenAI misses sales targets and closes self-serve fine-tuning, Qwen4 fine-tuning on free graphics cards, and an agent that plans in hidden notes."
date: 2026-12-13 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "proof-assistant", from: 1, more: ["riemann-hypothesis", "fine-tuning"] }
today:
  - { t: "OpenAI's AI claims proofs of the Riemann hypothesis and abc conjecture; computer checks pass.", why: "Anyone curious whether AI can do real research." }
  - { t: "Home Assistant released a critical update for the orjson holes and cut remote access for old versions.", why: "Everyone who runs a smart home on Home Assistant." }
  - { t: "Copilot got decision models that answer yes-or-no and multiple-choice questions in one pass.", why: "Developers who build agents and scripts." }
  - { t: "OpenAI reportedly missed sales targets, switched off GPT-5 and o3, and closes fine-tuning on Tuesday.", why: "Developers who build on OpenAI's API." }
other_lang_url: /da/2026/12/13/
items:
  - { n: 1, anchor: "openai-riemann-abc", signal: big, tracks: [general], min: 1.5, source: official, number: "145", number_label: "pages in OpenAI's Riemann hypothesis paper", topic: research, why: "If the statements hold, the hard part of AI maths moves from finding proofs to checking what they really say." }
  - { n: 2, anchor: "home-assistant-orjson", signal: big, tracks: [general, build], min: 1.5, source: official, topic: security, why: "A flaw in one small library can reach the smart home in your living room.", do: "Update Home Assistant to 2026.12.2 now, and update Music Assistant and ESPHome if you use them.", steps: { title: "How the flaw reached homes", list: ["orjson gets holes with no fix", "Home Assistant uses orjson for JSON", "Version 2026.12.2 fixes it", "Older versions lose remote access"] } }
  - { n: 3, anchor: "copilot-decision-models", signal: worth, tracks: [build], min: 1, source: official, topic: agent, why: "Small routing questions no longer need a full chat turn, so agents can make many quick choices.", do: "Try copilot -p --decision on a yes-or-no question in one of your scripts." }
  - { n: 4, anchor: "openai-sales-api", signal: worth, tracks: [build, general], min: 1.5, source: reported, number: "42%", number_label: "below target for OpenAI's business sales in November, WSJ reports", topic: business, why: "Building on one lab's models means living with its business plans and its shutdown dates.", do: "Save fine-tuning job records, checkpoints and file IDs before Tuesday 15 December." }
  - { n: 5, anchor: "unsloth-qwen4-kaggle", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "Teaching a strong open model your own data no longer needs rented hardware.", do: "Update to Unsloth v0.1.934-beta and try Qwen4 training in a free Kaggle notebook.", tiles: [{ n: "8.8 seconds", t: "per training step on 22 GB cards, down from 12.6" }] }
  - { n: 6, anchor: "plar-hidden-planning", signal: worth, tracks: [general], min: 1, source: official, topic: research, why: "Agents that plan in short hidden notes can be cheaper and still smarter than ones that write everything out.", bars: { title: "Hard unseen puzzles solved", max: 100, rows: [{ l: "Hidden notes", v: 60, t: "60%", hl: true }, { l: "Moves only", v: 49, t: "49%" }, { l: "Written out", v: 32, t: "32%" }] } }
---

### 1. OpenAI says its AI proved the Riemann hypothesis, and computer checks pass {#openai-riemann-abc}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>145</b><span>pages in OpenAI's Riemann hypothesis paper</span></div>

<p class="short"><span>The short version</span>OpenAI posted new papers by its AI that claim proofs of the Riemann hypothesis and the abc conjecture. An outside computer check says the formal proofs pass, but no mathematician has confirmed them yet.</p>

The Riemann hypothesis, about how prime numbers are spread out, has been open since 1859 (see Explained). The abc conjecture is another big open problem, about adding whole numbers.

On Saturday, OpenAI added twelve papers by an unnamed internal model to its public maths collection. One paper, 145 pages long, claims a broader version of the Riemann hypothesis that covers every number field, and with it the classic one. Another gives an explicit bound in the abc conjecture. Both come with proofs written in Lean, a program that checks every step (see Explained).

A verification page hosted at MIT ran those Lean proofs through several independent checkers. Its verdict on Saturday evening: "all pass". The page does not name who ran it.

The catch is what the check covers. Whether the Lean statements say what the papers claim "is a separate question", the page says. OpenAI itself calls the papers "raw research data".

On 7 December, Levent Alpöge, a mathematician at Anthropic, said he and a colleague used Claude on several of the same problems. 7am AI is written with Claude, so we treat both as claims until experts have checked them.

<div class="why"><b>Why it matters</b><p>It is like a building inspector who confirms every bolt is tight, while nobody has yet checked that it is the building on the drawing. If the statements hold, the hard part of AI maths moves from finding proofs to checking what they really say.</p></div>

Sources: [github.com/openai/math](https://github.com/openai/math/blob/main/history.md) · <span class="tag tag-official">Official</span> · [github.com/openai/math (Lean scope)](https://github.com/openai/math/blob/main/lean/docs/384.md) · <span class="tag tag-official">Official</span> · [math.mit.edu](https://math.mit.edu/~drew/erh/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. Home Assistant rushes out a fix for the orjson holes {#home-assistant-orjson}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Home Assistant, the popular smart-home software, released a critical update because of the orjson security holes. Older versions have lost remote access through Home Assistant Link until you update.</p>

Yesterday we wrote about orjson, a Python library with serious security holes and no fix. Home Assistant, which runs lights, locks and heating in many homes, uses it.

On Friday, its team released version 2026.12.2 and called it a critical security update. Nabu Casa, the company behind Home Assistant's cloud service, then switched off remote access through Home Assistant Link for version 2026.12.1 and older.

The catch: the team sees no evidence that anyone has used the holes. But away from home, you may not reach your system until you update. Your Nabu Casa account can turn remote access back on briefly for the update.

<div class="why"><b>Why it matters</b><p>It is like a lock maker's recall that reaches your front door, even though you only bought an alarm system. A flaw in one small library, deep inside other software, can end up in your living room.</p></div>

<p class="todo"><b>Do this:</b> Update Home Assistant to 2026.12.2 now (Settings, the menu at the top right, Check for updates). Update Music Assistant and ESPHome too, if you use them.</p>

Source: [home-assistant.io](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. Copilot gets fast models that only answer yes, no or multiple choice {#copilot-decision-models}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>GitHub Copilot now has "decision models", which answer yes-or-no, multiple-choice and scoring questions in one pass. They are for agents and scripts that need quick choices, not a conversation.</p>

Many steps in an agent are small choices, like which tool fits or whether an issue needs escalation. Still, they often go through a full chat turn.

The new models give a probability for each answer in a single pass. In the Copilot SDK, you can ask up to 32 questions about the same text in one request. On the command line, `copilot -p --decision` reads text you pipe in and returns short text or JSONL for scripts.

The catch: it is a public preview, GitHub lists no price, and the models do not show up in the normal model picker.

<div class="why"><b>Why it matters</b><p>It is like a receptionist who answers "which department?" so the expert does not have to. Agents can make many small choices quickly and save the big model for the hard parts.</p></div>

<p class="todo"><b>Try it:</b> Run `copilot -p --decision` on a yes-or-no question in one of your scripts, such as whether a log shows an error.</p>

Source: [github.blog](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. OpenAI misses sales targets and shuts down old models in its API {#openai-sales-api}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>42%</b><span>below target for OpenAI's business sales in November, WSJ reports</span></div>

<p class="short"><span>The short version</span>OpenAI missed most of its November sales targets, the Wall Street Journal reports. Separately, its API switched off GPT-5 and o3, and self-serve fine-tuning closes on Tuesday.</p>

#### <span>1 of 2</span> Sales grow slower than planned
Last Monday we wrote that OpenAI's revenue had stalled. Now the WSJ, as summarised by TechCrunch, adds details: sales to businesses came in 42% below target in November. Spending by big customers such as GitHub and Jane Street fell sharply. Earlier price cuts and a weak welcome for GPT-6.2 are named as possible reasons. "Clearly, there was stuff people didn't like about 6.2," Sam Altman said. OpenAI reportedly hopes GPT-6.3 Astra, released on Friday, can turn things around.

#### <span>2 of 2</span> Old models switched off, fine-tuning closes
On Friday, OpenAI's API stopped serving GPT-5, o3 and their smaller and pro versions. OpenAI announced this in June and points to the GPT-6 family instead. On Tuesday 15 December, self-serve fine-tuning (see Explained) stops taking new jobs. After that, you cannot see job status or history. Models you already trained keep working until their base model shuts down.

The shutdowns were planned months ago, so they are not a reaction to the sales numbers.

<div class="why"><b>Why it matters</b><p>Building on one lab's models is like renting in a building where the landlord sets the moving dates. Models can disappear on a date set months ago, and a lab under pressure wants you on its newest model.</p></div>

<p class="todo"><b>Do this:</b> If you have fine-tuned OpenAI models, save your job records, checkpoints and file IDs before Tuesday 15 December.</p>

Sources: [techcrunch.com](https://techcrunch.com/2026/12/12/openai-reportedly-sees-major-revenue-slowdown/) · <span class="tag tag-reported">Reported</span> · [developers.openai.com](https://developers.openai.com/api/docs/deprecations) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Unsloth lets you fine-tune Qwen4 on Kaggle's free graphics cards {#unsloth-qwen4-kaggle}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Unsloth, a free tool for training open models, can now fine-tune Alibaba's Qwen4-35B-A3B on the two free graphics cards Kaggle offers. Before, it crashed while loading.</p>

Fine-tuning a model this size usually means renting a big graphics card.

With Unsloth's new beta, Qwen4 trains on Kaggle's two free T4 cards instead of crashing. Training also got faster. On 22 GB cards, spare memory now holds parts of the model that used to stream from normal memory. A step takes 8.8 seconds, down from 12.6.

The catch: these are beta releases, and the speed numbers are Unsloth's own.

<div class="why"><b>Why it matters</b><p>It is like tailoring a suit at home instead of paying a shop. You can teach a strong open model your own data without renting hardware.</p></div>

<p class="todo"><b>Try it:</b> Update to Unsloth v0.1.934-beta and try Qwen4 training in a free Kaggle notebook.</p>

Source: [github.com/unslothai](https://github.com/unslothai/unsloth/releases) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### An AI agent that plans in short hidden notes solves more puzzles {#plar-hidden-planning}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Researchers taught a small AI to plan puzzle moves in a few hidden notes instead of long written reasoning. It solved more hard puzzles while writing far less.</p>

AI agents do better when they reason before each move, but writing it out costs thousands of tokens. Hidden reasoning in a few internal slots is cheaper, but models tend to ignore it.

In puzzles, a perfect solver knows the best plan. So the researchers trained each hidden slot to predict the board after the next planned move. The agent learns to look ahead.

A small model with 10 hidden notes per move solved 60% of hard puzzles it had not seen. The same model trained only to pick moves solved 49%. A version that wrote out 486 tokens per move solved only 32%.

The catch: it only works where a perfect solver exists, such as puzzles and games.

<div class="why"><b>Why it matters</b><p>It is like a chess player who sees the next moves in their head instead of writing every option on paper. Agents that plan in short hidden notes can be cheaper and still smarter.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.15943) · <span class="tag tag-official">Official</span>
{: .sources}
