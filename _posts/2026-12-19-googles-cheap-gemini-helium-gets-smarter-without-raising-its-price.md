---
title: "Google's cheap Gemini Helium gets smarter without raising its price"
summary: "Google's Gemini Helium costs the same per token as Gemini 4 Hydrogen, but needs fewer tokens for the same work. Also: ChatGPT's voice gets live video while OpenAI finds its researchers miss what Codex decides, Anthropic blocks Claude from parts of AI model research, an EFF extension hides AI answers in search, a leaner local coding model, and how much of a big web collection is now AI-written."
date: 2026-12-19 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "subagent", from: 1, more: ["token", "pre-training"] }
today:
  - { t: "Google's Gemini Helium costs the same as Hydrogen but uses fewer tokens per job.", why: "Anyone paying for AI agents or using Copilot." }
  - { t: "ChatGPT's voice can now see your camera, and OpenAI researchers miss many Codex decisions.", why: "ChatGPT users, and anyone who lets an agent work for them." }
  - { t: "Anthropic will block Claude from work on how AI models are trained and built.", why: "Developers who train their own AI models." }
  - { t: "The EFF released a free extension that hides AI answers in Google and Bing.", why: "Anyone who wants plain search results." }
other_lang_url: /da/2026/12/19/
items:
  - { n: 1, anchor: "gemini-helium", signal: big, tracks: [build, general], min: 2, source: official, number: "Over 40%", number_label: "fewer output tokens than Hydrogen for the same top score", topic: price, why: "You pay per token, so a model that needs fewer tokens makes every agent job cheaper.", do: "When Gemini Helium shows up in Copilot's model picker, compare it on a task you know." }
  - { n: 2, anchor: "openai-live-video-oversight", signal: big, tracks: [build, general], min: 1.5, source: official, topic: agent, why: "AI makes more small choices for you, and even OpenAI's own researchers often miss what it decided." }
  - { n: 3, anchor: "anthropic-research-safeguards", signal: worth, tracks: [build], min: 1.5, source: official, topic: model, why: "Most users will not notice, but people who train AI models get a fence around that work." }
  - { n: 4, anchor: "eff-just-the-links", signal: quick, tracks: [general], min: 0.5, source: official, topic: news, why: "Anyone can now get the AI off switch that Google has promised only to schools." }
  - { n: 5, anchor: "qwen4-pi-adapter", signal: worth, tracks: [build, europe], min: 1.5, source: official, topic: local, why: "Shorter answers with the same result mean a local agent finishes sooner on the same hardware." }
  - { n: 6, anchor: "deja-vu-ai-web-text", signal: worth, tracks: [general, build], min: 1.5, source: official, number: "12.4%", number_label: "of text in a big web collection was AI-written in 2025, by this estimate", topic: research, why: "New models learn more and more from older models, and now there is a way to measure how much." }
---

### 1. Google's cheap Gemini Helium gets smarter without raising its price {#gemini-helium}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">2 min</span></p>
<div class="number"><b>Over 40%</b><span>fewer output tokens than Hydrogen for the same top score</span></div>

<p class="short"><span>The short version</span>Google released Gemini Helium, a fast model for high-volume work. It costs the same per token as Gemini 4 Hydrogen, but it needs fewer tokens to reach the same top score.</p>

Most AI work is not one big question to the smartest model. It is thousands of small jobs, such as sorting mail, reading files and checking pages. Coding agents also split a task among many helpers, called subagents (see Explained). For that kind of work, the cheap and fast model matters most.

On Friday, Google released Gemini Helium for exactly this. It costs the same per token as Gemini 4 Hydrogen, which Google launched in November.

The difference is how much work you get for the money. Google says Helium matches Hydrogen's best score while it writes over 40% fewer output tokens. Since you pay per token, the same answer gets cheaper. On its highest setting, Helium also scores above Hydrogen on Artificial Analysis's index. Artificial Analysis, an independent test group, says Helium matches Claude Opus 5.5 on its index at about a third of the cost per task.

Helium is in the Gemini API and Google AI Studio now. Free users of the Gemini app get it when the app picks it for a prompt. GitHub made it available in Copilot the same day, in VS Code, JetBrains IDEs, Xcode and the Copilot CLI.

But most of the other numbers come from Google's own tests. And on that index, Google says, Helium still scores below the larger frontier models.

<div class="why"><b>Why it matters</b><p>A price list can hide the real price. Two taxis can charge the same per kilometre, and one still costs less because it knows a shorter route. When agents run thousands of small jobs, fewer tokens per job adds up to a smaller bill.</p></div>

<p class="todo"><b>Try it:</b> When Gemini Helium shows up in Copilot's model picker, compare it on a task you know.</p>

