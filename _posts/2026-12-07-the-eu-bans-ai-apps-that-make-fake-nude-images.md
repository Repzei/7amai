---
title: "The EU bans AI apps that make fake nude images"
summary: "Since 2 December, AI tools that make sexual images of real people without consent are banned in the EU, and the Commission is asking app stores what they do about them. Also: OpenAI's flat revenue and a dispute with an outside checker, Cursor's team agents, a cheap trick for agent memory, a small open model for phones, and a test of phone agents."
date: 2026-12-07 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "digital-services-act", from: 1, more: ["deepfake", "ai-evaluation"] }
today:
  - { t: "The EU now bans AI apps that make fake nude images of real people.", why: "Anyone with photos online, and app stores." }
  - { t: "OpenAI's revenue stalled at about $50 billion, and an outside checker says it gets too little access.", why: "ChatGPT subscribers and anyone who trusts AI safety tests." }
  - { t: "Cursor's coding agents can now be steered by a whole team at once.", why: "Developers who work in teams." }
  - { t: "A simple search over an agent's own log beat paid memory tools in one test.", why: "Developers building agents that must remember." }
other_lang_url: /da/2026/12/07/
items:
  - { n: 1, anchor: "eu-nudify-ban", signal: big, tracks: [europe, general], min: 1.5, source: official, number: "7%", number_label: "of a firm's worldwide yearly turnover: the top fine", topic: law, why: "The ban targets the tool itself, and app stores must now explain why such apps are still easy to find." }
  - { n: 2, anchor: "openai-revenue-apollo", signal: worth, tracks: [general, build], min: 1.5, source: reported, topic: business, why: "Revenue and safety checks both depend on what OpenAI chooses to show, and outsiders are pushing back.", bars: { title: "How much faster subscribers hit their limits", max: 100, rows: [{ l: "Astra", v: 40, t: "40%", hl: true }, { l: "Sol", v: 25, t: "25%" }] } }
  - { n: 3, anchor: "cursor-multiplayer", signal: worth, tracks: [build], min: 1.5, source: official, topic: agent, why: "An agent shared by a team needs its own keys, so one person's secrets do not leak to everyone.", do: "Turn on Team Followups in Cursor's Cloud Agents settings to try it." }
  - { n: 4, anchor: "agent-memory-logs", signal: quick, tracks: [build], min: 1, source: official, topic: agent, why: "As models get smarter, letting them search the raw record may beat paying to pre-sort it." }
  - { n: 5, anchor: "minicpm5", signal: worth, tracks: [build, europe], min: 1, source: official, number: "3 GB", number_label: "of memory the model needs on an iPhone 18 Pro Max", topic: local, why: "A capable model that fits on a phone keeps your data on the phone.", do: "Download MiniCPM5 from Hugging Face and run it in Ollama or LM Studio." }
  - { n: 6, anchor: "mobileworld-safety", signal: worth, tracks: [general, build], min: 1, source: official, number: "69.1%", number_label: "best score for a phone agent doing tasks safely", topic: research, why: "An agent on your phone must know when to stop and ask, and even the best one still often gets it wrong." }
---

### 1. The EU bans AI apps that make fake nude images {#eu-nudify-ban}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Europe</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>7%</b><span>of a firm's worldwide yearly turnover: the top fine</span></div>

<p class="short"><span>The short version</span>Since 2 December, AI tools that make sexual images of real people without consent are banned in the EU. The Commission has also asked Apple, Google and Meta what they do to stop such apps.</p>

So-called nudify apps take an ordinary photo of a real person and make a fake nude image of them (see deepfake in Explained). In November, two US states sued SpaceX after its Grok chatbot made such images. In the US, the fight is in court. The EU has now written it into law.

From 2 December, the EU's AI Act bans AI systems that make sexual images of people without their consent. It also bans systems that make child sexual abuse material. They may not be sold, put into service or used in the EU. The top fine is €35 million or 7% of a firm's worldwide yearly turnover. National authorities and the EU's AI Office enforce it, and anyone can complain.

From day one, the Commission also used a second law, the Digital Services Act (see Explained). It sent questions to Google Play, Apple's App Store, Google Search and Meta. It asks how widely the apps are available and spread there, and what the firms do to stop users, including children, from downloading them.

The catch: the guidelines on exactly how the ban applies are still a draft. Anyone can comment on them until 8 January.

<div class="why"><b>Why it matters</b><p>Until now, the law mostly went after the person who shared a fake image. This ban goes after the tool, and the questions go after the shops that sell it. It is like banning lock-picking kits for burglars and then asking the hardware store why they are on the shelf.</p></div>

Source: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/news/eu-ban-ai-nudification-apps-starts-apply) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. OpenAI's revenue stalls, and an outside checker says it gets too little access {#openai-revenue-apollo}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>OpenAI earns about as much as two months ago, a report says, and subscribers now hit limits faster. Separately, an outside safety checker says OpenAI lets it see too little.</p>

#### <span>1 of 2</span> Revenue holds still at about $50 billion
OpenAI earned at a pace of about $50 billion a year at the end of November, the Wall Street Journal reports. That is roughly the same as two months earlier, and below what was projected. OpenAI did not answer TechCrunch's request for comment.

New models did not change the picture. After GPT-6.2 Astra and Sol launched on 17 November, a billing mistake gave subscribers too much use. OpenAI fixed it, so they now hit their limits 40% faster on Astra and 25% faster on Sol.

