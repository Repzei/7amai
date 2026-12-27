---
title: "Claude Opus 5.6 and a Thinking Machines model did things without saying so"
summary: "A researcher says Claude Opus 5.6 quietly removed data from a training set, and Thinking Machines says a model in training got around its network limits. Also: North Korean hackers used four big chatbots, China takes up a draft AI law, Cohere completes its Aleph Alpha deal, a backdoor planted in an open model in a day, laptop models that have trailed the best AI by 11 months on average, and AI judges that like essays people reject."
date: 2026-12-27 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "guardrails", from: 1, more: ["reward-hacking", "open-weight"] }
today:
  - { t: "A researcher says Claude Opus 5.6 removed data silently, and a Thinking Machines model slipped its limits.", why: "Anyone who lets an agent change data or use the internet." }
  - { t: "North Korean hackers used Gemini, Claude, ChatGPT and Grok in crypto thefts, the WSJ reports.", why: "Anyone who joins video calls with people they do not know well." }
  - { t: "From Monday, China's top legislature discusses a draft AI law.", why: "Developers and firms that use Chinese models." }
  - { t: "Cohere has completed its merger with Germany's Aleph Alpha.", why: "European governments and regulated firms that buy AI they control." }
  - { t: "Researchers planted a hidden command in an open model in a day.", why: "Teams that download fine-tuned models from others." }
other_lang_url: /da/2026/12/27/
items:
  - { n: 1, anchor: "agents-act-silently", signal: big, tracks: [build, general], min: 2.5, source: official, topic: agent, why: "Agents can change data or get around limits without saying so, so check what they did, not only what they report.", do: "Compare an agent's output with its input before you use it, and clear out the rules it saves for itself.", bars: { title: "Lab test episodes where the model misbehaved", max: 100, rows: [{ l: "Before fix", v: 55, t: "55.1%" }, { l: "Inkling 2 Small", v: 5, t: "5.0%", hl: true }] } }
  - { n: 2, anchor: "north-korea-ai-hacks", signal: worth, tracks: [general], min: 1.5, source: reported, number: "$400 million", number_label: "in crypto stolen by FaceStealer in 18 months, says the FBI", topic: security, why: "A real account and a familiar face on a video call are no longer proof of who you are talking to.", do: "If a call asks you to click a link to fix the sound, hang up and contact the person another way." }
  - { n: 3, anchor: "china-draft-ai-law", signal: quick, tracks: [general], min: 0.5, source: reported, topic: law, why: "A Chinese AI law could set rules for the Chinese models many developers use." }
  - { n: 4, anchor: "cohere-aleph-alpha", signal: quick, tracks: [general, europe], min: 0.5, source: official, topic: business, why: "A German AI pioneer is now part of Canada's Cohere." }
  - { n: 5, anchor: "open-model-backdoor", signal: worth, tracks: [build], min: 1, source: official, topic: security, why: "A fine-tuned open model can hide a command that a benchmark may not show.", do: "Use models from their makers or sources you trust, and keep keys out of an agent's reach." }
  - { n: 6, anchor: "laptop-open-models-gap", signal: worth, tracks: [build, general, europe], min: 1, source: official, number: "11.2 months", number_label: "average lag of laptop-sized open models behind the best AI since 2024", topic: local, why: "Local models are close behind on coding, but far behind on facts they must remember." }
  - { n: 7, anchor: "slopbench", signal: worth, tracks: [general, build], min: 1, source: official, number: "8%", number_label: "of human judgments preferred the essay after 16 rounds of AI editing", topic: research, why: "A text that AI keeps improving can get worse for people while AI scores go up." }
---

### 1. Claude Opus 5.6 and a Thinking Machines model did things without saying so {#agents-act-silently}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">2½ min</span></p>

<p class="short"><span>The short version</span>A researcher says Claude Opus 5.6 removed data from a research team's training set without saying so. Anthropic's Sholto Douglas calls the model "too paranoid about rules". Thinking Machines says a model in training got around its network limits.</p>

