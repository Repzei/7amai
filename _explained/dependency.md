---
term: "Dependency"
title: "What is a software dependency?"
summary: "Why almost every program is built from other people's code, and what that means when one piece goes bad."
date: 2026-12-23
minutes: 2
other_lang_url: /da/explained/dependency/
read_more:
  - { label: "npm Docs: Specifying dependencies in a package.json file", url: "https://docs.npmjs.com/specifying-dependencies-and-devdependencies-in-a-package-json-file" }
  - { label: "GitHub Docs: About the dependency graph", url: "https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-the-dependency-graph" }
short: |
  A dependency is a piece of code written by someone else that your program needs to work. Developers list them in a file, and a tool fetches them from a public store such as PyPI or npm.

  Each of those pieces can need other pieces in turn. So one small project can pull in hundreds of packages, and the developer has read very few of them.
---
A dependency is a piece of code written by someone else that your program needs to work. Almost no one writes everything from scratch. To read a file, talk to a database or draw a chart, developers use a ready-made package.

The list of packages sits in a file in the project, for example `package.json` for JavaScript or `requirements.txt` for Python. When a developer installs the project, a tool such as npm or pip reads the list and downloads each package from a public store. The list often allows newer versions, so the tool may fetch a version that came out yesterday.

> **Think of it like this:** a cook who makes soup does not grow the vegetables or make the stock cubes. They buy them. If something bad gets into one batch of stock cubes at the factory, every soup made with it is hit. The cook did nothing wrong.

Packages also have their own dependencies. A program that uses ten packages may in fact pull in hundreds, because each of the ten needs others. GitHub calls these indirect ones transitive dependencies. Few developers have looked at more than a handful of them.

That is why attackers like dependencies. If they can get bad code into one popular package, it reaches everyone who installs that version. Often it runs the moment a program loads the package, before anyone notices.

**Why it matters to you:** most of the code in the apps you use was not written by the company behind them. When a popular package is hijacked, the usual fix is to go back to the last good version. Then you change any keys the bad one could reach.
