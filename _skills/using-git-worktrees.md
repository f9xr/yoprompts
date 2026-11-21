---
title: "Using git worktrees"
title_tag: "Using git worktrees — AI agent skill for Engineering"
slug: using-git-worktrees
category: engineering
date: 2026-11-21
excerpt: "Gives feature work its own checkout so an agent can build and test without disturbing the files you have open."
creator: "obra"
license: "MIT"
repo_url: "https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees"
tags: [git, worktrees, branches, workflow]
usage: |
  Use the using-git-worktrees skill to start this feature in an isolated
  checkout, then run the test suite there.
install: |
  npx skills add obra/superpowers@using-git-worktrees
---

An agent working in your main checkout competes with your editor, your dev server and your uncommitted changes. The skill creates a separate worktree per task, so builds and test runs happen in their own directory.

It prefers native tooling where the agent has a workspace abstraction, and falls back to `git worktree add` when it does not. Either way the branch, the path and the cleanup command are named before work starts.

Use it for multi-step changes and anything that needs a clean install. It also means a failed experiment can be deleted by removing the directory, without touching the branch you were on.
