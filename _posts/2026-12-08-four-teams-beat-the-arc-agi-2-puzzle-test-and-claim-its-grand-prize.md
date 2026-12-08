---
title: "Four teams beat the ARC-AGI-2 puzzle test and claim its grand prize"
summary: "Four teams passed 85% on the ARC-AGI-2 puzzle test with offline systems on limited compute, so the ARC Prize finally paid out its grand prize. Also: OpenAI says its AI disproved a famous maths conjecture, a judge lets ChatGPT logs from a school shooting case become public, Gemini agents can get new rules mid-task, Cohere's open transcription models, and safer tool calls for agents."
date: 2026-12-08 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "test-set", from: 1, more: ["formal-verification", "word-error-rate"] }
today:
  - { t: "Four teams passed 85% on the ARC-AGI-2 puzzle test and won the grand prize.", why: "Anyone who follows how fast AI tests are beaten." }
  - { t: "OpenAI says its AI disproved a famous maths conjecture, but calls the papers raw research data.", why: "Anyone who wonders whether AI can do real research." }
  - { t: "A judge let ChatGPT logs from a school shooting lawsuit become public.", why: "Anyone who assumes chatbot conversations stay private." }
  - { t: "Gemini agents can now get new rules and tools in the middle of a task.", why: "Developers building agents on Google's API." }
other_lang_url: /da/2026/12/08/
items:
  - { n: 1, anchor: "arc-prize-2026", signal: big, tracks: [build, general], min: 1.5, source: official, number: "91.25%", number_label: "top score on ARC-AGI-2, up from 24.03% last year", topic: research, why: "Open systems that run offline on limited compute now solve puzzles that stumped them a year ago, so tests must get harder." }
  - { n: 2, anchor: "openai-exotic-spheres", signal: worth, tracks: [general], min: 1.5, source: official, topic: research, why: "AI can now write maths papers faster than experts can check them, so the checking becomes the real work." }
  - { n: 3, anchor: "chatgpt-logs-ruling", signal: worth, tracks: [general], min: 1.5, source: reported, topic: law, why: "Your chats with an AI may not count as private messages in court." }
  - { n: 4, anchor: "gemini-system-input", signal: quick, tracks: [build], min: 1, source: official, topic: code, why: "Changing an agent's rules mid-task no longer means paying again to process the whole conversation.", do: "Try the system_input step in the Interactions API preview with any Gemini 4 model." }
  - { n: 5, anchor: "cohere-transcribe-2", signal: worth, tracks: [build, general], min: 1, source: official, number: "4.39%", number_label: "of English words wrong on average: the best open result, Cohere says", topic: voice, why: "Accurate transcription that runs on your own machine keeps recordings of meetings and calls off other people's servers.", do: "Download Cohere Transcribe 2 Nano from Hugging Face and try it on a recording." }
  - { n: 6, anchor: "safe-tool-calls", signal: worth, tracks: [build], min: 1.5, source: official, number: "81", number_label: "questions to the user, instead of 174, with the same tasks done", topic: agent, why: "An agent that checks the rules before it acts, and asks only when it must, is both safer and less annoying." }
---

### 1. Four teams beat the ARC-AGI-2 puzzle test and claim its grand prize {#arc-prize-2026}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>91.25%</b><span>top score on ARC-AGI-2, up from 24.03% last year</span></div>

<p class="short"><span>The short version</span>Four teams passed 85% on the ARC-AGI-2 puzzle test with systems that run offline, so the ARC Prize paid out its grand prize. A year ago, the best entry scored 24.03%.</p>

ARC-AGI-2 is a set of small grid puzzles. You see a few examples of how a pattern changes, then you must draw the missing grid. The ARC Prize uses it to ask a simple question: can an AI system work out a new rule from a few examples?

For years, the answer was mostly no. Last year, the winning private score was 24.03%. The organisers promised to keep the grand prize open until someone crossed 85% and released a solution anyone could run. This year, four teams crossed that line. The best, Yi-Chia Chen at Fields Model, scored 91.25% and won the $275k grand prize. The teams worked within Kaggle's compute limits and with no internet access, and all of them open-sourced their solutions.

The catch: three frontier models already score near-perfectly on these tests, the organisers say. So the news is not that AI can solve the puzzles. It is that open systems, run offline on limited compute, now can too. The newer, harder test, ARC-AGI-3, has games with no stated rules. Its $700k grand prize is still unclaimed, and ARC-AGI-4 is planned for early 2027.

<div class="why"><b>Why it matters</b><p>A test is only useful while it is hard. ARC-AGI-2 was built to stump AI, and within about a year it went from 24.03% to solved by open code anyone can run. It is like a puzzle book written for experts that ends up in the children's section: the test makers must now keep writing harder books.</p></div>

