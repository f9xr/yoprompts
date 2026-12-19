---
title: "UX Writing Review"
title_tag: "UX Writing Review - AI agent skill"
slug: ux-writing-review
category: writing
date: 2026-12-17
excerpt: "Reviews product copy, microcopy and error states for clarity, action, consistency, accessibility and localization readiness."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [writing, errors, ui, accessibility, support]
usage: |
  Review this product copy and UI text.

  For each string: what it is trying to make the user do, where the wording
  gets in the way, and a rewrite that fits the surface. Cover empty states,
  buttons, form help and errors. Flag accessibility and translation issues.

  Strings and screen context:
  [paste copy with surface and limits]

  User goal at this point:
  [describe]

  Voice examples or guidelines:
  [optional]
related_skills: [copy-editing, ai-slop-scan, accessibility-audit]
skill_file: |
  ---
  name: ux-writing-review
  description: Review product microcopy, empty states, labels, onboarding text and error messages for clarity, next action, consistency, accessibility and localization. Use when auditing UI copy, rewriting error messages, or checking a flow's wording before ship.
  ---

  # UX Writing Review

  UI copy is part of the interface. It tells people what a screen does, what
  a field expects and what to do when something fails. Review it against the
  user's goal at that moment, not as standalone prose.

  ## Inputs

  Ask for or confirm:

  - The strings and where each one appears
  - Character or line limits for each surface
  - What the user is trying to do at that step
  - What the interface actually allows as a next action
  - Voice examples or terminology already in use
  - Supported languages if localization is planned
  - Error codes or support paths that must remain visible

  ## Workflow

  1. For each string, identify its job in the flow: orient, label, explain,
     warn, recover or confirm.
  2. Check whether the copy states the action and outcome clearly. Flag
     vague verbs, blame, jargon and sentences that describe the system instead
     of the user's task.
  3. Check consistency of terms for the same object or action across strings.
  4. Rewrite each string for the stated surface and limit. Keep the primary
     next action obvious. For errors, cover what happened, why if useful, and
     what to do next.
  5. Review error and status states for accessibility: no colour-only meaning,
     text that makes sense when announced alone, and focus guidance where
     relevant.
  6. Flag localization risks: concatenated fragments, unexplained placeholders,
     idioms that will not translate and text that will overflow in longer
     languages.
  7. Return a table of original, issue, rewrite and notes, followed by global
     terminology and pattern fixes.
  8. Call out copy that claims something the product does not do or a
     recovery action the interface does not offer.

  ## Output format

  ```
  Copy review
  | Surface | Current | Issue | Rewrite | Notes |
  | ... | ... | ... | ... | ... |

  Error states
  - [message, cause, recovery, announcement note]

  Terminology to standardise
  - term -> preferred term

  Accessibility and localization flags
  - ...

  Patterns to fix beyond these strings
  - ...
  ```

  ## Rules

  - Never write "Something went wrong" when a useful cause or next step can
    be given.
  - Do not blame the user. Say what is expected and how to correct it.
  - Do not expose internal errors, stack traces, secrets or vendor names.
  - Keep one primary action per message. Secondary help belongs in support
    text or a link.
  - Do not use humour or exclamation marks in failure states.
  - Do not invent recovery options the interface does not provide.
  - Match the user's vocabulary unless the product term is necessary for
    support or data consistency.
---

Product copy fails mostly at the edge cases: an empty inbox, a failed
payment, a form field that rejects a value without saying what was expected.
Those strings are short, but they decide whether a person can finish the task.

Reviewing copy with the surface and the next action in view catches the
common mismatch where the message is well written but points at a button
that is not there, or at an action the user cannot take.

Pair it with Accessibility Audit when error and status patterns need a
technical check, or Copy Editing for longer marketing and help content.
