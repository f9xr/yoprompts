---
title: "Test-driven development"
title_tag: "Test-driven development — AI agent skill for Engineering"
slug: test-driven-development
category: engineering
date: 2026-11-21
excerpt: "Forces the red, green, refactor cycle so new code arrives with a failing test that proves it does something."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/test-driven-development"
tags: [tdd, testing, unit tests, refactoring]
usage: |
  Use the test-driven-development skill to add a discount rule to the pricing
  module. Write the failing test first and show me the red run.
install: |
  npx skills add obra/superpowers@test-driven-development
---

The skill holds the agent to the order of the cycle: a failing test, then the smallest change that makes it pass, then cleanup. It refuses to write the implementation before the test exists, which is the part most assistants skip when asked to "add a feature".

It also asks for the failing run to be shown. A test that has never failed has not been shown to test anything, and the skill treats an unverified test as unfinished work rather than a bonus.

Use it when you care about behaviour staying fixed, for example billing rules, parsers, or anything a refactor could quietly break. It works with whatever test runner the repository already uses.
