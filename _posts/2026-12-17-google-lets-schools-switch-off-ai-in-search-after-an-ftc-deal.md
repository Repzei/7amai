---
title: "Google lets schools switch off AI in Search after an FTC deal"
summary: "Google will let schools and parents turn off AI answers in Search after an agreement with the US FTC, reported at $1 billion. Also: four US states sue nine AI companies, attackers got into Redis's build systems, agents now write most of what OpenAI's models produce for firms, Cyera raises $1 billion, llama.cpp learns to listen and speak, and robots that undo their own work."
date: 2026-12-17 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "coppa", from: 1, more: ["supply-chain-attack", "ai-agent"] }
today:
  - { t: "Google will let schools and parents switch off AI in Search after an FTC deal.", why: "Schools, parents and anyone with kids on Google accounts." }
  - { t: "Four US states sued nine AI companies to force outside safety checks.", why: "Anyone who follows who keeps the AI labs in check." }
  - { t: "Attackers ran their own code in Redis's build systems, so Redis replaced its signing key.", why: "Anyone who installs Redis from its own Linux packages." }
  - { t: "OpenAI says agents now write 76% of what its models produce for companies.", why: "Anyone deciding how their firm should use AI." }
  - { t: "Cyera raised $1 billion to check what AI agents do with company data.", why: "Anyone following where AI security money goes." }
other_lang_url: /da/2026/12/17/
items:
  - { n: 1, anchor: "google-search-ai-off-switch", signal: big, tracks: [general], min: 1.5, source: official, number: "$1 billion", number_label: "reported FTC settlement, the largest under the US child privacy law", topic: law, why: "Google said schools could not turn off AI and keep Search. After pushback and an FTC deal, they can.", do: "If you manage Google accounts for a school or your kids, look for the new Search setting in the coming months." }
  - { n: 2, anchor: "states-sue-ai-labs", signal: worth, tracks: [general], min: 1.5, source: reported, number: "10%", number_label: "of computing power the states want spent on safety", topic: law, why: "If old rules can force outside safety checks on AI labs, states need not wait for new AI laws." }
  - { n: 3, anchor: "redis-build-breach", signal: big, tracks: [build, general], min: 1.5, source: official, topic: security, why: "When attackers have been inside a build system, nobody can be sure the old seal is safe, so Redis made a new one.", do: "If you install Redis from packages.redis.io, swap in the new signing key before your next update.", steps: { title: "How the attack worked", list: ["Attacker enters a test-results service", "Reads credentials stored there", "Adds workflows with stolen GitHub tokens", "Workflows leak keys and passwords"] } }
  - { n: 4, anchor: "openai-agents-share", signal: worth, tracks: [general, build], min: 1, source: official, topic: business, why: "Firms are moving from asking AI questions to handing it tasks, and the heaviest users pull further ahead.", bars: { title: "Share of firms' OpenAI output from agents", max: 100, rows: [{ l: "A year ago", v: 3, t: "3%" }, { l: "Late November", v: 76, t: "76%", hl: true }] } }
  - { n: 5, anchor: "cyera-agent-security", signal: quick, tracks: [general], min: 0.5, source: reported, topic: money, why: "Investors bet that firms will pay to keep their AI agents in check." }
  - { n: 6, anchor: "llama-cpp-speech", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "A voice assistant no longer has to send your voice to a company's server.", do: "Download llama.cpp 1.2.0 from GitHub and try a speech model on your own machine." }
  - { n: 7, anchor: "robots-know-when-to-stop", signal: worth, tracks: [general], min: 1, source: official, topic: research, why: "A robot that finishes a job and then undoes it is worse than one that does nothing, so stopping must be built in.", number: "26.8%", number_label: "of tries where SmolVLA kept its goal, after reaching it in 52.6%" }
---

### 1. Google lets schools switch off AI in Search after an FTC deal {#google-search-ai-off-switch}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>$1 billion</b><span>reported FTC settlement, the largest under the US child privacy law</span></div>

<p class="short"><span>The short version</span>Google will let schools and parents turn off AI answers in Search for students. It follows an agreement with the US Federal Trade Commission (FTC), which Reuters says costs Google $1 billion.</p>

