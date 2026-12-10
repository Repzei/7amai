---
title: "An open model hacks about as well as Claude Mythos 5 in UK tests"
summary: "UK testers found that Kimi K3.1 Pro, a model anyone can download, breaks into small test networks about as well as Anthropic's Mythos 5. Also: HashiCorp suspends HCP Terraform after unauthorized access, ChatGPT can now end chats over violence, Nvidia lists new risks, a US senator wants a pause on data centers, adapters that help open models use agent tools, and why voice agents mishear phone numbers."
date: 2026-12-10 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "cyber-range", from: 1, more: ["open-weight", "supply-chain-attack"] }
today:
  - { t: "UK testers found an open model hacks small test networks about as well as Mythos 5.", why: "Anyone who runs a company network." }
  - { t: "HashiCorp suspended HCP Terraform after finding unauthorized access in it.", why: "Teams that manage their cloud with HCP Terraform." }
  - { t: "ChatGPT can now warn, end chats or pause accounts when users fixate on violence.", why: "Everyone who uses ChatGPT, and parents of teens." }
  - { t: "Nvidia's list of business risks grew from 3 to 11, including its Hugging Face deal.", why: "Anyone who follows the chips and tools AI depends on." }
  - { t: "Senator Hawley wants a one-year pause on new AI data centers.", why: "Anyone who follows the power and land fights behind AI." }
other_lang_url: /da/2026/12/10/
items:
  - { n: 1, anchor: "kimi-cyber-ranges", signal: big, tracks: [general, build], min: 1.5, source: official, number: "$42", number_label: "average cost of each full break-in by Kimi, failed tries not counted", topic: security, why: "Hacking skills that only top closed models had in June are now in a model anyone can download.", do: "Check that your network has the basics in place: patches, strong logins and antivirus." }
  - { n: 2, anchor: "hcp-terraform-suspended", signal: big, tracks: [build], min: 1, source: official, topic: security, why: "The unauthorized access reached a service customers use every day, not just the factory behind the downloads.", do: "Follow HashiCorp's status updates, pin Terraform dependencies with lock files and avoid automatic upgrades." }
  - { n: 3, anchor: "chatgpt-violence", signal: worth, tracks: [general], min: 1, source: official, topic: news, why: "ChatGPT now acts on worrying patterns over many chats, not just on a single bad question." }
  - { n: 4, anchor: "nvidia-risks", signal: worth, tracks: [general, build], min: 1, source: reported, topic: chips, why: "Nvidia now warns that efforts to limit open models could hurt its Hugging Face deal.", bars: { title: "Risk factors in Nvidia's quarterly report", max: 11, rows: [{ l: "Last quarter", v: 3, t: "3" }, { l: "Now", v: 11, t: "11", hl: true }] } }
  - { n: 5, anchor: "hawley-data-centers", signal: worth, tracks: [general], min: 1, source: reported, number: "1 in 9", number_label: "Americans support building data centers near them", topic: law, why: "Anger over data centers has moved from local meetings to the US Senate." }
  - { n: 6, anchor: "harness-adapters", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "A small add-on can teach a model one tool, so a local model gets better at agent work cheaply." }
  - { n: 7, anchor: "cekura-bench", signal: worth, tracks: [build, general], min: 1, source: official, topic: voice, why: "A voice agent can sound right and still pass the wrong number on to the system behind it." }
---

### 1. An open model hacks about as well as Claude Mythos 5 in UK tests {#kimi-cyber-ranges}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>UK testers found that Kimi K3.1 Pro, a model anyone can download, breaks into small test networks about as well as Anthropic's Mythos 5. Mythos 5 came out in June, so open models caught up in months.</p>

The strongest AI models are now good at hacking. A lab can block misuse of a model it runs on its own servers. But once a model is released openly, AISI notes, its safeguards can be removed and it cannot be recalled.

