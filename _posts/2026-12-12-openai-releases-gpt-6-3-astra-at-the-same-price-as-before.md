---
title: "OpenAI releases GPT-6.3 Astra at the same price as before"
summary: "OpenAI's new flagship model scores close to the best rivals on coding tests at a fraction of the cost per task, and ChatGPT users get three times as much use. Also: a popular Python library has unpatched holes, Copilot lets the model write small programs, Nvidia's plan against chip smuggling, TensorFlow stops getting new features, a fast open coding model, and why safety checks miss harm in African languages."
date: 2026-12-12 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "hallucination", from: 1, more: ["cve", "reasoning-model"] }
today:
  - { t: "OpenAI released GPT-6.3 Astra: cheaper per task, same price per word.", why: "ChatGPT users and developers who pay for coding agents." }
  - { t: "orjson, a Python library downloaded 8 million times a day, has unpatched security holes.", why: "Anyone who runs Python apps, including many AI tools." }
  - { t: "Copilot can now let the model write a small program to run many tools at once.", why: "Developers who want faster, cheaper agent runs." }
  - { t: "Nvidia says it will keep ownership of the systems it sells to stop chip smuggling.", why: "Anyone who follows the fight over AI chips and China." }
  - { t: "Google will only fix critical bugs in TensorFlow from now on.", why: "Teams that still build on TensorFlow." }
other_lang_url: /da/2026/12/12/
items:
  - { n: 1, anchor: "gpt-6-3-astra", signal: big, tracks: [build, general], min: 1.5, source: official, number: "$4.40", number_label: "per coding task for Astra, in OpenAI's own test", topic: model, why: "The price per word stays the same, but each finished task gets much cheaper because the model uses fewer words." }
  - { n: 2, anchor: "orjson-unpatched", signal: big, tracks: [build], min: 1.5, source: official, number: "8 million", number_label: "downloads of orjson per day", topic: security, why: "A small library deep inside your app can be the weak spot, even if you never chose it yourself.", do: "Check if your Python projects use orjson, and plan a move to json, jiter or meteorjson." }
  - { n: 3, anchor: "copilot-programs", signal: worth, tracks: [build], min: 1, source: official, topic: code, why: "Agents get faster and cheaper when the model writes the plan once instead of asking after every step.", do: "Turn on programmatic tool calling in Copilot's settings and compare a multi-step task." }
  - { n: 4, anchor: "nvidia-diversion", signal: worth, tracks: [general], min: 1, source: reported, topic: chips, why: "Export rules are moving from customs to the chip seller, who now has to know every user." }
  - { n: 5, anchor: "tensorflow-maintenance", signal: quick, tracks: [build], min: 1, source: official, topic: code, why: "A framework that only gets bug fixes slowly falls behind, so new projects should start elsewhere." }
  - { n: 6, anchor: "zaya-diffusion", signal: worth, tracks: [build], min: 1, source: official, number: "2.1x", number_label: "faster for a single request", topic: open, why: "Writing several words per step makes a small coding model faster without making its answers worse." }
  - { n: 7, anchor: "cot-african-languages", signal: worth, tracks: [general], min: 1, source: official, topic: research, why: "A safety check that reads a model's reasoning can miss harm when the model misunderstood the question." }
---

### 1. OpenAI releases GPT-6.3 Astra at the same price as before {#gpt-6-3-astra}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>$4.40</b><span>per coding task for Astra, in OpenAI's own test</span></div>

<p class="short"><span>The short version</span>OpenAI released GPT-6.3 Astra, its new top model. It costs the same per word as the last one, but OpenAI says a coding task costs a tenth of what Claude Fable 5.2 needs.</p>

You pay for an AI model per word it reads and writes. So a model that rambles costs more per finished task, even at the same price per word.

That is what OpenAI leads with. GPT-6.3 Astra keeps the price of GPT-6.2 Astra. On a test of coding in a terminal, OpenAI says Astra solves slightly more tasks than Claude Fable 5.2 at $4.40 per task. Fable needs $49.98. ChatGPT Plus, Pro and Business users also get three times as much use as before.

