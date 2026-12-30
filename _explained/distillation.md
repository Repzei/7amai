---
term: "Distillation"
title: "What is distillation in AI?"
summary: "How a small model learns by copying a big one, and why labs try to stop others from doing it."
date: 2026-12-30
minutes: 2
other_lang_url: /da/explained/distillation/
read_more:
  - { label: "Hinton, Vinyals and Dean: Distilling the Knowledge in a Neural Network (2015)", url: "https://arxiv.org/abs/1503.02531" }
short: |
  Distillation is a way to train a small AI model by letting it copy the answers of a bigger one. The big model is the teacher, and the small one is the student.

  Labs use it to make fast, cheap models. Others can use it to copy a rival's model, by asking it many questions and training on the answers.
---
Distillation is a way to train an AI model by letting it learn from another model's answers, instead of only from raw data. The big model is called the teacher, and the smaller one is the student.

Geoffrey Hinton, Oriol Vinyals and Jeff Dean made the idea widely known in 2015, building on earlier work. A big model, or a group of models, is often too slow and costly to run for every user. So the knowledge is moved into a single smaller model, which is cheaper to run.

> **Think of it like this:** an experienced chef cooks a dish many times while an apprentice watches and tastes. The apprentice never reads the chef's notes, but learns to make something very close. It will rarely be quite as good as the original.

It works because the teacher's answers carry more than right or wrong. A teacher shows which answers it finds likely and which it finds close. The student learns from those patterns, so it needs less data and less computing power. When a lab trains its own student, it can see these likelihoods. Outsiders often see only the text, which still teaches a lot.

Labs use distillation on their own models to make small, fast versions. The same method can be used against them. Anyone with access can ask a model a very large number of questions, save the answers and train a similar model. That is why AI companies watch for unusual use of their services, and why some, like Google, say they take steps against distillation.

**Why it matters to you:** distillation is one reason small, cheap models keep getting better. It also explains why labs guard their models closely: a similar model can be built from the answers alone.