The UK's AI Security Institute (AISI) built three practice networks, called cyber ranges (see Explained). On the first, Kimi K3.1 Pro from Moonshot broke in fully in 3 of 10 tries, and Mythos 5 in 2 of 10. On the second, harder one, Kimi succeeded once.

Kimi's four full break-ins cost about $42 each on average, not counting failed tries. It also never refused a task.

The catch: with only 10 to 12 tries per range, AISI cannot rule out modest differences between the two. The networks had no defenders, and Mythos 5 was tested with its safeguards turned off. On the hardest range, neither model got through, but OpenAI's GPT-6 Astra models did.

<div class="why"><b>Why it matters</b><p>Think of a lock-picking skill that only a few locksmiths had in June. Now anyone can download it, and nobody can call it back. So the basics matter more, because AISI's test network followed only common baseline advice.</p></div>

<p class="todo"><b>Do this:</b> Check that your company network has the basics in place: up-to-date patches, strong logins and working antivirus.</p>

Source: [aisi.gov.uk](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) · <span class="tag tag-official">Official</span>
{: .sources}

### 2. HashiCorp suspends HCP Terraform after finding unauthorized access {#hcp-terraform-suspended}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>HashiCorp found unauthorized access inside HCP Terraform, its cloud service for managing servers, and suspended the service. The tools customers run themselves are not affected.</p>

Yesterday we wrote about malicious activity in the systems that build HashiCorp's software. On Wednesday, HashiCorp found "unauthorized access" inside HCP Terraform, the hosted version of Terraform that many teams use every day. To contain it, HashiCorp suspended the service.

Self-managed products such as Vault, Terraform and Consul are not affected. HashiCorp also says the releases on its official download site are authentic.

The catch: HashiCorp has not said what was accessed. It promises to tell customers if their data was affected.

<div class="why"><b>Why it matters</b><p>Until now, the worry was the factory that makes the downloads. Now someone got into a service customers log into every day. That is a bit like learning the burglar was not only near the warehouse but also in the shop.</p></div>

<p class="todo"><b>Do this:</b> If your team uses HCP Terraform, follow HashiCorp's status updates. Keep pinning Terraform dependencies with lock files, get providers only from official channels, and avoid automatic upgrades of HashiCorp software for now.</p>

Source: [discuss.hashicorp.com](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844) · <span class="tag tag-official">Official</span>
{: .sources}

### 3. ChatGPT can now end chats and pause accounts over violence {#chatgpt-violence}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>OpenAI is giving ChatGPT new steps for users who seem fixated on violence: a warning, an ended chat, or a 24-hour pause. Parents of linked teen accounts may be told.</p>

Until now, ChatGPT mostly said no to a bad question and moved on. That misses a person who keeps coming back to the same dark idea, chat after chat.

So ChatGPT now watches for patterns. It can show a warning or end a chat, and the user loses access to that chat. If the worry continues, OpenAI pauses the account for 24 hours. Just talking about violence does not trigger this.

In early tests, accounts with the new steps sent 43% fewer messages that hinted at harm to others.

The catch: these are OpenAI's own early numbers. OpenAI also admits that no technology can reliably predict who will hurt someone.

<div class="why"><b>Why it matters</b><p>It is like a bartender who stops serving one guest, rather than just refusing one drink. ChatGPT now acts on what a person does over many chats, not just on a single bad question.</p></div>

