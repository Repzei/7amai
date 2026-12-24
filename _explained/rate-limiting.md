---
term: "Rate limiting"
title: "What is rate limiting?"
summary: "How a website or API stops one client from asking too often, and why it matters more now that AI agents do the asking."
date: 2026-12-24
minutes: 2
other_lang_url: /da/explained/rate-limiting/
read_more:
  - { label: "MDN Web Docs: 429 Too Many Requests", url: "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429" }
  - { label: "OWASP API Security Top 10: Unrestricted Resource Consumption", url: "https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption" }
short: |
  Rate limiting is a rule on a website or API that says how often one client may send requests in a given time. Ask more often than that, and the server answers with an error and tells you to wait.

  It protects the service from overload and slows down attacks that need many tries, such as guessing passwords or copying data in bulk.
---
Rate limiting is a rule on a website or API. It says how many requests one client may send in a given time, such as 60 a minute. Above the limit, the server stops answering normally. On the web, it sends the error code 429, "Too Many Requests", and can say how long to wait before trying again.

> **Think of it like this:** a library lets each card holder borrow ten books a week. That is plenty for a reader. Someone who tries to empty the shelves is stopped after ten books, without the librarian having to judge what they are up to.

The hard part is deciding who counts as "one client". Many limits count per IP address, the number that identifies a connection on the internet. That is easy, but an attacker can spread requests across many addresses. When users log in, a limit can instead count per account, per access key or per session. Then one stolen key cannot be used for thousands of requests, whichever address it comes from.

The security group OWASP lists missing limits among the top risks for APIs. Without them, an attacker can overload a service, run up its bills, or try one login after another. Good limits are set to what normal use looks like, and they are stricter on sensitive actions such as password resets.

AI agents make this more important. An agent can send requests all day, read every error and try again. A limit does not stop a determined attacker, but it turns minutes into hours, and that gives defenders time to notice.

**Why it matters to you:** when an app makes you wait after too many tries, that is rate limiting protecting your account. For companies, a limit per key or login is one of the cheapest ways to slow down an automated attack.
