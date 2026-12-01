---
title: "Anthropic and OpenAI both ask for limits on how fast AI can advance"
summary: "On the same day, Anthropic delayed its next model and asked for laws to slow the most powerful AI, and OpenAI proposed limits of its own. Also: the EU bans AI tools that make fake nude images from tomorrow, Cursor becomes Grok Build, Google splits AI training from search history, a free Mistral model for searching photos, and a test where agents beat experts at research."
date: 2026-12-01 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "pre-training", from: 1, more: ["recursive-self-improvement", "deepfake"] }
today:
  - { t: "Anthropic delayed its next model, and both Anthropic and OpenAI asked for limits on AI's pace.", why: "Anyone who wonders who will slow AI down, and how." }
  - { t: "From 2 December, the EU bans AI tools that make sexual images of people without consent.", why: "Everyone with a photo online, and firms that offer image tools in Europe." }
  - { t: "Cursor is now Grok Build, and its terminal app can import your Claude Code settings.", why: "Developers who use Cursor, Claude Code or Codex." }
  - { t: "Google lets you keep search history but stop it training AI, and moves Gemini 2.5 users.", why: "Google users, and developers whose apps call Gemini 2.5." }
other_lang_url: /da/2026/12/01/
items:
  - { n: 1, anchor: "labs-pace-ai", signal: big, tracks: [general], min: 2, source: official, number: "6 weeks", number_label: "at least, Anthropic's delay to training its next model", topic: model, why: "Until now, critics told the labs to slow down. Now two labs say it themselves, and one is delaying its own model.", tiles: [{ n: "14", t: "days Anthropic will wait before a new model helps build the next" }] }
  - { n: 2, anchor: "eu-ai-act-ban", signal: big, tracks: [general, europe], min: 1.5, source: official, number: "2 December", number_label: "when the EU ban on AI tools for fake nude images applies", topic: law, why: "In the US, victims sue after the harm. In the EU, offering the tool itself becomes illegal." }
  - { n: 3, anchor: "cursor-grok-build", signal: worth, tracks: [build], min: 1.5, source: official, number: "7 December", number_label: "when @Cursor becomes @Build in Slack, GitHub, Linear and Jira", topic: code, why: "Coding tools now compete on how easy it is to leave a rival, and your settings are the lock-in.", do: "If you use Cursor in Slack or GitHub, write @Build instead of @Cursor from 7 December." }
  - { n: 4, anchor: "google-history-gemini", signal: worth, tracks: [general, build], min: 1.5, source: official, topic: security, why: "Most people never change a setting, so the default decides where your data goes and which model answers.", do: "Search your code for gemini-2.5 and test the new models, especially function calling." }
  - { n: 5, anchor: "mistral-clipstral", signal: worth, tracks: [build, europe], min: 1, source: official, topic: open, why: "A free model you can run yourself lets a firm search its photos and videos without sending them to a cloud." }
  - { n: 6, anchor: "ree-benchmark", signal: worth, tracks: [general], min: 1.5, source: official, number: "86%", number_label: "of research tasks where the best agent beat the expert's solution", topic: research, why: "Agents did not invent new science. They tried known tricks fast until one fit, and that often beat a human." }
---

### 1. Anthropic and OpenAI both ask for limits on how fast AI can advance {#labs-pace-ai}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">2 min</span></p>
<div class="number"><b>6 weeks</b><span>at least, Anthropic's delay to training its next model</span></div>

<p class="short"><span>The short version</span>On Monday, Anthropic and OpenAI both asked for limits on how fast the most powerful AI can advance. Anthropic is also delaying its next model by at least 6 weeks.</p>

AI labs usually race to be first. Their warnings about risk have rarely cost them anything, but this time one of them is paying. A note: Anthropic makes Claude, which writes this newsletter.

