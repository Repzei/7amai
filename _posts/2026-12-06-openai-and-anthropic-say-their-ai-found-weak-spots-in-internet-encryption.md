---
title: "OpenAI and Anthropic say their AI found weak spots in internet encryption"
summary: "Unreleased models at both labs found weaknesses in the math behind some of today's encryption. They call it no immediate threat, but will finish their own switch to new encryption in 2027. Also: MiniMax's cheap giant model, Google's faster live translation, YouTube's AI music cut, a Danish warning on AI at work, a robot model for small boards, and a guard for AI agents."
date: 2026-12-06 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "public-key-cryptography", from: 1, more: ["post-quantum-cryptography", "mixture-of-experts"] }
today:
  - { t: "OpenAI and Anthropic say their AI found weak spots in some internet encryption.", why: "Anyone who logs in, pays or chats online." }
  - { t: "China's MiniMax launched M4, a big model priced far below US rivals.", why: "Developers and firms paying for AI by the word." }
  - { t: "Google's new voice model starts live translation in under two seconds.", why: "Travellers and anyone talking across languages." }
  - { t: "YouTube stops sharing subscription money with fully AI-made songs.", why: "Musicians, and anyone who pays for music." }
  - { t: "Denmark's data watchdog says written AI bans at work are not enough.", why: "Anyone in Europe who handles other people's data at work." }
other_lang_url: /da/2026/12/06/
items:
  - { n: 1, anchor: "ai-crypto-weaknesses", signal: big, tracks: [general, build], min: 1.5, source: official, number: "2027", number_label: "the year both labs aim to finish their own switch to new encryption", topic: security, why: "The labs found cracks in the old math without a quantum computer, so the switch to new locks gets urgent." }
  - { n: 2, anchor: "minimax-m4", signal: worth, tracks: [build, general], min: 1, source: official, topic: price, why: "A near-top model at a fraction of the price makes many agent tasks cheap enough to try.", bars: { title: "Price per million output tokens", rows: [{ l: "MiniMax M4", v: 3, t: "$3.10", hl: true }, { l: "GPT-6.2 Sol", v: 10, t: "$10" }, { l: "Opus 5.5", v: 20, t: "$20" }] } }
  - { n: 3, anchor: "gemini-live-translate", signal: worth, tracks: [general, build], min: 1, source: official, topic: voice, why: "A shorter pause makes a translated chat feel like a real conversation.", do: "Try live translation in the Google Translate app with any headphones." }
  - { n: 4, anchor: "youtube-ai-music", signal: worth, tracks: [general], min: 1, source: official, topic: business, why: "AI songs can still play, but they no longer take a share of the money that pays human artists." }
  - { n: 5, anchor: "datatilsynet-ai", signal: worth, tracks: [europe, general], min: 1, source: official, topic: law, why: "A rule on paper is not a lock, so employers must now show the lock works." }
  - { n: 6, anchor: "ash-robot-model", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "A robot that thinks on its own board keeps working when the network drops.", bars: { title: "Size of the model's weights", rows: [{ l: "π0.5", v: 7, t: "7.47 GB" }, { l: "Ash", v: 3, t: "3.02 GB", hl: true }] } }
  - { n: 7, anchor: "prismguard", signal: worth, tracks: [build], min: 1, source: official, number: "36.58% to 8.26%", number_label: "share of successful attacks on an AI agent, without and with the guard", topic: research, why: "A guard that knows the agent's task can tell a normal step from a hijacked one." }
---

### 1. OpenAI and Anthropic say their AI found weak spots in internet encryption {#ai-crypto-weaknesses}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>2027</b><span>the year both labs aim to finish their own switch to new encryption</span></div>

<p class="short"><span>The short version</span>While testing unreleased AI models, OpenAI and Anthropic found weaknesses in the math behind some of today's encryption. The labs call it no immediate threat, but both will finish their own switch to new encryption in the first half of 2027.</p>

