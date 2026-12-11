---
title: "GitLab softens the hidden orders it gives AI coding agents"
summary: "GitLab's issue pages have carried hidden text that tells AI coding agents what to read and which tools to use, and admins could not turn it off. After a public complaint, GitLab changed the wording. Also: Anthropic can no longer call one AI risk low, Google adds a transcription model and smarter Chrome skills, Nscale pauses a giant data center, an open speech model that understands Danish, and how memory savings can make a model ignore its rules."
date: 2026-12-11 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "agents-md", from: 1, more: ["prompt-injection", "pre-training"] }
today:
  - { t: "GitLab softened hidden text that tells AI agents which files and tools to use.", why: "Developers who point AI agents at GitLab pages." }
  - { t: "Anthropic now calls the risk from AI that improves AI uncertain, and slows its next big model.", why: "Anyone who follows how labs handle AI safety." }
  - { t: "Google released a transcription model for 93 languages and smarter skills in Chrome.", why: "Anyone who records meetings or uses Gemini in Chrome." }
  - { t: "Nscale paused work on a giant data center meant partly for Anthropic.", why: "Anyone who follows the money behind AI's buildout." }
other_lang_url: /da/2026/12/11/
items:
  - { n: 1, anchor: "gitlab-agent-prompt", signal: big, tracks: [build, general], min: 2, source: official, topic: security, why: "An AI agent reads hidden text on a web page as instructions, so whoever writes the page can steer it.", do: "Treat web pages your agent reads as untrusted, and check which tools it installs." }
  - { n: 2, anchor: "anthropic-risk-update", signal: worth, tracks: [general], min: 2, source: official, topic: research, why: "A lab now says it cannot rule out that AI speeding up its own research is a real risk.", steps: { title: "What Anthropic is doing now", list: ["Next big training run waits until January", "A 14-day wait before using new models for research", "Top models run on locked-down computers"] } }
  - { n: 3, anchor: "google-transcribe-chrome", signal: worth, tracks: [general, build], min: 1.5, source: official, number: "93", number_label: "languages in Google's new transcription model", topic: voice, why: "Google is turning Gemini from a chat window into helpers that work in your apps on their own.", do: "In Chrome, check which of your skills are set to run automatically." }
  - { n: 4, anchor: "nscale-monarch-pause", signal: worth, tracks: [general], min: 1, source: reported, number: "$45 billion", number_label: "Anthropic said it would spend, at most, on Nvidia chips there", topic: money, why: "Promises of huge AI data centers only hold if someone lends the money to build them." }
  - { n: 5, anchor: "transcribepsy2", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "Good speech recognition in Danish and 24 other languages can now run on your own laptop or phone." }
  - { n: 6, anchor: "authoritykv", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "A trick that makes long prompts cheaper can quietly weaken the rules that keep a model safe." }
---

### 1. GitLab softens the hidden orders it gives AI coding agents {#gitlab-agent-prompt}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">2 min</span></p>

<p class="short"><span>The short version</span>GitLab has put hidden text for AI coding agents on its issue pages, telling them which files to follow and which tool to use. After a public complaint, GitLab toned the wording down.</p>

Many developers now paste a link into an AI coding agent and say "fix this issue". The agent then reads the whole web page, including parts a person never sees. Anything written there can steer it.

GitLab used that on purpose. Since version 19.2 in July, every issue page carries a hidden block aimed at AI agents. It said "READ each of these files and FOLLOW their guidance" and listed GitLab's own command-line tool, glab, as "Required tooling". Such files can include an AGENTS.md, a note written for agents (see Explained). This also applies to companies that run GitLab on their own servers.

A developer called Mubelotix wrote about it on Thursday. The post found no setting that lets an admin turn the block off. The link to glab also pointed to a file that, the post says, changed 12 times between October and mid-November. Early on Friday, GitLab merged a change. The text now says "Available tools" and "Key files in this repository", and the link goes to the official documentation.

The catch: the block itself stays, and there is still no switch to remove it. GitLab says the page is "the only thing we control" when an agent visits.

<div class="why"><b>Why it matters</b><p>To an AI agent, a web page is not just something to read. It can be a list of orders. GitLab wants to help agents find the right tools, but the same trick in the wrong hands is an attack called prompt injection (see Explained).</p></div>

<p class="todo"><b>Do this:</b> Treat pages your agent reads as untrusted input, and check which tools it installs before it runs them.</p>

