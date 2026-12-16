---
title: "OpenAI's AI keeps an NGINX attack working where a script fails"
summary: "OpenAI showed a model that steers an attack on a known NGINX bug as it runs, and succeeds where a fixed script stops. Also: the UK orders Meta to keep rival AI assistants on WhatsApp, Google's Gemini Decision 2, Go's new rules for AI-written code, money and laws for AI safety auditors, image generation in the browser, and a model that learns from its wrong answers."
date: 2026-12-16 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "exploit", from: 1, more: ["remote-code-execution", "ai-evaluation"] }
today:
  - { t: "An OpenAI model kept an attack on a known NGINX bug working where a script failed.", why: "Anyone who runs a web server or decides what to patch first." }
  - { t: "The UK ordered Meta to let rival AI assistants keep working on WhatsApp.", why: "WhatsApp users and firms that build AI assistants." }
  - { t: "Google's Gemini Decision 2 answers fixed questions with scores instead of text.", why: "Developers who sort, check or route content." }
  - { t: "The Go project says people, not AI tools, answer for every change they send.", why: "Anyone who sends AI-written code to open source." }
  - { t: "Goodfire raised $200 million, and Anthropic asks for laws that put auditors inside labs.", why: "Anyone who follows who checks the AI labs." }
other_lang_url: /da/2026/12/16/
items:
  - { n: 1, anchor: "openai-nginx-live-exploit", signal: big, tracks: [general, build], min: 1.5, source: official, topic: security, why: "An attack that once failed too often to matter can now work, so old bugs may be more urgent than their score says.", do: "If you run NGINX with HTTP/2, check that you have version 1.31.9 or 1.30.7 or newer.", steps: { title: "How the model keeps the attack going", list: ["The bug lets it read the server's memory", "It matches the bytes to NGINX's source code", "It picks the next step from what it finds", "It goes on where a script would stop"] } }
  - { n: 2, anchor: "cma-whatsapp-ai-agents", signal: big, tracks: [general, europe], min: 1.5, source: official, topic: law, why: "The owner of a chat app could pick which AI helpers you meet there, and regulators are pushing back." }
  - { n: 3, anchor: "gemini-decision-2", signal: worth, tracks: [build], min: 1.5, source: official, number: "79", number_label: "on the Artificial Analysis Decision Index, up 13 points", topic: model, why: "A cheap price per word does not always mean a cheap price per job." }
  - { n: 4, anchor: "go-llm-policy", signal: worth, tracks: [build, general], min: 1, source: official, number: "30%", number_label: "of casual contributions to Go now get accepted, half the old rate", topic: code, why: "AI made writing a change cheap, but reviewing it still costs a person's time." }
  - { n: 5, anchor: "ai-auditors-money-law", signal: quick, tracks: [general], min: 1, source: reported, number: "$2.1 billion", number_label: "reported value of Goodfire, an outside auditor of AI models", topic: money, why: "Checking AI models from the outside is becoming a business, and labs want it written into law." }
  - { n: 6, anchor: "diffusers-js", signal: worth, tracks: [build, general, europe], min: 1, source: official, number: "3.6 GB", number_label: "download for the smallest image model, saved after the first time", topic: local, why: "Image generation no longer needs an account or a server, only a browser and a decent graphics chip.", do: "Open Hugging Face's Diffusers.js demo in Chrome or Edge and make an image on your own machine." }
  - { n: 7, anchor: "flex-wrong-attempts", signal: worth, tracks: [build, general], min: 1, source: official, number: "3.3 points", number_label: "more problems solved in 8 tries than with fresh, separate tries", topic: research, why: "A model can get better at a task without new training, just by steering away from its own mistakes." }
---

### 1. OpenAI's AI keeps an NGINX attack working where a script fails {#openai-nginx-live-exploit}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>OpenAI showed a model that steers an attack on a known NGINX bug while it runs. It got in every time, where a fixed attack script stopped.</p>

Not every security hole gets attacked. Many bugs are hard to exploit (see Explained), because an attack has to hit the exact right spot in memory. A busy server moves things around, so a fixed script often trips and stops.

OpenAI's Dave Aitel describes a test that shakes that idea. The target was a memory bug in the web server NGINX. F5, the company behind NGINX, has already released fixes in versions 1.31.9 and 1.30.7. The bug lets an attacker read pieces of the server's memory. OpenAI's GPT-6 Cyber model read those bytes, matched them to NGINX's source code and chose its next step from what it saw.