Sources: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · <span class="tag tag-official">Official</span> · [blog.google (Hydrogen)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) · <span class="tag tag-official">Official</span> · [github.blog](https://github.blog/changelog/2026-12-18-gemini-helium-in-github-copilot/) · <span class="tag tag-official">Official</span> · [artificialanalysis.ai](https://artificialanalysis.ai/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. ChatGPT's voice now sees live video, and OpenAI finds researchers miss Codex's choices {#openai-live-video-oversight}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>OpenAI's new voice model can listen, talk and watch your camera at the same time. A separate OpenAI study found that its own researchers often do not know what its coding agent decided for them.</p>

#### <span>1 of 2</span> A ChatGPT voice that watches along
Until now, a voice chat with ChatGPT was mostly about sound. GPT-Live-1.2 can listen, speak and see at once. So you can point your phone camera at something, or share your screen, while you talk.

It is the default voice model for paying users, while Free and Go users get a version called Quip. Paying users get video and screen sharing on iOS and Android, and developers get the model in the API. But OpenAI admits it can miss quick movements and misread small text. It may also say you did a step that you skipped.

#### <span>2 of 2</span> People lose track of what Codex decides
OpenAI also measured how well its researchers follow the choices its coding agent Codex makes for them. Codex made 16 times as many research design decisions in November as in April, twice as fast as its use grew.

When researchers answered questions about their own recent sessions, they were unsure what the agent had done 43% of the time. Of the answers they did try, only 45% were right. OpenAI notes that few complaints do not mean good decisions, because people may not know a decision was made.

<div class="why"><b>Why it matters</b><p>Both parts point the same way. AI takes over more of the small steps, first in the lab and now on your phone screen. The faster it works, the easier it is to miss what it decided on your behalf.</p></div>

Sources: [openai.com (GPT-Live-1.2)](https://openai.com/index/introducing-gpt-live-1-2/) · <span class="tag tag-official">Official</span> · [openai.com (oversight study)](https://openai.com/index/human-oversight-of-ai-research/) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. Anthropic will block Claude from parts of the work on building AI models {#anthropic-research-safeguards}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>From its next Opus model, Anthropic will stop Claude from helping with how large language models are trained and built. Blocked requests go to an older Claude model.</p>

Claude can write code, also code for training new AI models. Anthropic now calls that a risk. Better training methods spread fast, and once they are shared, they cannot be taken back.

So from the next Opus model, Claude will block work on pretraining data, tokenizers, model designs, optimizers and scaling, for models of every size. In Anthropic's apps, such a request falls back to an earlier Claude model, and you can see that it happened. API developers can choose the same fallback. Anthropic has also delayed its own next big training run by at least six weeks.

But Anthropic admits the blocks will not be perfect and may flag work it did not mean to block. It also says a safeguard from June weakened answers without telling users, and calls that the wrong choice. Its own research models have no such limits.

<div class="why"><b>Why it matters</b><p>Most users will not notice, because the blocks cover a narrow field. People who train AI models now meet a fence around that work. Anthropic says it wants similar rules by law for all labs, with waits of perhaps 60 to 90 days.</p></div>

Source: [anthropic.com](https://www.anthropic.com/news/expanding-safeguards-ai-research) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. The EFF releases a free extension that hides AI answers in search {#eff-just-the-links}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">½ min</span></p>

The digital rights group EFF released Just the Links, a free browser extension that hides AI summaries in Google and Bing. It works in the big desktop browsers, and in Firefox and Safari on phones. EFF says it collects no data. So anyone can get the off switch that Google has promised only to schools.

Sources: [eff.org](https://www.eff.org/pages/just-links) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/18/eff-calls-on-google-to-let-everyone-turn-off-ai-in-search-launches-an-ai-removing-extension/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### Hugging Face teaches a local coding model to use fewer words {#qwen4-pi-adapter}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Hugging Face released an add-on for the open model Qwen4-35B-A3B. In the Pi coding agent, it gets the same result while it writes fewer tokens.</p>

When a coding agent runs on your own computer, every token takes time. A model that thinks out loud for too long makes the agent slow, even when the answer is right.

Hugging Face trained a small add-on, a LoRA adapter, that teaches the model to work more briefly in the Pi coding agent. On a hard coding test, the model solved 69.3% of tasks on a high effort setting, with or without the adapter. But with the adapter, it used 21% fewer output tokens per solved task than the plain model does on its lowest setting. A merged version runs locally in llama.cpp.

But the score changes are small and could be chance. An earlier version saved more tokens and lost real accuracy, and it was only tested in Pi. The blog names no license, so check the model card first.

<div class="why"><b>Why it matters</b><p>Running AI at home is mostly a question of patience. Shorter answers with the same result mean a local agent finishes sooner on the hardware you already have.</p></div>

Source: [huggingface.co](https://huggingface.co/blog/qwen4-harness-adapters) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### A study estimates that AI wrote 12.4% of a big web collection in 2025 {#deja-vu-ai-web-text}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>12.4%</b><span>of text in a big web collection was AI-written in 2025, by this estimate</span></div>

<p class="short"><span>The short version</span>Two researchers found a way to measure AI text in web data without a detector. They estimate the share grew from 0.2% in 2022 to 12.4% in 2025.</p>

AI models learn from the web, and the web holds more and more AI text. That matters, because a model that learns from other models' output can pick up their habits and errors. But AI detectors are unreliable, as we wrote on 15 December.

So the researchers took another route. They trained the same model further on web pages from 2021 and from 2025. The 2025 version got better at predicting ChatGPT's writing, while its guesses on human text barely changed. The size of that shift works as a meter. In a test where they hid a known share of AI text, the meter landed close to the true value.

They used it on FineWeb, a large public collection of web pages that many models train on. The authors say their numbers agree with an existing detector. But only two researchers did this, and nobody else has checked it yet.

<div class="why"><b>Why it matters</b><p>In this collection, 12.4% of the 2025 text may come from an AI. Each new model then learns a little from older ones, a bit like a copy of a copy. Now there is a way to measure how much.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.28223) · <span class="tag tag-official">Official</span>
{: .sources}
