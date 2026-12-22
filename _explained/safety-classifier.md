---
term: "Safety classifier"
title: "What is a safety classifier?"
summary: "The small extra model that reads your request before the AI answers, and why it sometimes blocks the wrong thing."
date: 2026-12-22
minutes: 2
other_lang_url: /da/explained/safety-classifier/
read_more:
  - { label: "Anthropic: Constitutional Classifiers", url: "https://www.anthropic.com/research/constitutional-classifiers" }
  - { label: "Google Machine Learning Crash Course: Thresholds and the confusion matrix", url: "https://developers.google.com/machine-learning/crash-course/classification/thresholding" }
short: |
  A safety classifier is a separate, smaller model that checks what goes into an AI model and what comes out. It sorts each request into a group, such as "fine" or "possibly harmful".

  If a request lands in the wrong group, the system can block it or send it to a weaker model. Classifiers make mistakes both ways: they let some bad requests through and stop some harmless ones.
---
A safety classifier is a separate, smaller model that sits next to a big AI model. It reads what you send in, and sometimes what the AI writes back, and sorts it into a group, such as "fine" or "possibly harmful".

> **Think of it like this:** a spam filter for your email. It does not write any mail. It only decides which messages go to your inbox and which go to the spam folder.

Classification simply means predicting which group something belongs to. The classifier gives each request a score, and a cutoff decides what happens. Above the cutoff, the request counts as risky.

That cutoff is a trade-off. Google's machine learning course uses the spam filter to explain it. Set the cutoff high, and good mail rarely lands in spam, but more real spam gets through. Set it low, and you catch more spam, but some good mail is lost too. A safety classifier has the same problem: stricter means more harmless questions get stopped.

Anthropic describes how it trains such classifiers. It writes a list of rules about what is allowed and what is not. Its example: a recipe for mustard is fine, a recipe for mustard gas is not. A model then makes many example questions and answers for each group, and the classifier learns from them.

What happens after a flag depends on the company. The request can be blocked, or it can be sent to an older, less capable model, with a note to the user.

**Why it matters to you:** when an AI refuses or gives a weaker answer, it is not always the main model deciding. Often a classifier made the call, and it can be wrong. If a harmless question gets stopped, try wording it more plainly, and check which model answered.
