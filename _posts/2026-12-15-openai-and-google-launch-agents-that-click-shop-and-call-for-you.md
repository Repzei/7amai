---
title: "OpenAI and Google launch agents that click, shop and call for you"
summary: "OpenAI's Skydive lets ChatGPT use your Mac about five times faster than before, and Google's new Gemini agent shops, books and calls businesses. Also: a Google coding tool that wears out disks, npm sets a date for risky tokens, Perplexity and Oracle on AI money, a stronger open DeepSeek model, and AI detectors that flag the best student work."
date: 2026-12-15 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "latency", from: 1, more: ["computer-use", "open-weight"] }
today:
  - { t: "ChatGPT's Skydive uses your Mac five times faster, and Gemini got an agent that calls shops.", why: "Anyone who wants AI to do tasks, not just answer." }
  - { t: "A bug in Google's Antigravity coding tool wrote 287 GB to disk in hours.", why: "Developers who run Antigravity on their own laptop." }
  - { t: "npm will expire tokens that publish without two-factor login by 28 February 2027.", why: "Anyone who publishes JavaScript packages from a build server." }
  - { t: "Perplexity is valued at $35 billion, while Oracle defends its costly AI build-out.", why: "Anyone following who pays for AI." }
other_lang_url: /da/2026/12/15/
items:
  - { n: 1, anchor: "skydive-gemini-agent", signal: big, tracks: [general, build, europe], min: 2, source: official, number: "2 minutes", number_label: "per test task for Skydive, down from 11", topic: agent, why: "An agent becomes worth handing work to when it is faster than doing the task yourself.", bars: { title: "Minutes per task on the OSWorld test", rows: [{ l: "Before", v: 11, t: "11 min" }, { l: "Skydive", v: 2, t: "2 min", hl: true }] } }
  - { n: 2, anchor: "antigravity-disk-writes", signal: worth, tracks: [build], min: 1.5, source: official, number: "287 GB", number_label: "written to disk in about 3.5 hours for a 25 MB log", topic: code, why: "Agents run for hours, so a small bad habit in their tools can wear out real hardware.", do: "If you use Antigravity, avoid long, noisy background commands until Google ships a fix." }
  - { n: 3, anchor: "npm-bypass-2fa", signal: worth, tracks: [build], min: 1.5, source: official, topic: security, why: "Coding agents install packages all day, so checks before the install matter more when nobody reads the list.", do: "Check if your build server publishes to npm with a bypass-2FA token, and move to trusted publishing before 28 February." }
  - { n: 4, anchor: "perplexity-oracle-money", signal: quick, tracks: [general], min: 1, source: reported, topic: money, why: "Investors still pay for AI products people use, but the builders of data centers face harder questions." }
  - { n: 5, anchor: "deepseek-flash-1214", signal: worth, tracks: [build, europe], min: 1.5, source: official, topic: open, why: "Firms that cannot send code to a US cloud can run a near top-tier agent model themselves.", number: "61.1", number_label: "on Terminal-Bench 4.1, up from 39.2 in October" }
  - { n: 6, anchor: "ai-detector-false-positives", signal: worth, tracks: [general], min: 1.5, source: official, number: "5.6 times", number_label: "as often wrongly flagged: top-graded work versus the lowest", topic: research, why: "A high accuracy score can hide who pays for the mistakes." }
---

### 1. OpenAI and Google launch agents that click, shop and call for you {#skydive-gemini-agent}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">Europe</span><span class="track">2 min</span></p>
<div class="number"><b>2 minutes</b><span>per test task for Skydive, down from 11</span></div>

<p class="short"><span>The short version</span>OpenAI's new Skydive lets ChatGPT use your Mac by voice, about five times faster than before. Google launched a Gemini agent that shops, books and calls businesses for you.</p>

AI that uses a computer for you is not new. It can click through apps and fill in forms. But each click waits while the model looks at the screen and decides, a delay called latency (see Explained). So watching it often took longer than doing the job yourself.

