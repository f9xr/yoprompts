---
title: "Humanizer"
title_tag: "Humanizer — AI agent skill for Writing"
slug: humanizer
category: writing
date: 2026-10-22
featured: true
excerpt: "Strips the tells out of AI-generated prose, from tricolons and hedges to the it-is-not-X-it-is-Y cadence, while keeping every supported fact."
creator: "blader"
license: "MIT"
repo_url: "https://github.com/blader/humanizer"
tags: [writing, editing, prose, ai-isms]
usage: |
  /humanizer [paste your text here]

  Or, for a report only: audit this draft for AI tells and change nothing.
install: |
  /plugin marketplace add blader/humanizer
  /plugin install humanizer@humanizer
related_skills: [human-article-writer, ai-slop-scan, copy-editing]
---

Humanizer names the specific patterns that make text read as machine-written and rewrites them rather than replacing flagged phrases one at a time. The list covers staging tricks, forced triads, inflated significance, borrowed authority, decorative formatting, and chatbot leftovers.

It works in three modes: pasted text, a named file, or an embedded pass inside another task. A writing sample overrides the defaults, so the rewrite matches the writer's sentence length, punctuation, and vocabulary instead of flattening everything into the same neutral voice.

Three options change how hard it works. A detect-only mode returns the patterns it found and edits nothing, which is the version to run before a rewrite on a draft you did not write. A voice profile sets the register to casual, professional, technical, warm, or blunt, so the output has a target instead of a neutral middle. An iterate-to-convergence pass repeats the rewrite until no pattern remains, and stops when the text stops changing.

The skill keeps claims intact. It may shorten, merge, or restructure, but it does not add a fact, name, number, or citation that was not in the source.

It needs no external tools or APIs, so it runs in any assistant that loads a `SKILL.md`. For a scored report with line numbers, run AI Slop Scan first, then this skill on the passages it flags.
