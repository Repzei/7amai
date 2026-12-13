---
term: "Proof assistant"
title: "What is a proof assistant?"
summary: "The program that checks a maths proof step by step, so a wrong step cannot slip through."
date: 2026-12-13
minutes: 2
other_lang_url: /da/explained/proof-assistant/
read_more:
  - { label: "Lean: programming language and proof assistant (lean-lang.org)", url: "https://lean-lang.org/" }
  - { label: "Lean community: Lean and its mathematical library Mathlib", url: "https://leanprover-community.github.io/" }
short: |
  A proof assistant is a program that checks a maths proof one step at a time. If any step does not follow from the ones before, it refuses the proof.

  Lean is the best known. It is free, and its library Mathlib holds over a million lines of checked maths. The catch: it only checks the statement you typed in, not whether that statement is the one you meant.
---
A proof assistant is a program that checks mathematical proofs. You write the proof in a strict language, and the program checks that every step follows from the rules and from earlier results.

The best known today is Lean. It is free and open source, and it is also a programming language. Its community library, Mathlib, holds over a million lines of maths that have already been checked, from algebra to probability. New proofs can build on all of it.

> **Think of it like this:** a proof assistant is like a very strict teacher who checks every line of your homework. The teacher never gets tired and never skips a line. But the teacher only checks the question written at the top of the page, not whether you copied the question correctly.

How does it work? A small core program, called the kernel, does the actual checking. Because the kernel is small, people can study it closely and trust it. Everything else, including the tools that help write proofs, must pass through it. Some teams also run the same proof through several independent checkers, to be extra sure.

The weak spot is the statement. A proof assistant can confirm that a proof proves exactly what was typed in. It cannot tell if the typed statement matches the famous problem in words. So experts still need to read the statement itself.

**Why it matters to you:** AI models now write long proofs that no person has time to read. Proof assistants are how anyone can trust such work at all. When you read that an AI proof "passed Lean", it means the steps are right. Whether it solved the problem everyone cares about depends on the statement.
