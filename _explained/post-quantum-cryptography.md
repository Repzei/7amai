---
term: "Post-quantum cryptography"
title: "What is post-quantum cryptography?"
summary: "Why the internet is changing its locks, and what the new ones are built on."
date: 2026-12-03
minutes: 2
other_lang_url: /da/explained/post-quantum-cryptography/
read_more:
  - { label: "NIST: Post-Quantum Cryptography project", url: "https://csrc.nist.gov/projects/post-quantum-cryptography" }
  - { label: "Cryptography Incident Review Group: assessment of new lattice results", url: "https://cirg.org/statements/1/" }
short: |
  Post-quantum cryptography is new encryption that should stay safe even against a powerful quantum computer. Today's common methods rest on math problems that such a machine could solve.

  In 2024, the US standards body NIST published the first three standards. Firms and governments are now moving to them, often by using old and new methods together.
---
Post-quantum cryptography is encryption designed to stay safe even if someone builds a powerful quantum computer.

Every time you open a secure website or a VPN, your device and the server agree on a secret key. Most of that uses methods like RSA or elliptic curves. They are safe because certain math problems are extremely hard for normal computers. A large enough quantum computer could solve those problems, NIST warns, and then today's keys could be broken.

> **Think of it like this:** your front door has a lock that no normal lockpick can open. Someone is building a new kind of pick that might open it in a few years. So you change to a different lock now, one that the new pick does not fit.

In August 2024, the US standards body NIST published the first three post-quantum standards. Two of them, ML-KEM for agreeing on keys and ML-DSA for digital signatures, rest on a type of math problem called lattices. The third, SLH-DSA, rests on hash functions. NIST plans to remove the old, vulnerable methods from its standards by 2035, and says high-risk systems should move much earlier.

Experts often recommend a hybrid: use an old and a new method at the same time. An attacker then has to break both. They also advise building systems so one method can be swapped out quickly. New research, including research done with AI, keeps testing how hard these math problems really are. In late 2026, AI-assisted research found a new quantum attack on the lattice math. Experts say it falls far short of breaking the standards.

**Why it matters to you:** you will mostly not notice the switch, because browsers, phones and apps do it in updates. But if you run servers, VPNs or software that signs files, the move is your job, and the deadlines are getting closer.
