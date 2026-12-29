---
title: "OpenSSH will release more often as AI finds more of its bugs"
summary: "OpenSSH, the software behind remote login on most servers, will ship fixes more often because AI tools now find so many of its bugs. Also: researchers tell US states that OpenAI and Anthropic lowered safety standards, Anthropic turns off a hidden device check in Claude Desktop, two agent tools let outsiders run commands, a small open model reads documents, and even the best AI agent fails many tests when it moves a program to a new language."
date: 2026-12-29 07:00:00 +0100
reviewed: false
checked: true
minutes: 7
explained: { main: "security-patch", from: 1, more: ["cve", "mcp"] }
today:
  - { t: "OpenSSH will ship fixes more often, because AI now finds so many of its bugs.", why: "Anyone who runs or looks after servers." }
  - { t: "Seven researchers told US states that OpenAI and Anthropic lowered safety standards.", why: "Anyone who follows how AI labs test their models." }
  - { t: "Anthropic turned off a hidden device check in Claude Desktop and is deleting the data.", why: "People who use the Claude Desktop app." }
  - { t: "Two agent tools let outsiders run commands, and FastAPI adds MCP servers.", why: "Developers who run MCP servers or agent tools." }
other_lang_url: /da/2026/12/29/
items:
  - { n: 1, anchor: "openssh-ai-bug-reports", signal: big, tracks: [build, general], min: 1.5, source: official, topic: security, why: "With more flaws found and fixed, keeping systems updated becomes routine work.", do: "Install your system's latest OpenSSH update, or move to 10.7 if you build OpenSSH yourself.", number: "19,081", number_label: "security flaws published in December so far, against 5,431 a year ago" }
  - { n: 2, anchor: "researchers-sworn-statements", signal: worth, tracks: [general], min: 1.5, source: reported, topic: law, why: "A court could now weigh insiders' accounts of how labs test models before release." }
  - { n: 3, anchor: "claude-desktop-device-check", signal: worth, tracks: [general, europe], min: 1.5, source: official, topic: security, why: "An app can collect far more about a computer than its users expect, and a remote switch can turn that on.", do: "Update Claude Desktop to the newest version, at least 20.3155.2 on the standard channel." }
  - { n: 4, anchor: "agent-tools-open-commands", signal: worth, tracks: [build], min: 2, source: official, topic: agent, why: "An MCP server runs with your rights, so anyone who reaches it can use its tools as you.", do: "Remove the UI-TARS MCP servers or run them over stdio, and update vibe-kanban to 0.1.47 or newer." }
  - { n: 5, anchor: "dt-ocr-1-0", signal: worth, tracks: [build, europe], min: 1, source: official, topic: local, why: "Scanned contracts and reports can be turned into text on your own server, without sending them out." }
  - { n: 6, anchor: "code-migration-benchmark", signal: worth, tracks: [build, general], min: 1, source: official, topic: research, why: "An agent cannot yet move old systems to new code on its own, so people still need to test the result." }
---

### 1. OpenSSH will release more often as AI finds more of its bugs {#openssh-ai-bug-reports}
<p class="item-meta"><span class="signal signal-big">Big deal</span><span class="track">Build</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>OpenSSH, the software most servers use for remote login, will ship fixes more often. Its team now gets many security reports, and many of them come from AI.</p>

OpenSSH 10.7 came out on 28 December. The team writes that it "received a large number of security bug reports", many of them "findings from AI models or made with AI assistance". It credits, among others, "Anthropic's OSS scanner". From now on, it will release more often, so fixes do not wait for the next planned version.

Many AI reports have no security impact in a realistic attack, the team notes, and apart from three, the listed bugs have limited impact. But in some cases, another researcher later found the same bug, so attackers can likely find such bugs too.

OpenSSH is not alone. Epoch AI counts 19,081 published security flaws (see Explained: CVE) in December so far, against 5,431 a year ago. The jump began when bug-hunting AI models from Anthropic and OpenAI arrived in April and May, Epoch notes. Reporting habits differ between software makers, it warns. The US vulnerability database published more than 107,000 flaws from January to November, TechCrunch reports, more than double its total for 2025.

<div class="why"><b>Why it matters</b><p>OpenSSH now releases more often, and the number of published flaws has jumped. Teams should expect more updates, so keeping systems current becomes routine work.</p></div>

