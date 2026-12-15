---
term: "Latency"
title: "What is latency?"
summary: "Why an AI answer or action can feel slow, even on a fast connection."
date: 2026-12-15
minutes: 2
other_lang_url: /da/explained/latency/
read_more:
  - { label: "OpenAI docs: Latency optimization", url: "https://developers.openai.com/api/docs/guides/latency-optimization" }
  - { label: "MDN: Understanding latency", url: "https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Understanding_latency" }
short: |
  Latency is the waiting time between asking for something and getting the answer back. On the web, it is the time a request takes to travel to a server and back.

  With AI, latency also includes the time the model spends reading your input and writing its answer. Every extra step in a row adds another wait.
---
Latency is the time between when you ask for something and when the answer comes back. It is a delay, not a speed limit.

On the web, latency is the time a request takes to reach a server and return. A first visit to a site is slower, because your computer and the server must first find and greet each other.

> **Think of it like this:** latency is how long you wait for the waiter to come back. How much food fits on the tray is bandwidth. A bigger tray does not help if every trip to the kitchen is slow.

AI adds its own delays on top of the network. A long prompt takes time to read before the first word appears. A long answer takes time to write, and so does any hidden reasoning before it. OpenAI's guide lists one more cause: each model or tool call made one after the other adds another wait.

That last part matters most for AI agents. An agent that uses a computer looks at the screen, decides, clicks, and then looks again. If each round takes a few seconds, a task with a hundred clicks takes many minutes. Cutting the wait per round is what makes such an agent feel quick.

The usual fixes follow from this. Use a faster model, ask for shorter answers, send less text, make fewer calls in a row, and run independent steps at the same time. Showing the answer as it is written also makes the wait feel shorter.

**Why it matters to you:** when an AI tool feels slow, the cause is often many small waits in a row, not one slow step. A tool that cuts those waits can turn a demo into something you actually use.
