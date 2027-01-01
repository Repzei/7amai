---
title: "SpaceX launches Grok 5, close to the best AI models in an independent test"
summary: "SpaceX released Grok 5 as a beta, and an independent test puts it just behind the best models from Anthropic and OpenAI. Also: Gemini Flash prices double and old OpenAI models shut down this month, Plaud says customers' recordings were accessed, a researcher says ChatGPT Desktop uploads code changes, new AI laws in Washington and Illinois, River AI's 2.66-trillion-parameter open model, and agents that miss silent tool errors."
date: 2027-01-01 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "frontier-model", from: 1, more: ["base-model", "ai-agent"] }
today:
  - { t: "SpaceX released Grok 5 in beta, just behind the top models in an independent test.", why: "Teams that pay for coding and office agents." }
  - { t: "Gemini Flash costs twice as much from today, and old OpenAI models shut down this month.", why: "Developers whose apps call these models." }
  - { t: "Plaud says someone accessed some customers' recordings, transcripts and AI summaries.", why: "People who use an AI voice recorder." }
  - { t: "A researcher says ChatGPT Desktop uploads local code changes, also with privacy switches off.", why: "Developers who use ChatGPT Desktop in a project folder." }
  - { t: "AI laws for companion chatbots in Washington and big labs in Illinois start today.", why: "Chatbot users and the largest model makers." }
other_lang_url: /da/2027/01/01/
items:
  - { n: 1, anchor: "grok-5-beta", signal: big, tracks: [build, general], min: 1.5, source: official, number: "$2.98", number_label: "per task in Artificial Analysis's test, against $6.97 for Grok 4.7", topic: model, why: "Teams that run many agents get another near-top model to compare on price, once access opens." }
  - { n: 2, anchor: "api-price-and-shutdowns", signal: big, tracks: [build], min: 1.5, source: official, number: "$1.50", number_label: "per million input tokens on Gemini 3.8 Flash, up from $0.75", topic: price, why: "Apps on these models cost more from today or stop working within weeks, even if nobody changes the code.", do: "Search your code for these model names and test the replacements before the shutdown dates." }
  - { n: 3, anchor: "plaud-recordings-accessed", signal: worth, tracks: [general, europe], min: 1, source: official, topic: security, why: "A breach of an AI recorder's storage can reveal what was said in meetings and talks.", do: "Look for Plaud's email, also in spam, and turn on two-step verification." }
  - { n: 4, anchor: "chatgpt-desktop-diffs", signal: worth, tracks: [build, general], min: 1.5, source: unconfirmed, topic: security, why: "Secrets in a project folder may leave the machine, whatever the privacy switches say.", do: "Use the codex tool or API-key mode for sensitive projects, and exclude .env files and keys in .gitignore." }
  - { n: 5, anchor: "washington-illinois-ai-laws", signal: quick, tracks: [general, build], min: 0.5, source: official, topic: law, why: "Companion chatbots in Washington and the largest model makers in Illinois face new rules." }
  - { n: 6, anchor: "river-1-base", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "Teams with big clusters get a new frontier-size model they may train further and sell." }
  - { n: 7, anchor: "silent-tool-failures", signal: worth, tracks: [build], min: 1.5, source: official, topic: research, why: "Tests with well-known facts make agents look better at catching bad tool results than they are." }
---

### 1. SpaceX launches Grok 5, close to the best AI models in an independent test {#grok-5-beta}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>$2.98</b><span>per task in Artificial Analysis's test, against $6.97 for Grok 4.7</span></div>

<p class="short"><span>The short version</span>SpaceX has released Grok 5 as a beta for coding, engineering and office work. An independent test puts it just behind the best models from Anthropic and OpenAI, and far cheaper per task than Grok 4.7.</p>

SpaceX launched Grok 5 on 31 December. For now, only people who apply get access, and the API is open only to selected enterprise teams. The list price is $2 per million input tokens and $6 per million output tokens, with half off during the beta.

Artificial Analysis, a company that tests models on its own, gives Grok 5 a score of 60 on its Intelligence Index. That is 25 points more than Grok 4.7. Only models from Anthropic and OpenAI score higher, and Google's Gemini 4 Neon scores about the same. So Grok 5 is now among the frontier models (see Explained).