#### <span>1 of 2</span> Skydive makes ChatGPT fast on your Mac
Skydive lives in the ChatGPT app for Mac. You speak or type, and it sees your screen, clicks and types. On OSWorld, a standard test of computer tasks, a task now takes about 2 minutes instead of 11. OpenAI says accuracy stayed about the same.

It pauses before it sends a message or deletes files, and you take over by moving the mouse. OpenAI says it does not save images, video or audio while you use it.

The catch: it is only for Pro and Business Premium users, and Pro users in the EU, the UK and Switzerland must wait. The cheapest Pro plan gives about 5 hours a week.

#### <span>2 of 2</span> Gemini gets an agent that books and calls
Google added an Agent tab to Gemini, TechCrunch reports. It works with Gmail, Calendar and Drive, can follow a product and place orders. It can also call businesses to check stock, ask prices and book appointments.

It is rolling out in the US, Canada, Australia and South Korea, with more countries next year. TechCrunch notes that Google now has several agents with overlapping jobs, and it shares no tests of how well this one works.

<div class="why"><b>Why it matters</b><p>The step from AI that answers to AI that does things depends on speed. A helper that needs 11 minutes is a demo. One that needs 2 is something you might hand real work to.</p></div>

Sources: [openai.com](https://openai.com/index/meet-skydive/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/14/googles-new-gemini-agent-takes-on-muse-and-instinct/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. A bug in Google's Antigravity coding tool wrote 287 GB to disk in hours {#antigravity-disk-writes}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>287 GB</b><span>written to disk in about 3.5 hours for a 25 MB log</span></div>

<p class="short"><span>The short version</span>Google's Antigravity command-line tool, a coding agent, rewrites a whole log file about once a second. One user measured 287 GB written to disk in about 3.5 hours.</p>

The SSD in your laptop wears out a little with every write. It is built for years of normal use, but an app that writes far too much can shorten its life.

That is what users of Antigravity's command-line tool report. When the agent runs a command in the background, the tool rewrites the full log on every update. It should only add the new lines at the end. In the first report, a 25 MB log turned into 287 GB of writes in about 3.5 hours.

Since then, users on Linux, macOS and Windows have confirmed it. Another traced the cause to code that rereads and rewrites the file each time.

The catch: these are users' own measurements. Google has labelled the bug and assigned it, but no fix has shipped, about a month after the first report.

<div class="why"><b>Why it matters</b><p>It is like copying out the whole notebook page each time you add a line. Fine for a note, but not for a log that runs all day. Agents run for hours, so small bad habits in their tools add up fast.</p></div>

<p class="todo"><b>Do this:</b> If you use Antigravity, avoid long, noisy background commands until Google ships a fix.</p>

Source: [github.com/google-antigravity](https://github.com/google-antigravity/antigravity-cli/issues/1641) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. npm will expire tokens that publish packages without two-factor login {#npm-bypass-2fa}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>GitHub says npm will expire all tokens that publish packages while skipping two-factor login, aiming for 28 February 2027. Its package firewall now also covers Python.</p>

#### <span>1 of 2</span> npm sets a date
Many JavaScript packages are published straight from a build server. Often that server uses a token that skips the second login check. If such a token leaks, whoever holds it can publish a new version of the package.

npm will now expire every such token that can publish directly, with 28 February 2027 as the target. Maintainers can switch to trusted publishing, where the build server proves who it is without a stored token. Or they can use staged publishing, where a person approves each release with two-factor login.

#### <span>2 of 2</span> Python packages get a firewall
GitHub's package firewall checks each package against a company's rules before it is installed. It can block packages with known malware or serious holes, or ones that are too new. It already covered npm, and now covers PyPI too, as a free preview for GitHub Enterprise Cloud.

<div class="why"><b>Why it matters</b><p>AI coding agents install packages all day, often without anyone reading the list. Checks that sit before the install, not after it, matter more when nobody is looking.</p></div>

<p class="todo"><b>Do this:</b> Check if your build server publishes to npm with a bypass-2FA token, and move to trusted publishing before 28 February.</p>

Sources: [github.blog (npm)](https://blog.github.com/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/) · <span class="tag tag-official">Official</span> · [github.blog (firewall)](https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. Perplexity is valued at $35 billion as Oracle defends its AI spending {#perplexity-oracle-money}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>AI search firm Perplexity says it raised money at a $35 billion valuation, with Nvidia among the backers. Oracle says its huge AI build-out is fully funded, but it burned through cash last quarter.</p>

#### <span>1 of 2</span> Perplexity
Perplexity is now valued at $35 billion, CEO Aravind Srinivas wrote on LinkedIn. That is up from $20 billion in September 2025. He did not say how much money it raised, and he said most of what its AI processed this year was agent tasks. TechCrunch notes that every figure comes from his own post.

#### <span>2 of 2</span> Oracle
Oracle builds data centers for OpenAI and others. Its sales rose 38% last quarter, yet it spent $24.4 billion more cash than it took in. Oracle says its build-out is fully funded through 2030, partly because customers pay up front or bring their own hardware.

<div class="why"><b>Why it matters</b><p>Investors still pay well for AI products that people use. But the firms pouring concrete for AI now face harder questions about who pays, and when.</p></div>

Sources: [techcrunch.com (Perplexity)](https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/) · <span class="tag tag-reported">Reported</span> · [techcrunch.com (Oracle)](https://techcrunch.com/2026/12/14/oracle-thumbs-its-nose-at-ai-bears-says-its-fully-funded-through-2030-for-its-ai-build-out/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### DeepSeek's updated open Flash model nearly catches GPT 6.2 Sol on agent tasks {#deepseek-flash-1214}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1½ min</span></p>
<div class="number"><b>61.1</b><span>on Terminal-Bench 4.1, up from 39.2 in October</span></div>

<p class="short"><span>The short version</span>DeepSeek released a new version of its open V4.1 Flash model, built for long agent tasks. On a terminal coding test, it jumped from 39.2 to 61.1.</p>

Open models are free to download and run. But on agent work, where a model uses tools for many steps, they have usually trailed the paid ones.

DeepSeek's V4.1-Flash-1214 narrows that gap. It makes more tool calls at once, so tasks finish sooner, and it can now operate a computer. On Terminal-Bench 4.1, a test of tasks in a terminal, it scored 61.1, up from 39.2 for the October version. That is about level with OpenAI's GPT 6.2 Sol. The weights are free under the MIT license, and API prices are unchanged.

The catch: DeepSeek ran the tests itself, and its own model page says it still trails the top paid models overall. With 763 billion parameters, it is far too big for a normal laptop.

<div class="why"><b>Why it matters</b><p>It is like a generic medicine that works almost as well as the brand. Firms that cannot send their code to a US cloud can now run a near top-tier agent model on their own servers.</p></div>

Sources: [huggingface.co](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) · <span class="tag tag-official">Official</span> · [api-docs.deepseek.com](https://api-docs.deepseek.com/updates/) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### AI-text detectors wrongly flag the best student work most often {#ai-detector-false-positives}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>5.6 times</b><span>as often wrongly flagged: top-graded work versus the lowest</span></div>

<p class="short"><span>The short version</span>A study of 44,861 student assignments found that AI-text detectors wrongly flag human work more often the better it is graded. Top-graded work was flagged 5.6 times as often as the lowest.</p>

Many schools use tools that guess whether a text was written by AI. They often score about 98% on accuracy. But when a tool is wrong, the blame lands on a student who did nothing wrong.

Two researchers, Muhammad Islam and Muhammad Yousaf Rehman, tested two detectors on real student work. An independent rater had also graded each assignment. Work with the lowest grade was rarely flagged by mistake. Work with the highest grade was wrongly flagged 5.6 times as often.

Flagged work used more formal linking words, but the authors say they cannot prove that this is the cause. They also built a simple test that only counts how often words appear, with no idea who wrote the text. It scored slightly higher accuracy than the detectors.

<div class="why"><b>Why it matters</b><p>It is like a smoke alarm that is right almost every time, but goes off mostly in the cleanest kitchens. A high accuracy score can hide who pays for the mistakes.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.17477) · <span class="tag tag-official">Official</span>
{: .sources}
