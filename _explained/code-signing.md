---
term: "Code signing"
title: "What is code signing?"
summary: "How your computer can tell that a download really comes from its maker, and has not been changed on the way."
date: 2026-12-09
minutes: 2
other_lang_url: /da/explained/code-signing/
read_more:
  - { label: "Sigstore: Overview", url: "https://docs.sigstore.dev/about/overview/" }
short: |
  Code signing adds a digital signature to a program or update. The signature shows who made the software, and that nobody has changed it since it was signed.

  Your computer checks the signature before it trusts the file. That is why the keys used for signing are among the most valuable things a software maker owns.
---
Code signing adds a digital signature to a piece of software, such as a program, an update or a package. The signature shows two things: who made it, and that nobody has changed it since.

> **Think of it like this:** a wax seal on a letter. The seal shows who sent it, and a broken seal shows that someone opened it on the way.

It works with a pair of keys (see public-key cryptography). The maker keeps a private key secret and uses it to sign the file. Everyone else gets the matching public key. With it, your computer can check that the signature fits the file and comes from the expected maker. If a single byte in the file has changed, the check fails.

The open project Sigstore lists the attacks that signing helps against. Attackers may upload a package with a name close to a real one. They may break into the site that hosts the downloads. Or they may change the software after it was published. A valid signature shows that the file came from the expected source and was not altered after signing.

The weak spot is the private key. If attackers steal it, they can sign their own malware, and it will look genuine. That is why a break-in at a software maker raises one question first: did the attackers reach the signing keys?

**Why it matters to you:** Most of the time, signing works quietly in the background when you install apps and updates. But it is only as safe as the maker's keys. When a maker reports a break-in, check whether its signing keys were touched.
