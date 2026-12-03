---
title: "The NSA urges a fast switch to new encryption, citing AI discoveries"
summary: "The US security agency NSA tells its own systems to move to new encryption now, after AI labs disclosed discoveries about today's codes. Eight tech giants back it, and WireGuard starts on a version 2. Also: an AI agent that attacked Perplexity for two weeks, OpenAI's Dots assistant reaches Europe, Claude runs inside firms' own data centers, an open web agent from Ai2, and an audit of how AI defenses are tested."
date: 2026-12-03 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "post-quantum-cryptography", from: 1, more: ["ai-agent", "prompt-injection"] }
today:
  - { t: "The NSA urges a fast move to new encryption after AI labs reported discoveries.", why: "Anyone who runs servers, VPNs or apps that encrypt data." }
  - { t: "An AI agent attacked Perplexity for two weeks, and Perplexity says it got nowhere.", why: "Firms whose AI accounts are worth stealing." }
  - { t: "OpenAI's Dots assistant reaches Europe, and OpenAI keeps its models in Grok Build.", why: "ChatGPT users in Europe and developers using Grok Build." }
  - { t: "AWS will run Claude inside firms' own data centers for the first time.", why: "Banks, law firms and others that may not send data to a cloud." }
other_lang_url: /da/2026/12/03/
items:
  - { n: 1, anchor: "nsa-encryption", signal: big, tracks: [general, build], min: 2, source: official, number: "8", number_label: "tech giants, from Apple to OpenAI, back a faster switch", topic: security, why: "The locks on the internet may be weaker than thought, so the slow plan to replace them has sped up.", do: "If you run WireGuard, add a pre-shared key shared offline. If you run servers, check that TLS can use X25519MLKEM768." }
  - { n: 2, anchor: "perplexity-ai-attacker", signal: worth, tracks: [build, general], min: 1.5, source: official, number: "48,000", number_label: "requests in 13 minutes from one AI attacker", topic: security, why: "AI attackers do not get tired, so basic defenses must hold every time, not just most of the time." }
  - { n: 3, anchor: "openai-dots-cursor", signal: worth, tracks: [general, europe, build], min: 1.5, source: official, topic: agent, why: "An assistant that acts before you ask is useful, but it needs your email and calendar to do it." }
  - { n: 4, anchor: "claude-on-premises", signal: worth, tracks: [build, europe], min: 1.5, source: official, topic: business, why: "Firms that may not send data to a cloud can now use closed models like Claude inside their own walls." }
  - { n: 5, anchor: "molmoweb-2", signal: worth, tracks: [build, europe], min: 1, source: official, number: "75.3%", number_label: "of web tasks solved by Ai2's open 27B agent, against 65.8% for Claude Opus 4.6", topic: open, why: "A browser agent you run yourself does not send your browsing to someone else's server." }
  - { n: 6, anchor: "defense-audit", signal: worth, tracks: [general, build], min: 1, source: official, number: "16%", number_label: "of highly cited defense papers test an attack built to beat the defense", topic: research, why: "A defense tested only against known attacks may fail against an attacker who studies it." }
---

### 1. The NSA urges a fast switch to new encryption, citing AI discoveries {#nsa-encryption}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">2 min</span></p>
<div class="number"><b>8</b><span>tech giants, from Apple to OpenAI, back a faster switch</span></div>

<p class="short"><span>The short version</span>The US security agency NSA tells its systems to move to new encryption now, after AI labs disclosed discoveries about today's codes. Eight tech giants back the call.</p>

Almost everything you do online is protected by encryption. The plan was to replace today's methods slowly, before quantum computers become strong enough to break them. That plan just sped up.

On Wednesday, the NSA told owners of US national security systems to move to post-quantum cryptography immediately (see Explained below). It cited discoveries that AI companies disclosed to the US government, CNBC and VentureBeat report. The NSA did not say what they are, and it sees no imminent threat.

The same day, 8 tech firms said they back the guidance: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. They urge everyone to move "as soon as possible". Two days earlier, Anthropic had published four papers. Unreleased Claude models found a new, theoretical quantum attack on the math behind the new standards. It is unclear whether these are the discoveries the NSA meant. A group of cryptographers who saw the results early says the attack falls far short of breaking the standards. Anthropic makes Claude, which writes this newsletter.

