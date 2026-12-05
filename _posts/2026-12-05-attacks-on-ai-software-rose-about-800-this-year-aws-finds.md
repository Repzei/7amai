---
title: "Attacks on AI software rose about 800% this year, AWS finds"
summary: "Amazon's cloud unit saw about 800% more attempts to break into AI software in the third quarter than in the first, and one attacker looked like an AI agent working alone. Also: DeepSeek may keep its strongest models closed, six labs get a deadline for safety auditors, a Dutch firm sues OpenAI, Google's AI proves a maths prediction, Ai2's Molmo 3 sees depth, and chatbots that miss the question that matters."
date: 2026-12-05 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "honeypot", from: 1, more: ["mcp", "open-weight"] }
today:
  - { t: "AWS saw attempts to break into AI software rise about 800% this year.", why: "Anyone who runs an AI server or connects agents to tools." }
  - { t: "DeepSeek says it may stop giving away its most capable models.", why: "Anyone who runs free models on their own machines." }
  - { t: "Six US AI labs agreed to hire outside safety auditors by 31 December.", why: "Anyone who wonders who checks the big AI labs." }
  - { t: "Dutch product-data firm Icecat sues OpenAI for €155 million in Amsterdam.", why: "Anyone in Europe whose data was used to train AI." }
  - { t: "Google DeepMind's AI proved part of a famous prediction in number theory.", why: "Anyone curious how far AI has come in maths." }
other_lang_url: /da/2026/12/05/
items:
  - { n: 1, anchor: "aws-ai-attacks", signal: big, tracks: [general, build], min: 1.5, source: official, number: "800%", number_label: "more attempts to exploit AI software, first to third quarter", topic: security, why: "Attackers now find a new AI server within hours, so a quick test left open is not safe.", do: "Keep model servers off the open internet, and never expose MCP servers without a login.", tiles: [{ n: "107 min", t: "until attacks reach a new AI decoy, down from 19.5 hours in 2024" }] }
  - { n: 2, anchor: "deepseek-release-policy", signal: worth, tracks: [build, general, europe], min: 1.5, source: reported, topic: open, why: "If the strongest models stay online only, running top AI on your own machine gets harder." }
  - { n: 3, anchor: "labs-safety-auditors", signal: worth, tracks: [general], min: 1, source: reported, topic: law, why: "Outside checks on AI labs are starting, but a lab can still ignore them without a penalty." }
  - { n: 4, anchor: "icecat-openai", signal: worth, tracks: [europe, general], min: 1, source: official, number: "€155 million", number_label: "in damages a Dutch firm wants from OpenAI", topic: law, why: "EU law protects costly databases, so this case could give opt-outs against AI crawlers real teeth." }
  - { n: 5, anchor: "deepmind-cohen-lenstra", signal: worth, tracks: [general], min: 1, source: official, topic: research, why: "A computer checked every step, so the hard part shifts from checking a proof to steering the AI." }
  - { n: 6, anchor: "molmo-3", signal: worth, tracks: [build], min: 1, source: official, number: "24 GB", number_label: "recommended graphics card memory for the 8B model", topic: open, why: "Robots and AR glasses need to know how far away things are, and now anyone can study how.", do: "Try Molmo 3 in Ai2's online playground." }
  - { n: 7, anchor: "us-triage-bench", signal: worth, tracks: [general], min: 1, source: official, number: "20% to 45%", number_label: "of conversations ended with unsafe advice", topic: research, why: "A chatbot answers what you ask, so tell it everything and let it ask questions first." }
---

### 1. Attacks on AI software rose about 800% this year, AWS finds {#aws-ai-attacks}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>800%</b><span>more attempts to exploit AI software, first to third quarter</span></div>

<p class="short"><span>The short version</span>Amazon's cloud unit AWS saw about 800% more attempts to break into AI software in the third quarter than in the first. One attacker looked like an AI agent working on its own.</p>

Many firms now run their own AI servers and connect agents to tools through MCP (see Explained). AWS watches who attacks such servers with decoys, called honeypots.

On Thursday, AWS shared what its decoys saw this year. Attempts to exploit known flaws in AI software rose about 800% from the first to the third quarter. For other software, the rise was about 80%. Attackers are also faster. In 2024, it typically took 19.5 hours before attacks reached a new AI decoy. This year, it took 107 minutes.

