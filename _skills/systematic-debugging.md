---
title: "Systematic debugging"
title_tag: "Systematic debugging — AI agent skill for Engineering"
slug: systematic-debugging
category: engineering
date: 2026-11-21
excerpt: "A disciplined debugging loop: reproduce, isolate, form one hypothesis at a time, and prove the fix instead of guessing."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/systematic-debugging"
tags: [debugging, troubleshooting, root cause, testing]
usage: |
  Use the systematic-debugging skill on the failing test in src/cart.test.ts.
  Reproduce it first, then narrow it to the smallest failing case.
install: |
  npx skills add obra/superpowers@systematic-debugging
---

The skill replaces guess-and-check with a fixed loop. It asks the agent to reproduce the failure, shrink it to the smallest input that still fails, and change one variable at a time. Each hypothesis has to be testable before any code is edited.

That order matters. Most slow debugging sessions come from editing three things at once, then not knowing which change mattered. The skill keeps a written log of what was tried and what each attempt proved, so a failed hypothesis still removes a suspect.

It is written for test failures, bug reports and unexpected behaviour in application code. Give it the failing command and its output, and it will keep asking for evidence rather than proposing a fix from the error message alone.