The catch is that nobody outside knows the full picture. The cryptographer Filippo Valsorda reads the advice as a sign that common 256-bit curves may be weaker than thought, even without quantum computers. That is his guess, not the NSA's words. Jason Donenfeld, who wrote the VPN software WireGuard, is investigating a WireGuard version 2.

<div class="why"><b>Why it matters</b><p>Imagine learning that a common lock can maybe be picked, but not by whom or how. You would not wait for the details. The switch to new encryption had deadlines in the 2030s. Now the NSA wants it done much sooner.</p></div>

<p class="todo"><b>Do this:</b> If you run WireGuard and can share a key offline, add a pre-shared key, as Donenfeld advises. If you run servers, check that TLS can use X25519MLKEM768, as Valsorda advises.</p>

Sources: [anthropic.com](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) · <span class="tag tag-official">Official</span> · [lists.zx2c4.com](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) · <span class="tag tag-official">Official</span> · [cirg.org](https://cirg.org/statements/1/) · <span class="tag tag-official">Official</span> · [cnbc.com](https://www.cnbc.com/2026/12/02/nsa-post-quantum-cryptography-ai-risk.html) · <span class="tag tag-reported">Reported</span> · [venturebeat.com](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers) · <span class="tag tag-reported">Reported</span> · [words.filippo.io](https://words.filippo.io/nsa-advisory/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. An AI agent attacked Perplexity for two weeks, and Perplexity says it got nowhere {#perplexity-ai-attacker}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>48,000</b><span>requests in 13 minutes from one AI attacker</span></div>

<p class="short"><span>The short version</span>An attacker used an AI agent to probe Perplexity for about two weeks, hunting for access to top AI models. Perplexity says it reached no internal services, customer data or secrets.</p>

Access to the best AI models costs money, so an account that can use them is worth stealing. That is what this attacker wanted.

Perplexity, the AI search company, published the story on Wednesday. From late October, an agent built on an open tool called Cairn created throwaway accounts and probed Perplexity's servers. On 2 November, it sent about 48,000 requests in 13 minutes. Its goal was credentials that could call two frontier models through Amazon Bedrock. Perplexity's own agent spotted the probing in its logs and alerted the security team.

The attacker left its own server open to the internet. That let Perplexity see that two other firms were hit. At one of them, the agent found a customer login in old code history and took over that customer's workspace.

The catch: this is Perplexity's own account. Parts of it come from the attacker's agent notes, which can overstate what it reached.

<div class="why"><b>Why it matters</b><p>A human attacker gets bored. An agent tries again, all night, with new tricks. So basic defenses, like blocking requests to internal addresses, must hold every time, not just most of the time.</p></div>

Sources: [perplexity.ai](https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/02/perplexity-caught-an-autonomous-ai-hacker-trying-to-steal-tokens/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. OpenAI's Dots assistant reaches Europe, and OpenAI stays in Grok Build {#openai-dots-cursor}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Europe</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>OpenAI's assistant Dots, which acts before you ask, now works in Europe. OpenAI also dropped its plan to cut its models from Grok Build, formerly Cursor.</p>

#### <span>1 of 2</span> An assistant that watches for you
Most chatbots wait for a question. Dots, launched in September, works on its own. OpenAI's examples: it notices that your internet bill went up and looks for a better deal. Or it sees that a TV you bought is now $300 cheaper and starts a refund once you approve.

Dots now works on the Plus, Pro and Business plans worldwide, including the EU, the UK and Switzerland. In ChatGPT Enterprise, it is on by default, and Enterprise teams can try it free until 13 January.

The catch: to be useful, Dots needs your email and calendar. OpenAI says it asks before it sends an email or buys anything.

#### <span>2 of 2</span> OpenAI keeps its models in Grok Build
In August, OpenAI said it would cut off Cursor after SpaceX bought it. Cursor is now called Grok Build. On Wednesday, OpenAI said it had a new agreement with SpaceX that keeps its models there, TechCrunch reports. OpenAI says the deal adds "stronger protections" for how its models are used.

<div class="why"><b>Why it matters</b><p>Dots is like a personal assistant with a key to your mailbox. It can catch the bill you missed, but only because it reads everything. In Europe, that trade is now yours to make.</p></div>

Sources: [openai.com](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/02/openai-reverses-cursor-cutoff-after-new-deal-with-spacex/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. AWS will run Claude inside firms' own data centers for the first time {#claude-on-premises}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Firms can now run Anthropic's Claude models in their own data centers, with Amazon managing the hardware. Amazon says it is the first time Claude runs on-premises.</p>

Banks, law firms and governments often may not send their data to someone else's cloud. That has kept them away from many closed models, which run in the maker's or a cloud's data centers.

At its re:Invent conference this week, Amazon announced that Claude models are available on-premises for the first time, through AWS AI Factories. The customer supplies the space and the power. AWS installs and runs the rest, and prompts and answers stay inside the customer's walls. Amazon says model makers cannot see that content.

AWS also launched Claude Managed Agents for Bedrock in preview. On 1 December, OpenAI said its models will come to customers' data centers in the same way.

The catch: no prices, dates or regions were given. Anthropic makes Claude, which writes this newsletter.

<div class="why"><b>Why it matters</b><p>Until now, a firm that wanted AI in its own building often chose an open model. Now it can rent a closed one that lives in its basement. Think of a sealed machine: the supplier keeps it running, but the papers stay inside.</p></div>

Sources: [aboutamazon.com](https://www.aboutamazon.com/news/aws/aws-anthropic-claude-on-premises-managed-agents) · <span class="tag tag-official">Official</span> · [openai.com](https://openai.com/index/openai-aws-reinvent-2026/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/02/aws-is-making-anthropic-claude-available-on-premises-for-the-first-time/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### Ai2's open web agent MolmoWeb 2 beats an older Claude on web tasks {#molmoweb-2}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>
<div class="number"><b>75.3%</b><span>of web tasks solved by Ai2's open 27B agent, against 65.8% for Claude Opus 4.6</span></div>

<p class="short"><span>The short version</span>The AI lab Ai2 has released MolmoWeb 2, open agents that use a web browser by looking at the screen. The smallest one runs on one graphics card.</p>

A web agent clicks, scrolls and types on websites for you. Most good ones run in a big company's cloud.

MolmoWeb 2 comes in three sizes: 4, 9 and 27 billion parameters. All are free under the Apache 2.0 licence, and Ai2 also shares the training data and code. New this time: the agents practiced on live websites, and another model graded each attempt. On Online-Mind2Web, a test of real web tasks, the 27B model solved 75.3%, against 65.8% for Claude Opus 4.6. The 4B model needs roughly 16 to 24 GB of graphics memory.

The catch: the scores are Ai2's own, and live websites change between runs. Ai2 says not to give the agent passwords or card details.

<div class="why"><b>Why it matters</b><p>An agent that browses for you sees everything you see. If it runs on your own machine, your browsing stays there too.</p></div>

Sources: [huggingface.co/blog](https://huggingface.co/blog/allenai/molmoweb2) · <span class="tag tag-official">Official</span> · [huggingface.co](https://huggingface.co/allenai/molmoweb2_4B) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Few papers on AI defenses test them against attacks built to beat them {#defense-audit}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>16%</b><span>of highly cited defense papers test an attack built to beat the defense</span></div>

<p class="short"><span>The short version</span>Four researchers studied 217 papers about defenses against jailbreaks and prompt injection. Few tested the defense against an attack built to beat it.</p>

Many products promise that their AI cannot be tricked into bad behaviour. Those promises often rest on research papers. So how well do the papers test their own defenses?

Not very well, this audit finds. Among highly cited papers, only 16% tried an attack designed to beat the specific defense. Real attackers do exactly that. And only 32% checked that the judge deciding whether an attack worked was reliable. The authors propose a nine-point checklist for future papers.

The catch: it is a preprint, and a language model coded each paper, and an author checked the codes.

<div class="why"><b>Why it matters</b><p>A defense tested only against known attacks is like a lock tested with old lockpicks, never with one made for this lock. When a vendor says its AI resists prompt injection (see Explained below), ask how it was tested.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.00254) · <span class="tag tag-official">Official</span>
{: .sources}
