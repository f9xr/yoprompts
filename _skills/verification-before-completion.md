---
title: "Verification before completion"
title_tag: "Verification before completion — AI agent skill"
slug: verification-before-completion
category: engineering
date: 2026-11-21
excerpt: "Blocks success claims until the command has actually run, and reports what was tested, what failed and what was skipped."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/verification-before-completion"
tags: [testing, verification, quality, honesty]
usage: |
  Use the verification-before-completion skill before you tell me this task
  is done. Run the checks and quote the output.
install: |
  npx skills add obra/superpowers@verification-before-completion
---

The skill makes "done" a claim that needs evidence. Before writing a completion summary, the agent runs the build, the tests and the lint command, then quotes the real result instead of describing what it expects.

It also asks for the gaps to be named. A passing typecheck does not prove the feature works, and the skill keeps those two statements separate rather than letting one stand in for the other.

Use it on any task where you will act on the outcome, especially before a commit or a pull request. The result is a short report: what passed, what failed, and what could not be run in this environment.