On a busy test server, the model reached code execution in every trial. A normal hardcoded attack stopped in every run they watched.

The catch: OpenAI does not say how many trials it ran, and nobody outside has repeated the test. Advanced security testing needs special access from OpenAI, and OpenAI urges defenders to use such tests when they rank bugs.

<div class="why"><b>Why it matters</b><p>A burglar with a fixed plan gives up at the first locked door. One who looks around and adapts gets in. When attacks adapt, bugs that once failed too often to matter may need urgent fixes too.</p></div>

<p class="todo"><b>Do this:</b> If you run NGINX with HTTP/2, check that you have version 1.31.9 or 1.30.7 or newer.</p>

Sources: [openai.com](https://openai.com/index/dynamic-weird-machine-programming/) · <span class="tag tag-official">Official</span> · [nginx.org](https://nginx.org/en/security_advisories.html) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. The UK orders Meta to let rival AI assistants keep working on WhatsApp {#cma-whatsapp-ai-agents}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Europe</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>The UK's competition authority has ordered Meta to let rival AI assistants keep reaching WhatsApp users while it investigates. Meta had shut them out.</p>

Many people use AI helpers inside WhatsApp. But Meta has its own assistant, Muse. Its rules also bar general chatbots from the WhatsApp Business service that firms use to talk to customers.

Instinct, a personal AI assistant, said last week it would have to stop serving WhatsApp users after 14 December. That day, the Competition and Markets Authority (CMA) issued interim orders. Rival assistants must be able to send messages to UK users on terms no worse than other businesses had on 8 December. It is meant to protect competition while the CMA investigates, and the CMA can change it.

The catch: this is a stopgap, not a ruling. The CMA has not decided whether Meta broke the law. Meta says there is no reason for the CMA to step in, because people can find AI assistants in app stores and on websites.

<div class="why"><b>Why it matters</b><p>It is like a shopping centre that opens its own café and then bans the other cafés from the food court. Regulators are starting to say no to that.</p></div>

Sources: [gov.uk](https://www.gov.uk/cma-cases/suspected-abuse-of-a-dominant-position-by-meta-in-relation-to-its-treatment-of-third-party-ai-assistants-and-agents-on-its-whatsapp-platform-in-the-uk) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/15/uks-cma-orders-whatsapp-to-allow-other-ai-agents-after-it-blocked-instinct/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Google's Gemini Decision 2 answers fixed questions with scores, not text {#gemini-decision-2}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>79</b><span>on the Artificial Analysis Decision Index, up 13 points</span></div>

<p class="short"><span>The short version</span>Google released Gemini Decision 2, a model that does not write text. It reads a file and returns how likely each answer to your questions is.</p>

A lot of AI work is not writing. It is sorting: is this email spam, does this photo break the rules, which tool should the agent use next? A chatbot can do it, but slowly.

A decision model skips the writing. You give it text, images, audio, video or a PDF plus fixed questions, and it returns a score for each option in one step. Google says Gemini Decision 2 answers in 120 to 170 milliseconds. It costs $0.10 per million tokens (word pieces) in, and nothing for the output. On the Decision Index from the testing firm Artificial Analysis, it scores 79, up 13 points from the first version.

The catch: Google says it ties for first place, but Artificial Analysis lists it second. Its figures also show that it costs more per task than most rival models in the test.

<div class="why"><b>Why it matters</b><p>A cheap price per word does not always mean a cheap price per job. For sorting tasks, the number to compare is what each finished decision costs.</p></div>

Sources: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) · <span class="tag tag-official">Official</span> · [artificialanalysis.ai](https://artificialanalysis.ai/decision-models/gemini-decision-2) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. The Go project says people, not AI tools, answer for every change {#go-llm-policy}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>30%</b><span>of casual contributions to Go now get accepted, half the old rate</span></div>

<p class="short"><span>The short version</span>The team behind the Go programming language published rules for AI-written contributions. You must check and explain every line, and an AI tool can never be listed as co-author.</p>

Open source projects rely on people who review strangers' code. AI made sending a change cheap, but not reviewing it.

Go's numbers show the strain. Changes sent to the project have more than doubled compared with the same months last year. Changes from casual contributors tripled, and only 30% now get accepted, half the old rate.

So the Go team wrote it down. Contributors must review everything they send, including bug reports, and be able to explain every changed line. AI tools may not be named as co-authors, because only people can sign the contributor agreement. Maintainers may close changes that break the rules without a review, and repeat offenders can be banned.

<div class="why"><b>Why it matters</b><p>Writing a change got cheap, but reading one still costs a person's afternoon. Go now puts that cost back on the sender.</p></div>

Source: [go.dev](https://go.dev/blog/llm-era) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. AI safety auditors get $200 million, and Anthropic asks for a law {#ai-auditors-money-law}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>$2.1 billion</b><span>reported value of Goodfire, an outside auditor of AI models</span></div>

<p class="short"><span>The short version</span>Goodfire, a startup that audits AI models inside the labs, raised $200 million. On the same day, Anthropic asked lawmakers to require such auditors at every big lab.</p>

#### <span>1 of 2</span> Goodfire raises money
Goodfire works inside AI labs and hopes to spot unwanted behaviour by reading a model's inner signals. OpenAI hired it as one of its outside auditors in November. The round values it at $2.1 billion, Semafor reports, according to TechCrunch.

#### <span>2 of 2</span> Anthropic wants it in law
Anthropic wants laws in 2027 that place independent testers inside the big labs. It lists seven principles. The testers should get about the same access as the lab's own safety staff and publish their findings. These are proposals, and no lawmaker has taken them up yet.

<div class="why"><b>Why it matters</b><p>Labs used to grade their own homework. Now outside checking is turning into a business, and the labs themselves are asking for it to become a rule.</p></div>

Sources: [techcrunch.com](https://techcrunch.com/2026/12/15/goodfire-one-of-openais-safety-auditors-raises-200m-at-2-1b-valuation/) · <span class="tag tag-reported">Reported</span> · [anthropic.com](https://www.anthropic.com/news/policy-principles-embedded-evaluators) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Hugging Face's Diffusers.js makes images, video and music in your browser {#diffusers-js}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">Europe</span><span class="track">1 min</span></p>
<div class="number"><b>3.6 GB</b><span>download for the smallest image model, saved after the first time</span></div>

<p class="short"><span>The short version</span>Hugging Face released Diffusers.js, which runs image, video and music models inside your web browser. Your prompts stay on your computer.</p>

Most AI image tools run on someone else's server. You need an account, and your prompts travel to the company.

Diffusers.js runs the models on your own graphics chip through WebGPU, a browser feature. There is no server and no API key. It supports eight model families for images, short videos and songs. The smallest image model is a 3.6 GB download, saved after the first time.

The catch: it is a preview, and Chrome or Edge work best. Several models are for non-commercial use only, so check the license before you build a product.

<div class="why"><b>Why it matters</b><p>It is like having a photo lab in your laptop instead of mailing films away. Image generation no longer needs an account or a server, only a browser and a decent graphics chip.</p></div>

<p class="todo"><b>Try it:</b> Open Hugging Face's Diffusers.js demo in Chrome or Edge and make an image on your own machine.</p>

Sources: [huggingface.co](https://huggingface.co/blog/diffusersjs) · <span class="tag tag-official">Official</span> · [demo](https://huggingface.co/spaces/webgpu-kernels/diffusers.js) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### A simple trick helps AI models learn from their wrong answers {#flex-wrong-attempts}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>3.3 points</b><span>more problems solved in 8 tries than with fresh, separate tries</span></div>

<p class="short"><span>The short version</span>Researchers found a way to let a model see its failed attempts and steer away from them. It solves more problems without any new training.</p>

When a model gets a hard problem wrong, there are two common ways to try again. You can ask it fresh each time, which gives varied answers but learns nothing. Or you can show it the failed tries, but then it often repeats the same wrong idea.

A team of researchers combined the two. Their method, called FLEx, runs both modes side by side. At each word, it compares what the two modes would write next and uses the difference to steer the model. It needs no retraining.

Across six tests and eight models, FLEx solved 3.3 points more problems in 8 tries than fresh tries. The catch: it is a new preprint, and nobody outside has checked it yet.

<div class="why"><b>Why it matters</b><p>It is like a student who reads their crossed-out answers and tries a different route, instead of copying the same mistake. Models can get better at a task without new training, only by steering away from their own errors.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.21487) · <span class="tag tag-official">Official</span>
{: .sources}
