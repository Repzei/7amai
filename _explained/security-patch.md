---
term: "Security patch"
title: "What is a security patch?"
summary: "The small update that fixes a known security hole, and why it only helps once it is installed."
date: 2026-12-29
minutes: 2
other_lang_url: /da/explained/security-patch/
read_more:
  - { label: "NIST glossary: patch", url: "https://csrc.nist.gov/glossary/term/patch" }
short: |
  A security patch is a small update that fixes a known hole in a program. The US standards body NIST calls a patch a "repair job" for a piece of programming.

  A patch only protects you once it is installed. Between the day a fix is published and the day you install it, attackers can study the fix to find the hole.
---
A security patch is an update that fixes a known security hole in software. The US standards body NIST describes a patch as a "repair job" for a piece of programming, also known as a fix. It is often a quick fix for one known problem, and the maker may solve it more fully in a later version.

Patches usually arrive in one of two ways. Some come inside a new version of the program, like OpenSSH 10.7. Others come through the updates your operating system or app store installs for you.

> **Think of it like this:** a patch is a new lock for a door whose old lock has been picked. The new lock only helps once someone fits it, and until then, everyone who heard about the picked lock knows which door to try.

The time between a fix and its installation is the risky part. Once a patch is public, attackers can compare the old and new code to see exactly what was wrong. Systems that are not updated can then be easier to break into than before the fix came out.

That is why software makers think hard about how often to release. Collecting many fixes in one big release is easier to plan for, but each fix waits longer. Releasing often gets fixes out sooner, but people must install updates more often.

AI tools now find bugs much faster than before. More fixes arrive, so the work of installing them grows too.

**Why it matters to you:** turn on automatic updates where you can, on phones, laptops and servers. A patch you have not installed does not protect you.
