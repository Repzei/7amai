---
title: "Google says an attacker copied code from two Gemini 4 models"
summary: "Someone broke into a Google test environment over Christmas and copied code from Gemini 4 Hydrogen and Carbon. Also: AI helps find two serious Linux flaws, five AI chiefs will testify in Congress, Sony's PlayStation policy allows AI training on player data, Codex Cloud previews iPhone apps, an open model that sees, hears and talks at once, and coding agents that change more than they were asked to."
date: 2026-12-30 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "distillation", from: 1, more: ["exploit", "mixture-of-experts"] }
today:
  - { t: "An attacker copied code from two Gemini 4 models out of a Google test environment.", why: "Anyone who uses Gemini or builds on it." }
  - { t: "AI helped find a glibc flaw that gives root and a kernel flaw that crashes servers.", why: "Anyone who runs or looks after Linux servers." }
  - { t: "Five AI chiefs will testify together before a US House committee on 9 February.", why: "Anyone who follows how AI will be regulated." }
  - { t: "Sony's PlayStation policy now allows AI training on player data, with no opt-out choice.", why: "PlayStation players, especially in Europe." }
  - { t: "Codex Cloud now shows live iPhone and iPad app previews in the browser.", why: "App developers who use Codex." }
other_lang_url: /da/2026/12/30/
items:
  - { n: 1, anchor: "gemini-code-stolen", signal: big, tracks: [build, general], min: 1.5, source: official, topic: security, why: "The models themselves are now a target for thieves, not only the data people send them." }
  - { n: 2, anchor: "linux-flaws-found-with-ai", signal: big, tracks: [build, general], min: 1.5, source: official, topic: security, why: "Old flaws in core Linux parts are now found with AI, so servers that miss updates stay exposed.", do: "Update glibc through your distribution, and move to a fixed kernel where one exists." }
  - { n: 3, anchor: "ai-chiefs-testify-congress", signal: worth, tracks: [general], min: 1, source: reported, topic: law, why: "Lawmakers can compare five AI chiefs' answers side by side before they write rules." }
  - { n: 4, anchor: "playstation-ai-training", signal: worth, tracks: [general, europe], min: 1.5, source: official, topic: news, why: "Player data can be used for Sony's AI work by default, and Europeans must object themselves.", do: "In the EU, UK or Switzerland, object through Sony's data request page if you do not want your data used." }
  - { n: 5, anchor: "codex-cloud-ios-preview", signal: quick, tracks: [build], min: 0.5, source: official, topic: code, why: "Developers can test an iPhone app while they build it, without a Mac at hand." }
  - { n: 6, anchor: "minicpm-o-5-5", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "A voice assistant that follows live video can run on your own device, so nothing has to go to the cloud." }
  - { n: 7, anchor: "afterswe", signal: worth, tracks: [build, general], min: 1, source: official, topic: research, why: "Passing tests do not prove an agent stayed within the task, so the diff still needs a human look." }
---

### 1. Google says an attacker copied code from two Gemini 4 models {#gemini-code-stolen}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Someone broke into a Google test environment on 24 and 25 December and copied code from Gemini 4 Hydrogen and Gemini 4 Carbon. Google sees no sign that customer or user data was reached.</p>

Google disclosed the break-in on 29 December, in a post by two of its security chiefs. The attacker "exploited a vulnerability involving an employee credential" to reach a standalone cloud testing environment with Gemini models. Google's security teams then blocked the access. The company is working with law enforcement to find out who did it.

The post speaks of "copies of code" from the two models, which are both widely available. It does not say whether the weights, the files that hold a trained model, were part of it. Google says there are no signs of tampering with the models, of insider help, or of access to customer, user or training data. It has also seen no sign that the attacker reached other models, including unreleased ones.

Alphabet reported the incident to the US securities regulator, CNBC writes, and its shares fell 1.6% on Tuesday. Google adds that it sees many attempts to access, distill or steal model code from it and other AI companies (see Explained: distillation).