Source: [openai.com](https://openai.com/index/violence-interventions-in-chatgpt/) · <span class="tag tag-official">Official</span>
{: .sources}

### 4. Nvidia's list of business risks grows from 3 to 11 {#nvidia-risks}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Nvidia filed its delayed quarterly report, and its list of risks grew from 3 to 11. One new risk is its planned purchase of Hugging Face.</p>

Much of today's AI runs on Nvidia's chips. So when Nvidia lists what could go wrong, the whole AI industry should pay attention.

The report came on Wednesday, after a delay. Nvidia repeats that its internal financial controls "should no longer be relied upon". It can also no longer sell its H200 chips to China, after earning $2.4 billion from them there.

For the first time, Nvidia also warns about open source. Its pending $12.93 billion purchase of Hugging Face could suffer if governments restrict open models, and Nvidia says others are lobbying for that.

The catch: a risk list is written by lawyers to cover everything. Not every risk will happen.

<div class="why"><b>Why it matters</b><p>Nvidia is paying $12.93 billion for Hugging Face, a hub for open models. When it warns that limits on open models could hurt that deal, it shows how much money now rides on models anyone can download.</p></div>

Source: [techcrunch.com](https://techcrunch.com/2026/12/09/nvidia-just-issued-a-slew-of-new-warnings-about-problems-with-its-business/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 5. A US senator wants a one-year pause on new AI data centers {#hawley-data-centers}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Republican senator Josh Hawley has proposed a one-year stop on building and upgrading AI data centers. Projects can still go ahead if they meet conditions, such as paying all their own power bills.</p>

AI needs huge data centers, but few people want one next door. In a poll from the University of Massachusetts Amherst, only 1 in 9 Americans supported building one near them.

Hawley's Moratorium on AI Data Centers Act puts that anger into a bill. A data center could still be built if it meets five conditions. Among them, it must pay all its utility costs and let the local community have a say. Owners whose land is taken must get 150% of market value.

The catch: it is one senator's bill, and TechCrunch names no co-sponsors. Many in Hawley's own party disagree with him.

<div class="why"><b>Why it matters</b><p>Until now, fights over data centers were mostly local, one town hall at a time. A bill in the Senate, and the first from a Republican, shows the anger has moved up a level.</p></div>

Source: [techcrunch.com](https://techcrunch.com/2026/12/09/senator-hawley-introduces-a-data-center-moratorium-bill-the-first-from-a-republican/) · <span class="tag tag-reported">Reported</span>
{: .sources}

## Open source & local AI

### Small add-ons teach a local model to use one agent tool better {#harness-adapters}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Hugging Face released small add-ons that train a downloadable model for one specific agent tool. With one of them, the model solved clearly more coding tasks.</p>

Coding agents run inside a program, called a harness, that gives the model its tools. Each harness works a bit differently, and a model can stumble on the one it was not trained for.

Hugging Face's answer is a "harness adapter": a small set of extra weights added on top of a model. The team made six for Inkling 2 Mini, a model you can download and run yourself.

With the adapter for the Pi harness, the model solved 70.8% of tasks on a terminal test, up from 56.2%. Some adapters come as GGUF files, so you can run them on your own machine.

The catch: Hugging Face ran the tests itself. Adapters for Qwen4 are only promised "soon".

<div class="why"><b>Why it matters</b><p>It is like giving a skilled driver a short lesson on one particular car. A small add-on can make a local model much better at agent work, without training a new model.</p></div>

Source: [huggingface.co/blog](https://huggingface.co/blog/harness-adapters-for-all) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Voice agents often send the wrong phone number after a short pause {#cekura-bench}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A new test made thousands of live phone calls to AI voice agents. When a caller paused for 3 seconds in the middle of a phone number, the agent often passed on the wrong number.</p>

More companies let AI voice agents answer their phones. They sound fluent, but sounding right is not the same as doing the right thing.

The Cekura team made 2,952 live calls to voice agents in 11 different speech setups. Callers coughed, interrupted or went quiet at set moments.

A short pause did real damage. When a caller stopped for 3 seconds inside a phone number, 16 of 36 calls sent a different number to the lookup system. And in a strict Medicare intake task, an AI judge approved most failed calls. Only a check of the system's records caught the errors.

The catch: the agents used mock systems, not real clinics.

<div class="why"><b>Why it matters</b><p>It is like a receptionist who smiles and nods but writes down the wrong number. If you only listen to the call, everything sounds fine. You have to check what was actually typed in.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.12131) · <span class="tag tag-official">Official</span>
{: .sources}
