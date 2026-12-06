---
term: "Public-key cryptography"
title: "What is public-key cryptography?"
summary: "The two-key trick that lets strangers on the internet talk in secret, and why it rests on hard math."
date: 2026-12-06
minutes: 2
other_lang_url: /da/explained/public-key-cryptography/
read_more:
  - { label: "NIST glossary: public key cryptography", url: "https://csrc.nist.gov/glossary/term/public_key_cryptography" }
  - { label: "NIST: Post-Quantum Cryptography project", url: "https://csrc.nist.gov/projects/post-quantum-cryptography" }
short: |
  Public-key cryptography uses two keys that belong together. The public key can be shared with anyone. The private key stays secret with its owner.

  What one key locks, only the other can open. It also works for signatures: the private key signs, and anyone with the public key can check the signature. RSA and elliptic-curve cryptography are the best-known kinds.
---
Public-key cryptography is a way to keep data secret, or prove who sent it, with a pair of keys instead of one shared password. It is also called asymmetric cryptography.

> **Think of it like this:** You hand out open padlocks to anyone who asks. Anyone can snap one shut on a box and send it to you, but only you have the key that opens it.

The two keys are linked by math. The public key can be shared freely, for example by a website. The private key never leaves its owner. Data locked with the public key can only be opened with the private key. It also works the other way for signatures: the owner signs with the private key, and anyone can check the signature with the public key.

The point is that two strangers can agree on a secret without meeting first. Your browser uses this every time it opens a secure connection to a site. After that first handshake, faster methods usually take over.

It is safe only because one step is very hard. According to the US standards body NIST, working out the private key from the public key must be "computationally infeasible". RSA and elliptic-curve cryptography, the best-known kinds, each rest on a math problem that ordinary computers cannot solve in any useful time. A large quantum computer could solve them, which is why post-quantum methods are on the way. If someone finds a shortcut in the math itself, the lock gets weaker for everyone at once.

**Why it matters to you:** Logins, online payments and private messages all lean on this trick. When experts say a weakness sits "in the math", it means the fix is not a quick update but a switch to new locks.
