---
title: "US agencies urge a faster move away from widely used encryption"
summary: "US security agencies named the encryption methods to replace first after AI labs found new attacks, and NIST set an end-2027 cutoff for P-256 and Ed25519. Also: new AI rules start on 1 January in Denmark, New York, Colorado and California, SpaceX reportedly trained Grok on Claude's answers, GitHub moves Copilot review billing, Alibaba's Qwen-Image-3.5, a local creative studio from Unsloth, and why one test run misjudges agent changes."
date: 2026-12-31 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "elliptic-curve-cryptography", from: 1, more: ["deepfake", "distillation"] }
today:
  - { t: "US agencies named the encryption to replace first, and NIST set a 2027 cutoff.", why: "Companies that run websites, apps or old equipment." }
  - { t: "New AI rules on deepfakes, big models and chatbots start on 1 January.", why: "People in Denmark, and companies serving four places." }
  - { t: "SpaceX teams trained Grok on Claude's answers, the New York Times reports.", why: "Anyone who follows how AI labs compete." }
  - { t: "GitHub now bills Copilot code reviews to the organization by default.", why: "Admins of Copilot Business and Enterprise." }
  - { t: "Alibaba says Qwen-Image-3.5 keeps details intact over more than 100 edits.", why: "People who edit images with AI." }
other_lang_url: /da/2026/12/31/
items:
  - { n: 1, anchor: "encryption-cutoff-2027", signal: big, tracks: [build, general], min: 2, source: official, number: "31 December 2027", number_label: "the last day NIST allows P-256 and Ed25519 for new use", topic: security, why: "Companies that use these methods now have a fixed date, and switching encryption is slow.", do: "List where your systems use P-256, Ed25519, DSA or RSA, and plan the move to NIST's post-quantum methods." }
  - { n: 2, anchor: "ai-rules-january-1", signal: big, tracks: [general, europe, build], min: 1.5, source: official, topic: law, why: "People get new rights against AI copies of themselves and chatbots that pass as human." }
  - { n: 3, anchor: "spacex-grok-claude", signal: worth, tracks: [general, build], min: 1.5, source: reported, topic: business, why: "Labs now police how rivals use their models, and a ban on training is hard to enforce." }
  - { n: 4, anchor: "copilot-review-billing", signal: quick, tracks: [build], min: 0.5, source: official, topic: price, why: "An organization's Copilot bill can grow without anyone changing a setting." }
  - { n: 5, anchor: "qwen-image-3-5", signal: quick, tracks: [build, general], min: 0.5, source: reported, topic: image, why: "People who edit an image in many steps can try a model built for that, through an API." }
  - { n: 6, anchor: "unsloth-creative-studio", signal: worth, tracks: [build, general, europe], min: 1, source: official, topic: local, why: "Images, video and voice clips can be made on your own PC, so prompts and pictures stay there." }
  - { n: 7, anchor: "single-run-agent-tests", signal: worth, tracks: [build], min: 1.5, source: official, topic: research, why: "One before-and-after run mostly measures noise, so teams need repeated runs per task type." }
---

### 1. US agencies urge a faster move away from widely used encryption {#encryption-cutoff-2027}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">2 min</span></p>
<div class="number"><b>31 December 2027</b><span>the last day NIST allows P-256 and Ed25519 for new use</span></div>

<p class="short"><span>The short version</span>US security agencies have named the encryption methods that companies should replace first, after AI labs found new attacks. NIST will stop allowing P-256 and Ed25519 for new use after 31 December 2027.</p>

The NSA and other US agencies published a follow-up statement on 30 December. On 2 December they had warned that frontier AI labs had found new mathematical attacks on encryption. They did not link the findings to specific methods. Now they name the methods at risk. The list has DSA, old forms of Diffie-Hellman and pairing-based cryptography. It also has elliptic curves smaller than P-384, such as P-256 and Ed25519 (see Explained). Some must be dealt with immediately, and the rest should be replaced faster than planned.

P-256 is in wide use across the web, TNW writes. The same family of methods helps protect messaging apps, browsing, some online banking and crypto payments.

NIST, the US standards body, put dates on the switch the same day. After 31 December 2027, P-256 and Ed25519 may only be used to check old signatures, not to protect anything new. RSA and the larger curves are discouraged after 2028. After 2032, NIST plans to rule out methods a quantum computer could break, as a general rule. NIST points to attacks recently disclosed by US frontier labs.

