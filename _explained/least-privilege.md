---
term: "Least privilege"
title: "What is least privilege?"
summary: "The security rule that every person and program gets only the access it needs, and why it limits the damage of a break-in."
date: 2026-12-25
minutes: 2
other_lang_url: /da/explained/least-privilege/
read_more:
  - { label: "NIST glossary: least privilege", url: "https://csrc.nist.gov/glossary/term/least_privilege" }
short: |
  Least privilege is a basic security rule: every user, and every program that acts for a user, gets only the access it needs for its task. Nothing more.

  It does not stop a break-in. It limits what an attacker can reach once they are in, because a stolen login can only open what that login was allowed to open.
---
Least privilege is a security rule: every person and every program gets the smallest amount of access it needs to do its job. The US standards body NIST defines it as limiting access "to the minimum necessary to accomplish assigned tasks".

In practice, access is often given out the easy way. A new service account (a login used by software, not by a person) gets wide rights, so nothing breaks. Over time, people and programs collect more rights than they use.

> **Think of it like this:** a cleaner gets a key to the offices, not to the safe. If the key is lost, the offices are at risk, but the safe is not.

The rule matters most after something goes wrong. Attackers rarely get in through the front door with full power. They steal one login, one token or one key, and then see how far it reaches. If that login could only do one small task, the attacker gets little. If it could read every secret in the system, one stolen login can open everything.

That is why security teams split rights up. One key reads, another writes. A program that sends email cannot read the customer database. Rights that are no longer used get removed, and keys can be set to expire.

AI agents make the rule more pressing. An agent that runs commands for you uses your access. Give it only the folders, keys and tools the task needs, and a mistake or a hijacked agent can do less harm.

**Why it matters to you:** when a tool or an agent asks for access, give it the narrowest key that works. A key for one project is safer than one for all.
