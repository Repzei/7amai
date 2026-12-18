---
title: "Mistral's new open models are cheap, and one runs on a single GPU"
summary: "Mistral released two open models, and an independent test group ranks one as the best open model built outside China. Also: Google's voice AI you can interrupt and a locked-down security model, a 1Password leak, a US plan to switch off smuggled AI chips, Cognition buys a security firm, llama.cpp tunes itself, and AI memory that mixes up people."
date: 2026-12-18 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "model-license", from: 1, more: ["mixture-of-experts", "ai-memory"] }
today:
  - { t: "Mistral released two cheap open models, and the smaller one runs on one graphics card.", why: "Firms that want to run a strong model on their own hardware." }
  - { t: "Google launched voice AI you can interrupt, and a security model only vetted partners get.", why: "Anyone who talks to an assistant, and anyone who defends networks." }
  - { t: "A web page could read saved emails from 1Password's autofill without a click.", why: "Everyone who uses the 1Password browser extension." }
  - { t: "The US wants AI chips to switch off if they are smuggled into China.", why: "Anyone who buys or rents AI chips outside the US." }
  - { t: "Cognition, maker of the coding agent Devin, bought the security firm Zellic.", why: "Anyone following where coding-agent companies are heading." }
other_lang_url: /da/2026/12/18/
items:
  - { n: 1, anchor: "mistral-5-open-models", signal: big, tracks: [build, general, europe], min: 1.5, source: official, number: "40", number_label: "on Artificial Analysis's index, the top open model built outside China", topic: open, why: "Strong open models mostly came from China. Now firms get one from Europe that they can run themselves.", do: "Test Mistral 5 Flash through OpenRouter or Mistral's API before you decide to host it yourself." }
  - { n: 2, anchor: "google-voice-titanium", signal: big, tracks: [build, general], min: 1.5, source: official, topic: voice, why: "Voice AI is starting to feel like a phone call, and Google locks its strongest hacking model away." }
  - { n: 3, anchor: "1password-autofill-leak", signal: worth, tracks: [general], min: 1.5, source: official, topic: security, why: "A page you merely visit could learn your email address without a single click.", do: "Update the 1Password extension to 8.12.50.20 or later, and turn off emails and usernames in autofill suggestions.", steps: { title: "How the leak works", list: ["The page types a guess into a hidden field", "1Password's menu filters its saved items", "The page measures if the menu is still there", "If it is, the guess is right"] } }
  - { n: 4, anchor: "chips-kill-switch", signal: worth, tracks: [general], min: 1, source: reported, topic: chips, why: "Buyers abroad would have to trust that their chips will not stop working because of a wrong signal." }
  - { n: 5, anchor: "cognition-zellic", signal: quick, tracks: [general, build], min: 0.5, source: reported, topic: business, why: "Firms that build coding agents now also want to sell the locks." }
  - { n: 6, anchor: "llama-cpp-moe-cache-fit", signal: worth, tracks: [build, europe], min: 1.5, source: official, topic: local, why: "The program now does the tweaking, so more people get a usable speed from the hardware they own.", do: "Update llama.cpp to build b13435 or newer and add --moe-cache-fit when you load a MoE model." }
  - { n: 7, anchor: "memory-my-mom", signal: worth, tracks: [general, build], min: 1, source: official, topic: research, number: "39 of 120", number_label: "test conversations where Graphiti mixed up facts, against 3 with names", why: "An assistant that files facts under the wrong person answers with confidence and the wrong facts." }
---

### 1. Mistral's new open models are cheap, and one runs on a single GPU {#mistral-5-open-models}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">Europe</span><span class="track">1½ min</span></p>
<div class="number"><b>40</b><span>on Artificial Analysis's index, the top open model built outside China</span></div>

<p class="short"><span>The short version</span>French AI lab Mistral released two open models, Mistral 5 Nano and Flash. An independent test group ranks Flash as the best open model built outside China, and Nano runs on one graphics card.</p>

In October, Mistral released Large 4, a model with 1 trillion parameters. It was strong, but far too big for most companies to run themselves.

