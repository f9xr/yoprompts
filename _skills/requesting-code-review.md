---
title: "Requesting code review"
title_tag: "Requesting code review — AI agent skill for Engineering"
slug: requesting-code-review
category: engineering
date: 2026-11-21
excerpt: "Packages the change, the requirement and the diff into a review request, then dispatches a reviewer with only the context it needs."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/requesting-code-review"
tags: [code review, pull requests, quality]
usage: |
  Use the requesting-code-review skill on this branch before I open the PR.
  Send the reviewer the diff, the ticket and the commands I ran.
install: |
  npx skills add obra/superpowers@requesting-code-review
skill_file: |
  ---
  name: requesting-code-review
  description: Use when completing tasks, implementing major features, or before merging to verify work meets requirements
  ---

  # Requesting Code Review

  Dispatch a code reviewer subagent to catch issues before they cascade. The reviewer gets precisely crafted context for evaluation — never your session's history.

  **Core principle:** Review early, review often.

  ## When to Request Review

  **Mandatory:**
  - After completing major feature
  - Before merge to main

  **Optional but valuable:**
  - When stuck (fresh perspective)
  - Before refactoring (baseline check)
  - After fixing complex bug

  **Executing a plan?** superpowers:subagent-driven-development reviews each task with its own task reviewer, and both it and superpowers:executing-plans end with one whole-branch review using [code-reviewer.md](code-reviewer.md). Follow their review steps; don't add a review of your own after each task.

  ## How to Request

  **1. Get git SHAs:**
  ```bash
  BASE_SHA=$(git rev-parse HEAD~1)  # or: git merge-base origin/main HEAD
  HEAD_SHA=$(git rev-parse HEAD)
  ```

  **2. Dispatch code reviewer subagent:**

  Dispatch a `general-purpose` subagent, filling the template at [code-reviewer.md](code-reviewer.md)

  **Placeholders:**
  - `[DESCRIPTION]` - Brief summary of what you built
  - `[PLAN_OR_REQUIREMENTS]` - What it should do
  - `[BASE_SHA]` - Starting commit
  - `[HEAD_SHA]` - Ending commit

  **3. Act on feedback:**
  - Fix Critical issues immediately
  - Fix Important issues before proceeding
  - Note Minor issues for later
  - Push back if reviewer is wrong (with reasoning)

  ## Common Rationalizations

  | Excuse | Reality |
  |--------|---------|
  | "I'll just review the diff myself instead of dispatching a reviewer" | You're the coordinator — reviewing the diff inline burns the context window you need to keep driving the work. Dispatch a reviewer subagent: the diff and the evaluation live in its context, and only the findings come back to you. |
  | "The reviewer needs my whole session history to understand the change" | Hand it precisely crafted context, never your session's history. That keeps the reviewer on the work product, not your thought process. |

  ## Red Flags

  **Never:**
  - Skip review because "it's simple"
  - Ignore Critical issues
  - Proceed with unfixed Important issues
  - Argue with valid technical feedback

  **If reviewer wrong:**
  - Push back with technical reasoning
  - Show code/tests that prove it works
  - Request clarification

  See template at: [code-reviewer.md](code-reviewer.md)
---

The skill assembles a review package: the requirement, the diff, the tests that were run, and the parts of the change the author is least sure about. That last item is what most review requests leave out.

It then hands the package to a reviewer subagent with a bounded brief instead of the entire session history. The reviewer sees what it needs and nothing that would bias it toward the author's reasoning.

Use it before merging anything that touches shared code. The output is a list of findings with file and line references, which is easy to triage and easy to act on.