On Wednesday, the US security agency NSA urged a fast move to new encryption, citing discoveries by AI companies. On Saturday, two of those labs said a little more.

While testing unreleased models, researchers at each lab separately found weaknesses in some of the cryptography that protects the internet. The flaws sit "in the underlying mathematics" and have always existed. The new post-quantum standards from the US standards body NIST are not affected, because they rest on different math. Both labs told the US government first and limited access to the findings.

The labs do not say which methods are hit. Cloudflare's CEO, Matthew Prince, wrote that people should assume anything using RSA or elliptic-curve cryptography could be affected, TechCrunch reports. Both are kinds of public-key cryptography (see Explained). 9 tech firms, from Apple to Meta, back a faster switch.

The catch: there are no methods and no list of affected systems, so nobody outside can judge how serious it is. The sociologist Zeynep Tufekci called the reaction a "fake" freakout over "a maybe of a maybe of a maybe squared". Anthropic makes Claude, which writes this newsletter.

<div class="why"><b>Why it matters</b><p>Until now, the big threat to today's encryption was a future quantum computer. The labs say their models found cracks in the old math without one. It is like learning a common lock can be picked, without being shown how: the safe move is to change the locks sooner.</p></div>

Sources: [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. China's MiniMax launches a near-top model at a fraction of rivals' prices {#minimax-m4}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>The Chinese lab MiniMax has launched M4, a very large model that charges $3.10 per million tokens of output. Claude Opus 5.5 charges $20 for the same.</p>

When a firm pays for AI, most of the bill is the text the model writes.

On Thursday, MiniMax launched M4 through its API and coding plans. It is a mixture-of-experts model (see Explained): it has 2.74 trillion parameters, but only a small part works on each word. That keeps it cheap to run. It charges $3.10 per million output tokens, against $10 for OpenAI's GPT-6.2 Sol and $20 for Claude Opus 5.5, according to VentureBeat. MiniMax promises to share the weights "within the next few weeks".

The catch: the test scores are MiniMax's own. On a long coding test, it lands well behind Claude Opus 5.5, VentureBeat reports.

<div class="why"><b>Why it matters</b><p>Not every task needs the best model. When a slightly weaker one costs a fraction as much, agent jobs that were too expensive become worth trying.</p></div>

Sources: [minimax.io](https://minimax.io/blog/m4) · <span class="tag tag-official">Official</span> · [venturebeat.com](https://venturebeat.com/technology/minimax-m4-is-here-a-new-frontier-model-optimized-for-non-nvidia-chips-with-open-weights-to-come) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Google's new voice model starts live translation in under two seconds {#gemini-live-translate}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Google's Gemini 4 Live Translate starts translating speech in under two seconds, not over three. It works in more than 70 languages in the Translate app, with any headphones.</p>

On Tuesday, Google released two voice models. Gemini 4 Live Translate cuts the wait before a translation starts from over three seconds to under two. It is now in the Google Translate app on Android and iOS, and in Google Meet for some paying subscribers. The other model, Gemini 4 Live, is rolling out in the talking assistant in the Gemini app. Google says it starts answering in 0.39 seconds, over three times faster than before. Developers can try both in preview.

The catch: the speed numbers are Google's own, and Google gives no price for developers yet.

<div class="why"><b>Why it matters</b><p>A pause of two seconds feels like someone thinking. A pause of three feels like a bad line. That small gap decides whether people actually use translation in a shop or a taxi.</p></div>

<p class="todo"><b>Try it:</b> Use live translation in the Google Translate app with any pair of headphones.</p>

Source: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. YouTube stops sharing subscription money with fully AI-made songs {#youtube-ai-music}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>YouTube is cutting songs that are fully made by AI out of its subscription payouts. Artists also get a tool that finds songs faking their voice.</p>

When you pay for music on YouTube, the money is shared among the songs people play, so cheap AI songs can take a slice.

On Thursday, YouTube said it is rolling out changes to exclude tracks that are "fully AI" from subscription payouts. Artists who sign up also get voice likeness detection. It scans YouTube for AI songs that copy their singing voice, and the artist decides whether to ask for removal.

The catch: YouTube does not define "fully AI" or give a start date. AI music is not banned, and the change says nothing about ad money, TechCrunch notes.

<div class="why"><b>Why it matters</b><p>Think of a shared tip jar. If bots fill the room, every musician's share shrinks. AI songs can still play on YouTube, but they no longer take from the jar.</p></div>

Sources: [blog.youtube](https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-tracks-from-subscription-payouts/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 5. Denmark's data watchdog says written AI bans at work are not enough {#datatilsynet-ai}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Europe</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Denmark's data protection authority wants employers to stop staff from pasting personal data into public AI tools with technical controls, not only with rules.</p>

Many workplaces have a rule: never put customers' data into a public chatbot. Denmark's Datatilsynet has received a series of breach reports where staff did it anyway, by uploading documents or pasting text.

On 1 December, the authority said written rules are often not enough. Public bodies and firms that handle a lot of personal data should add technical measures. They should also check that those measures work, for example by logging staff use of AI and doing spot checks. Kerteminde municipality allowed one AI tool and banned personal data in it. It was still told that bans alone are generally not enough.

The catch: the authority gives no numbers and no deadline, and this is guidance, not a new law.

<div class="why"><b>Why it matters</b><p>A sign saying "no phones in the exam" is a rule. Collecting the phones at the door is a control. Datatilsynet now expects the second.</p></div>

Source: [datatilsynet.dk](https://www.datatilsynet.dk/presse-og-nyheder/nyhedsarkiv/2026/dec/skaerpet-fokus-paa-utilsigtet-brug-af-personoplysninger-i-ai) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Multiverse shrinks an open robot model to fit on a small board {#ash-robot-model}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>The firm Multiverse Computing has released Ash, a compressed copy of an open robot model. It is less than half the size and runs on a small 8 GB computer.</p>

Many robots use an AI model that sees, understands an instruction and then moves. The open π0.5 model from Physical Intelligence is one. Its weights take 7.47 GB, so it runs out of memory on a small board.

Multiverse compressed it into Ash, whose weights take 3.02 GB. On NVIDIA's 8 GB Jetson Orin Nano Super board, it makes a decision in 230 milliseconds, while the original did not fit at all.

The catch: the tests are Multiverse's own. Ash is free, also for business, only for organisations with less than $20 million in yearly revenue. Larger firms may only use it for non-commercial work.

<div class="why"><b>Why it matters</b><p>A robot that must ask a server in the cloud stops when the Wi-Fi drops. A model small enough to live on the robot's own board keeps it working.</p></div>

Source: [huggingface.co/blog](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### A guard that follows an AI agent's task blocks most hijack attempts {#prismguard}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>36.58% to 8.26%</b><span>share of successful attacks on an AI agent, without and with the guard</span></div>

<p class="short"><span>The short version</span>Researchers built PrismGuard, a guard that keeps track of what an AI agent is trying to do. In one test, it cut successful attacks from 36.58% to 8.26%.</p>

AI agents read emails, web pages and files. Hidden instructions in that text can take over the agent, an attack called prompt injection.

PrismGuard keeps a short summary of the user's goal and what the agent has done so far. Then a small model answers a list of safety questions about the next action in one quick pass. Fixed rules turn the answers into allow or block. Firms can tune it without retraining. On the AgentDojo test with a Qwen3.6 agent, successful attacks fell from 36.58% to 8.26%. The agent kept 89.41% of its usefulness on normal tasks.

The catch: the authors ran the tests themselves, and on a harder test, 15.19% of attacks still got through.

<div class="why"><b>Why it matters</b><p>A bank guard who knows why you came in can spot when you head for the vault. A guard that knows the agent's task can tell a normal step from a hijacked one.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.06137) · <span class="tag tag-official">Official</span>
{: .sources}
