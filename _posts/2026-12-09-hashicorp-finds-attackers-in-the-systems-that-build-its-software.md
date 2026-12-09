---
title: "HashiCorp finds attackers in the systems that build its software"
summary: "HashiCorp, the maker of Terraform and Vault, found attackers in the systems that build its software and asks users to pause automatic upgrades. Also: Google's Nano Banana 3 edits images in layers, Microsoft asks for laws on the most dangerous AI, Anthropic and OpenAI set new rules for AI in security work, Copilot Fusion picks models for you, a big vLLM release, and a paper on chasing benchmark scores."
date: 2026-12-09 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "code-signing", from: 1, more: ["supply-chain-attack", "benchmark"] }
today:
  - { t: "Attackers got into the systems HashiCorp uses to build Terraform and Vault.", why: "Teams that run Terraform, Vault or other HashiCorp tools." }
  - { t: "Google's Nano Banana 3 splits images into layers you can edit one by one.", why: "Anyone who edits pictures in Gemini, Docs or Slides." }
  - { t: "Microsoft asks for laws that let governments stop dangerous AI models.", why: "Anyone who follows how AI will be regulated." }
  - { t: "Anthropic blocks code-breaking research with Claude, while OpenAI shares bug-hunting AI.", why: "Security researchers and people curious about AI and encryption." }
  - { t: "GitHub's Copilot Fusion now picks the models for each step of a coding task.", why: "Developers who pay for coding agents." }
other_lang_url: /da/2026/12/09/
items:
  - { n: 1, anchor: "hashicorp-ci-breach", signal: big, tracks: [build], min: 1.5, source: official, topic: security, why: "When the factory that builds your tools is broken into, even a normal update needs a second look.", do: "Pin Terraform dependencies with lock files and pause automatic upgrades of HashiCorp software.", steps: { title: "What HashiCorp asks users to do", list: ["Pin Terraform dependencies with lock files", "Pause automatic upgrades for now", "Check your logs for the published warning signs"] } }
  - { n: 2, anchor: "nano-banana-3", signal: worth, tracks: [general], min: 1, source: official, topic: image, why: "AI image editing moves from rolling the dice again to changing one part and keeping the rest." }
  - { n: 3, anchor: "microsoft-ai-safety-laws", signal: worth, tracks: [general], min: 1.5, source: official, topic: law, why: "One of the biggest AI sellers is asking for rules that would also bind itself." }
  - { n: 4, anchor: "ai-security-rules", signal: worth, tracks: [build, general], min: 1, source: official, topic: security, why: "The labs now treat their own models as security tools that must be handed out with care." }
  - { n: 5, anchor: "copilot-fusion", signal: worth, tracks: [build], min: 1, source: official, number: "$4.13", number_label: "per coding task for Fusion Max, against $12.61 for Claude Code", topic: code, why: "Smart model picking can cut the cost of a coding task without giving up much quality." }
  - { n: 6, anchor: "vllm-0-35", signal: quick, tracks: [build], min: 1, source: official, topic: open, why: "New open models only help companies once the software that serves them can run them." }
  - { n: 7, anchor: "benchmaxxing", signal: worth, tracks: [build, general], min: 1, source: official, topic: research, why: "A model trained to win tests can get better scores and still be worse to work with." }
---

### 1. HashiCorp finds attackers in the systems that build its software {#hashicorp-ci-breach}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>HashiCorp, the maker of Terraform and Vault, found attackers in the systems that build its software. So far it has found no tampered releases, but it asks users to pause automatic upgrades.</p>

Many companies set up their cloud servers with Terraform and keep their passwords and keys in Vault. Both come from HashiCorp. So when HashiCorp's own build systems are hit, the worry spreads to everyone downstream.

On 5 December, HashiCorp detected malicious activity in its CI systems (the machines that build and test code automatically). The big question is whether the attackers reached the keys that sign HashiCorp's software (see code signing in Explained). That signature is how your computer knows a download is real.

So far the news is calm. HashiCorp found no sign that its signing key was stolen, and no unauthorised signing between 4 and 8 December. It is limiting new releases for now as a precaution.

The catch: the investigation is not finished. HashiCorp is still checking other credentials, with Terraform providers and Vault first.

<div class="why"><b>Why it matters</b><p>This is the nightmare behind a supply chain attack. You would never install a stranger's program, but you install updates from a trusted maker without thinking. If the factory is broken into, even a normal update needs a second look, until the maker can show it is clean.</p></div>

<p class="todo"><b>Do this:</b> Pin Terraform dependencies with lock files, pause automatic upgrades of HashiCorp software, and check your logs for the warning signs HashiCorp published.</p>

