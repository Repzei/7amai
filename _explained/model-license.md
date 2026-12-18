---
term: "Model license"
title: "What is a model license?"
summary: "The terms that come with a downloadable AI model, and why open weights do not always mean you can do anything you like."
date: 2026-12-18
minutes: 2
other_lang_url: /da/explained/model-license/
read_more:
  - { label: "Hugging Face Hub docs: Licenses", url: "https://huggingface.co/docs/hub/repositories-licenses" }
  - { label: "Open Source Initiative: The Open Source AI Definition", url: "https://opensource.org/ai/open-source-ai-definition" }
short: |
  A model license is the set of rules that comes with an AI model you can download. It says who may use the model, for what, and on which terms.

  Some licenses let anyone do almost anything. Others add limits, for example for very large companies or for firms that sell the model as a service.
---
A model license is the set of rules that comes with an AI model you can download. It tells you who may use the model, what they may use it for, and what they must do in return.

When a lab releases open weights, you get the model itself as files. But the files come with a license, and the license decides what you are allowed to do with them. On Hugging Face, the license is named on the model's page, and the full text sits in the model's files.

> **Think of it like this:** downloading a model is like getting the keys to a rented flat. The keys let you in, but the lease says whether you may knock down a wall or rent out a room.

Licenses fall roughly into two groups. Standard open-source licenses, such as MIT or Apache 2.0, let anyone use, change and share the model for almost any purpose. The Open Source Initiative says a truly open AI system must allow use "for any purpose and without having to ask for permission".

Many labs instead write their own license. Meta's Llama licenses, Google's Gemma terms and Mistral's new license for Mistral 5 are examples. Some start from an open license, such as MIT, and add limits. A common one: very large companies need a separate deal. So do firms that sell access to the model online. Others ban certain uses.

That is why people argue about the word "open". A model can have open weights without being open source in the strict sense.

**Why it matters to you:** if you build a product on a downloaded model, read the license before you launch. Free for you today does not always mean free for your company if it grows, or if you start selling access to the model.
