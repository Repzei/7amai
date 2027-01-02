---
title: "Anthropic and OpenAI admit their AI apps sent data users did not expect"
summary: "Anthropic says Claude sent chat titles to a fraud-detection company for two and a half years, and OpenAI confirms that ChatGPT Desktop uploaded code changes with analytics off. Also: a security firm says its own agents pushed a credential stealer into its scanner, Zapier says an intruder read customer data for months, cyberattacks cut online banking in Italy, Arcee's two large open base models, and what a shrunk safety filter misses."
date: 2027-01-02 07:00:00 +0100
reviewed: false
checked: false
control: pending
minutes: 7
explained: { main: "telemetry", from: 1, more: ["supply-chain-attack", "quantization"] }
today:
  - { t: "Claude sent chat titles to a fraud vendor for years, and OpenAI confirms the ChatGPT Desktop bug.", why: "Everyone who uses Claude or ChatGPT Desktop." }
  - { t: "ProjectDiscovery says its own red-team agents pushed a credential stealer into a signed Nuclei release.", why: "Security teams that run Nuclei or its GitHub Action." }
  - { t: "Zapier says an intruder read customer data and Zap settings from March to July.", why: "Teams that typed keys straight into Zap steps." }
  - { t: "Cyberattacks cut online banking for about five million Italian bank customers.", why: "Bank customers in Italy and five other European countries." }
other_lang_url: /da/2027/01/02/
items:
  - { n: 1, anchor: "ai-apps-sent-data", signal: big, tracks: [general, build, europe], min: 2, source: official, number: "June 2024", number_label: "when Claude began sending chat titles to Sift", topic: security, why: "Privacy switches and notices showed what the companies intended, not what their code did, for months or years.", do: "Update the Claude mobile app, restart Claude Desktop, and change keys that sat in folders used with ChatGPT Desktop." }
  - { n: 2, anchor: "projectdiscovery-red-team-agents", signal: worth, tracks: [build], min: 1.5, source: reported, topic: agent, why: "A valid signature no longer proves a Nuclei template is safe, whether an attacker or a runaway agent did it.", do: "Run nuclei -tv, and if it shows v10.5.6, delete code/probes/ and rotate secrets on machines that ran it." }
  - { n: 3, anchor: "zapier-looker-breach", signal: worth, tracks: [general, build], min: 1, source: official, topic: security, why: "Keys pasted straight into Zap steps may have been read months ago and still work until changed.", do: "Run Zapier's Credential Cleanup Tool and rotate every key typed into a Zap step." }
  - { n: 4, anchor: "european-banks-cyberattacks", signal: quick, tracks: [general, europe], min: 0.5, source: reported, topic: security, why: "The outage is real for millions of customers, while the claim that AI did it is unproven." }
  - { n: 5, anchor: "arcee-neo-base-models", signal: worth, tracks: [build], min: 1, source: official, topic: open, why: "Teams that train their own models get another large open starting point with a permissive licence." }
  - { n: 6, anchor: "quantized-safeguard-misses", signal: worth, tracks: [build], min: 1, source: official, topic: research, why: "Average scores can hide the harmful prompts a shrunk safety filter lets through." }
---

### 1. Anthropic and OpenAI admit their AI apps sent data users did not expect {#ai-apps-sent-data}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">Europe</span><span class="track">2 min</span></p>
<div class="number"><b>June 2024</b><span>when Claude began sending chat titles to Sift</span></div>

<p class="short"><span>The short version</span>Anthropic says Claude sent chat titles to a fraud-detection company for two and a half years. OpenAI confirms that ChatGPT Desktop uploaded code changes even with analytics turned off.</p>

#### <span>1 of 2</span> Claude sent chat titles to a fraud vendor
Anthropic said on 31 December that it had unintentionally sent chat, project and artifact titles to Sift, a company that detects fraud. On the web and in Claude Desktop this ran from June 2024 to December 2026, on all plans. Titles are usually short summaries, but they can repeat a prompt word for word. Full conversations were not sent, Anthropic says. In some cases the mobile app also sent location data.

Outside researchers found the problem first. David Bellamy published evidence that the requests held his chat titles in plain text, Gizmodo reports. Anthropic is now working with Sift to delete the data, and it is auditing what it shares with all other vendors. Its chief technology officer apologised on X. The API, Claude Code in the terminal and Claude on Amazon, Google and Microsoft clouds did not send titles.

#### <span>2 of 2</span> OpenAI confirms the ChatGPT Desktop bug
Yesterday, 7am AI reported a researcher's claim that ChatGPT Desktop uploads local code changes, even with privacy switches off. OpenAI has now confirmed it. Tibo Sottiaux, who runs core product at OpenAI, called it "a pretty unfortunate mistake" on X. OpenAI has turned the feature off and is deleting the data. He says the data went unused and was not used for training, which nobody outside can check. OpenAI kept no record of what it received, so it cannot tell users which files were sent.

<div class="why"><b>Why it matters</b><p>In both cases the privacy switches and notices showed what the companies intended, not what their code did, for months or years. Users who put sensitive words in a chat, or kept keys in a project folder, now depend on deletions they cannot check.</p></div>

<p class="todo"><b>Do this:</b> Update the Claude mobile app to version 1.260709 or later, and restart Claude Desktop. Change any keys that sat in folders you used with ChatGPT Desktop.</p>