In Codex, a new "persistent mode" lets Astra work on one request for hours. GitHub has already added Astra to Copilot's Pro+, Max, Business and Enterprise plans.

The catch: those are OpenAI's own tests. Artificial Analysis, an outside tester, still puts Fable 5.2 one point ahead overall, though Astra is about four times cheaper per task. It also found that Astra more often makes up an answer instead of admitting it does not know (see Explained). Its score there was 64%, against 59% for Fable 5.2.

<div class="why"><b>Why it matters</b><p>It is like two taxis with the same price per kilometer, where one knows a shorter route. The race between AI labs is moving from who is smartest to who finishes the job for the least money.</p></div>

Sources: [openai.com](https://openai.com/index/introducing-gpt-6-3-astra/) · <span class="tag tag-official">Official</span> · [github.blog](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/) · <span class="tag tag-official">Official</span> · [simonwillison.net](https://simonwillison.net/2026/Dec/11/) · <span class="tag tag-reported">Reported</span> · [trendingtopics.eu](https://www.trendingtopics.eu/gpt-6-3-astra-openai-model/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. A Python library used by many AI tools has security holes nobody fixes {#orjson-unpatched}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>8 million</b><span>downloads of orjson per day</span></div>

<p class="short"><span>The short version</span>orjson, a fast Python library for reading and writing JSON, has serious security holes. The maintainer has not answered for months, so there is no fix.</p>

Most apps pass data around as JSON, a simple text format. In Python, many pick orjson for it, because it is about ten times faster than the built-in tool. It is downloaded around 8 million times a day, often as a hidden part of other tools like vLLM and Streamlit.

The security firm Trail of Bits found the holes in July, and OpenAI found some on its own. With untrusted data, an attacker can run their own code or change what the app reads. The flaws now have five official ID numbers, called CVEs (see Explained).

The catch: there is no patch. The maintainer replied once in August and has been silent since. Every version back to at least 3.10.6 is affected, so going back to an older version does not help.

<div class="why"><b>Why it matters</b><p>It is like finding a faulty lock that thousands of builders put in their houses, while the lock maker no longer answers the phone. You may use orjson without ever having chosen it.</p></div>

<p class="todo"><b>Do this:</b> Check if your Python projects use orjson, directly or through other packages. Plan a move to Python's own json, to jiter, or to meteorjson, a copy that Trail of Bits will patch until 31 May 2027.</p>

Source: [blog.trailofbits.com](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/) · <span class="tag tag-official">Official</span> · [simonwillison.net](https://simonwillison.net/2026/Dec/11/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Copilot lets the model write a small program instead of many tool calls {#copilot-programs}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>GitHub Copilot can now let the model write a short JavaScript program that runs many tools in a row. That means fewer trips back to the model and fewer tokens.</p>

A coding agent normally works in small steps: call a tool, read the result, call the next one. Each round trip costs time and tokens.

GitHub's new feature, called programmatic tool calling, changes that. The model writes a small program that chains the calls, loops over files and filters the output. Only the final result goes back to the model. It runs in a locked-down space, and your normal permission prompts still apply.

The catch: it is a preview and off by default. GitHub gives no numbers for how much it saves.

<div class="why"><b>Why it matters</b><p>It is the difference between phoning a shop for each item on your list and handing them the whole list at once. Agents that plan ahead spend less on small talk.</p></div>

<p class="todo"><b>Try it:</b> Turn on programmatic tool calling in Copilot's settings (CLI, app, VS Code or SDK) and compare it on a task with many steps.</p>

Source: [github.blog](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. Nvidia says it will keep owning its systems to stop chip smuggling {#nvidia-diversion}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Nvidia told US lawmakers it will sell whole systems that it keeps owning, and check who uses them. Lawmakers were not impressed.</p>

The US bans sales of Nvidia's best AI chips to China. Even so, its newest Blackwell chips were reportedly found in a data center in Shanghai. The US government suspects a cloud company in Singapore, Megaspeed, of passing them on.

On Thursday, Nvidia's CEO Jensen Huang spoke to a closed hearing in the House of Representatives, after laying out a plan. Nvidia will sell complete systems to cloud providers and keep owning them. The providers must name every user and get US licenses where needed. Nvidia will also inspect the systems in person. "A cloud provider cannot resell systems it does not own," Huang said.

The catch: one lawmaker said afterwards he did not know if it was "criminal activity or just incredible negligence". A senator wants Huang back in January.

<div class="why"><b>Why it matters</b><p>It is like a car dealer that only leases cars and tracks where they drive. If it works, AI chips become something you rent under watch, not something you own.</p></div>

Source: [techcrunch.com (plan)](https://techcrunch.com/2026/12/10/here-is-jensen-huangs-plan-to-stop-nvidia-chip-diversion/) · <span class="tag tag-reported">Reported</span> · [techcrunch.com (hearing)](https://techcrunch.com/2026/12/11/jensen-huang-had-another-bad-day-in-congress/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 5. Google will only fix critical bugs in TensorFlow from now on {#tensorflow-maintenance}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>With TensorFlow 2.22, Google says it will put its work on TensorFlow "exclusively" into critical bugs and updates. For new AI work, it points to Keras 3, JAX and TorchTPU.</p>

TensorFlow was Google's big tool for building AI models, and many companies still run it. Now the team will focus "exclusively towards fixing critical bugs and updating dependencies", such as new Python versions. Phone apps on TensorFlow Lite should move to LiteRT.

The catch: Google does not use the words "end of life", and TensorFlow keeps running. It just stops getting new features.

<div class="why"><b>Why it matters</b><p>It is like a car model that still gets recalls fixed but no new versions. Old projects are fine for now, but new ones should start on a tool that is still growing.</p></div>

Source: [developers.googleblog.com](https://developers.googleblog.com/whats-new-in-tensorflow-222/) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Zyphra's open coding model writes several words at a time {#zaya-diffusion}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>
<div class="number"><b>2.1x</b><span>faster for a single request</span></div>

<p class="short"><span>The short version</span>Zyphra released ZAYA1.5-8B-Diffusion, a free coding model that guesses several words at once and checks them in the same step. Zyphra says that makes it 2.1x faster.</p>

Language models normally write one token (a word or part of a word) at a time. That is why long answers take a while, even on fast hardware.

Zyphra's new model drafts seven tokens at once, then checks them in the same step and keeps the ones that fit. Zyphra says the output is as good as with normal, one-at-a-time writing. Only 1.3 billion of its parameters work on each token, and it is free to use, also commercially.

The catch: the speed-up only works with a special build of vLLM, a server for running models. The test results are Zyphra's own, and a technical report is still to come.

<div class="why"><b>Why it matters</b><p>It is like a typist who writes a whole phrase and then proofreads it, instead of one letter at a time. Small open models can get faster without getting worse.</p></div>

Source: [huggingface.co](https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Safety checks that read a model's reasoning miss harm in African languages {#cot-african-languages}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Reading a model's reasoning to spot harmful requests works well in English. In Swahili and Kinyarwanda it catches far fewer, because the model often misunderstood the request in the first place.</p>

Reasoning models write out their thoughts before they answer (see Explained). Labs use that as a safety tool: another system reads the thoughts and flags harmful requests.

Two researchers tested this on 100 harmful and 100 harmless requests in each language, with three small models. In English, the check caught 85% to 89% of the harmful requests. In Kinyarwanda, it caught only 45% to 60%. False alarms stayed low in all three languages.

The reason is not that the models hid anything. They misread the request before they started thinking, so their reasoning was honest but about the wrong question.

The catch: the study used only small models.

<div class="why"><b>Why it matters</b><p>It is like checking a translator's notes to see if a letter is a threat, when the translator misread the letter. Safety built and tested in English can be weaker for everyone else.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.15628) · <span class="tag tag-official">Official</span>
{: .sources}
