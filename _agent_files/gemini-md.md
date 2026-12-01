---
title: "GEMINI.md"
title_tag: "GEMINI.md: the Gemini CLI repository guide"
slug: gemini-md
file_type: agents
date: 2026-11-18
excerpt: "The Gemini CLI project context file: a monorepo map, build and test commands, and the conventions an agent needs before touching the code."
creator: "Google"
creator_url: "https://github.com/google-gemini"
license: "Apache-2.0"
repo_url: "https://github.com/google-gemini/gemini-cli"
source_file: "GEMINI.md"
tags: [agent instructions, gemini cli, monorepo, typescript, testing]
related_files: [agents-md, claude-md, astro-agents]
---

GEMINI.md is the context file the Gemini CLI reads at the start of a session in its own repository. It is a compact project brief: what the product is, which runtime and language it uses, how the monorepo is laid out, and the commands for build, test, lint and debug.

The monorepo map is the part that earns its place. Each package is described by the job it does, so an agent can decide where a change belongs before it opens a file. Without that map, a model tends to put CLI code in the core package or the other way around, and the mistake survives until a reviewer catches it.

The file also sets the quality bar explicitly: the unit, integration, memory and performance test commands, and the note that some suites should run locally only when the change touches them. That is the difference between a test command and a testing policy.
