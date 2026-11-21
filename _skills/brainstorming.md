---
title: "Brainstorming"
title_tag: "Brainstorming — AI agent skill for Content"
slug: brainstorming
category: content
date: 2026-11-21
excerpt: "Runs a structured question-and-answer before any building starts, so the first draft is aimed at the real problem."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/brainstorming"
tags: [ideation, discovery, planning, product]
usage: |
  Use the brainstorming skill before we design the onboarding flow. Ask me
  questions first, then propose three directions.
install: |
  npx skills add obra/superpowers@brainstorming
---

The skill front-loads the part most assistants skip: asking what the work is actually for. It interviews you about the audience, the constraint and the definition of success, one question at a time, before it offers any solution.

Only then does it propose directions. Because the questions are on record, the proposals can be judged against the brief rather than against how plausible they sound.

It works for software features, but the skill is deliberately general: a talk, a business or a renovation all benefit from the same discipline. Use it whenever the request is still fuzzy and you would otherwise get a confident answer to the wrong question.