<p class="todo"><b>Do this:</b> Install your system's latest OpenSSH update, or move to 10.7 if you build OpenSSH yourself.</p>

Sources: [openssh.org](https://www.openssh.org/releasenotes.html) · <span class="tag tag-official">Official</span> · [epoch.ai](https://epoch.ai/data/cve) · <span class="tag tag-official">Official</span> · [techcrunch.com](https://techcrunch.com/2026/12/28/ais-gift-to-workers-in-2027-could-be-more-security-holes-to-patch/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 2. Researchers tell US states that OpenAI and Anthropic lowered safety standards {#researchers-sworn-statements}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Seven AI researchers have filed sworn statements in a US lawsuit against AI labs. They say safety reviews were skipped and rules loosened so models could be released.</p>

The statements back a December lawsuit by Rhode Island, Kentucky, New Hampshire and New Mexico, Reuters reports. The states sued OpenAI, Anthropic, Meta and others. They want a court to block more advanced models until an independent process shows they are safe.

Former Anthropic employee Mrinank Sharma says the company released Claude Opus 4 despite staff concerns. He also says it weakened a safety policy, and cites internal notes suggesting the rules changed because a release would otherwise break them. At OpenAI, former researcher Mikita Balesni says an inquiry into a July incident looked at only about 10% of the transcripts. OpenAI denies the inquiry was narrow.

Reuters could not check the claims, or how the states chose the researchers. OpenAI and Anthropic dispute them, though Anthropic says it agrees "AI needs strong government oversight".

<div class="why"><b>Why it matters</b><p>A court can now weigh sworn accounts from insiders, not just the labs' own reports. That may shape what testing the law ends up demanding before a model is released.</p></div>

Source: [investing.com (Reuters)](https://www.investing.com/news/stock-market-news/formeropenai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show-5104903) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 3. Anthropic turns off a hidden device check in the Claude Desktop app {#claude-desktop-device-check}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">General</span><span class="track">Europe</span><span class="track">1½ min</span></p>

<p class="short"><span>The short version</span>Claude Desktop checked some users' computers in detail in late December to spot account fraud. Anthropic has turned the check off, admits it was too broad, and is deleting the data.</p>

A researcher found the module, hidden in an encrypted file that Anthropic's servers could switch on, CyberInsider reports. Anthropic says it ran from 15 to 27 December on fewer than 10% of Free, Pro, Max and Ultra accounts in the app. Team, Enterprise and API accounts were not part of it.

The goal was to find people who create fake accounts in bulk or resell access. The check collected hashed device IDs, hardware details, security settings and whether a VPN was in use. Anthropic says it "did not read your chats, your documents, or anything you typed". It also admits the code "was broader than the test required, and could have allowed for access to data that we did not collect". The iOS and Android apps had a similar test, which is also off.

<div class="why"><b>Why it matters</b><p>A desktop app can see far more of a computer than its users expect, and a remote switch can turn that on without an update. The test became known after a researcher took the app apart.</p></div>

<p class="todo"><b>Do this:</b> Update Claude Desktop to the newest version, at least 20.3155.2 on the standard channel, which removes the code.</p>

Sources: [support.claude.com](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) · <span class="tag tag-official">Official</span> · [cyberinsider.com](https://cyberinsider.com/anthropic-claude-desktop-device-fingerprinting/) · <span class="tag tag-reported">Reported</span>
{: .sources}

### 4. Two agent tools let outsiders run commands, and FastAPI adds MCP {#agent-tools-open-commands}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">2 min</span></p>

<p class="short"><span>The short version</span>Two popular AI agent tools could be made to run an outsider's commands on a developer's machine. Meanwhile, FastAPI now makes MCP servers in one line, and by default anyone who can reach one can use its tools.</p>

#### <span>1 of 3</span> ByteDance's UI-TARS MCP servers still ship open
ByteDance's MCP servers (see Explained) for its UI-TARS agent listen on the whole network in HTTP mode, with no password, Pluto Security reports. The command server then runs anything it receives. The flaw is rated 10.0, the highest score. ByteDance fixed the code on GitHub in July but never released the fix on npm, and it archived the project in November. VulnCheck now lists the flaw as used in real attacks.

#### <span>2 of 3</span> A web page could take over vibe-kanban
vibe-kanban, a board that manages coding agents, had a local server without a password. A web page could use a trick called DNS rebinding to send it requests, says the CVE record published on 28 December. The page could then add MCP servers and run terminal commands. Version 0.1.47, out since 29 November, fixes it.

#### <span>3 of 3</span> FastAPI adds MCP servers in one line
FastAPI, a widely used Python web framework, added MCP support on 27 December. One call, app.mcp(), creates the server, and functions marked as tools become callable by agents. The docs warn that "by default, anyone who can reach the MCP server can call its tools". FastAPI's usual login checks do not cover them.

<div class="why"><b>Why it matters</b><p>An MCP server acts with the rights of the person who started it. If it answers anyone on the network, or any web page in the browser, that someone can use its tools with the developer's rights.</p></div>

<p class="todo"><b>Do this:</b> Remove the UI-TARS MCP servers or run them over stdio. If one was ever reachable from a network, change the keys its user could read. Update vibe-kanban to 0.1.47 or newer, and set auth before you put a FastAPI MCP server online.</p>

Sources: [pluto.security](https://pluto.security/blog/cvss-10-in-bytedance/) · <span class="tag tag-official">Official</span> · [cve.org](https://www.cve.org/CVERecord?id=CVE-2026-160695) · <span class="tag tag-official">Official</span> · [fastapi.tiangolo.com](https://fastapi.tiangolo.com/tutorial/mcp/) · <span class="tag tag-official">Official</span> · [github.com/fastapi](https://github.com/fastapi/fastapi/releases/tag/0.169.0) · <span class="tag tag-official">Official</span>
{: .sources}

## Open source & local AI

### A new small open model reads documents on one graphics card {#dt-ocr-1-0}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">Europe</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>DT-OCR-1.0 turns scanned pages and PDFs into text, tables and formulas. It is small enough to run on one graphics card, and it is free to use.</p>

Ant Digital Technologies released the model on Hugging Face on 28 December, under the inclusionAI name. It has 0.8 billion parameters, and its weights take about 1.7 GiB. The Apache 2.0 licence allows business use.

On the OmniDocBench test, it scores 97.83, the best in the makers' own comparison. Nobody else has checked that yet. The card also lists weak spots: it can skip characters, misread formulas or get the reading order wrong. A technical report is "coming soon".

<div class="why"><b>Why it matters</b><p>Firms with contracts, invoices or reports on paper can turn them into searchable text on their own server. The documents never have to leave the building.</p></div>

Source: [huggingface.co](https://huggingface.co/inclusionAI/DT-OCR-1.0) · <span class="tag tag-official">Official</span>
{: .sources}

## Paper of the day

### Even the best AI agent fails many tests when it moves a program to a new language {#code-migration-benchmark}
<p class="item-meta"><span class="signal signal-worth">Worth knowing</span><span class="track">Build</span><span class="track">General</span><span class="track">1 min</span></p>

<p class="short"><span>The short version</span>A new test asks AI agents to rebuild whole programs in another language, including old COBOL code. The best model passed 55.1% of the hidden tests.</p>

Banks and governments still run core systems on COBOL, and moving them to modern code takes years. Researchers at Vals AI asked agents to rebuild 30 command-line programs in other languages and move 10 COBOL programs to Java. A rebuilt program only scores if it behaves like the original in tests the agent never sees.

The authors tested 23 models. Anthropic's Claude Fable 5 came first, but each test cost about $112. OpenAI's GPT 5.5 reached 45.2% for about $6 per test. On the COBOL part, other models did best. The authors work at Vals AI, and nobody else has repeated the test yet.

<div class="why"><b>Why it matters</b><p>An agent cannot yet modernise old systems on its own. Even the best one failed almost half the hidden tests, so people still need to test every program an agent moves.</p></div>

Source: [arxiv.org](https://arxiv.org/abs/2612.40054) · <span class="tag tag-official">Official</span>
{: .sources}

## Corrections {#corrections-repeat}

Repeated from 28 December, because the correction came after the email went out. The story about [China's draft AI law](https://7amai.com/2026/12/28/#china-ai-law-first-reading) said Chinese models face no new law before the end of 2027. The source expects the law to pass by then, so it can also come earlier.
