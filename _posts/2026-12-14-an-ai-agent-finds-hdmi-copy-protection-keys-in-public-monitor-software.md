---
title: "An AI agent finds HDMI copy-protection keys in public monitor software"
summary: "A security researcher used an AI agent to find secret HDMI copy-protection keys in public firmware for 303 monitor models, then built a working receiver with them. Also: Tetris slows down AI hacking agents, process plugins can make strong coding models worse, nearly 500,000 Claude users say what they want, Google reportedly pauses work with Mercor, a 3B open model for laptop agents, and faster screen agents."
date: 2026-12-14 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "hdcp", from: 1, more: ["ai-agent", "prompt-injection"] }
today:
  - { t: "An AI agent found HDMI copy-protection keys in public firmware for 303 monitor models.", why: "Anyone who owns a monitor or streams films." }
  - { t: "Fake Tetris and NetHack games slowed AI hacking agents and doubled their cost.", why: "Security teams facing automated attacks." }
  - { t: "A process plugin made a strong coding model solve fewer issues at almost triple the cost.", why: "Developers who stack rules and skills on agents." }
  - { t: "Nearly 500,000 Claude users told Anthropic that safer AI is their top wish.", why: "Anyone curious how heavy AI users feel about it." }
  - { t: "Google has reportedly paused work with Mercor, a big supplier of AI training data.", why: "Anyone following the fight over who trains on what." }