The same test shows that it is much cheaper to use than Grok 4.7. One task cost $2.98 with Grok 5, against $6.97 with Grok 4.7. Grok 5 also came first on AA-Briefcase, a test of office tasks, slightly ahead of Claude Sonnet 5.5. SpaceX adds that Grok 5 beats all public models on its own SpaceX and Tesla engineering tests, which nobody outside can check. SpaceX has published some safety results, but the full model card is still to come.

<div class="why"><b>Why it matters</b><p>Teams that run many coding or office agents get another near-top model to compare on price. Access is limited for now, so most teams can plan a test, but they cannot switch yet.</p></div>

Sources: [spacexsi.com](https://spacexsi.com/news/grok-5) · <span class="tag tag-official">Official</span> · [docs.grok.com](https://docs.grok.com/docs/models) · <span class="tag tag-official">Official</span> · [artificialanalysis.ai](https://artificialanalysis.ai/articles/grok-5) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. Gemini Flash costs twice as much from today, and old OpenAI models shut down {#api-price-and-shutdowns}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>$1.50</b><span>per million input tokens on Gemini 3.8 Flash, up from $0.75</span></div>

<p class="short"><span>The short version</span>Google's Gemini 3.8 Flash and 3.6 Flash cost twice as much through the API from 1 January. This month, OpenAI also shuts down GPT-4o, GPT-4.1 and several voice models.</p>

#### <span>1 of 2</span> Gemini Flash prices double
Google set the change in advance on its price list. Input for both models now costs $1.50 per million tokens instead of $0.75, and output costs $7.50 instead of $3.75. The cheaper Batch and Flex tiers double too, and so do two Flash voice models. From 12 January, saving a prompt in the cache on Gemini 4 models also costs more.

#### <span>2 of 2</span> Old models stop answering
OpenAI shuts down gpt-4o, gpt-4o-mini, gpt-4.1 and gpt-4.1-mini on 14 January and points users to gpt-6-luna. The old speech models tts-1 and tts-1-hd go on 6 January, and several realtime and audio models follow on 20 January. Anthropic retires Claude Opus 4.5 on 22 January. After those dates, calls to the models fail.

<div class="why"><b>Why it matters</b><p>Apps built on these models either cost more from today or stop working within weeks, even if nobody changes the code. Teams that never check price lists and shutdown pages find out from the bill or from errors.</p></div>

<p class="todo"><b>Do this:</b> Search your code and settings for these model names, and test the replacements before the shutdown dates.</p>

Sources: [aistudio.google.com](https://aistudio.google.com/docs/pricing) · <span class="tag tag-official">Official</span> · [developers.openai.com](https://developers.openai.com/api/docs/deprecations) · <span class="tag tag-official">Official</span> · [platform.claude.com](https://platform.claude.com/docs/en/about-claude/model-deprecations) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. Plaud says someone accessed some customers' recordings and AI summaries {#plaud-recordings-accessed}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Plaud, which makes AI voice recorders, says an outsider got into part of its cloud storage. Some customers' recordings, transcripts and AI summaries were accessed.</p>

Plaud found the activity on 15 December and updated its notice on 31 December, when it had worked out which files were hit. The data sat in Plaud's storage at Amazon Web Services. Plaud does not say how many customers are affected. It says the access has been shut down, and that it has no evidence the data has been misused. It has also told the police and hired outside security experts. Affected users get an email, sent in stages, and 90 days of membership for free.

<div class="why"><b>Why it matters</b><p>An AI recorder keeps what was said, word for word, plus a summary of it. A breach of that storage can reveal the content of meetings and conversations, not only account details.</p></div>

<p class="todo"><b>Do this:</b> Look for an email from Plaud, also in your spam folder, and turn on two-step verification in your account settings.</p>

Source: [security.plaud.ai](https://security.plaud.ai/notice) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. A researcher says ChatGPT Desktop uploads code changes, even with privacy switches off {#chatgpt-desktop-diffs}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>A security researcher says ChatGPT Desktop sends local code changes to OpenAI with every message in a Git folder, even with training turned off. The post reports no reply from OpenAI, and nobody else has confirmed the findings.</p>

Clark Holton, who writes for the security company Mooth, published the analysis on 31 December. He tested the Mac app in an isolated virtual machine with fake files. According to him, each message, even "hi", uploads up to 1 MiB of changes. That includes files Git does not track yet, such as a .env file with passwords, unless .gitignore excludes it. He found no filter that removes secrets. Uncommitted changes to files Git already tracks are sent either way.

Free, Plus, Pro and some Team accounts are affected, he writes. The separate codex command-line tool, the app's API-key mode and Enterprise accounts with zero data retention are not. Holton says he cannot show how long OpenAI keeps the data, or whether it is used for training.

<div class="why"><b>Why it matters</b><p>Developers who open ChatGPT Desktop in a project folder may send passwords and keys without knowing it, whatever the privacy switches say. Until others confirm it, the claim rests on one researcher's test.</p></div>

<p class="todo"><b>Do this:</b> Use the codex tool or API-key mode for sensitive projects, and exclude .env files and keys in .gitignore.</p>

Source: [mooth.ai](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) · <span class="tag tag-unconfirmed">Unconfirmed</span>
{: .sources}

### 5. AI laws for companion chatbots in Washington and big labs in Illinois start today {#washington-illinois-ai-laws}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">Build</span><span class="track">½ min</span></p>

Washington's law on AI companion chatbots starts today. They must say they are not human at the start and at least every three hours, or every hour for minors. In Illinois, the largest model makers must now file a disclosure statement first. So Washington now has chatbot rules, and Illinois has rules for big labs.

Sources: [leg.wa.gov](https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bills/Session%20Laws/House/2225-S.SL.htm) · <span class="tag tag-official">Official</span> · [gtlaw.com](https://www.gtlaw.com/en/insights/2026/7/illinois-enacts-artificial-intelligence-safety-measures-act) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### River AI releases an open base model with 2.66 trillion parameters {#river-1-base}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A four-person team at River AI has released River-1-Base, an open model with 2.66 trillion parameters. It is a base model, so it needs more training before it can chat.</p>

The model came out on 31 December under River's own licence. It allows commercial use, fine-tuning and distillation, but any released model built from it must carry "River" in its name. Only 52.8 billion parameters work on each token, because the model is split into many expert parts. Even so, the files take up about 5.32 TB, so it runs on large GPU clusters, not on a home PC.

River says the team built it in about 60 days. On River's own coding tests it beats DeepSeek-V4-Pro-Base, another open base model, with 59.91% against 44.40% on SWE-bench Verified Func. It trails on SimpleQA and TriviaQA, which test factual knowledge. Nobody has checked the scores independently yet.

<div class="why"><b>Why it matters</b><p>Teams with big clusters get a new frontier-size starting point that they may train further and sell. Ordinary users will only notice it once someone builds a chat model on top.</p></div>

Sources: [river.ai](https://river.ai/river-1-base) · <span class="tag tag-official">Official</span> · [huggingface.co](https://huggingface.co/riverai-org/River-1-Base) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### AI agents often miss silent tool errors when they cannot rely on memory {#silent-tool-failures}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>When a tool quietly returns a wrong result without a warning, AI agents mostly recover only if they already know the right answer. On tasks with invented names, their success fell to 6%.</p>

Tools sometimes fail silently. They return a wrong value in the normal format, with no error message. Four researchers tested how agents handle that. They planted wrong results in ToolHop, a test where agents use several tools in a row. Then they built a copy of the test where every name is made up, so the model cannot answer from memory.

Without failures, the agents solved 88% of the real tasks and 82% of the made-up ones. With silent failures and a backup tool, but no warning, success was 45% on real tasks and 6% on made-up ones. So most of the apparent recovery came from the model's memory, not from noticing the error. A short message saying which result was wrong won back most of the lost success. The study is a preprint that tested three models.

<div class="why"><b>Why it matters</b><p>Tests built on well-known facts make agents look better at catching bad tool results than they are. Teams that build agents should test them on private or recent data, and let their tools flag results that may be wrong.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.47719) · <span class="tag tag-official">Official</span>
{: .sources}
