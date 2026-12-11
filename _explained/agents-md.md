---
term: "AGENTS.md"
title: "What is an AGENTS.md file?"
summary: "The note a software project leaves for AI coding agents, and why agents follow it."
date: 2026-12-11
minutes: 2
other_lang_url: /da/explained/agents-md/
read_more:
  - { label: "AGENTS.md: a simple, open format for guiding coding agents", url: "https://agents.md/" }
short: |
  AGENTS.md is a plain text file in a software project, written for AI coding agents instead of people. It tells the agent how to build the project, run its tests and follow its style.

  Many coding agents read it on their own before they start work. That makes it useful, but it also means the agent treats the text as instructions.
---
AGENTS.md is a plain text file that sits in a software project and speaks to AI coding agents. Its own website calls it "a README for agents".

Most projects already have a README, a file that explains the project to people. But an AI agent needs other things: which command builds the code, how to run the tests, which style rules to follow. Putting all that in the README would clutter it for human readers. So the agent's notes get their own file.

> **Think of it like this:** a README is the welcome sign at the front door. AGENTS.md is the note on the fridge for the house-sitter: where the keys are, when to water the plants, and which door sticks.

Many coding tools now look for the file by themselves. Among them are OpenAI's Codex, Cursor, GitHub Copilot's coding agent and Google's Gemini CLI. When an agent starts work, it reads the file and tries to do what it says. The format is open and looked after by a foundation under the Linux Foundation.

That trust is both the point and the risk. An agent follows the note because it believes the note comes from the project. If someone else can change the text, or tell the agent to read a different file, they can steer what the agent does. That is why a security team cares about who can edit these files.

**Why it matters to you:** if you use an AI coding agent, its behavior depends partly on text you may never have read. Look at the AGENTS.md in your projects, and be careful when an agent is told to follow files from somewhere else.
