---
title: "Writing plans"
title_tag: "Writing plans — AI agent skill for Productivity"
slug: writing-plans
category: productivity
date: 2026-11-21
excerpt: "Turns a spec into an ordered implementation plan with small, verifiable steps before any code is written."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/writing-plans"
tags: [planning, implementation, specs, project management]
usage: |
  Use the writing-plans skill on this feature spec. Produce a plan I can hand
  to another session, with a checkpoint after every step.
install: |
  npx skills add obra/superpowers@writing-plans
---

The skill converts a specification into a sequence of steps that each produce something checkable. Every step names the file it touches and the command that proves it worked, so progress is visible rather than assumed.

Plans written this way survive a context reset. Because each step carries its own verification, a fresh session can pick up the next step without re-reading the whole conversation.

It is the step before implementation, not a replacement for it. Give it the requirements and the constraints you already know, and expect it to ask about anything ambiguous instead of filling the gap with an assumption.
