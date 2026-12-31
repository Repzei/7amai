---
term: "Elliptic curve cryptography"
title: "What is elliptic curve cryptography?"
summary: "The maths behind many secure websites, apps and payments, and why it now has an end date."
date: 2026-12-31
minutes: 2
other_lang_url: /da/explained/elliptic-curve-cryptography/
read_more:
  - { label: "Cloudflare: A (relatively easy to understand) primer on elliptic curve cryptography", url: "https://blog.cloudflare.com/a-relatively-easy-to-understand-primer-on-elliptic-curve-cryptography/" }
  - { label: "NIST SP 800-186: Elliptic Curve Domain Parameters", url: "https://csrc.nist.gov/pubs/sp/800/186/final" }
  - { label: "NIST: Cryptographic transitions", url: "https://csrc.nist.gov/projects/crypto-transitions" }
short: |
  Elliptic curve cryptography is a way to lock and sign data with a pair of keys: a secret one you keep and a public one you share. It rests on a sum that is easy to do one way and very hard to undo.

  It needs much shorter keys than the older RSA method, so it is fast. P-256 and Ed25519 are two common versions, used across the web.
---
Elliptic curve cryptography is a family of methods for keeping data secret and proving who sent it. Two computers can agree on a secret without ever sending the secret itself. Each user has a private key, which stays hidden, and a public key, which anyone may see.

It is built on points on a special kind of curve. You can combine two points to get a third. You can also repeat that step on one point many times. Going forward is easy: start at a known point and repeat the step. Going backward is very hard: if you see only the start and the end point, you cannot work out how many steps were taken. The number of steps is the private key, and the end point is the public key.

> **Think of it like this:** a long walk on a strange billiard table. Anyone can follow the rules and see where the ball ends up after a million bounces. But looking only at where the ball stopped, nobody can tell how many bounces it took.

The method needs much shorter keys than RSA, the older standard, for the same strength. That makes it fast and cheap. It is used to set up secure connections to websites, to sign messages and to prove ownership in crypto payments. P-256 and Ed25519 are two widely used versions.

Its safety depends on nobody finding a shortcut back. A large quantum computer could find one, and in 2026 US agencies said AI labs had found new attacks on some of these methods. NIST plans to stop allowing P-256 and Ed25519 for new use after 2027.

**Why it matters to you:** much of what keeps your browsing, messages and payments private relies on this maths. Over the next years, the software you use will move to newer methods, mostly through ordinary updates.
