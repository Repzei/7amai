---
term: "Base model"
title: "What is a base model?"
summary: "Why some AI models continue your text instead of answering you, and what it takes to turn them into a chatbot."
date: 2026-12-04
minutes: 2
other_lang_url: /da/explained/base-model/
read_more:
  - { label: "Hugging Face Transformers: Chat basics", url: "https://huggingface.co/docs/transformers/main/en/conversations" }
  - { label: "Hugging Face LLM Course: Transformer architectures", url: "https://huggingface.co/learn/llm-course/chapter1/6" }
short: |
  A base model is a language model straight after its first big round of training. It has read huge amounts of text and learned to predict the next word, but nobody has taught it to follow instructions.

  So it continues your text instead of answering you. Chatbots are built on top of a base model with a second round of training called instruction tuning.
---
A base model is a language model straight after its first big round of training, often called pretraining. It has read a huge amount of text and learned one skill: predicting the next word. Hugging Face also calls these "pretrained" models.

That skill is more powerful than it sounds. To guess the next word well, the model has to pick up grammar, facts and some reasoning. But it has not learned to be a helpful assistant. Ask a base model a question, and it may simply write more questions, because that is how the text often goes on.

> **Think of it like this:** a base model is a person who has read a whole library but has never had a job. They know a lot, but they do not yet know how to take an order and deliver what was asked.

To turn a base model into a chatbot, its makers train it a second time. This step is called instruction tuning, a kind of fine-tuning. The model sees many examples of instructions and good answers, and it learns to reply instead of just continuing. Most chat models today, also called "instruct" models, are made this way.

Labs sometimes release a base model on its own. Researchers and firms like that, because they can do the second step themselves, with their own data, language or rules.

**Why it matters to you:** if you download a model called "base" and it rambles instead of answering, nothing is broken. It is the raw material. Look for the "instruct" or "chat" version, or wait for one, if you want a model that talks back.
