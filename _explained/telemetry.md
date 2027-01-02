---
term: "Telemetry"
title: "What is telemetry?"
summary: "The data apps send home about how they are used, and why the settings do not always tell the whole story."
date: 2027-01-02
minutes: 2
other_lang_url: /da/explained/telemetry/
read_more:
  - { label: "OpenTelemetry: What is OpenTelemetry?", url: "https://opentelemetry.io/docs/what-is-opentelemetry/" }
  - { label: "OpenTelemetry: Signals (traces, metrics and logs)", url: "https://opentelemetry.io/docs/concepts/signals/" }
short: |
  Telemetry is the data an app or service sends back to its maker about how it runs and how it is used. It can be error reports, timings, clicks or the pages you open.

  Makers use it to find bugs and see what people use. The problem is that it can also carry personal details, and the app's settings may not cover everything it sends.
---
Telemetry is the data an app or a service sends back to its maker about how it runs and how people use it. The word means "measuring from a distance".

> **Think of it like this:** a car that reports its position, speed and warning lights to the garage while you drive. The garage spots faults early, but it also learns where you have been.

Software makers collect telemetry in three main forms, which the open source project OpenTelemetry calls signals. Logs record single events, such as "the app crashed". Metrics are measurements, such as how long a page took to load. Traces follow one request through all the parts of a system, so an engineer can see where it got slow or failed.

This data is useful. It shows which bugs hit the most people and which features nobody uses. Fraud checks use similar data to spot fake accounts.

The risk lies in what gets attached. A crash report may include the text you were writing. A page address may contain a search term. An AI app may add a chat title or a piece of your code. Most apps have a switch to turn analytics off, but the switch only covers the code paths its maker connected to it. A feature that forgets to check the switch keeps sending.

**Why it matters to you:** telemetry helps apps get better, but it is also data about you that leaves your device. Settings show what a company intends to collect. Only outside checks of what the app actually sends show what it does.
