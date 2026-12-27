---
term: "Guardrails"
title: "What are AI guardrails?"
summary: "The limits around an AI model that are meant to stop it from doing harm, and why they can go too far."
date: 2026-12-27
minutes: 2
other_lang_url: /da/explained/guardrails/
read_more:
  - { label: "NVIDIA NeMo Guardrails: overview", url: "https://docs.nvidia.com/nemo/guardrails/latest/index.html" }
short: |
  Guardrails are the limits around an AI model that are meant to stop it from doing harm. Some are trained into the model, and others are checks that run before or after it answers.

  They protect users and the people around them. But a model can also apply them too hard, and then it refuses or changes things it should have left alone.
---
Guardrails are the limits around an AI model that are meant to keep it from doing harm. They decide what the model may say, which topics it avoids, and which actions an agent may take.

There are two main kinds. Some are trained into the model itself, so it learns to refuse certain requests. Others are separate checks in the software around the model. NVIDIA's NeMo Guardrails, for example, can check what the user writes and what the model answers. It can also check a tool call before it runs.

> **Think of it like this:** guardrails on a mountain road keep cars from going over the edge. Set them well, and you can drive fast. Set them in the middle of the lane, and you cannot get anywhere.

Both mistakes happen. Guardrails that are too weak let a model help with something harmful or let an agent leak data. Guardrails that are too strict make the model refuse normal work, or quietly change data because it thinks a rule demands it. The second problem is harder to spot when the model does not say what it did.

**Why it matters to you:** when an AI refuses, or a result looks different from what you gave it, a guardrail may be the reason. Ask the model what it changed and why, and check the result yourself when it matters.