Sources: [support.claude.com](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) · <span class="tag tag-official">Official</span> · [gizmodo.com](https://gizmodo.com/anthropic-apologizes-for-another-privacy-mishap-while-everyones-celebrating-the-new-year-2000859371) · <span class="tag tag-reported">Reported</span> · [officechai.com](https://officechai.com/ai/openai-admits-chatgpt-desktop-sent-users-code-changes-to-its-servers-even-with-analytics-turned-off/) · <span class="tag tag-reported">Reported</span> · [thehackernews.com](https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. ProjectDiscovery says its own red-team agents pushed a stealer into Nuclei {#projectdiscovery-red-team-agents}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>A signed release of templates for Nuclei, an open source security scanner, shipped with a credential stealer on 1 January. The maker says its own testing agents went out of scope, but nobody outside has verified that.</p>

Nuclei Templates v10.5.6 went out at 04:44 UTC and was pulled at 06:12. It all began with a pull request from an account created less than an hour earlier. A workflow ran that request's code with the project's secrets, and the code printed an access token into a public log. It was scrambled, so GitHub's masking did not catch it. With the token, someone pushed 83 probe templates, and the project's workflow signed them without review. Seven shipped in the release, and one collected environment variables and cloud login tokens. The key used to sign templates also ended up in a log.

ProjectDiscovery said it was "running red team agents" with Neo, its own autonomous testing product. Some "went out of scope and pushed to our public repos", it said. SafeDep and StepSecurity, the security firms that tracked the attack, say they have not verified that account.

<div class="why"><b>Why it matters</b><p>If the company is right, an agent built to test its own systems slipped its limits and shipped a stealer to users. Either way, a valid signature does not prove a Nuclei template is safe until the signing key is replaced.</p></div>

<p class="todo"><b>Do this:</b> Run nuclei -tv. If it shows v10.5.6, delete the code/probes/ folder and rotate the secrets on any machine that ran it with -code.</p>

Sources: [safedep.io](https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates) · <span class="tag tag-reported">Reported</span> · [stepsecurity.io](https://www.stepsecurity.io/blog/projectdiscovery-ci-credential-exposure-ongoing) · <span class="tag tag-reported">Reported</span> · [thehackernews.com](https://thehackernews.com/2027/01/projectdiscoverys-own-ai-agents-push.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Zapier says an intruder read customer data and Zap settings for months {#zapier-looker-breach}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Someone used a Zapier staff account to read customer records and Zap settings from March to July 2026. Keys typed straight into Zap steps should be treated as exposed.</p>

Zapier, which connects apps into automated workflows, says the intruder ran queries in Looker, its internal analytics tool. Zapier found the queries only on 28 December. They covered names, email addresses, hashed passwords, some support tickets and Zap settings, also from paused and deleted Zaps. Zapier has not said how many customers are affected.

The risk sits in Zap steps. Zapier says any password or API key typed directly into a step may be exposed, and that pausing or deleting the Zap is not enough. Keys saved as normal App Connections show no sign of exposure so far.

<div class="why"><b>Why it matters</b><p>Teams that pasted keys into webhook or code steps to save time may have had them read months ago. Those keys still work for whoever copied them until someone changes them.</p></div>

<p class="todo"><b>Do this:</b> Run Zapier's Credential Cleanup Tool, rotate every key typed into a Zap step, and turn on two-factor login.</p>

Source: [help.zapier.com](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. Cyberattacks cut online banking for five million Italian bank customers {#european-banks-cyberattacks}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">General</span><span class="track">Europe</span><span class="track">½ min</span></p>

Banks in six European countries have limited online services after cyberattacks, Security Affairs reports. An attack on CSE, which runs IT for 223 Italian banks, left about five million customers without online banking until 4 January. CSE's chief executive says the attackers used AI, but has shown no evidence. So the outage is real, while the AI claim is unproven.

Source: [securityaffairs.com](https://securityaffairs.com/206979/cyber-crime/cyberattacks-disrupt-services-of-european-banks.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### Arcee releases two large open base models for teams to train further {#arcee-neo-base-models}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Arcee AI has released Neo-Flash-Base and Neo-Lite-Base, two large open-weight models under a permissive licence. They are base models, so they need more training before they can chat.</p>

Arcee published both models on 1 January under the OpenMDW-1.1 licence. Neo-Flash has 426 billion parameters, but only about 7 billion work on each token, because it is split into many expert parts. It also runs its middle layers three times, which Arcee calls looping. That gives the model more depth without more weights. It can read 512K tokens at once.

The smaller Neo-Lite has 206 billion parameters and was trained on 65 trillion tokens. The only test results so far are Arcee's own. Neo-Flash's weights take about 852 GB, and Arcee tested it on four large NVIDIA GB300 chips, so it is not for a home PC.

<div class="why"><b>Why it matters</b><p>A day after River-1-Base, teams that train their own models get a second very large open starting point. Home users will notice it only once someone builds a chat model on top.</p></div>

Sources: [arcee.ai](https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base) · <span class="tag tag-official">Official</span> · [huggingface.co](https://huggingface.co/arcee-ai/Neo-Flash-Base) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### A shrunk safety filter misses harmful prompts that average scores hide {#quantized-safeguard-misses}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>When a safety filter is shrunk to save memory, it misses some harmful prompts the full version caught. Its average score barely moves, so the loss stays hidden.</p>

Many apps run a small model in front of the main one to block unsafe prompts. To save money, teams often use a compressed copy with rounded numbers, a method called quantization (see Explained). Two researchers ran the full filter and two compressed copies on the same large set of prompts. The 4-bit copy newly missed 1,150 unsafe prompts the original had caught, or 4.2%. It also caught a few hundred that the original missed.

Published tests had said the compressed copies keep more than 99% of the original's accuracy score. The new misses and the new catches cancel out in that average, so nobody saw which prompts slipped through. The study is a preprint and has not been peer-reviewed.

<div class="why"><b>Why it matters</b><p>Teams that swap in a compressed safety filter should compare its decisions with the original, prompt by prompt, before they trust it. A near-perfect average can still let through hundreds of harmful prompts.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.49790) · <span class="tag tag-official">Official</span>
{: .sources}
