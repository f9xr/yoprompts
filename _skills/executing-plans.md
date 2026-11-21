---
title: "Executing plans"
title_tag: "Executing plans — AI agent skill for Productivity"
slug: executing-plans
category: productivity
date: 2026-11-21
excerpt: "Works through an existing implementation plan step by step, verifying each checkpoint instead of racing to the end."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/executing-plans"
tags: [planning, execution, checkpoints, workflow]
usage: |
  Use the executing-plans skill on plan.md. Work one step at a time and stop
  if a verification command fails.
install: |
  npx skills add obra/superpowers@executing-plans
---

This is the companion to writing plans. It takes an ordered plan and works through it in the session, running the verification command after each step and stopping when one fails rather than continuing on a broken base.

The stopping rule is the useful part. An agent that keeps going after a failed checkpoint produces a pile of changes with an unknown starting point, which is harder to debug than the original task.

Give it the plan file and the repository state. It assumes the plan is the source of truth, so if reality diverges, it reports the divergence instead of silently rewriting the plan.
