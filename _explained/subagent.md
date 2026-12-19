---
term: "Subagent"
title: "What is a subagent?"
summary: "Why an AI agent hands parts of a task to helpers, and why that makes cheap, fast models matter more."
date: 2026-12-19
minutes: 2
other_lang_url: /da/explained/subagent/
read_more:
  - { label: "Claude Code Docs: Create custom subagents", url: "https://code.claude.com/docs/en/sub-agents" }
short: |
  A subagent is a helper that a main AI agent starts to do one part of a task. It works on its own and sends back only a short summary.

  Several subagents can work at the same time, and each one can use a smaller, cheaper model. That keeps the main agent focused and the bill lower.
---
A subagent is a helper that an AI agent starts to handle one part of a bigger task. It might search through files or check a web page.

An AI agent can only keep so much text in view at once, its context window. If it reads a hundred files itself, that window fills up with things it will never need again. So the main agent gives the job to a subagent instead. The subagent starts with a clean slate, gets its own instructions and tools, does the work, and returns only a short summary.

> **Think of it like this:** a project manager does not read every report herself. She asks three colleagues to each read a pile and come back with one page. She keeps her head clear for the decisions, and the three piles get read at the same time.

Because each subagent works on its own, several can run in parallel. A coding tool can, for example, look at three parts of a program at once. Each subagent can also use a different model. A small, fast model is often enough for reading and searching, while the main agent uses a stronger one for the hard choices.

There is a cost, though. Every subagent reads and writes tokens, so many helpers can still add up to a big bill. And when the summaries come back, they take up room in the main agent's window.

**Why it matters to you:** subagents are why AI companies now compete hard on small, cheap models. When one task turns into many small jobs, the price and speed of the helper model decide much of what the whole task costs.
