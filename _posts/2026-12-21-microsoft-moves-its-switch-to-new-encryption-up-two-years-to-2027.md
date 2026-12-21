---
title: "Microsoft moves its switch to new encryption up two years, to 2027"
summary: "Microsoft will move its critical products to new, harder-to-break encryption by the end of 2027, not 2029, and says AI is the reason. Also: the US Senate votes to track AI chips, a bug showed strangers the titles of Gemini chats, OpenAI's models program a chip they had never seen, a voice AI that works while it talks, a 27B model in a 6 GB file, and when coding agents should clean their memory."
date: 2026-12-21 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "hybrid-cryptography", from: 1, more: ["quantization", "prompt-caching"] }
today:
  - { t: "Microsoft will switch its critical products to new encryption by 2027, not 2029.", why: "Anyone who uses Windows, Azure or .NET." }
  - { t: "The US Senate passed a bill to block top AI chips for China and track them.", why: "Chip buyers and anyone who rents AI computing." }
  - { t: "A fixed Gemini bug let strangers see the titles of other people's chats.", why: "Everyone who tells an AI chatbot private things." }
  - { t: "OpenAI says its models learned to program Etched's new AI chip from the manual.", why: "Anyone curious how fast new AI chips can catch up." }
  - { t: "Thinking Machines launched a voice AI that keeps talking while it works.", why: "People who want to talk to an AI, not type." }
other_lang_url: /da/2026/12/21/
items:
  - { n: 1, anchor: "microsoft-pqc-2027", signal: big, tracks: [general, build], min: 1.5, source: official, number: "2027", number_label: "Microsoft's new deadline for new encryption, moved up from 2029", topic: security, why: "When the company behind Windows speeds up, much of the software world follows." }
  - { n: 2, anchor: "senate-chip-controls", signal: worth, tracks: [general], min: 1.5, source: reported, topic: chips, why: "Chips that can be located are harder to smuggle, but more checks can make AI computing slower to get." }
  - { n: 3, anchor: "gemini-chat-titles", signal: worth, tracks: [general], min: 1, source: official, topic: security, why: "A short chat title can give away what you were worried about, even when the chat stays private." }
  - { n: 4, anchor: "openai-etched-kernels", signal: worth, tracks: [build], min: 1, source: official, topic: chips, why: "If models can write chip software in a day, new chips could be ready to use much sooner." }
  - { n: 5, anchor: "inkling-interaction", signal: quick, tracks: [general], min: 0.5, source: official, topic: voice, why: "Voice assistants are getting closer to a colleague who can listen and work at once." }
  - { n: 6, anchor: "loyal-6gb", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "A strong private assistant may no longer need a gaming PC or the cloud." }
  - { n: 7, anchor: "lazysweep-context", signal: worth, tracks: [build], min: 1.5, source: official, topic: research, why: "Agents that tidy their memory at the right moment cost less to run, with the same results." }
---

### 1. Microsoft moves its switch to new encryption up two years, to 2027 {#microsoft-pqc-2027}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>2027</b><span>Microsoft's new deadline for new encryption, moved up from 2029</span></div>

<p class="short"><span>The short version</span>Microsoft will move its critical products to new, harder-to-break encryption by the end of 2027, two years earlier than planned. It says AI is the reason.</p>

Almost everything you do online is protected by encryption. Most of it rests on math problems that are very hard to solve. For years, the big worry was a future quantum computer that could solve them, so companies are moving to new methods built on different math.

On Friday, Microsoft moved its own deadline: its critical products and services should switch by the end of 2027, not 2029. The reason is recent work by AI labs, which suggests AI can find new attacks on the math behind today's encryption. Earlier this month, OpenAI and Anthropic said their models had found such weak spots.

Microsoft will use hybrid cryptography (see Explained). An old and a new method work together, so your data stays safe if one of them breaks. The work starts in SymCrypt, the encryption library inside Windows, Azure Linux and .NET.

But nobody outside the labs has seen the AI findings, so it is hard to judge how urgent this really is. Microsoft has not said which products count as critical. It promises a plan and a roadmap in late January.

<div class="why"><b>Why it matters</b><p>When the company behind Windows changes its timetable, much of the software world follows, because so many programs rely on its encryption. Switching early is like changing your locks after hearing that a common lock can be picked. You do not wait to see it happen.</p></div>

