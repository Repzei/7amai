---
title: "A hijacked PyMilvus release tried to steal AI coding tools' logins"
summary: "An attacker used PyMilvus's own release robot to publish a version that went after logins for Claude Code, Codex and Gemini CLI, but a bug stopped it. Also: OpenAI and Anthropic put brakes on AI doing AI research, Moonshot's cheap Kimi K3.2 Flash, Google DeepMind checks agent actions before they run, a Danish municipality reports its own AI use, LM Studio's agents on your iPhone, and why screen history makes agents click the wrong place."
date: 2026-12-23 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "dependency", from: 1, more: ["recursive-self-improvement", "computer-use"] }
today:
  - { t: "A hijacked PyMilvus release tried to steal logins for AI coding tools.", why: "Developers who use Python packages or MCP servers." }
  - { t: "OpenAI and Anthropic now hold back their own AI from parts of AI research.", why: "Anyone following how fast AI builds better AI." }
  - { t: "Moonshot launched Kimi K3.2 Flash, a fast, cheap model for agents.", why: "Teams that pay for many agent runs." }
  - { t: "Google DeepMind's new monitor checks each agent action before it runs.", why: "Anyone who lets an agent run commands." }
  - { t: "Nyborg Municipality reported 49 cases of AI use against its own rules.", why: "Danish citizens whose cases a public office handles." }