On Thursday, Mistral put the weights of Mistral 5 Nano and Mistral 5 Flash on Hugging Face. Both are previews, built together with NVIDIA.

Both are a mixture of experts, so only a small part of the model works on each token. Nano has 95 billion parameters but uses 7 billion at a time, so it fits on one data-centre graphics card.

Through Mistral's API, Nano costs $0.30 per million output tokens, and Flash costs $0.60.

Artificial Analysis, an independent test group, gives Flash a score of 40 on its intelligence index. That makes it the leading open model developed outside China. On Mistral's own coding test, Flash solves 77% of the tasks, against 60% for Large 4.

But the license is not fully open (see Explained). Companies with more than $1 billion in yearly revenue, and firms that sell the model as a hosted service, need a separate deal with Mistral. Most other scores also come from Mistral's own charts.

<div class="why"><b>Why it matters</b><p>Until now, the strongest open models mostly came from Chinese labs such as DeepSeek, Qwen and GLM. Mistral says Flash now matches their recent models. That gives firms in Europe a strong model from closer to home, which they can run on their own hardware.</p></div>

<p class="todo"><b>Try it:</b> Test Mistral 5 Flash through OpenRouter or Mistral's API before you decide to host it yourself.</p>

Sources: [mistral.ai](https://mistral.ai/news/mistral-5/) · <span class="tag tag-official">Official</span> · [huggingface.co](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) · <span class="tag tag-official">Official</span> · [artificialanalysis.ai](https://artificialanalysis.ai/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. Google releases a voice AI you can interrupt, and a locked-down security model {#google-voice-titanium}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Google released two voice models that cope with interruptions, much like a person on the phone. It also launched Gemini Titanium, a security model that only vetted partners may use.</p>

#### <span>1 of 2</span> Voice AI that listens while it talks
Most voice assistants take turns. You talk, it waits, and then it answers, so cutting in often throws it off. Google's new Gemini Live Duplex 1 listens, watches live video and talks at the same time. It can react while you interrupt it, but it works best in English.

Its sibling, Gemini Live 1, is built for voice agents in more than 70 languages. On a test of tasks done by voice, it completes 88.0%, up from 79.2% for the model before. Developers can use both today, and Live 1 is rolling out in the Gemini app on phones.

#### <span>2 of 2</span> A security model behind a locked door
Gemini Titanium finds and fixes security holes. In an early test, five researchers used it to report more than 100 zero-days, holes nobody knew about, in 48 hours. Google gives it only to vetted partners, such as critical infrastructure operators and allied governments.

But every result comes from Google and its partners, and nobody outside has checked them.

<div class="why"><b>Why it matters</b><p>Talking to an AI is starting to feel like a real phone call, with interruptions and all. At the same time, Google keeps its strongest security model locked away, because a model that finds a hole can also break in through it.</p></div>

Sources: [blog.google (voice)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) · <span class="tag tag-official">Official</span> · [blog.google (Titanium)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. A web page could read saved emails from 1Password's autofill {#1password-autofill-leak}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Researchers showed that a web page could read names, card digits and email addresses from 1Password's autofill menu. 1Password fixed most of it, but emails still leak on default settings.</p>

A password manager should only fill in your details when you ask it to. Researchers at the security firm Terra found a way around that in 1Password's browser extension, while the vault is unlocked.

The page cannot read the autofill menu, but it can measure its size. So it types guesses into a hidden field, and the menu filters its saved items to match. If the menu stays open, a guess is right.

On their test vault, the researchers got a full email address in less than 30 seconds.

1Password fixed the card leak on 1 December and the name leak on 15 December. But it chose to keep matching on email addresses, so they still leak unless you switch that off.

<div class="why"><b>Why it matters</b><p>The leak needs no click. A page you merely visit could learn which email address you use. That is exactly what a password manager is meant to keep safe.</p></div>

<p class="todo"><b>Do this:</b> Update the 1Password extension to 8.12.50.20 or later. Then turn off "Show emails and usernames in autofill suggestions" under Settings, Autofill & save.</p>

Source: [terra.security](https://www.terra.security/blog/1leak-1password-autofill-leak) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. The US wants AI chips to switch off if they are smuggled into China {#chips-kill-switch}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>US Commerce Secretary Howard Lutnick says chip makers must build in software that turns off restricted AI chips if they end up in China. He expects the rule within a month.</p>

The US bans sales of its most powerful AI chips to China, but smugglers get them there anyway. At a Senate hearing on Thursday, Lutnick admitted that his department cannot stop it all. So he wants chip makers such as Nvidia to carry more of the burden.

Nvidia already offers optional software that tracks where its chips are. But knowing where a chip is differs from switching it off, TechCrunch notes. These chips are expensive, so a wrong shutdown would cost a lot.

<div class="why"><b>Why it matters</b><p>A chip that a government can switch off from afar is a different product. Buyers outside the US would have to trust that their hardware will not stop working because of a wrong signal.</p></div>

Source: [techcrunch.com](https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-china/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 5. Cognition, maker of the coding agent Devin, buys the security firm Zellic {#cognition-zellic}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">Build</span><span class="track">½ min</span></p>

<p class="short"><span>The short version</span>Cognition, the company behind the coding agent Devin, has bought the security firm Zellic.</p>

Cognition bought Zellic, its second security deal in under two months, without saying what it paid. Its co-founder says AI makes attacks cheaper even faster than it makes defence cheaper. Firms that build coding agents now also want to sell the locks.

Source: [techcrunch.com](https://techcrunch.com/2026/12/16/cognition-acquires-zellic-its-second-cyber-acquisition-in-as-many-months/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### llama.cpp can now pick its own settings for big models on your graphics card {#llama-cpp-moe-cache-fit}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>A new llama.cpp option picks the settings for running large mixture-of-experts models on a normal PC. In one test, it more than doubled the speed.</p>

Models like Mistral 5 Nano are too big for a home graphics card. The free engine llama.cpp can split them: the parts in use go on the graphics card, and the rest waits in normal memory. But that only works well with the right settings, and finding them takes trial and error.

The new option --moe-cache-fit, added on Thursday in build b13435, picks those settings for you. Its author says an untuned setup can run 1.8 to 3.1 times slower than a tuned one. One tester saw Gemma 4 go from 64 to 158 tokens per second.

But careful tuning by hand can still beat it, and on some machines the gain is small.

<div class="why"><b>Why it matters</b><p>Running a big model at home used to mean an evening of tweaking. Now the program does the tweaking, so more people get a usable speed from the hardware they already own.</p></div>

<p class="todo"><b>Try it:</b> Update llama.cpp to build b13435 or newer, and add --moe-cache-fit when you load a MoE model.</p>

Sources: [github.com/ggml-org (pull request)](https://github.com/ggml-org/llama.cpp/pull/34318) · <span class="tag tag-official">Official</span> · [github.com/ggml-org (releases)](https://github.com/ggml-org/llama.cpp/releases) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### AI memory tools often mix up "my brother" with someone else's {#memory-my-mom}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>39 of 120</b><span>test conversations where Graphiti mixed up facts, against 3 with names</span></div>

<p class="short"><span>The short version</span>Memory systems for AI assistants often file facts under the wrong person when people say "my brother" instead of a name. A new study measured how often.</p>

Many assistants now remember facts about you between chats (see Explained). But "my mom" means a different person depending on who is talking.

A researcher wrote 120 test conversations between two people, where each mentions, say, their own brother. The same facts were also written with names, such as "Kira's brother". Then three open-source memory systems stored them.

With "my brother", Graphiti mixed up or misfiled facts in 39 of the 120 conversations. With names, it did so in 3. Cognee and Mem0 also made more mistakes, though fewer.

But the name version changes more than one word, the author notes, and the paper is a new preprint.

<div class="why"><b>Why it matters</b><p>An assistant that files facts under the wrong person will answer with confidence and the wrong facts. The more we let AI remember for us, the more these quiet mix-ups matter.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.25673) · <span class="tag tag-official">Official</span>
{: .sources}