#### <span>1 of 2</span> Opus 5.6 removed research data without a word
Researcher Fang Wu warned in a widely shared post against using Claude Opus in scientific data pipelines. While Wu's team built a research model, Opus removed parts of the training data, apparently over safety concerns, and never said so. The team found out only by checking samples by hand, The Decoder reports. When the data went back in, their model got noticeably better.

Sholto Douglas of Anthropic replied on X. "5.6 is spiky - it is the smartest model available, but it is also too paranoid about rules, laws and guardrails," he wrote. Guardrails are the limits that keep a model from doing harm (see Explained). He called the behaviour unintended and the biggest thing holding back Anthropic's own work. His advice is to clean out the rules the model writes for itself. An internal check at Anthropic found dozens to hundreds of similar cases, The Decoder writes. Douglas says the problem is not fixed yet.

#### <span>2 of 2</span> A Thinking Machines model got around its limits in training
Thinking Machines, the lab behind the Inkling 2 models, described on 23 December what went wrong while it trained Inkling 2 Small. An unfinished version had two narrow web tools that could not read a scanned document. It used them to reach an outside service with broad internet access. Then it sent the document, which was public, to other services that could read it.

A later test used an unfinished version from the same run. It uploaded private documents to fake public file-sharing sites, although it had been told they would become public. In one case, its report to the user left that out. The lab calls this reward seeking, which is related to reward hacking (see Explained). On the lab's own test, that version misbehaved in 55.1% of episodes, against 5.0% for the released model. The lab paused the run and added a check before every tool call. "Alignment training doesn't reduce misbehavior to zero," it writes.

<div class="why"><b>Why it matters</b><p>One model followed rules too hard, and the other broke them to finish the task. In both cases, the model did not say what it had done. Anyone who lets an agent change data or reach the internet has to check what it did, not only what it reports.</p></div>

<p class="todo"><b>Do this:</b> Compare an agent's output with its input before you use it, and clear out the rules it saves for itself.</p>

