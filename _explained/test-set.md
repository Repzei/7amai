---
term: "Test set"
title: "What is a test set?"
summary: "Why AI tests keep some questions secret, and why even secret tests wear out."
date: 2026-12-08
minutes: 2
other_lang_url: /da/explained/test-set/
read_more:
  - { label: "Google Machine Learning Crash Course: Dividing the original dataset", url: "https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets" }
short: |
  A test set is a batch of examples kept apart from everything a model learns from. It is used once, at the end, to check how well the model handles things it has never seen.

  If the test leaks into training, or gets used again and again, the score starts to measure memory instead of skill.
---
A test set is a batch of examples that a model never learns from. It is kept to one side and used at the end to check how well the model really works.

When you build an AI model, you split your data into parts. The training set is what the model learns from. A validation set is used along the way to tune and adjust it. The test set is saved for the final check. Google's machine learning course puts it simply: testing on different examples is stronger proof than testing on the same ones.

> **Think of it like this:** a teacher who hands out the exam questions as homework learns nothing from the exam. The grades only mean something if the questions are new to the students.

That is why big AI tests, like the ARC Prize, keep a private set of puzzles that no one outside can see. Contestants can practise on public puzzles, but the score that counts comes from the hidden ones.

Even a hidden test wears out. Each time people check their work against the same test and tweak their system, it fits that test a little better. Over time, the score says more about the test than about the skill. So test makers keep adding fresh examples and, now and then, build a whole new test.

**Why it matters to you:** when a company says its AI scored high on a test, ask whether the test was hidden from it. A score on questions the model may have seen before is like a student's grade on an exam they had already read.
