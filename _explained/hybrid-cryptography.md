---
term: "Hybrid cryptography"
title: "What is hybrid cryptography?"
summary: "Why companies lock data with an old and a new method at the same time."
date: 2026-12-21
minutes: 2
other_lang_url: /da/explained/hybrid-cryptography/
read_more:
  - { label: "IETF: Hybrid key exchange in TLS 1.3", url: "https://datatracker.ietf.org/doc/draft-ietf-tls-hybrid-design/" }
  - { label: "Microsoft: Accelerating the transition to stronger cryptography", url: "https://www.microsoft.com/en-us/security/blog/2026/12/18/accelerating-the-transition-to-stronger-cryptography/" }
short: |
  Hybrid cryptography means using two encryption methods at once, usually an old, well-tested one and a new post-quantum one. The secret stays safe as long as at least one of them holds.

  It is a safety net during the switch to new encryption. If a flaw turns up in the new method, the old one still protects you, and the other way round.
---
Hybrid cryptography means protecting the same secret with two (or more) methods at the same time, each built on different math.

Today, it usually pairs a classic method, such as elliptic curves, with a new post-quantum method. The classic one has been tested for decades. The new one should resist quantum computers, but it is young. Using both means you do not have to bet everything on one of them.

> **Think of it like this:** you put two different locks on your door, from two different makers. A burglar who learns to pick one lock still faces the other. You only lose if both are broken.

On the internet, the most common use is agreeing on a key when your browser opens a secure website. Your device and the server each run both methods and mix the two results into one key. The internet standards body IETF describes this for TLS 1.3, the protocol behind the padlock in your browser. Its rule is simple: the key stays secure as long as at least one of the methods remains unbroken.

The cost is small. The messages get a bit bigger, and the computer does a little more work. In return, companies can switch to new methods now, without trusting them fully yet. Microsoft uses this approach for its move to post-quantum encryption. It also points out that hybrids make it easier to swap a method later, as standards change.

**Why it matters to you:** you will rarely see it, because browsers and apps do it in the background. But it is the reason the switch to new encryption can happen quickly without making things less safe. If one lock fails, the other still holds.