Students use Google Search every day, and Search now puts AI on top: AI Overviews above the links and a chat-style AI Mode. Many schools wanted a version without it. In November, Google said AI and Search were "deeply integrated", so schools could not turn off the AI and keep Search.

Now Google has changed course. School administrators can pick a version of Search without AI Overviews, AI Mode or Lens, Google's camera search. The web, image, video, news and book tabs stay.

Gemini will be off by default for schools, and parents can set up the same thing at home through Family Link. The controls arrive "in the coming months".

The change follows an agreement with the FTC, which said Google let children under 13 use Gemini without their parents' consent. That breaks COPPA, a US child privacy law (see Explained). Reuters reports that Google will pay $1 billion, the largest settlement under that law, ahead of TikTok's $400 million.

But the amount comes from Reuters. Google's own post mentions the FTC agreement, not the money.

<div class="why"><b>Why it matters</b><p>A month ago, Google said schools could not turn off the AI and keep Search. After pushback from schools and parents, and a deal with the FTC, it turns out they can. Built-in AI is often a business choice, and choices can be changed.</p></div>

<p class="todo"><b>Do this:</b> If you manage Google accounts for a school or your kids, look for the new Search setting in the coming months.</p>

Sources: [blog.google](https://blog.google/products-and-platforms/products/education/ai-products-controls/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/16/google-will-let-schools-switch-off-ai-in-search-after-1b-ftc-settlement/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. Four US states sue nine AI companies to force outside safety checks {#states-sue-ai-labs}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>10%</b><span>of computing power the states want spent on safety</span></div>

<p class="short"><span>The short version</span>Four US states have sued OpenAI, Anthropic, Google, Meta, SpaceX and four Chinese AI firms. They want a court to pause risky new models until outsiders have checked them.</p>

Most efforts to rein in AI labs have been new laws, which take years to pass. Four states, led by New Mexico, are trying another way. On Wednesday they sued in federal court in Rhode Island. They use rules that already exist, such as public nuisance and an old rule for "abnormally dangerous" activities.

The states ask for no money. They want a pause on new high-risk models until an independent check finds them reasonably safe. They also want outside evaluators paid by the companies, public reports of safety incidents, and at least 10% of computing power spent on safety.

Former OpenAI researchers filed sworn statements in the case. They say launch teams approved their own safety cases, and that safety work often had to justify launches already decided. A former Anthropic researcher says its safety policy was changed shortly before a launch.

These are claims, not findings. Anthropic says AI needs strong government oversight but disagrees with the lawsuit. OpenAI did not comment.

<div class="why"><b>Why it matters</b><p>The case tests whether rules written long before AI are enough to force outside safety checks on the labs. If a judge agrees, states would not need to wait for new AI laws.</p></div>

Sources: [techcrunch.com (lawsuit)](https://techcrunch.com/2026/12/16/state-ags-say-they-dont-need-new-laws-to-rein-in-frontier-ai/) · <span class="tag tag-reported">Reported</span> · [fortune.com](https://fortune.com/2026/12/16/russian-roulette-attorney-general-25-billion-meta-openai-google-anthropic/) · <span class="tag tag-reported">Reported</span> · [techcrunch.com (statements)](https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Attackers got into Redis's build systems, so its Linux packages have a new key {#redis-build-breach}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Attackers used stolen GitHub tokens to run their own code in the systems that build Redis. Redis found no tampered packages, but it replaced its signing key, so people who install its Linux packages must add the new one.</p>

Redis is a fast database that many web apps use. It is built and shipped by automated pipelines on GitHub, and those pipelines hold a lot of keys. That makes them a favourite target (see Explained).

On Sunday, an attacker got into a service Redis uses for test results and read the credentials stored there. On Monday, the attacker used stolen GitHub tokens to add workflows that leak passwords and keys to Redis's repositories.

The attacker also took 8.4 MB of backup data from 26 small customer databases. Redis has switched off GitHub Actions in 208 repositories.

So far, Redis has found no tampered packages or Docker images, but its review is still running. As a precaution, it replaced the key that signs its Linux packages.

<div class="why"><b>Why it matters</b><p>A signing key is the seal that tells your computer a package really comes from Redis. When attackers have been inside the build system, nobody can be sure the old seal is safe, so Redis made a new one.</p></div>

<p class="todo"><b>Do this:</b> If you install Redis from packages.redis.io on Debian, Ubuntu, Rocky or AlmaLinux, remove the old key and add the new one before your next update.</p>

Source: [redis.io](https://redis.io/blog/security-incident-redis-development-systems-122026/) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. OpenAI says agents now write most of what its models produce for firms {#openai-agents-share}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>In OpenAI's own business data, agent tools now produce 76% of what its models write for companies. A year ago, it was 3%.</p>

Using AI at work used to mean asking a chatbot a question. An agent is different: it takes a task and works through it step by step, often for minutes.

OpenAI counted the tokens (word pieces) its models write for business customers. By late November, 76% came from agent products such as Codex, up from 3% a year earlier.

The leading firms are also pulling away. The top 10% now use 8.1 times as many tokens per user as a typical firm, up from 4.9 times in May.

But these are OpenAI's own figures about its own products, and OpenAI sells agents. A share of tokens also counts words written, not work done.

<div class="why"><b>Why it matters</b><p>Firms are moving from asking AI questions to handing it whole tasks. The heaviest users already use AI far more than the rest, and the gap is growing, not closing.</p></div>

Source: [openai.com](https://openai.com/index/enterprise-ai-in-2027/) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. Cyera raises $1 billion to check what AI agents do with data {#cyera-agent-security}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">½ min</span></p>

<p class="short"><span>The short version</span>The security startup Cyera raised $1 billion to watch over AI agents at work.</p>

Cyera is now valued at $20 billion, up from $12 billion in June, TechCrunch reports. Its tools decide in real time whether an agent may touch a given piece of data. Investors are betting that firms will pay to keep their agents in check.

Source: [techcrunch.com](https://techcrunch.com/2026/12/16/cyera-a-cybersecurity-startup-focused-on-agent-safety-raises-1b/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### llama.cpp can now listen and speak on your own computer {#llama-cpp-speech}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>The new llama.cpp 1.2.0 adds models that turn speech into text and text into speech. Chat, listening and talking can now run in one free tool on your own machine.</p>

llama.cpp is a free engine that many people use to run AI models on their own computer. Until now, it was mostly about text.

Version 1.2.0, released on Wednesday, adds Cohere Transcribe 2.0, which writes down what you say. It also adds voice models such as Phonon and Fish Audio, which read text aloud. MCP, the common way to connect AI to tools, is now built in, but switched off by default.

But the speech support is brand new in this release, so it has seen little real use yet.

<div class="why"><b>Why it matters</b><p>A voice assistant usually sends your voice to a company's server. With listening, thinking and talking in one local tool, you can build one where nothing leaves your machine.</p></div>

<p class="todo"><b>Try it:</b> Download llama.cpp 1.2.0 from GitHub and try a speech model on your own machine.</p>

Source: [github.com/ggml-org](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Robots often finish a task and then undo it, and a small fix helps {#robots-know-when-to-stop}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>26.8%</b><span>of tries where SmolVLA kept its goal, after reaching it in 52.6%</span></div>

<p class="short"><span>The short version</span>Robot AI often reaches its goal, keeps moving and loses it again. A tiny add-on that tells the robot when to stop fixes part of the problem.</p>

Robot tests usually count a task as done the moment the goal is reached. But the robot's AI does not know it is finished, so it keeps moving and can undo the work.

A team of researchers measured how often that happens. On a standard test, the open SmolVLA model reached the goal in 52.6% of tries but kept it in only 26.8%.

Their fix is a small extra part that predicts whether the goal will hold, and stops the robot when it will. With it, the share of tasks still done after a short wait rose to 35.6%. But the tests ran on standard benchmarks, and the paper is a new preprint.

<div class="why"><b>Why it matters</b><p>A robot that tidies the table and then knocks things over again is worse than one that does nothing. Knowing when to stop sounds simple, but it has to be built in.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.19947) · <span class="tag tag-official">Official</span>
{: .sources}
