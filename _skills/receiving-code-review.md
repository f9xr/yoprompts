---
title: "Receiving code review"
title_tag: "Receiving code review — AI agent skill for Engineering"
slug: receiving-code-review
category: engineering
date: 2026-11-21
excerpt: "Handles review feedback with evidence: verify each point, disagree with reasons, and never agree just to end the thread."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/receiving-code-review"
tags: [code review, feedback, refactoring, communication]
usage: |
  Use the receiving-code-review skill on these review comments. Verify each
  one against the code before changing anything.
install: |
  npx skills add obra/superpowers@receiving-code-review
---

Most assistants respond to review feedback by agreeing and applying every suggestion. This skill does the opposite: it checks each comment against the code, then either fixes it with a reason or pushes back with evidence.

It also separates blocking issues from style preferences. Without that split, a fifteen-comment review turns into fifteen edits, some of which make the change worse.

Use it when a review is long, when you suspect a comment is wrong, or when feedback arrives from several people at once. The output is a short response per comment: fixed, fixed differently, or not applicable, with the reasoning.