Sources: [microsoft.com](https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/) · <span class="tag tag-official">Official</span> · [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · <span class="tag tag-official">Official</span> · [cyberscoop.com](https://cyberscoop.com/microsoft-accelerates-post-quantum-cryptography-2027-linux-foundation/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. The US Senate votes to block top AI chips for China and track where chips go {#senate-chip-controls}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>The US Senate passed a bill to ban the strongest AI chips for countries like China and make firms check where chips are. The House must still vote.</p>

Powerful AI chips are hard to track once they are sold. On 3 December, Nvidia boss Jensen Huang told senators that knowing who finally uses them is "nearly impossible". A scandal around a Nvidia customer suspected of moving chips to China has since raised the pressure.

Early on Sunday, the Senate passed a package of chip bills without a single objection, CNBC reports. It would block the strongest AI chips for countries such as China and Iran. It would also require location checks on advanced chips.

Nvidia is already tightening up. In documents CNBC has seen, it asks AI cloud providers to check their customers' customers. One chip reseller estimates that buying a small cluster of servers now takes 12 months, up from 8.

But the bill is not law yet. The same rules were meant to ride on the yearly defense bill, which failed. The House could take it up as early as this week.

<div class="why"><b>Why it matters</b><p>A chip with a location check works a bit like a phone with "find my device". The seller can see if it turns up where it should not. For everyone who rents AI computing, more checks can mean slower access.</p></div>

Sources: [cnbc.com](https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html) · <span class="tag tag-reported">Reported</span> · [techcrunch.com](https://techcrunch.com/2026/12/20/us-senate-passes-new-chip-export-controls/) · <span class="tag tag-reported">Reported</span> · [cnbc.com (Nvidia)](https://www.cnbc.com/2026/12/18/nvidia-ai-cloud-compliance.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. A bug let strangers see the titles of other people's Gemini chats {#gemini-chat-titles}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A security researcher found that anyone could read the titles of other people's Gemini chats, without signing in. Google fixed it in November and paid a $31,337 reward.</p>

Gemini gives each chat a short title. That title can say a lot, because it sums up what you asked about.

The researcher found that Gemini's service for live updates sent these titles to anyone who asked in the right way. No Google account and no link were needed, just four web requests. The feed showed titles and chat IDs from other users, but not the questions or Gemini's answers.

The researcher reported it on 7 September, and Google marked it fixed on 19 November. The details came out on Saturday. But we only have the researcher's account, and the write-up does not say whether anyone else used the hole.

<div class="why"><b>Why it matters</b><p>Even when the chat itself stays private, a title can give away what you were worried about. The bug is fixed, so there is nothing to do. It shows that the parts around an AI app can leak too.</p></div>

Source: [paul.koeck.dev](https://paul.koeck.dev/writeups/gemini-chat-titles) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. OpenAI's models learned to program a new AI chip from its manual {#openai-etched-kernels}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>OpenAI says its models wrote fast software for Etched's new AI chip, starting from the manual. One piece reached 97% of the chip's top speed in 28 hours.</p>

Every AI chip needs kernels: small programs, tuned by hand, that do the heavy math. A new chip is only useful once someone has written them for it.

OpenAI worked with Etched, which is getting its first chip system ready for mass production. Etched's design was not in the models' training data, so they learned from its documentation and from measuring their own code. One kernel built from scratch reached 97% of the chip's estimated top speed in 28 hours. For a large DeepSeek model under heavy load, the models made it 116% faster than an already tuned version.

But these are OpenAI's own "early results", and nobody outside has repeated them. The code is not public.

<div class="why"><b>Why it matters</b><p>Every new chip has to wait for this software before anyone can use it. If models can write it in a day, new chips could be ready much sooner, and new chip makers could catch up faster.</p></div>

Source: [openai.com](https://openai.com/index/faster-inference-with-etched/) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. Thinking Machines launches a voice AI that keeps talking while it works {#inkling-interaction}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">½ min</span></p>

Thinking Machines has launched Inkling Interaction, a voice AI that follows your camera or screen and runs tasks while you talk. It starts answering in about half a second. US adults can try it free, 15 sessions a day. Voice assistants are getting closer to a colleague who listens and works at once.

Source: [thinkingmachines.ai](https://thinkingmachines.ai/news/inkling-interaction/) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### A 27B open model now fits in a 6 GB file for laptops {#loyal-6gb}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Loyal 6GB squeezes a 27-billion-parameter open model into a file of about 6 GB, small enough for an ordinary laptop. Its makers say it even scores higher than the original.</p>

Good local models are big. Qwen3.8-27B, a popular open model, needs more memory than most laptops have in its normal form.

LoyalAI shrank it with an extreme form of quantization (see Explained). Most of its numbers are stored as just -1, 0 or 1, so the file is 8.7 times smaller. On tests of following instructions and using tools, it matches or beats the original model. It uses the Apache 2.0 license, so anyone may use it.

But the scores are LoyalAI's own, and this is the first checkpoint of a model that is still in training. It also needs a patched version of llama.cpp, so it is not a one-click install yet.

<div class="why"><b>Why it matters</b><p>If a model this size runs well in 6 GB, a strong private assistant no longer needs a gaming PC or the cloud. Your chats and files can stay on your own machine.</p></div>

Source: [huggingface.co](https://huggingface.co/LoyalAI/loyal-6gb) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Coding agents save money by cleaning their memory less often {#lazysweep-context}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>A new paper shows when an AI agent should throw old, useless text out of its memory. Doing it at the right moment cuts costs without hurting results.</p>

A coding agent rereads its whole conversation, with every file and test result, each time it acts. Prompt caching (see Explained) makes this cheaper, because text the model has already read costs much less the second time.

That creates a trap. When an agent deletes an old tool result, everything after it must be read again at full price. Clean up too often, and you pay for rereading. Too rarely, and you pay for dead text.

The researchers treat this like renting versus buying. Their rule, LazySweep, marks dead text at once. It only sweeps it out when the cost of keeping it has grown to the cost of a sweep. Across 7,215 recorded sessions, it stayed within 6.8% of the best possible schedule. In live coding tests, it solved about as many tasks as cleaning up at once, which cost 1.6 to 2.3 times as much for input.

But the live test was small, with five runs, and the code is not linked yet.

<div class="why"><b>Why it matters</b><p>You rent skis until the rental fees add up to the price of a pair, and then you buy. Agents that follow the same rule for their memory cost less to run, with the same results.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.28038) · <span class="tag tag-official">Official</span>
{: .sources}
