---
term: "Hallucination"
title: "What is an AI hallucination?"
summary: "Why AI models sometimes state things that are false with full confidence, and why tests can make it worse."
date: 2026-12-12
minutes: 2
other_lang_url: /da/explained/hallucination/
read_more:
  - { label: "OpenAI: Why language models hallucinate", url: "https://openai.com/index/why-language-models-hallucinate/" }
short: |
  A hallucination is when an AI model states something false as if it were true. It is not lying on purpose. It produces the answer that sounds most likely, even when it does not know.

  Part of the reason is how models are tested. Many tests only count right answers, so a guess scores better than "I don't know".
---
A hallucination is when an AI model gives an answer that sounds right but is false, and says it with full confidence. It can be a made-up date, a quote nobody said, or a source that does not exist.

A language model writes by picking words that are likely to come next. It has no built-in sense of "I don't know this". So when it lacks the facts, it can still write something that sounds like an answer.

> **Think of it like this:** a student on a multiple-choice exam who does not know the answer. A blank answer gives zero points, while a guess might be right. So the student guesses, and over many questions, guessing looks better on the scoreboard.

OpenAI argues that this is a big part of the problem. Many tests only count correct answers. A model that guesses can then beat a model that honestly says it is unsure. Some newer tests therefore give a penalty for confident wrong answers and count "I don't know" as better than a wrong guess.

That is why outside testers now measure how often a model makes something up instead of saying it does not know. Two models can be equally smart on paper and still differ a lot on that point.

**Why it matters to you:** An AI answer that sounds sure is not proof that it is right. For facts that matter, such as numbers, names, quotes and sources, check the answer against a source you trust.
