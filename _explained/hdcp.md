---
term: "HDCP"
title: "What is HDCP?"
summary: "The hidden handshake that decides whether your screen may show a protected film."
date: 2026-12-14
minutes: 2
other_lang_url: /da/explained/hdcp/
read_more:
  - { label: "Digital Content Protection: HDCP specifications", url: "https://www.digital-cp.com/hdcp-specifications" }
  - { label: "Binary Ninja: Breaking HDCP 2.x, part 1", url: "https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html" }
short: |
  HDCP is copy protection for the cable between a device and a screen, such as HDMI or DisplayPort. It stops someone from tapping the cable to copy films, TV and music.

  Before protected video flows, the sending device checks that the screen is a licensed device. Each licensed screen holds a secret key that proves it. If that key leaks, anyone can build a fake screen that passes the check.
---
HDCP is copy protection for the cable between a device and a screen. Intel developed it to protect films, TV shows and music on their way through digital cables such as HDMI and DisplayPort.

> **Think of it like this:** a doorman at a private party. Before you get in, you show a membership card, and the doorman checks that it is real. Only members see the show.

When your laptop, game console or streaming box wants to send protected video, it first does a quick handshake with the screen. The screen shows a certificate, a kind of digital ID card. Then it proves that it holds the secret key that belongs to the ID.

Only if both checks pass does the video flow. It travels scrambled on the cable, so tapping the wire gives nothing useful.

That is why the secret key must never leave the screen. If it leaks, anyone can build a box that pretends to be a licensed screen. That box then gets the video unscrambled.

The licensing body can block a leaked ID with a signed list that devices check. But blocking has a price. Every legal screen with the same ID would stop showing protected video too. A security researcher found in December 2026 that this list for HDCP 2.x had never blocked a single ID.

**Why it matters to you:** HDCP is why an old screen or adapter sometimes refuses to play a film. When its keys leak, the lock gets weaker for everyone. Your own screen keeps working unless its key is blocked.