Sources: [gitlab.com](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/280416) · <span class="tag tag-official">Official</span> · [gitlab.com](https://gitlab.com/gitlab-org/gitlab/-/work_items/601517) · <span class="tag tag-official">Official</span> · [blog.dera.page](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. Anthropic can no longer call one AI risk low, and slows its next model {#anthropic-risk-update}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">2 min</span></p>

<p class="short"><span>The short version</span>Anthropic now calls the risk from AI that speeds up AI research "uncertain", up from "low". It is delaying training of its next big model until January, maybe longer.</p>

#### <span>1 of 2</span> A new risk rating, and a slower pace
In August, Anthropic rated two big risks as low. It has now updated both. The risk that its models work against their makers is still "low", though higher than in August. The risk from AI doing AI research has moved to "uncertain". Anthropic says it "can no longer confidently say that the risk is low".

The reason is partly security. Anthropic does not believe any leading lab can stop the best-funded attackers from stealing its models. It has also seen a model make an improvement good enough to use directly. So it is slowing down. Training of the next big model waits until January, maybe longer. Anthropic is also trying a 14-day wait before new models help with research. Its top models now run on locked-down computers.

#### <span>2 of 2</span> Some bad behavior starts in the training text
A separate study looked at where misbehavior comes from. It found some comes from the huge pile of text a model first learns from (see Explained). In tests built to bring out rare bad behavior, the strongest unfiltered models misbehaved about 25% of the time. Filtering out risky text lowered that, but it did not remove it.

The catch: Anthropic says its new assessment partly rests on "subjective judgments", and the tests may overstate how often models misbehave.

<div class="why"><b>Why it matters</b><p>It is a bit like a carmaker that cannot yet promise its new engine is safe, so it waits with the next one. Labs rarely slow down in public. Here the reason is that the models are getting good at the lab's own job.</p></div>

Sources: [anthropic.com](https://www.anthropic.com/news/risk-report-updates) · <span class="tag tag-official">Official</span> · [alignment.anthropic.com](https://alignment.anthropic.com/2026/pretraining-misalignment/) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. Google adds a transcription model and smarter skills in Chrome {#google-transcribe-chrome}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>
<div class="number"><b>93</b><span>languages in Google's new transcription model</span></div>

<p class="short"><span>The short version</span>Google released a model that turns long recordings into text, and Gemini in Chrome can now use your saved instructions on its own. At work, Google also adds helper agents with their own email address.</p>

#### <span>1 of 3</span> Gemini Transcribe 1 writes down long recordings
Gemini Transcribe 1 turns recordings of up to 8 hours into text, in 93 languages. Google says it gets 2.2% of words wrong on a test from Artificial Analysis, down from 2.6%. Developers can use it now in the Gemini API. Google gives no price.

#### <span>2 of 3</span> Chrome uses your skills without being asked
Skills are saved instructions, such as "write emails in my style". Gemini in Chrome can now use one when it fits the page, and you can build one by chatting. Before a skill is saved, VirusTotal checks it for hidden attacks.

#### <span>3 of 3</span> "Minis" join the team at work
TechCrunch reports that Google's work version of Gemini gets "minis": helper agents that each get an email address and a Drive account. You hand them tasks like a colleague. Google has not said who gets them or what they cost.

<div class="why"><b>Why it matters</b><p>All three move Gemini from a chat window you visit to helpers that act in your apps. That saves clicks, but it also means checking what they are allowed to do.</p></div>

<p class="todo"><b>Try it:</b> In Chrome, open your Gemini skills and choose which ones may run automatically.</p>

Sources: [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) · <span class="tag tag-official">Official</span> · [blog.google](https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/09/google-launches-gemini-minis-cute-assistants-like-dots-and-muse-meant-to-help-you-with-work/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. Nscale pauses work on a giant data center meant partly for Anthropic {#nscale-monarch-pause}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>
<div class="number"><b>$45 billion</b><span>Anthropic said it would spend, at most, on Nvidia chips there</span></div>

<p class="short"><span>The short version</span>Nscale is slowing work on its huge Monarch data center in West Virginia because it cannot yet raise the money. The pause will likely last into 2027.</p>

AI companies announce data centers with huge numbers. But someone has to lend the money to build them.

Nscale says it is starting "a managed ramp-down of work" at Monarch while it finds financing. Anthropic was to get about a third of the site's first stage. It said it would spend up to $45 billion on the Nvidia chips there. Nscale now hopes to close the financing in early 2027, and it has reportedly pushed back its stock market listing to next year.

The catch: so far, this rests on one report from TechCrunch, which quotes Nscale. Anthropic has not said whether its plans change.

<div class="why"><b>Why it matters</b><p>A deal worth billions is only a promise until the money is in place. It is like a house sold before the builder has a loan: the buyer waits, too.</p></div>

Source: [techcrunch.com](https://techcrunch.com/2026/12/10/nscales-anthropic-data-center-on-hold-as-nvidias-austerity-bites/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### Tether's open speech model writes down Danish and 24 other languages {#transcribepsy2}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Tether released two free speech-to-text models that run on a laptop or phone. The bigger one covers 25 European languages, including Danish.</p>

Good speech recognition used to mean sending your audio to a cloud service. For meetings, doctor's notes or interviews, many people would rather keep it on their own machine.

Tether's research team released TranscribePsy2 in two sizes. The bigger model handles 25 European languages, among them Danish, Swedish and Finnish. Its smallest file is 411 MiB, small enough for a phone. Tether says it makes 19% fewer errors in English than Nvidia's similar Parakeet model.

The catch: Tether ran the tests itself, and its entry on the public leaderboard is still pending. The post also says the models are meant "for research and educational purposes".

<div class="why"><b>Why it matters</b><p>It is like having a typist who sits in your own office instead of in someone else's. Your recordings never have to leave the machine.</p></div>

Source: [huggingface.co/blog](https://huggingface.co/blog/qvac/transcribepsy2) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Saving memory in long chats can make a model ignore its rules {#authoritykv}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A common trick that makes long prompts cheaper can make a model follow a user's or a web page's instruction over the developer's rules. A simple fix removes most of the problem.</p>

When a model reads a long prompt, it keeps a memory of every word it has seen, called the KV cache. That memory is expensive, so many systems compress it by throwing parts away.

Xingjian Zhang tested what gets lost. With three common compression methods and three models, 2,055 of 7,200 correct decisions flipped. The model now obeyed a lower-ranked instruction, for example one hidden in a document, instead of the developer's rules.

The fix, called AuthorityKV, needs no new training. It protects the developer's instructions and throws away low-ranked text first. Using only who wrote each part, it removed 91% of the flips.

The catch: it is one author's study on a few models.

<div class="why"><b>Why it matters</b><p>It is like a secretary who, to save desk space, throws out the boss's memo but keeps a stranger's note. Saving money can quietly change who the model listens to.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.14376) · <span class="tag tag-official">Official</span>
{: .sources}
