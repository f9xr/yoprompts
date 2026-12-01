---
title: "Decision Log Writer"
title_tag: "Decision Log Writer: AI agent skill for Productivity"
slug: decision-log-writer
category: productivity
date: 2026-11-18
excerpt: "Turns a messy discussion into a decision record with the context, the options, the choice, the owner, and the condition that would reopen it."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [decisions, meetings, documentation, adr, alignment]
usage: |
  Turn these meeting notes into a decision log entry. Separate what was
  decided from what is still open, and name the owner of each action.
skill_file: |
  # Decision Log Writer

  ## What this skill does

  Converts a discussion, transcript, or thread into a short decision record.

  ## When to use it

  - After a meeting that changed a plan.
  - When a choice keeps getting relitigated.
  - When onboarding someone who needs the reasoning, not the slides.

  ## Process

  1. State the decision in one sentence, in the past tense.
  2. Record the context and the constraint that forced a choice.
  3. List the options considered and why each lost.
  4. Name the owner and the date.
  5. Record the condition that would reopen the decision.
  6. Separate open questions from the decision.

  ## Output

  - One decision, one owner, one date.
  - Context, options, and the reason the chosen option won.
  - A reopen condition.
  - Open questions with owners.

  ## Rules

  - Do not record a discussion as a decision.
  - Do not list an option without why it lost.
  - Do not leave the owner unnamed.
  - Do not hide disagreement; record it briefly.
  - Do not invent a rationale nobody gave.
---

A decision log is not meeting minutes. Minutes record what happened; a decision record preserves the reasoning so the same debate does not return in three months with less context.

The reopen condition is the part that keeps a decision honest. It says what new information would change the answer, which is different from saying the decision is permanent.