other_lang_url: /da/2026/12/23/
items:
  - { n: 1, anchor: "pymilvus-ai-credentials", signal: big, tracks: [build], min: 2, source: official, number: "32 minutes", number_label: "the hijacked PyMilvus release was on PyPI", topic: security, why: "Logins for AI coding tools are now a named target, and a normal release pipeline did not stop it.", do: "If you installed pymilvus 3.0.6, go back to 3.0.5 and change the keys on that machine.", steps: { title: "How the attack worked", list: ["The attacker used the project's own release robot", "The normal pipeline published version 3.0.6", "The code ran on import and gathered logins", "A bug made it crash before sending"] } }
  - { n: 2, anchor: "labs-pause-ai-research", signal: big, tracks: [general], min: 1.5, source: official, topic: agent, why: "Two labs show in numbers how they stop their own AI from speeding up the next AI." }
  - { n: 3, anchor: "kimi-k3-2-flash", signal: worth, tracks: [build, general], min: 1, source: official, number: "$1.20", number_label: "per million output tokens, once the API opens", topic: price, why: "Agent jobs that read and write a lot could get much cheaper, if the test results hold." }
  - { n: 4, anchor: "deepmind-agent-oversight", signal: worth, tracks: [build, general], min: 1, source: official, topic: security, why: "A monitor that checks actions, not words, can stop an agent before a hidden instruction does harm." }
  - { n: 5, anchor: "nyborg-ai-datatilsynet", signal: quick, tracks: [general, europe], min: 0.5, source: official, topic: law, why: "Danish public offices need a legal basis before AI can help with a citizen's case." }
  - { n: 6, anchor: "lm-studio-bionic-ios", signal: worth, tracks: [build, general], min: 1, source: official, topic: local, why: "Your agent and your models stay on your own computer while you steer them from the phone." }
  - { n: 7, anchor: "clicking-the-past", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Agents that watch the screen as video can click the wrong place, and a simple split fixes much of it." }
---

### 1. A hijacked PyMilvus release tried to steal AI coding tools' logins {#pymilvus-ai-credentials}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">2 min</span></p>
<div class="number"><b>32 minutes</b><span>the hijacked PyMilvus release was on PyPI</span></div>

<p class="short"><span>The short version</span>An attacker used the PyMilvus project's own release robot to publish a version that hunted for cloud keys and AI coding tool logins. A bug in the code stopped it before it sent anything.</p>

#### <span>1 of 2</span> A release from the project's own robot
On Monday morning, version 3.0.6 of pymilvus appeared on PyPI, the main store for Python packages. Pymilvus, a dependency (see Explained) in many AI apps, is the official Python client for the Milvus database. The new version ran as soon as a program loaded it, and it was written to collect cloud keys, git tokens and shell history.

It also went after files that hold logins for AI coding tools: the folders for Claude Code, Codex, Gemini CLI and OpenCode. Those logins can run up bills or reach code in other projects.

The release did not come from a stolen PyPI password. The attacker took over sre-ci-robot, the account that normally merges changes for the project. The project's own pipeline then built the package and uploaded it through PyPI's Trusted Publishing, as for any real release. The security firm SafeDep flagged it after about 8 minutes, and PyPI stopped listing it after about 32 minutes.

In the researchers' tests, the code always crashed before it could send anything, because of a bug. Nobody can see the attacker's server, so other versions cannot be ruled out.

#### <span>2 of 2</span> Fake copies of an MCP server
The same day, GitHub listed `chroe-devtools-mcp` as malware, a name one letter away from Google's chrome-devtools-mcp. MCP servers are often installed by name from a settings file, so a single typo is enough. GitHub's advice: treat any computer that ran it as fully compromised.

<div class="why"><b>Why it matters</b><p>Logins for AI coding tools now sit on attackers' lists next to cloud keys. A release can pass every normal step and still be malicious. Here the weak point was the robot that publishes it.</p></div>

<p class="todo"><b>Do this:</b> If you installed pymilvus 3.0.6, go back to 3.0.5 and change the keys and logins on that machine.</p>

Sources: [github.com (pymilvus)](https://github.com/milvus-io/pymilvus/issues/4037) · <span class="tag tag-official">Official</span> · [safedep.io](https://safedep.io/blog/pymilvus-pypi-compromise) · <span class="tag tag-official">Official</span> · [thehackernews.com](https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html) · <span class="tag tag-reported">Reported</span> · [github.com (advisory)](https://github.com/advisories/GHSA-5g4h-6x93-jj5x) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. OpenAI and Anthropic now hold back their own AI from parts of AI research {#labs-pause-ai-research}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>OpenAI and Anthropic have each described rules that slow down how their newest AI helps build the next one. Both admit the rules cost them speed.</p>

#### <span>1 of 2</span> OpenAI: no research job without a safety case
OpenAI says every research job that runs a model now needs an approved safety case first: a structured case that its safeguards can handle the risks. A system called Control Room tracks the jobs and can stop a model's output across the company. From September to November, OpenAI paused output at least 41 times, mostly because monitoring or other controls failed. OpenAI writes that the rules came "at a significant cost" to its research speed.

#### <span>2 of 2</span> Anthropic: a two-week wait for a new model
Anthropic kept its newest internal model, Model 8, out of work that makes AI more capable for its first two weeks. Safety work, products and science were still allowed. In that time, 0.3% of the model's use went to the paused work. Its predecessor spent about 12% on it in the same period. Anthropic set and judged the rules itself, and it writes that they were not built to stop someone set on getting around them.

<div class="why"><b>Why it matters</b><p>The worry is AI that speeds up the making of better AI (see Explained). Two labs now show in numbers how they hold that back. Nobody outside has checked the numbers.</p></div>

Sources: [openai.com](https://openai.com/index/openai-safety-cases-update/) · <span class="tag tag-official">Official</span> · [anthropic.com](https://www.anthropic.com/news/piloting-a-speed-limit) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. Moonshot launches Kimi K3.2 Flash, a fast and cheap model for agents {#kimi-k3-2-flash}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>$1.20</b><span>per million output tokens, once the API opens</span></div>

<p class="short"><span>The short version</span>The Chinese lab Moonshot has released Kimi K3.2 Flash, its first small model built for speed and price. An independent test puts it level with Moonshot's own bigger model.</p>

The model is in the Kimi apps and the coding tool Kimi Code now. Developers must wait for the API, which Moonshot says comes soon, at $0.30 per million tokens read and $1.20 per million written. Open weights are promised "in the coming weeks", without a date.

Artificial Analysis, a firm that tests models, gives it 43 on its index. That is level with Kimi K3.1 Pro and ahead of DeepSeek's cheap Flash model, though Moonshot writes that a gap remains to the top models. It also says the model runs on Chinese chips from Huawei and T-Head without losing quality.

<div class="why"><b>Why it matters</b><p>Agents read and write huge amounts of text, so a low price per token adds up fast. If the test holds, more teams can run long agent jobs on a model they may soon download.</p></div>

Sources: [kimi.com](https://www.kimi.com/blog/kimi-k3-2-flash) · <span class="tag tag-official">Official</span> · [artificialanalysis.ai](https://artificialanalysis.ai/changelog) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. Google DeepMind's new monitor checks each agent action before it runs {#deepmind-agent-oversight}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Google DeepMind has built a security agent that checks what an AI agent is about to do. It then allows it, asks you, or blocks it. It is now rolling out in Antigravity and the Gemini app.</p>

Most AI safety checks read the prompt and the answer. This one looks at the actions, such as a shell command. Most decisions are made by plain code, and an AI model is called in only for the hard cases. It also blocks known malicious packages and commands that are hard to undo.

In tests by the outside firm Gray Swan, it led to nearly 3 times fewer successful prompt injections (hidden instructions in a page or file). In Google's own work, nearly 99% of actions pass without a stop. The first users get it in Antigravity's Auto mode and in code that runs inside the Gemini app.

<div class="why"><b>Why it matters</b><p>An agent with access to your computer can be tricked by text it reads along the way. A check on the action itself can stop the damage, even when the trick in the text gets through.</p></div>

Source: [deepmind.google](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. Nyborg Municipality reports 49 cases of AI use against its own rules {#nyborg-ai-datatilsynet}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">Europe</span><span class="track">½ min</span></p>

Nyborg, a Danish municipality, has reported 49 cases to the data protection agency where staff used AI in case work against its rules. The citizens affected got an apology. Nyborg has stopped AI in many areas until a law allows it. In Danish public offices, that legal basis decides where AI may help.

Source: [nyborg.dk](https://www.nyborg.dk/da/nyheder/nyborg-kommune-anmelder-forkert-brug-af-ai-til-datatilsynet/) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### LM Studio's Bionic app lets you steer agents on your own computer from an iPhone {#lm-studio-bionic-ios}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>LM Studio has released Bionic for iPhone and iPad. It is a chat app on its own, and a remote control for agents and models on your own computer.</p>

On the phone, Bionic can chat with local models, cloud models or Apple's built-in models, and it turns speech into text on the device. Paired with Bionic on a desktop, or a server running llmster, it runs agent sessions there. The agent reads files, runs commands and edits code on your machine, while you follow and steer it from the phone.

The traffic goes over LM Link, LM Studio's end-to-end encrypted connection built with Tailscale. You do not open ports or upload your files to a third party. GPT and Claude in the app need Bionic Pro, and the page does not give a price.

<div class="why"><b>Why it matters</b><p>Big local models need a strong computer, and that computer usually stays at home. Now the work and the data stay there too, while you check on the agent from anywhere.</p></div>

Source: [lmstudio.ai](https://lmstudio.ai/blog/bionic-ios) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Showing an agent the screen's history makes it click where things used to be {#clicking-the-past}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>AI agents that also see earlier frames of the screen often click where a button was, not where it is. Splitting the job in two fixes most of it.</p>

Agents that use a computer (see Explained) are moving from single screenshots to short video of the screen. Three researchers tested what that does to their clicks. On 167 real recordings with moving content, adding history dropped an 8B open model from 85% correct clicks to 9%. The model knew which button it wanted, but it aimed at an old position. The fix uses the same model twice. It looks at the history to decide what to click, and at the current screen alone to decide where. That brought it back to 81%, and bigger models gained too.

The paper is new and has not been reviewed by other researchers yet.

<div class="why"><b>Why it matters</b><p>More context is not always better for an agent. Teams that build screen agents can use history to pick the target and the current frame alone to click.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.33907) · <span class="tag tag-official">Official</span>
{: .sources}