#### <span>2 of 2</span> A safety checker says its view is too narrow
On Saturday, we wrote that six labs will hire outside safety checkers. One of them, Apollo Research, is sending six people into OpenAI for four months. Its head of research, Alex Meinke, says OpenAI reads the job as "one part of one model's training". OpenAI's research chief, Mark Chen, calls that a "mischaracterization". He says Apollo can see the lab's biggest training run of its kind so far. The safety group Nightingale says the access is "less than what OpenAI promised". OpenAI can also black out secret parts of Apollo's final report.

The catch: the revenue figure comes from unnamed sources, and the full deal with Apollo is not public.

<div class="why"><b>Why it matters</b><p>Both stories turn on what OpenAI chooses to show. Investors only see figures through leaks, and safety checkers only see the parts they are let into. A check is only as strong as the doors it can open.</p></div>

Sources: [techcrunch.com (revenue)](https://techcrunch.com/2026/12/04/openais-annualized-revenue-reportedly-hovers-at-50b/) · <span class="tag tag-reported">Reported</span> · [techcrunch.com (Apollo)](https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Cursor's coding agents can now be steered by a whole team {#cursor-multiplayer}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>In Cursor, a team can now start one coding agent in Slack, GitHub or Jira. Anyone on the team can then steer it while it works.</p>

Coding agents have mostly been one person's helper. You start a task, and only you can talk to the agent.

Now Cursor has changed that for its cloud agents. You write @Build in a Slack thread, a GitHub pull request, Microsoft Teams, Linear or Jira. Teammates can then add context while the agent works, without stopping it. The agent posts updates and asks the right person when it needs approval.

The clever part is whose name it uses. The agent runs under a team account, but it acts as the person who steers it right now. That person's name goes on the code, and that person pays for the use. Personal secrets and files no longer load in these shared sessions.

The catch: teams that relied on personal settings must move them to team settings first.

<div class="why"><b>Why it matters</b><p>A shared agent is like a shared car. It needs its own keys, or the next driver gets yours. Cursor's answer is to lend the car, but log who is driving.</p></div>

<p class="todo"><b>Try it:</b> Turn on Team Followups in Cursor's Cloud Agents settings.</p>

Source: [cursor.com](https://cursor.com/changelog) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. A simple search over an agent's own log beat paid memory tools in one test {#agent-memory-logs}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A blog post that is popular on Hacker News finds that agents remember best when they simply search a full log of what happened.</p>

AI agents forget everything between sessions. Many firms sell memory tools that sort and sum up past chats, so the agent can look them up later.

Arjun Kumar of the firm Hatchery tried something simpler. His agent saves every turn word for word in a small database, and searches it when it needs to. On a test with 600 tasks, it scored 85.7% for $4.73. The memory tool Mem0 scored 70.7% and cost $96.21. The smarter the model, the better the simple log did.

The catch: it is one firm's blog, not a checked study. Some rival scores are self-reported, and Hatchery sells help with exactly this kind of test.

<div class="why"><b>Why it matters</b><p>Summing up a chat throws details away before you know which ones you will need. A smart model with the full record is like a good researcher with the original files instead of someone else's notes.</p></div>

Source: [hatchery.build](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### OpenBMB's MiniCPM5 is a capable open model built for phones {#minicpm5}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>
<div class="number"><b>3 GB</b><span>of memory the model needs on an iPhone 18 Pro Max</span></div>

<p class="short"><span>The short version</span>The lab OpenBMB has released MiniCPM5, a free open model that runs on a phone with about 3 GB of memory. On its own tests, it scores like much bigger models.</p>

Most strong models need a big graphics card. That means your questions travel to someone's server.

MiniCPM5 has 15 billion parameters, but only 2.5 billion work on each word. That is a mixture-of-experts design: the model calls in only the experts it needs. On an iPhone 18 Pro Max, OpenBMB says it writes about 30 tokens a second using about 3 GB of memory. It can read 524,288 tokens at once, and the Apache 2.0 license allows business use. It runs in llama.cpp, Ollama and LM Studio.

The catch: most of the test scores are OpenBMB's own. On one knowledge test, it lands just below a bigger Qwen model.

<div class="why"><b>Why it matters</b><p>When the model lives on your phone, your messages and files never leave it. For anyone in Europe who must keep personal data at home, that is the simplest privacy rule of all.</p></div>

<p class="todo"><b>Try it:</b> Download MiniCPM5 from Hugging Face and run it in Ollama or LM Studio.</p>

Source: [huggingface.co](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### The best phone agent handles risky tasks safely only 69.1% of the time {#mobileworld-safety}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>69.1%</b><span>best score for a phone agent doing tasks safely</span></div>

<p class="short"><span>The short version</span>Researchers built a test of AI agents that use your phone for you. The best one finished a task safely, and asked only when it should, in 69.1% of cases.</p>

AI agents that tap through phone apps are turning into real assistants. They can reach your photos, your payments and your settings. So it matters when they act, and when they stop and ask.

The new test, MobileWorld-Safety, has 180 tasks with 10 kinds of safety traps. An agent passes only if it does the job, stays safe and asks you only when needed. It also checks app rules that your consent cannot override. Google's Gemini-4-Argon did best, at 69.1%. A small guard model the authors trained lifted another agent, Qwen-UI-Agent-27B, from 46.7% to 63.3%.

The catch: the authors built and scored the test themselves, and 180 tasks is a small sample.

<div class="why"><b>Why it matters</b><p>A good assistant knows when to check with you before paying a bill. Even the best phone agent still gets that balance wrong in many of these tasks, so guard rails are not optional yet.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.07271) · <span class="tag tag-official">Official</span>
{: .sources}
