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
tags: [code review, pull requests, quality, teamwork]
usage: |
  Use the requesting-code-review skill on this branch before I open the PR.
  Send the reviewer the diff, the ticket and the commands I ran.
install: |
  npx skills add obra/superpowers@requesting-code-review
---

The skill assembles a review package: the requirement, the diff, the tests that were run, and the parts of the change the author is least sure about. That last item is what most review requests leave out.

It then hands the package to a reviewer subagent with a bounded brief instead of the entire session history. The reviewer sees what it needs and nothing that would bias it toward the author's reasoning.

Use it before merging anything that touches shared code. The output is a list of findings with file and line references, which is easy to triage and easy to act on.