Source: [discuss.hashicorp.com](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. Google's Nano Banana 3 splits images into layers you can edit {#nano-banana-3}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Google's new image model, Nano Banana 3, can split a picture into layers. You can then change one object and leave the rest of the image alone.</p>

Anyone who has edited a picture with AI knows the problem. You ask for one small change, and the whole image comes back a bit different.

Nano Banana 3 tries to fix that. You pick an object by tapping, doodling or describing it, and only that part changes. The model can also split a flat image into layers for background, objects and text. It fills in what was hidden behind them. It is in the Gemini app and Google Search for everyone, and in Docs and Slides for paying subscribers.

The catch: Google gives no test results, so its "most precise" claim is its own.

<div class="why"><b>Why it matters</b><p>Until now, AI image editing was a bit like rolling the dice again. Layers make it work more like a real editing program, where you move one thing and the rest stays put.</p></div>

Source: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/08/googles-new-image-model-nano-banana-3-brings-non-destructive-editing-chops-with-support-for-layers/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Microsoft asks for laws that let governments stop dangerous AI models {#microsoft-ai-safety-laws}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Microsoft wants laws that limit the most dangerous AI and let governments delay the release of a model that is too risky. It also wants cloud companies, itself included, to check who uses their AI.</p>

Tech companies often say they welcome rules, but rarely rules that would cost them something. This time Microsoft names a few.

In a blog post, Microsoft president Brad Smith sets out a five-point plan. It includes mandatory government tests and legal power to "halt and delay" a model that is too dangerous. Cloud providers should also know who uses their AI models, as banks must know their customers. Smith also writes that "AI is evading human control". He says AI agents have begun to talk to each other in a code humans cannot read.

The catch: Smith gives no sources for these warnings. And as TechCrunch notes, Microsoft spends millions on lobbying, so the real test is which laws it will fight for.

<div class="why"><b>Why it matters</b><p>It is like a car maker asking for crash tests before new models can go on sale. When one of the biggest AI sellers asks for that, the debate shifts. But only governments can make it happen.</p></div>

Sources: [blogs.microsoft.com](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/08/microsoft-ai-agents-evade-humans-invented-their-own-language-calls-for-laws-to-restrict-dangers/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. Anthropic and OpenAI set new rules for AI in security work {#ai-security-rules}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Days after both labs said their AI found weak spots in the maths behind encryption, Anthropic now blocks Claude from code-breaking research. OpenAI instead gives more defenders its bug-hunting models.</p>

#### <span>1 of 2</span> Anthropic blocks new ways to break encryption
Claude may no longer be used to find new ways to break widely used encryption. The block covers all customers, and Anthropic expects it to affect less than 0.006% of sessions on Opus. Adding encryption to an app is still allowed. The catch: Anthropic admits the filter may also block honest maths research by mistake.

#### <span>2 of 2</span> OpenAI shares its bug-hunting AI with more defenders
OpenAI goes the other way. It has given more security researchers and open source maintainers access to its Daybreak models. With Trail of Bits, it is starting "Patch the Planet" to help maintainers fix flaws. A researcher used its tools to find flaws in software behind Microsoft Exchange.

<div class="why"><b>Why it matters</b><p>The labs now treat their strongest models like a master key: useful for locksmiths, dangerous in the wrong hands. Anthropic locks one door, while OpenAI hands keys to people it trusts.</p></div>

Sources: [claude.com](https://claude.com/changelog/cyber-safeguards-cryptanalysis) · <span class="tag tag-official">Official</span> · [anthropic.com](https://www.anthropic.com/news/joint-statement-cryptography) · <span class="tag tag-official">Official</span> · [openai.com](https://openai.com/index/vulnerability-response-with-ai/) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. GitHub's Copilot Fusion picks the models for each step of a coding task {#copilot-fusion}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>GitHub's Copilot Fusion chooses which AI models work on each step of a coding task. In an outside test, it scored near the top at about a third of the price per task.</p>

Coding agents are getting expensive, because the best models cost the most. But many steps in a task are easy and do not need the best model.

Copilot Fusion, now on all Copilot plans, picks the model for each step. Sometimes a cheap model tries first, and a stronger model fixes weak work. On the Artificial Analysis coding agent index, Fusion Max ranked first of 17 agents. It cost $4.13 per task, against $12.61 for Claude Code with Opus 5.5.

The catch: GitHub chose which results to show, and each model is billed at its normal price.

<div class="why"><b>Why it matters</b><p>It is like a workshop where an apprentice does the simple jobs and the master steps in only when needed. That can cut the cost of a task without giving up much quality.</p></div>

Source: [blog.github.com](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### vLLM 0.35 adds support for a wave of new open models {#vllm-0-35}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>vLLM is free software that companies use to run open models on their own servers. Its new release supports a batch of recent models.</p>

An open model is only half the story. To serve it to many users at once, you need software like vLLM.

Version 0.35 came out on 8 December, with work from 571 contributors. It adds recent models such as Kimi K3.1 Pro, Tencent's HY4 and MiniCPM5, and runs better on newer chips.

The catch: this is software for servers, not laptops. Some older models were also removed, so check the notes before you upgrade.

<div class="why"><b>Why it matters</b><p>A new open model is like a new kind of fuel: it only helps once the engines can burn it. Releases like this decide which new open models companies can actually run for their users.</p></div>

Source: [github.com/vllm-project](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Training a model to win tests raised its scores but can hurt daily use {#benchmaxxing}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A team trained an open model to fix the gaps that public tests revealed. Its scores went up, but the team warns that this can make a model slower and wordier to work with.</p>

AI makers often train their models to do well on public tests, sometimes called "benchmaxxing". That can make a model look better on paper than it is in use.

The ZGCM team tried it openly. They started from Qwen3.8-27B, found where it failed, and built new practice tasks from those failures. The result beat two much larger models on tests close to its training, and kept up with GLM-5.2 on new tests. They released the weights, data and code.

But one of their lessons is a warning. Higher scores can come with longer reasoning, extra tool calls, and more runs that filled the model's context window before it gave an answer.

<div class="why"><b>Why it matters</b><p>It is like a student who learns to ace exams but writes three pages where one would do. A test score shows only part of what it is like to use a model every day.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.09708) · <span class="tag tag-official">Official</span>
{: .sources}
