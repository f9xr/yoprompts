---
title: "Writing skills"
title_tag: "Writing skills — AI agent skill for Skill Building"
slug: writing-skills
category: meta
date: 2026-11-21
excerpt: "Guidance for authoring a SKILL.md that an agent can follow: tight scope, testable instructions and a description that triggers correctly."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/writing-skills"
tags: [skill authoring, skill.md, documentation, meta]
usage: |
  Use the writing-skills skill to turn these release-checklist notes into a
  SKILL.md with a description that triggers at the right moment.
install: |
  npx skills add obra/superpowers@writing-skills
---

The skill treats a SKILL.md as a specification with two audiences: the model that decides whether to load it, and the model that follows it. The description has to say when to use the skill, and the body has to say what to do, in that order.

It pushes for one job per skill. A file that covers triage, review and release will trigger at the wrong time and give vague instructions when it does load.

Use it when you are creating a skill, editing one that misfires, or checking a skill before publishing. It finishes with a test: does the description match the requests you would actually type?