<div class="why"><b>Why it matters</b><p>The models themselves are now a target for thieves, not only the data people send them. For Gemini users, Google says its products run as normal, but its post leaves open exactly what was copied.</p></div>

Sources: [blog.google](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) · <span class="tag tag-official">Official</span> · [cnbc.com](https://www.cnbc.com/2026/12/29/google-says-attacker-stole-code-of-gemini-ai-models-in-cyber-breach.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. AI helped find two serious Linux flaws, and one gives root {#linux-flaws-found-with-ai}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Two serious Linux flaws came out this week, and both were found with help from AI. One lets a local user become root, and the other can crash servers over the network.</p>

#### <span>1 of 2</span> A setting from 1999 lets local users take over
The security firm Wakefield says its AI agents found a flaw in glibc, the basic library almost every Linux system uses. A local user could set a variable called OUTPUT_CHARSET and then run programs such as su. That gave root before any password prompt. The variable dates from August 1999, but the attack needs changes from later glibc versions. Wakefield says it cost its agents "a couple of cents" to write the exploit (see Explained). The fix came out on 8 December. Systems without installed translations are safe, and that includes most container images.

#### <span>2 of 2</span> ConfusedTCP can crash servers that use both IPv4 and IPv6
The researcher Juan Agustin Niccolini found ConfusedTCP while he used a language model to check kernel patches for similar bugs. An attacker on the network must first guess a value. A forged error message then corrupts the kernel's memory. In his test, a default Ubuntu 24.04 server with nginx crashed after 48 minutes. He made it run code only in a lab, with a security feature turned off. Linux 7.4, 7.3.11 and 6.18.71 fix it, while the older 6.12, 6.6 and 6.1 branches had no fix on 29 December.

<div class="why"><b>Why it matters</b><p>AI now helps find flaws in the oldest and most used parts of Linux. Servers that miss updates stay exposed to bugs that, by Wakefield's account, cost cents to exploit.</p></div>

<p class="todo"><b>Do this:</b> Update glibc through your distribution's package manager, and move to a fixed kernel where one exists for your branch.</p>

Sources: [wakefield.co](https://wakefield.co/research/glibc-local-privilege-escalation) · <span class="tag tag-official">Official</span> · [agus.red](https://agus.red/ConfusedTCP) · <span class="tag tag-official">Official</span> · [openwall.com](https://www.openwall.com/lists/oss-security/2026/12/29/9) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. Five AI chiefs will testify together in Congress on 9 February {#ai-chiefs-testify-congress}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>The heads of OpenAI, Meta, Google, Anthropic and SpaceX will appear before a US House committee on 9 February. The new Democratic majority wants rules for AI.</p>

Sam Altman, Mark Zuckerberg, Sundar Pichai, Dario Amodei and Elon Musk have agreed to testify. The New York Times reported it on 29 December. They will face the House Energy and Commerce Committee. Frank Pallone, the committee's incoming chair, had announced the hearing on 16 December. "The days of Big Tech policing itself are over", he said then. Democrats take over the House and the Senate in January.

Lawmakers plan to ask about AI safety and about cyber incidents involving the companies' models, Engadget writes. They may also press the chiefs on whether they back specific safety bills. Altman has proposed a federal AI agency, while Amodei has called for a law that lets the government or licensed testers block unsafe models.

<div class="why"><b>Why it matters</b><p>Lawmakers can compare the five chiefs' answers side by side before they write rules. That may show which limits the companies will accept, and which they will fight.</p></div>

Sources: [engadget.com](https://www.engadget.com/2359174/elon-musk-mark-zuckerberg-and-sam-altman-will-testify-in-congress-about-ai-safety/) · <span class="tag tag-reported">Reported</span> · [thenextweb.com](https://thenextweb.com/news/ai-ceos-testify-congress-february-9-musk-altman-zuckerberg) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. Sony's PlayStation privacy policy now allows AI training on player data {#playstation-ai-training}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Europe</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Sony's new PlayStation privacy policy says it may use personal information to train AI models. None of the privacy choices it lists turns that off.</p>

The policy says Sony may use personal information to build new technologies, "including developing and training artificial intelligence and machine learning models". It does not say which data. It took effect on 29 September, but Sony only emailed players about it around Christmas, TNW reports. The email said no action was needed. PlayStation had 125 million monthly users this summer.

Players can limit data sharing or stop voice transcripts, but the policy does not say this keeps their data out of AI training. In the UK, the EEA and Switzerland, players have a right to object to some uses, through Sony's data request page. Whether an objection works depends on the legal basis Sony relies on, TNW notes.

<div class="why"><b>Why it matters</b><p>Player data can now go into Sony's AI work by default. In Europe, the only way out is to object, with no promise that it works.</p></div>

<p class="todo"><b>Do this:</b> In the EU, UK or Switzerland, object through Sony's data request page (playstation.com/data-subject-request) if you do not want your data used.</p>

Sources: [playstation.com](https://www.playstation.com/en-gb/legal/privacy-policy/) · <span class="tag tag-official">Official</span> · [thenextweb.com](https://thenextweb.com/news/playstation-privacy-policy-ai-training-no-opt-out) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 5. Codex Cloud now shows live iPhone and iPad apps in the browser {#codex-cloud-ios-preview}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">½ min</span></p>

OpenAI's Codex Cloud can now show a live preview of an iPhone or iPad app next to the chat, without Xcode. It works for Plus, Pro and Business users, but not for Android or Apple Watch apps. Building and installing the real app still needs a Mac, so the preview mainly speeds up testing.

Sources: [help.openai.com](https://help.openai.com/en/articles/20001545-using-codex-cloud) · <span class="tag tag-official">Official</span> · [the-decoder.com](https://the-decoder.com/openais-codex-cloud-brings-live-previews-of-iphone-and-ipad-apps-to-your-browser/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### OpenBMB releases an open model that sees, hears and talks at the same time {#minicpm-o-5-5}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>MiniCPM-o 5.5 follows live video and sound while it speaks, and it can hand tasks to coding agents in the background. The weights are free, also for business use.</p>

OpenBMB published the weights on 29 December, after an API launch on 23 December. The model is a mixture of experts (see Explained) with 35 billion parameters, of which about 3 billion work at each step. Its Apache 2.0 licence allows business use.

The model keeps listening while it talks, so a user can interrupt it as in a phone call. The makers say it runs in real time on an M4 iPad, after they cut its memory use from 42.4 to 7.58 GiB. Through a desktop app, it can start and cancel tasks for agents such as Codex and Claude Code while the conversation goes on. All scores come from the makers, and nobody else has checked them yet.

<div class="why"><b>Why it matters</b><p>A voice assistant that follows live video can now run on a user's own device. The sound and pictures then never have to leave it.</p></div>

Sources: [huggingface.co](https://huggingface.co/openbmb/MiniCPM-o-5_5) · <span class="tag tag-official">Official</span> · [github.com/OpenBMB](https://github.com/OpenBMB/MiniCPM-o) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Coding agents often add things nobody asked for, even when tests pass {#afterswe}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A new test finds that AI coding agents often change a program's commands beyond the request. With open-ended requests, 26% of runs added two or more such changes.</p>

Tests check that code works, but not that it does only what was asked. Xingdi Yuan and Zhengyan Shi built AfterSWE to measure that gap. They gave agents open-ended requests in command-line projects. Then they counted new options and subcommands, and checked whether old commands still behaved the same.

Across 4,640 runs with eight agent systems, 26% added two or more of these changes. When the requests were narrow, the rate fell to 0.5%. The models differed a lot: Qwen3.8-Flash made four or more changes far more often than Claude Haiku 5.5. The paper is a preprint, and nobody has repeated the test yet.

<div class="why"><b>Why it matters</b><p>A green test run does not prove that an agent stayed within the task. Narrow requests and a human look at the diff keep surprise changes out of a codebase.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.41689) · <span class="tag tag-official">Official</span>
{: .sources}