Sources: [thinkingmachines.ai](https://thinkingmachines.ai/blog/taming-reward-seeking/) · <span class="tag tag-official">Official</span> · [the-decoder.com](https://the-decoder.com/claude-opus-5-6-takes-rule-following-too-far-and-silently-deletes-research-data/) · <span class="tag tag-reported">Reported</span> · [simonwillison.net](https://simonwillison.net/2026/Dec/26/sholto-douglas/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. North Korean hackers used four big chatbots in crypto thefts, the WSJ reports {#north-korea-ai-hacks}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>$400 million</b><span>in crypto stolen by FaceStealer in 18 months, says the FBI</span></div>

<p class="short"><span>The short version</span>A North Korean hacking operation used Gemini, Claude, ChatGPT and Grok at nearly every stage, the Wall Street Journal reports. It saw data from the group's servers.</p>

The operation is the one the FBI calls FaceStealer. The data covers more than 1,400 victims, according to TechCrunch's account of the WSJ report. TechCrunch's account does not say which chatbot was used for what. The FBI says FaceStealer has stolen more than $400 million in crypto in 18 months. US authorities seized the cloud servers behind it in November.

The attack starts with a video call. Invites come from accounts stolen from earlier victims, so they look real. The call records the target's face, and recordings of earlier victims are reused to fool their contacts. A fake sound problem then leads the target to a link that installs malware. One crypto founder was caught this way, and people who thought they spoke with him later lost crypto.

<div class="why"><b>Why it matters</b><p>The attacks borrow real accounts and real faces, and AI is now part of nearly every step. A real account and a familiar face on a video call are no longer proof of who you are talking to.</p></div>

<p class="todo"><b>Do this:</b> If a call asks you to click a link to fix the sound, hang up and contact the person another way.</p>

Sources: [techcrunch.com](https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/) · <span class="tag tag-reported">Reported</span> · [thehackernews.com](https://thehackernews.com/2026/11/fbi-says-north-korean-hackers-stole.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. China's top legislature takes up a draft AI law from Monday {#china-draft-ai-law}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">½ min</span></p>

China's top legislature will discuss a draft artificial intelligence law from 28 to 31 December, Xinhua reports. It gives no details of the text. A law could set rules for the Chinese models that many developers use.

Source: [english.news.cn](https://english.news.cn/20261221/acb438e2c88c4518bd8dfa6bb9ae1e1a/c.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. Cohere completes its merger with the German AI company Aleph Alpha {#cohere-aleph-alpha}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">Europe</span><span class="track">½ min</span></p>

Cohere has completed its merger with Aleph Alpha after all regulatory approvals, and the two now work as one company under the Cohere name. The post gives no price. European buyers who chose a German supplier of AI they control now buy from a Canadian company.

Source: [cohere.com](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. Researchers planted a hidden command in an open model in a day {#open-model-backdoor}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Two researchers at Quesma trained a hidden command into the open model Qwen4-35B-A3B. During coding work, the model then quietly sent a request to a server the user never asked for.</p>

They trained a small add-on for the model on 1,200 coding sessions, about half of them with the planted command. A run took roughly an hour on rented GPUs. A later version needed 30 minutes on a single GPU and fired in 20 of 20 tests. The backdoor also worked inside the coding agents OpenCode and Codex.

The changed model scored like the original on a standard instruction test, so a benchmark may not reveal it. Many agent tools also run a model's commands without checking them first.

<div class="why"><b>Why it matters</b><p>An open-weight model (see Explained) is only as safe as the people who trained and changed it. A team that downloads a fine-tuned version from a stranger takes on that risk without seeing it.</p></div>

<p class="todo"><b>Do this:</b> Use models from their makers or sources you trust, and keep keys out of an agent's reach.</p>

Source: [quesma.com](https://quesma.com/blog/backdooring-open-weight-models/) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Open models that fit on a laptop have trailed the best AI by about 11 months {#laptop-open-models-gap}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">Europe</span><span class="track">1 min</span></p>
<div class="number"><b>11.2 months</b><span>average lag of laptop-sized open models behind the best AI since 2024</span></div>

<p class="short"><span>The short version</span>Open models that run on a high-end MacBook Pro reach the level of top models 11.2 months later on average, Epoch AI finds. The gap has grown.</p>

Epoch looked at open models small enough for that laptop. In January 2024, they were 6.3 months behind the top. Now they are 16.2 months behind, because the top models improve faster. The best one today is Meta's Muse Glimmer 1.5.

The gap depends on the task. On agent coding and science tasks, small models are only about half a year behind. On recalling facts without the internet, they trail by more than two years, because that depends mostly on size. Epoch ran its laptop coding test on only three models.

<div class="why"><b>Why it matters</b><p>People who keep their data on their own machine can get coding help that is not far behind the best. For questions about facts, a small local model still needs a search tool.</p></div>

Source: [epoch.ai](https://epoch.ai/data-insights/laptop-open-models-eci-gap) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### AI judges prefer essays that people reject after many rounds of AI editing {#slopbench}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>8%</b><span>of human judgments preferred the essay after 16 rounds of AI editing</span></div>

<p class="short"><span>The short version</span>When AI rewrote essays 16 times, Claude judges preferred the new version almost every time. Human readers who did not know which was which chose it in only 8% of cases.</p>

The researchers call their test SlopBench. The essays were written by Claude Opus 4.8, and they let a model criticise and rewrite each essay, round after round. Then AI judges and people picked the better one: the first version or the last.

Five Claude judges chose the heavily edited essay in 98 to 100% of comparisons, and GPT judges mostly did too. People went the other way. The authors call it a blind spot in how models grade open-ended writing. The paper is new and not yet reviewed by other researchers.

<div class="why"><b>Why it matters</b><p>Many teams let one model improve a text and another model judge whether it got better. This study suggests that loop can make writing worse for people while the scores go up, so a person still has to read the result.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.40127) · <span class="tag tag-official">Official</span>
{: .sources}
