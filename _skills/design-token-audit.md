---
title: "Design Token Audit"
title_tag: "Design Token Audit: AI agent skill for Design"
slug: design-token-audit
category: design
date: 2026-11-18
excerpt: "Finds hardcoded colours, spacing and type values, groups them by intent, and proposes token names that match the system already in use."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [design tokens, css, consistency, refactor, design system]
usage: |
  Audit this stylesheet for hardcoded values. Group the duplicates, map them
  to existing tokens where possible, and name the new tokens by intent.
skill_file: |
  # Design Token Audit

  ## What this skill does

  Finds values that should be tokens, groups duplicates, and proposes a
  naming scheme consistent with the existing system.

  ## When to use it

  - When a design system exists but components still carry raw values.
  - Before a theme or brand refresh.
  - When spacing and colour drift between pages.

  ## Process

  1. Collect hardcoded colours, spacing, radii, shadows, and font sizes.
  2. Count duplicates and near-duplicates by value.
  3. Group each cluster by the intent it serves.
  4. Map to an existing token where one fits; propose a new name otherwise.
  5. Flag values that are one-offs and should stay local.
  6. Produce the replacement map and the order to apply it.

  ## Output

  - A duplicate report with counts.
  - Proposed token names by intent, not by value.
  - A replacement map from raw value to token.
  - A list of values that should remain local.

  ## Rules

  - Name tokens by role, not by hex or pixel value.
  - Do not create a token for a single use.
  - Do not merge near-duplicates without checking the visual difference.
  - Do not break dark mode or contrast when replacing a colour.
  - Do not rename an existing token without a migration note.
---

Tokens fail when they are named after their value. `blue-500` survives a rebrand badly; `surface-accent` survives it. The audit exists to move a codebase from the first kind of name to the second.

It also protects the exceptions. Not every raw value deserves a token, and a system that tokenises everything becomes harder to read than the stylesheet it replaced.
