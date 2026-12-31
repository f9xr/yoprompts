---
title: "Writing Guidelines"
title_tag: "Writing Guidelines — AI agent skill for Writing"
slug: writing-guidelines
category: writing
date: 2026-10-23
excerpt: "Reviews docs and prose against Vercel's writing handbook, covering voice, structure, lists, code samples, typography, and AI workflow."
creator: "Vercel"
license: "MIT"
repo_url: "https://github.com/vercel-labs/agent-skills/tree/main/skills/writing-guidelines"
tags: [writing, documentation, style guide, editing, prose]
usage: |
  Use writing-guidelines to review [file or page].
install: |
  npx skills add vercel-labs/agent-skills@writing-guidelines
related_skills: [human-article-writer, copy-editing, humanizer]
skill_file: |
  ---
  name: writing-guidelines
  description: Review docs/prose for Writing Guidelines compliance. Use when asked to "review my docs", "check writing style", "audit prose", "review docs voice and tone", or "check this page against the writing handbook".
  metadata:
    author: vercel
    version: "1.0.0"
    argument-hint: <file-or-pattern>
  ---

  # Writing Guidelines

  Review files for compliance with Writing Guidelines.

  ## How It Works

  1. Fetch the latest guidelines from the source URL below
  2. Read the specified files (or prompt user for files/pattern)
  3. Check against all rules in the fetched guidelines
  4. Output findings in the terse `file:line` format

  ## Guidelines Source

  Fetch fresh guidelines before each review:

  ```
  https://raw.githubusercontent.com/vercel-labs/writing-guidelines/main/command.md
  ```

  Use WebFetch to retrieve the latest rules. The fetched content contains all the rules and output format instructions.

  ## Usage

  When a user provides a file or pattern argument:
  1. Fetch guidelines from the source URL above
  2. Read the specified files
  3. Apply all rules from the fetched guidelines
  4. Output findings using the format specified in the guidelines

  If no files specified, ask the user which files to review.
---

Writing Guidelines checks documentation and prose against the rules in Vercel's writing handbook. It starts with content type and purpose, then reviews voice, headings, lists, code samples, and sentence-level clarity.

The typography pass catches banned punctuation and formatting, including em dashes, curly quotes, ellipses, units, and number style. The workflow section covers planning, review, and disclosure of AI assistance.

Findings are tied to specific passages with a suggested rewrite, so the review produces an edit rather than a general score.