Neither the agencies nor the labs have described the attacks. OpenAI and Anthropic have said that their unreleased models found the weaknesses, according to TNW. Officials told CyberScoop that they had seen nothing since the earlier statement that made the situation "more dire".

<div class="why"><b>Why it matters</b><p>Companies that rely on these methods now have a fixed date, one year away. Switching encryption is slow, so firms with old equipment have the most to do and the least time to waste.</p></div>

<p class="todo"><b>Do this:</b> List where your systems use P-256, Ed25519, DSA or RSA, and plan the move to the post-quantum methods NIST approved in 2024.</p>

Sources: [csrc.nist.gov](https://csrc.nist.gov/projects/crypto-transitions) · <span class="tag tag-official">Official</span> · [thenextweb.com](https://thenextweb.com/news/nsa-encryption-list-ai-p-256-nist-2027) · <span class="tag tag-reported">Reported</span> · [cyberscoop.com](https://cyberscoop.com/federal-agencies-warn-mitigate-encryption-algorithms-post-quantum-immediately/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. New AI rules start on 1 January in Denmark, New York, Colorado and California {#ai-rules-january-1}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">General</span><span class="track">Europe</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>From tomorrow, Danes can demand that deepfakes of them come down. In the US, new state rules start for the biggest model makers and for chatbots.</p>

#### <span>1 of 3</span> Denmark: AI copies of a person need consent
Denmark's new law takes effect on 1 January 2027. Sharing digital imitations of a real person's face or voice without consent becomes illegal, and the same goes for artists' performances. Social media must remove unlawful imitations when someone reports them. The law is civil, not criminal, so a person can demand removal and compensation, Atak.dk writes. Satire and parody are exempt, and whoever shares a copy must prove consent.

#### <span>2 of 3</span> New York: big model makers must report incidents
New York's RAISE Act covers developers of frontier models, which are trained with more computing power than a fixed legal threshold. They must report critical safety incidents within 72 hours, and within 24 hours if someone could soon be killed or badly hurt. Developers with more than $500 million in yearly revenue must also register with the state's financial regulator and publish a safety framework.

#### <span>3 of 3</span> Colorado and California: chatbots must say they are AI
Colorado's chatbot law makes operators tell users they are talking to AI. They must also estimate users' age, protect minors, and follow a plan when someone mentions self-harm. California makes large companies' customer service bots say they are not human, and lets customers ask for a person. A violation in Colorado can cost up to $20,000, the law firm Alston & Bird writes.

<div class="why"><b>Why it matters</b><p>People get new rights against AI copies of themselves and against chatbots that pass as human. From tomorrow, social media must act on Danish reports, and big model makers and chatbot operators must follow the US rules.</p></div>

Sources: [kum.dk](https://kum.dk/aktuelt/nyheder/lov-om-beskyttelse-af-personlige-kendetegn-er-vedtaget) · <span class="tag tag-official">Official</span> · [atak.dk](https://www.atak.dk/artikler/deepfake-loven-er-vedtaget-det-kan-du-kraeve-hvis-du-bliver-efterlignet/) · <span class="tag tag-reported">Reported</span> · [dfs.ny.gov](https://www.dfs.ny.gov/digit/Frontier-Developers) · <span class="tag tag-official">Official</span> · [leg.colorado.gov](https://leg.colorado.gov/bills/hb26-1263) · <span class="tag tag-official">Official</span> · [alston.com](https://www.alston.com/en/insights/publications/2026/12/ai-automated-decision-making-chatbot-regulations) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. SpaceX used Claude's answers to train Grok, the New York Times reports {#spacex-grok-claude}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>For more than a year, SpaceX teams at times trained Grok on Claude's answers, against Anthropic's terms, the New York Times reports. Elon Musk calls the report "half-truths and outright lies", but he does not deny the training.</p>

The Times spoke with more than a dozen current and former SpaceX employees and read internal memos, The Decoder writes. Teams compared Grok with Claude and sometimes used Claude's answers as training data, which is called distillation (see Explained). When Anthropic blocked this, engineers used personal accounts and other providers. After Anthropic's executives complained, SpaceX suspended its staff's access to Claude. Tesla staff and some SpaceX engineers got it back within days, but the Grok team did not, according to the report.

Musk wrote on X that Grok is trained on about 130 trillion tokens. "Some microscopic number of Anthropic coding examples is irrelevant", he added. He also said that the dispute was solved within days, and that Tesla signed a long-term deal with Anthropic last week. The two sides are tied in other ways too, because Anthropic rents computing power from SpaceX.

<div class="why"><b>Why it matters</b><p>AI labs now police how rivals use their models, even when they are business partners. A ban on training with a model's answers is hard to enforce, because staff in this case found ways around the blocks.</p></div>

Sources: [the-decoder.com](https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/) · <span class="tag tag-reported">Reported</span> · [siliconangle.com](https://siliconangle.com/2026/12/30/report-spacex-suspended-employees-access-to-anthropic-models-over-ai-distillation) · <span class="tag tag-reported">Reported</span> · [finance.yahoo.com](https://finance.yahoo.com/technology/article/musk-reveals-long-term-tesla-deal-with-anthropic-after-report-spacex-secretly-used-its-ai-to-train-grok-185059921.html) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. GitHub now bills Copilot code reviews to the organization by default {#copilot-review-billing}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">½ min</span></p>

Since 30 December, Copilot code reviews by licensed members are billed to the organization that owns the repository. Before, they used the member's own allowance. The change applies to Copilot Business and Enterprise when no choice was saved. Admins can pick Member in the Copilot policy settings, so the bill does not grow unnoticed.

Source: [github.blog](https://blog.github.com/changelog/2026-11-25-copilot-code-review-billing-will-default-to-the-organization/) · <span class="tag tag-official">Official</span>
{: .sources}

### 5. Alibaba says its new image model keeps details intact over 100 edits {#qwen-image-3-5}
<p class="item-meta"><span class="signal signal-quick">Quick hit</span><span class="track">Build</span><span class="track">General</span><span class="track">½ min</span></p>

Alibaba has released Qwen-Image-3.5, which makes and edits pictures and takes up to 10 reference images. Alibaba says it keeps the untouched parts intact over more than 100 edits in a row, but nobody has tested that independently. The model runs only through Alibaba's API, so long edit chains can be tried there, not on your own machine.

Sources: [the-decoder.com](https://the-decoder.com/alibaba-says-qwen-image-3-5-can-preserve-image-details-through-hundreds-of-edits/) · <span class="tag tag-reported">Reported</span> · [qwen.ai](https://qwen.ai/blog?id=qwen-image-3.5) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### Unsloth's local app now makes images, video and audio on your own PC {#unsloth-creative-studio}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>Unsloth's desktop app, which runs AI models on the user's own computer, added a Creative Studio on 30 December. It makes and edits images, video, music and voices in one place.</p>

The beta release brings models such as FLUX-3 and Qwen-Image-2.1 for pictures, LTX-2.5 for video, and Kokoro for speech. Unsloth says image generation also got much faster. Krea-2-Turbo now makes a picture in about 15 seconds on a 16 GB AMD graphics card on Linux, instead of 32 to 55 seconds. New installs on Windows and Linux leave out PyTorch, a large software library, until it is needed.

The app now checks the chat templates that come with GGUF model files before it runs them. The speed figures are Unsloth's own, and each model keeps its own licence, so commercial use depends on the model.

<div class="why"><b>Why it matters</b><p>Images, video and voice clips can now be made on a PC with a 16 GB graphics card, without a cloud service. The prompts and pictures stay on the user's own machine.</p></div>

Source: [github.com/unslothai](https://github.com/unslothai/unsloth/releases/tag/v0.1.944-beta) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Testing an AI agent once often shows a change that is not there {#single-run-agent-tests}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>A new study finds that one before-and-after test run often calls a change that did nothing a gain or a loss. Testing each type of task on its own caught real setbacks far better.</p>

Teams that change an agent's prompt or model often run a benchmark once before and once after. Tanu Kansal checked how reliable that is. The study used τ-bench 2.0, where agents serve customers in a simulated shop. An agent, an unchanged copy and 13 realistic changes each ran ten times.

With a 2-point threshold, a single comparison called 52% to 73% of the do-nothing changes a gain or a loss. A higher threshold cut those false alarms but missed most small real gains. Overall totals also hid setbacks that hit only one type of task. A method that checks each task type after every run caught large planted setbacks almost every time in the bigger task types. One change even helped one model and hurt another. The study is a preprint by one author, and its data and code are public.

<div class="why"><b>Why it matters</b><p>For agents, one benchmark run mostly measures noise. Teams need repeated runs, split by task type, before they decide that a change helped or hurt.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.45641) · <span class="tag tag-official">Official</span>
{: .sources}