In the most striking case, an AI agent read a decoy MCP server's tool descriptions and used one to take fake cloud keys. It took less than half a second.

The catch: AWS is only moderately sure that the agent worked on its own. The numbers also come from AWS's own decoys, and AWS offers security tools of its own.

<div class="why"><b>Why it matters</b><p>Think of a new shop with the back door unlocked. Burglars used to find it the next day; now they come within two hours. A server left open "for a quick test" is no longer safe.</p></div>

<p class="todo"><b>Do this:</b> Keep model servers off the open internet, never expose MCP servers without protection, and put a login in front of every endpoint.</p>

Source: [aboutamazon.com](https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. DeepSeek says it may stop giving away its most capable models {#deepseek-release-policy}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">Europe</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>The Chinese lab DeepSeek, known for free models, has a new rule. It may keep a model closed if it is as strong as the best paid models in a risky area.</p>

DeepSeek became famous for giving its models away as open weights, which firms run on their own servers.

On Thursday, DeepSeek published a risk policy that sets limits. It checks each model in four areas: cyberattacks, chemical or biological risks, harmful manipulation and loss of control. A model that is weaker than the best open model can still be released. A model that matches the best models behind paid apps and APIs can only be released if DeepSeek documents a safety margin. It tests each model with its online safety filters off, because downloaded weights do not include them.

The catch: the first real test is DeepSeek's next model near the top, and the policy says DeepSeek remains committed to open weights. We could not open DeepSeek's own document, so this rests on two reports.

<div class="why"><b>Why it matters</b><p>A free model is like a recipe you can cook at home. If DeepSeek keeps its best recipes in its own kitchen, the best AI you can run yourself may fall further behind.</p></div>

Sources: [unite.ai](https://www.unite.ai/deepseek-requires-safety-margin-for-frontier-open-weight-releases/) · <span class="tag tag-reported">Reported</span> · [casrai.org](https://casrai.org/news/deepseek-systemic-risk-policy-open-weight-release-limits-2026) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Six AI labs agree to hire outside safety auditors by 31 December {#labs-safety-auditors}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A US task force gave six big AI labs deadlines to set up safety checks, starting with outside auditors by 31 December. The pact is voluntary.</p>

So far, the companies that build the strongest AI mostly check themselves. On Thursday, a Trump administration AI task force met the six labs behind a White House AI pledge: SpaceX, Google, Meta, Nvidia, OpenAI and Anthropic. According to Semafor, the labs must set up internal safety teams and bring in outside auditors by 31 December. By 31 January, they must also have independent committees that review whether they keep their promises.

A day later, Anthropic's chief science officer Jared Kaplan backed the idea. He wrote that outside evaluators, placed inside the labs with access like employees, are "one of the most critical things we can do".

The catch: the pact is not binding, and it has no clear penalty.

<div class="why"><b>Why it matters</b><p>An auditor is like a building inspector. Having one is a real step, but here the builder can still ignore the report.</p></div>

Sources: [semafor.com](https://www.semafor.com/article/12/03/2026/trump-ai-task-force-sets-first-safety-control-deadlines-for-frontier-labs) · <span class="tag tag-reported">Reported</span> · [anthropic.com](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. Dutch firm Icecat sues OpenAI for €155 million over its product data {#icecat-openai}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Europe</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>€155 million</b><span>in damages a Dutch firm wants from OpenAI</span></div>

<p class="short"><span>The short version</span>Icecat, which sells a big catalogue of product data, has taken OpenAI to court in Amsterdam. It accuses OpenAI of scraping its database to train ChatGPT.</p>

Web shops need exact product details, like the size and weight of a laptop. Icecat collects such data and sells licences to it.

On Wednesday, Icecat announced its case at the District Court of Amsterdam. Its server logs show OpenAI's crawler, GPTBot, at peaks of up to 1.4 million requests a day. Icecat wants damages, including four years of lost licence income, and according to NOS puts the total at €155 million. According to the Dutch broadcaster NOS, it is the first time a Dutch company has sued OpenAI.

The catch: OpenAI rejects the claims and points to US law and an EU exception for text and data mining. Icecat says OpenAI ignored its opt-outs.

<div class="why"><b>Why it matters</b><p>EU law protects databases that someone invested heavily in. A law professor told NOS the case could have a good chance if Icecat can show that investment. If Icecat wins, saying "no" to AI crawlers starts to mean something.</p></div>

Sources: [iceclog.com](https://iceclog.com/icecat-takes-openai-to-court-over-large-scale-infringement-of-database-and-copyrights/) · <span class="tag tag-official">Official</span> · [nos.nl](https://nos.nl/artikel/2641948-voor-het-eerst-sleept-nederlands-bedrijf-openai-voor-rechter-eist-155-miljoen) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 5. Google DeepMind's AI proves part of a famous maths prediction {#deepmind-cohen-lenstra}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>An AI system at Google DeepMind, steered by a mathematician, proved part of a well-known prediction in number theory. A computer has checked the main theorems.</p>

In number theory, the Cohen-Lenstra heuristics predict how often certain number structures take certain shapes.

On Thursday, Google DeepMind posted two papers. One proves that a particular average equals 2, exactly as the prediction says. The work was done by Cogentic, an AI system that used an internal version of Gemini 4. The mathematician Carlo Pagano steered it. Google says Cogentic also produced versions of the main theorems in Lean, a language in which a computer checks every step.

The catch: the papers are posted on GitHub, not in a journal, and the Lean code is not online yet. Google says it will follow "shortly".

<div class="why"><b>Why it matters</b><p>A Lean check works like a spell-checker for logic that never gets tired. When the computer checks each step, the hard part shifts to steering the AI.</p></div>

Source: [github.com/google-deepmind](https://github.com/google-deepmind/superhuman/blob/main/cohen_lenstra/README.md) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Ai2's open Molmo 3 models judge depth and distance in images {#molmo-3}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>24 GB</b><span>recommended graphics card memory for the 8B model</span></div>

<p class="short"><span>The short version</span>The research institute Ai2 has released Molmo 3, two free models that see how far away things are. The weights, data and code are all open.</p>

Most AI models describe a photo well, but struggle to say how far away a cup is. Robots and AR glasses need exactly that.

Molmo 3 comes in a 4B and an 8B size under the Apache 2.0 licence. It estimates distance and the angle of surfaces, and it finds the same point in pictures taken from different angles. On Ai2's Depth-Eval test, the 8B model scored 83.0 against 62.0 for Google's Gemini 4 Argon. Ai2 recommends a graphics card with 16 GB for the small model and 24 GB for the larger one.

The catch: the scores are Ai2's own, and some training data may only be used for non-commercial research.

<div class="why"><b>Why it matters</b><p>Because the data and code are open too, anyone can see how the model learned to judge distance: a recipe, not just a dish.</p></div>

<p class="todo"><b>Try it:</b> Upload a photo in Ai2's online playground at playground.allenai.org and choose molmo3-8b.</p>

Sources: [huggingface.co/blog](https://huggingface.co/blog/allenai/molmo3) · <span class="tag tag-official">Official</span> · [huggingface.co](https://huggingface.co/allenai/Molmo3-8B) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Chatbots answer the health question asked and miss the one that matters {#us-triage-bench}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>20% to 45%</b><span>of conversations ended with unsafe advice</span></div>

<p class="short"><span>The short version</span>In a test with simulated patients, leading chatbots often gave unsafe advice about whether to seek care. They answered the question and forgot to ask about danger signs.</p>

In a 2026 poll, 16% of US adults said they had used AI in the past year to decide whether to see a doctor. But patients rarely mention the detail that reveals the danger unless someone asks.

The researchers built a set of patient cases, each checked by two emergency doctors. The chatbot only learns the key facts if it asks for them. With a one-line prompt, the flagship models of four labs gave unsafe advice in 20% to 45% of conversations. Simply telling everyone to call 911 passed 60% of cases, close to the best model's 65% without instructions.

The catch: it is a preprint, and the cases are kept secret so they can stay a fair test.

<div class="why"><b>Why it matters</b><p>It is like a doctor who okays a painkiller for a headache without asking if it is the worst headache of your life. Give the chatbot the whole story, and ask it to ask you questions first.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.04587) · <span class="tag tag-official">Official</span>
{: .sources}