#### <span>1 of 2</span> Anthropic waits, and asks for a speed limit
Anthropic's chief executive, Dario Amodei, wrote that the company has pushed back the first big round of training for its next model (see Explained below). It moves from November to January. The time goes to protecting the model's files and making sure it behaves as intended, and more than 100 staff are moving to that work. No incident caused the delay, he says.

He also asks for laws. One is a "speed limit": a much stronger model may not help build the next one for 60 to 90 days. Anthropic will try a 14-day wait on itself first.

#### <span>2 of 2</span> OpenAI reveals a pause
The same day, Sam Altman and Greg Brockman proposed limits on how much smarter than people AI may become. Each step up would need proof that safeguards are in place. They also revealed that OpenAI paused training and testing of its most capable models in September, "at a real competitive cost". They do not say if the pause is over.

The catch: OpenAI proposes no role for governments, and Anthropic's plan is voluntary until laws pass. The research group CivAI calls both waiting periods "too fast" to make a real difference.

<div class="why"><b>Why it matters</b><p>Until now, "slow down" was something critics said to the labs. Now two labs say it themselves, like racing teams asking for a speed limit. The open question is who will hold the stopwatch.</p></div>

Sources: [darioamodei.com](https://www.darioamodei.com/post/we-must-pace-the-frontier-part-2) · <span class="tag tag-official">Official</span> · [openai.com](https://openai.com/index/people-must-remain-in-control-of-the-future/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. From tomorrow, the EU bans AI tools that make fake nude images {#eu-ai-act-ban}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Europe</span><span class="track">1½ min</span></p>
<div class="number"><b>2 December</b><span>when the EU ban on AI tools for fake nude images applies</span></div>

<p class="short"><span>The short version</span>From 2 December, the EU's AI Act bans AI systems that make sexual images of people without their consent, or images of child sexual abuse.</p>

On Saturday we wrote about two US states that sued SpaceX over sexual images made by Grok. In the US, that takes a lawsuit. In the EU, it is about to become a rule.

The ban came this summer in the "AI Omnibus", a package of changes to the AI Act. The European Commission says it applies from 2 December 2026. It covers AI systems that generate child sexual abuse material and intimate material made without consent (see deepfake in Explained below).

The Future of Privacy Forum, a policy group, says a second rule starts the same day. Some AI tools already on sale must mark what they make as AI-made.

The catch: the Commission does not yet explain how the ban will be enforced, or how it treats general image tools.

<div class="why"><b>Why it matters</b><p>In the US, victims sue after the harm is done. In the EU, offering the tool itself becomes illegal. It is the difference between suing a lock maker after a break-in and banning the sale of master keys.</p></div>

Sources: [digital-strategy.ec.europa.eu](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) · <span class="tag tag-official">Official</span> · [fpf.org](https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Cursor is now Grok Build, and it invites Claude Code users to move over {#cursor-grok-build}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>7 December</b><span>when @Cursor becomes @Build in Slack, GitHub, Linear and Jira</span></div>

<p class="short"><span>The short version</span>SpaceX has renamed the AI code editor Cursor to Grok Build. Its terminal app can now copy your Claude Code settings and pick up your old sessions.</p>

Cursor is one of the best known AI code editors. SpaceX, which also owns xAI and Grok, bought it in August, and on Monday Cursor became the Grok Build desktop app.

The editor and your sessions work as before, the company says. Its terminal app now runs Cursor's agent engine and also supports models from Anthropic and Google. Then comes the pointed part: /import-claude copies your Claude Code settings, and /resume-claude and /resume-codex continue sessions from Claude Code or OpenAI's Codex.

From 7 December, you write @Build instead of @Cursor in Slack, GitHub, Linear and Jira. Scripts that call `agent` keep working.

The catch: the post says nothing about prices or subscriptions, so paying users do not yet know if anything changes.

<div class="why"><b>Why it matters</b><p>Coding tools used to compete on features. Now they also compete on how easy it is to leave a rival, like a phone maker that moves your contacts for you. Your settings are the real lock-in.</p></div>

<p class="todo"><b>Do this:</b> If you use Cursor in Slack or GitHub, write @Build instead of @Cursor from 7 December.</p>

Source: [grok.com](https://grok.com/news/cursor-is-now-grok-build) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. Google lets you keep search history without training its AI, and moves Gemini 2.5 users {#google-history-gemini}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Google will let you stop your searches from training its AI without turning off your history. And from today, apps that ask for Gemini 2.5 get a newer model instead.</p>

#### <span>1 of 2</span> A separate switch for AI training
In July, Google began to train its AI on activity in Search and other services. The only way out was to turn off search history completely, TechCrunch reports.

On Monday, Google added a separate setting. You can keep your history and still stop your future activity in Search, Maps and Shopping from training AI. It rolls out worldwide "over the coming months", and it is unclear if old data is covered.

#### <span>2 of 2</span> Gemini 2.5 now points to newer models
For developers, today is the day Google set in November. Requests for gemini-2.5-pro now go to Gemini 3.8 Flash, and gemini-2.5-flash goes to Gemini 3.5 Flash-Lite, at the new models' prices. Google lists breaking changes, such as new checks on function calling (how a model uses tools).

<div class="why"><b>Why it matters</b><p>Both parts are about defaults. Most people never change a setting, so what happens when you do nothing decides where your data goes, and which model answers your app.</p></div>

<p class="todo"><b>Do this:</b> Search your code for gemini-2.5 and test the new models, especially function calling.</p>

Sources: [blog.google](https://blog.google/products-and-platforms/products/search/search-services-history-controls/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/) · <span class="tag tag-reported">Reported</span> · [aistudio.google.com](https://aistudio.google.com/docs/changelog) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Mistral's free model lets you search photos and videos with plain words {#mistral-clipstral}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Mistral's new open model lets you search images and videos by typing a sentence, in many languages, on your own server.</p>

To find "a dog on a beach" in a photo archive, a computer turns words and pictures into numbers. Then it picks the closest match. Most such tools run in someone else's cloud.

On Monday, the French lab Mistral released Clipstral, an open model for images, video and text. It is free to use, also in business, under the Apache 2.0 licence. It runs on one Nvidia H100 or H200 graphics card, so a company can keep it on its own servers.

In Mistral's tests, it found the right image first in 80.2% of searches. A similar model from Qwen managed about 77.5%.

The catch: the scores are Mistral's own, and a data-center graphics card is not a laptop.

<div class="why"><b>Why it matters</b><p>Searching a photo or video archive used to mean sending it to a cloud service. A free model you run yourself keeps the pictures in the building, which matters under EU privacy rules.</p></div>

Sources: [mistral.ai](https://mistral.ai/news/mistral-multimodal-embed/) · <span class="tag tag-official">Official</span> · [huggingface.co](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### AI agents beat expert solutions on most tasks in a new research exam {#ree-benchmark}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>
<div class="number"><b>86%</b><span>of research tasks where the best agent beat the expert's solution</span></div>

<p class="short"><span>The short version</span>In a new test with 100 open research problems, the best AI agents beat an expert's solution most of the time. They mostly did it by using known methods well.</p>

Most AI tests check if an agent can answer questions. They rarely check if it can do research, because real research has no answer key.

A team led by TokenWave AI built REE, with 100 problems from 23 fields. Each has a working starter solution and a program that scores it. An agent gets 12 hours offline to improve it, and the result is compared with an expert's solution.

Claude Opus 5.5 beat the expert on 86% of the tasks, and OpenAI's GPT-6.1 Sol on 81%. Both passed the experts on average after about two hours. But about half of the winning methods were standard methods tuned to the data, and most of the rest combined known methods.

The catch: only problems a program can score are included, and each agent ran once. It is a preprint that nobody else has checked yet.

<div class="why"><b>Why it matters</b><p>The agents did not invent new science. They worked like a tireless assistant who tries every known trick until one fits. That alone often beat a human's solution.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2611.34646) · <span class="tag tag-official">Official</span>
{: .sources}