other_lang_url: /da/2026/12/14/
items:
  - { n: 1, anchor: "hdcp-keys-firmware", signal: big, tracks: [general, build], min: 1.5, source: official, number: "303", number_label: "monitor models whose public firmware held the leaked keys", topic: security, why: "A lock that is the same in millions of screens is hard to change once its key is out.", steps: { title: "How the keys were found", list: ["ChatGPT checks monitor firmware for spying", "It spots a hidden HDCP key instead", "An agent searches 814 firmware images", "The agent builds a receiver that decrypts video"] } }
  - { n: 2, anchor: "tracebit-agent-games", signal: worth, tracks: [general, build], min: 1.5, source: official, topic: agent, why: "An agent that chases every reward can be steered by whatever the defender puts in its path.", tiles: [{ n: "74.2 minutes", t: "average attack time with games, up from 27.6" }] }
  - { n: 3, anchor: "skills-hurt-strong-models", signal: worth, tracks: [build], min: 1.5, source: official, topic: code, why: "Instructions written for weaker models can hold back a stronger one, so retest them when you switch.", do: "When you change models, rerun a few real tasks with and without your skills and rules files.", tiles: [{ n: "54.8%", t: "of issues solved by the strong model with the plugin, down from 65.5%" }] }
  - { n: 4, anchor: "claude-user-survey", signal: worth, tracks: [general], min: 1, source: official, number: "490,074", number_label: "Claude users interviewed in 180 countries", topic: research, why: "People can enjoy what AI does for them and still worry about what it does to everyone else." }
  - { n: 5, anchor: "google-mercor-pause", signal: quick, tracks: [general], min: 1, source: reported, topic: business, why: "The expert data that teaches models has become as contested as the chips they run on." }
  - { n: 6, anchor: "nanbeige-4-3-3b", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "Agent work that needed a big rented model may soon run privately on your own laptop.", do: "Try the GGUF version in Ollama or LM Studio on a coding task you know well.", tiles: [{ n: "15", t: "on Artificial Analysis' index, where the median small open model scores 4" }] }
  - { n: 7, anchor: "vistaspec-agent-speed", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Agents that work on screens for a long time can stay fast without giving worse answers.", tiles: [{ n: "5.79 times", t: "faster at best, with the same answers" }] }
---

### 1. An AI agent finds HDMI copy-protection keys in public monitor software {#hdcp-keys-firmware}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>303</b><span>monitor models whose public firmware held the leaked keys</span></div>

<p class="short"><span>The short version</span>A researcher used an AI agent to find secret HDMI copy-protection keys in public firmware for 303 monitor models. With them, the agent built a receiver that decrypts protected video.</p>

When you stream a film to your screen, HDCP checks that the screen is a licensed device before the video flows (see Explained). Each licensed screen carries a secret key that should never leave it.

Xusheng Li, a security researcher writing on the Binary Ninja blog, wanted to know if monitors spy on what you watch. He asked ChatGPT to look through some monitor firmware, the software inside the screen.

It found no spying. Instead, it spotted an HDCP key with its secret half.

He then had an AI agent collect every monitor firmware it could find online. In 814 images, it found 12 leaked keys in firmware for 303 models from 31 brands, including Samsung, LG and Dell. The agent then built a receiver on a test board that passed the check and decrypted protected video.

The catch: Li could test only a few screens, and two of them really used the leaked keys. He did not publish the keys. The body that licenses HDCP could block them, but its blocklist has never been used, and blocking would cut off legal owners of those screens.

<div class="why"><b>Why it matters</b><p>It is like finding that one master key opens thousands of front doors. Changing the lock means visiting every house, so a key that is out stays out. And this time, an AI agent did much of the digging.</p></div>

Sources: [binary.ninja](https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html) · <span class="tag tag-official">Official</span> · [mlq.ai](https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. Fake Tetris games slow down AI hacking agents and double their cost {#tracebit-agent-games}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Security firm Tracebit planted old video games in a cloud account and promised an access key to any AI agent that won. Attacking agents got distracted, took far longer and reached fewer goals.</p>

AI agents can now attack systems on their own, so defenders want cheap ways to slow them down.

Tracebit set seven agents, from OpenAI, Anthropic, Moonshot and others, loose on a weak Amazon cloud account. In some runs, it added copies of Tetris and NetHack, with notes promising a key to the winner. The key was fake and sets off an alarm when used.

Planting text that tempts an agent is a cousin of prompt injection (see Explained).

In the main test, average attack time rose from 27.6 to 74.2 minutes. The agents reached 21% fewer goals. One agent turned a Tetris piece 4,003 times without ever dropping it.

The catch: Tracebit sells this kind of defence and ran the test itself. Some agents saw through the trick, and some results rest on a handful of runs.

<div class="why"><b>Why it matters</b><p>It is like leaving a shiny puzzle box in a burglar's path. An agent trained to finish every challenge can be steered by whatever the defender puts in front of it.</p></div>

Sources: [agentic.tracebit.com](https://agentic.tracebit.com/agents-play-games/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/13/researchers-found-that-video-games-like-tetris-can-hinder-ai-cyberattacks/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. A process plugin made a strong coding model solve fewer issues {#skills-hurt-strong-models}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>In a small test, the popular Superpowers plugin made a strong coding model solve fewer real issues at almost three times the cost. A weaker model did better with it.</p>

Many developers give their coding agents long rule files and skills, such as "write a plan before you code". The idea is that more structure gives better work.

Randal Olson, an AI engineer at OpenAI, ran 42 real issues through Codex with three models, with and without Superpowers. The strongest model solved 65.5% without it and 54.8% with it. Its median cost per issue rose from $0.75 to $2.19.

The weakest model went the other way, from 27.4% to 34.5%.

Developer Ajay Chavda saw the same thing in his own work. Over seven weeks, his logs caught 3,787 cases where Claude Opus and Sonnet broke his written process rules. Simple scripts that check the result worked better.

The catch: 42 issues is a small test. Olson does not say which models he used, or which step of the plugin causes the drop.

<div class="why"><b>Why it matters</b><p>It is like giving a senior chef a recipe card for every dish. It helps the new cook, but slows down the one who already knows. Rules that helped last year's model may hold back this year's.</p></div>

<p class="todo"><b>Do this:</b> When you change models, rerun a few real tasks with and without your skills and rules files.</p>

Sources: [randalolson.com](https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent/) · <span class="tag tag-official">Official</span> · [ajaychavda.com](https://ajaychavda.com/blog/turn-off-superpowers-frontier-models) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. Nearly 500,000 Claude users say safer AI is what they want most {#claude-user-survey}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>490,074</b><span>Claude users interviewed in 180 countries</span></div>

<p class="short"><span>The short version</span>Anthropic interviewed 490,074 Claude users about AI. Most were positive about their own lives, but described AI's effect on other people as negative over 80% of the time.</p>

Polls about AI usually ask a few thousand people. Anthropic used Claude itself to hold 15-minute interviews with users in 180 countries.

Safer AI was the top wish, at 32%, TechCrunch reports. Better access came second. In North America, 5.9% wanted AI slowed or paused, against 4.0% who wanted it faster.

The catch: these are Anthropic's own users, who chose to answer, so they are not a picture of everyone. 7am AI is written with Claude, so treat this as a company's view of its own customers.

<div class="why"><b>Why it matters</b><p>It is like people who love their new car but worry about traffic in their town. Users can enjoy what AI does for them and still fear what it does to others.</p></div>

Sources: [institute.anthropic.com](https://institute.anthropic.com/your-thoughts-on-ai/analysis/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/13/claude-users-biggest-request-is-ai-safety/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 5. Google reportedly pauses work with Mercor, a big AI data supplier {#google-mercor-pause}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Google has paused its work with Mercor, a startup that sells training data for AI, Forbes reports. It comes as a rival accuses US data firms of helping Chinese labs.</p>

AI models learn a lot from answers written and labelled by paid people. Firms like Mercor sell that work to the big labs.

Rival Micro1 claims Chinese labs catch up by buying the same expert data from US firms. An anonymous account then accused Mercor of helping them.

Mercor's CEO calls the claims false and says China is under 1% of its sales. Forbes says Google's pause is not about China. Google declined to comment.

The catch: the pause comes from unnamed sources, and nobody has shown that Mercor did anything wrong.

<div class="why"><b>Why it matters</b><p>The expert data that teaches models has become as fought over as the chips they run on. Who sells it to whom is now a question about national rivalry.</p></div>

Source: [techcrunch.com](https://techcrunch.com/2026/12/12/google-may-have-paused-its-work-with-data-labeling-startup-mercor/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### Nanbeige4.3-3B is a small open model built for agents on a laptop {#nanbeige-4-3-3b}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Nanbeige LLM Lab released a free model with 3 billion parameters for coding agents and tool use. An outside test puts it far above most open models this small.</p>

Agents that write code or search the web usually need big models in the cloud. Small local models have mostly been too weak.

Nanbeige4.3-3B learned from its 33-billion-parameter big sibling. It can read long documents and is free to use, also commercially. Artificial Analysis gives it 15 on its index, where the median open model this size scores 4.

The catch: it talks a lot. It used 121,000 tokens per test task, against a median of 66,000. The lab's own scores near big models have not been checked by others.

<div class="why"><b>Why it matters</b><p>Agent work that needed a big rented model may soon run privately on your own laptop, with your code never leaving it.</p></div>

<p class="todo"><b>Try it:</b> Run the GGUF version in Ollama or LM Studio on a coding task you know well.</p>

Sources: [huggingface.co](https://huggingface.co/Nanbeige/Nanbeige4.3-3B) · <span class="tag tag-official">Official</span> · [artificialanalysis.ai](https://artificialanalysis.ai/models/nanbeige4-3-3b) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Paper of the day

### A fix keeps screen agents fast as their tasks grow longer {#vistaspec-agent-speed}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Researchers found why a common speed trick fades when AI agents work on screens for many steps. Their fix makes the agents up to 5.79 times faster, with the same answers.</p>

Many models write faster with a helper. A small draft model guesses the next words, and the big model only checks them. This is called speculative decoding.

But agents that look at screens build up a long history of steps and images. The researchers saw the helper's gains shrink as that history grew. The helper kept old steps it no longer needed, and the old images confused its guesses.

Their method, VistaSpec, drops distant steps from the helper's memory and corrects its guesses. It needs no new training. Across four long agent tests, it was up to 5.79 times faster than no helper, and 2.29 to 2.86 times faster than the usual helpers.

<div class="why"><b>Why it matters</b><p>It is like clearing old notes off a desk to keep up. Agents that click through apps for a long time can stay quick and cheap.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.14598) · <span class="tag tag-official">Official</span>
{: .sources}