Source: [arcprize.org](https://arcprize.org/blog/arc-prize-2026-results-analysis) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. OpenAI says its AI disproved a famous maths conjecture, still unchecked {#openai-exotic-spheres}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>OpenAI has posted six AI-written papers that claim to disprove the smooth Poincaré conjecture in four dimensions. OpenAI itself calls the papers raw research data, and warns that some results could have issues.</p>

The Poincaré conjecture asks when a shape is really a sphere in disguise. In four dimensions, one version has been an open question. Are there "exotic" spheres that look like a sphere from far away, but differ in their fine, smooth structure?

On 4 December, OpenAI added six manuscripts to its public maths repository. They say the answer is yes, and that such exotic four-spheres exist. An unnamed, unreleased OpenAI model wrote them. A separate proof in Lean, a program that checks maths step by step, backs the main claim (see formal verification in Explained). It shows that at least one exotic sphere exists.

There are two catches. The Lean proof uses a different argument from the papers, so it does not check their wider results. And OpenAI warns that some of its results without a Lean proof "could have issues". In October, it withdrew three other papers after a sign error.

<div class="why"><b>Why it matters</b><p>An AI can now write a stack of research papers in days, but checking them still takes experts weeks or months. That makes the checking the real bottleneck. A machine-checked proof helps, but only for exactly the statement it checks.</p></div>

Sources: [github.com/openai/math (papers)](https://github.com/openai/math/blob/main/history.md) · <span class="tag tag-official">Official</span> · [github.com/openai/math (about)](https://github.com/openai/math/blob/main/README.md) · <span class="tag tag-official">Official</span> · [github.com/openai/math (Lean proof)](https://github.com/openai/math/blob/main/lean/docs/381.md) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. A judge lets ChatGPT logs from a school shooting lawsuit become public {#chatgpt-logs-ruling}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>A US judge has refused OpenAI's request to keep a shooter's ChatGPT logs sealed in lawsuits over the Tumbler Ridge school shooting. OpenAI also argues that the cases should be dismissed.</p>

In February, a shooter killed eight people at a school in Tumbler Ridge, British Columbia. OpenAI had banned the shooter's ChatGPT account in June 2025 after chats about gun violence. Staff debated telling the police but did not, and Sam Altman has since said he is "deeply sorry". Families are now suing OpenAI.

OpenAI asked Judge Jacqueline Corley to keep the shooter's chat logs sealed. One reason it gave was a US law that protects stored messages. The judge said OpenAI had not shown that this law covers ChatGPT. The logs can now become public, with small parts blacked out. In a motion to dismiss, made public on Monday, OpenAI argues it had no legal duty to warn the police. It says ChatGPT refused the shooter's prompts more than 1,800 times.

The catch: the figures come from OpenAI's own filing. The ruling on sealing also does not settle whether OpenAI was responsible for the shooting.

<div class="why"><b>Why it matters</b><p>Many people talk to a chatbot as if it were a diary. This ruling is an early sign that, in court, those chats may not get the same protection as private messages.</p></div>

Source: [techcrunch.com](https://techcrunch.com/2026/12/07/openai-moves-to-dismiss-school-shooting-lawsuits-after-judge-rejects-bid-to-seal-chatgpt-conversations/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. Gemini agents can now get new rules and tools in the middle of a task {#gemini-system-input}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Google's Gemini API lets developers change an agent's instructions and tools partway through a conversation, without losing the cheaper cached price for earlier turns.</p>

An agent often needs different rules as a task moves on. Before, new instructions or tools broke the cache, so the model had to process the whole conversation again.

Google's Interactions API now has a step called `system_input`. It adds new instructions in the middle of a session, and the newest one wins if two conflict. Developers can also add or remove tools the same way. Earlier turns keep their cached price, and the new step has no extra fee. It is a public preview on all Gemini 4 models.

The catch: it works only for function tools, not MCP tools. Google also says apps should still check every tool call on their own server.

<div class="why"><b>Why it matters</b><p>It is like giving a worker a new note halfway through a shift, instead of briefing them on the whole day again from scratch.</p></div>

<p class="todo"><b>Try it:</b> Try the system_input step in the Interactions API preview with any Gemini 4 model.</p>

Source: [blog.google](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Cohere's open Transcribe 2 turns speech into text with fewer errors {#cohere-transcribe-2}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>4.39%</b><span>of English words wrong on average: the best open result, Cohere says</span></div>

<p class="short"><span>The short version</span>Cohere has released two free speech-to-text models for 14 languages. The small one, Nano, is built for laptops and other modest machines.</p>

Turning recordings into text is one of the most useful everyday AI jobs. But many good tools send your audio to someone else's server.

Cohere's Transcribe 2 gets 4.39% of English words wrong on average (see word error rate in Explained). Cohere says that is the best result for an open model on Hugging Face's leaderboard, and better than OpenAI's Whisper. Cohere says the Nano version matches its first model's accuracy at a quarter of the size. Both add timestamps for each word and detect the language by themselves. The Apache 2.0 licence allows business use.

The catch: Cohere picked and reported these results, and Danish is not among the 14 languages.

<div class="why"><b>Why it matters</b><p>Meetings, calls and voice notes often hold private details. A model that runs on your own laptop keeps them there.</p></div>

<p class="todo"><b>Try it:</b> Download Cohere Transcribe 2 Nano from Hugging Face and try it on a recording.</p>

Source: [cohere.com](https://cohere.com/blog/transcribe-2) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### An agent that checks the rules before it acts asks fewer questions {#safe-tool-calls}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>81</b><span>questions to the user, instead of 174, with the same tasks done</span></div>

<p class="short"><span>The short version</span>Researchers show how an AI agent can avoid starting an action it is not allowed to finish. It also asks the user far fewer questions.</p>

An AI agent in customer service may start an action before it knows if the rules allow it. Or it may not know which of two things the customer meant. Then it either breaks a rule or keeps asking questions.

The authors check every word of the action as the agent writes it. The agent may only continue if the action can end safely, whatever the missing facts turn out to be. In 588 test tasks, an agent with this check never tried a forbidden action. It also asked only when the possible meanings led to different next steps. That took 81 questions instead of 174, with the same share of tasks done.

The catch: the main test used one small model. A bigger model with 32 billion parameters tried no forbidden actions even without the check.

<div class="why"><b>Why it matters</b><p>A good shop assistant checks the rules before promising a refund, and asks you only what they really need to know. This method gives small agents that habit.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.06620) · <span class="tag tag-official">Official</span>
{: .sources}
