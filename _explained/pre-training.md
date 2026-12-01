---
term: "Pre-training"
title: "What is pre-training of an AI model?"
summary: "Pre-training is the first and biggest round of training, where a language model learns from huge amounts of text. Here is what happens and why it costs so much."
date: 2026-12-01
minutes: 2
other_lang_url: /da/explained/pre-training/
read_more:
  - { label: "Hugging Face LLM Course: How do Transformers work?", url: "https://huggingface.co/learn/llm-course/chapter1/4" }
short: |
  Pre-training is the first and biggest round of training for an AI model. The model starts with random settings and learns from huge amounts of text, with no human labels.

  It takes the most time, money and computing power. Fine-tuning comes after, and needs far less data. When a lab delays pre-training, it delays the whole next model.
---
Pre-training is the first and biggest round of training for an AI model. Hugging Face describes it as training a model from scratch: the settings start out random, and the model has no prior knowledge.

> **Think of it like this:** a child who reads a whole library before school starts. Nobody explains each book. The child just picks up words, facts and patterns from reading so much.

A language model learns by guessing. It reads a piece of text, guesses the next word, checks the real word, and adjusts its settings a tiny bit. It does this again and again over a huge amount of text. No human has to label anything, because the text itself holds the answer. Experts call this self-supervised learning.

This is the costly part. Hugging Face notes that it takes a lot of time and computing power. That is why labs plan their big training runs long in advance.

After pre-training, the model knows a lot, but it is not yet a helpful assistant. So it gets more training, called fine-tuning, on a much smaller set of examples. That teaches it to follow instructions, chat and refuse harmful requests. Fine-tuning needs far less data to get good results.

**Why it matters to you:** a lab that delays pre-training delays the start of its next model, not a small update. Everything else, such as safety tests, fine-tuning and release, comes after it. So a delay here pushes back the whole line.
