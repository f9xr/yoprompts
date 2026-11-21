---
title: "Discernment nudge"
title_tag: "Discernment nudge — AI agent skill for Skill Building"
slug: discernment-nudge
category: meta
date: 2026-11-21
excerpt: "Adds a short check to advice and drafts: what should the reader verify before acting on this?"
creator: "Anthropic"
license: "Source-available"
repo_url: "https://github.com/anthropics/skills/tree/main/skills/discernment-nudge"
tags: [verification, judgment, review, safety]
usage: |
  Use the discernment-nudge skill on this pricing recommendation before I send
  it, and tell me which numbers are assumptions.
install: |
  npx skills add anthropics/skills@discernment-nudge
---

The skill adds one closing step to substantive answers: naming what the reader should check before acting. It targets recommendations, estimates, plans and drafted emails rather than factual lookups.

The nudge is deliberately small. A three-line note about assumptions beats a disclaimer, and the skill is written to keep the caveat proportional to the claim instead of hedging everything equally.

It is useful in agent pipelines that produce advice rather than code, where a confident paragraph can travel further than it should. Pair it with a verification skill and the agent both checks its work and says what it could not check.
