---
term: "Honeypot"
title: "What is a honeypot?"
summary: "A decoy computer or file set up to attract attackers, so defenders can watch what they do."
date: 2026-12-05
minutes: 2
other_lang_url: /da/explained/honeypot/
read_more:
  - { label: "NIST glossary: honeypot", url: "https://csrc.nist.gov/glossary/term/honeypot" }
short: |
  A honeypot is a decoy: a computer, server or file that looks real and tempting, but exists only to be attacked. No real user needs it, so anyone who touches it is suspicious.

  Defenders use honeypots to learn which attacks are popular, how fast attackers find new targets, and what tools they use.
---
A honeypot is a decoy system set up to attract attackers. The US standards body NIST describes it as a system or resource made to look attractive to intruders, "like honey is attractive to bears".

> **Think of it like this:** A honeypot is a fake shop window full of fake jewellery, with cameras everywhere. Nothing of value can be stolen, but every thief who tries teaches the shop owners a new trick.

A honeypot can be a whole server, a fake login page or a single file with fake passwords. It has no real users. That makes it useful: normal traffic does not hide the attacks, because any visit is already a warning sign.

Security teams often run many honeypots at once, spread across the internet. Then they can count how often each kind of software is attacked. They also see how quickly a new server is found, and which flaws attackers try first. Some honeypots now pretend to be AI servers or tool servers for AI agents, to see who goes after them.

There are limits. A honeypot only sees attackers who find it, and a careful attacker may spot the decoy and stay away. So the numbers show trends, not the whole picture.

**Why it matters to you:** When a security firm says attacks on some kind of software are rising, the numbers often come from honeypots. They show what happens to a server that is simply left on the internet, which is a good reason to keep test servers closed.
