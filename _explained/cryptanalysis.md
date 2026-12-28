---
term: "Cryptanalysis"
title: "What is cryptanalysis?"
summary: "The study of how to break encryption, why defenders need it too, and why AI labs now limit it."
date: 2026-12-28
minutes: 2
other_lang_url: /da/explained/cryptanalysis/
read_more:
  - { label: "NIST glossary: cryptanalysis", url: "https://csrc.nist.gov/glossary/term/cryptanalysis" }
short: |
  Cryptanalysis is the study of how to break encryption. It looks for ways to read protected data without the secret key, or for flaws in the maths or the code behind it.

  Attackers use it to break in. Defenders use it to find weak spots first, so the same knowledge can protect or harm.
---
Cryptanalysis is the study of how to defeat encryption. The US standards body NIST describes it as the work of breaking cryptographic protection without knowing the key. That includes the search for errors or weaknesses in an algorithm, or in the way it is built.

Encryption turns readable data into scrambled text that only the holder of a key can turn back. Its safety rests on maths problems that are believed to be very hard to solve. Cryptanalysis tests that belief.

> **Think of it like this:** a lock maker hires people to pick its locks. Every lock they open shows a flaw that can be fixed before a burglar finds it. The same skill in the wrong hands opens doors.

There are two main ways in. One attacks the maths: if someone finds a faster way to solve the hard problem, every lock built on it gets weaker at once. The other attacks the code: a scheme can be sound on paper, but a mistake in how a program uses it can leak the key.

That is why cryptanalysis is called dual-use. Researchers publish attacks so the world can move to stronger schemes. The move to post-quantum encryption started that way, because future quantum computers could solve the maths behind today's encryption.

AI changes the speed. A model that can search for flaws in maths or code can help defenders, but it can also help attackers. Some AI companies now block requests that would help break widely used encryption, while still allowing defensive work.

**Why it matters to you:** almost everything you do online, from banking to messaging, depends on encryption holding. Cryptanalysis is how anyone finds out whether it still does.
