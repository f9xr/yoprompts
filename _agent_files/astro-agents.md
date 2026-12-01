---
title: "Astro AGENTS.md"
title_tag: "Astro AGENTS.md: a framework repo's agent guide"
slug: astro-agents
file_type: agents
date: 2026-11-18
excerpt: "Astro's AGENTS.md is a short engineering philosophy for agents: surface assumptions, prefer the smallest change, and verify against a goal."
creator: "Astro"
creator_url: "https://github.com/withastro"
license: "MIT"
repo_url: "https://github.com/withastro/astro"
source_file: "AGENTS.md"
tags: [agent instructions, astro, engineering, simplicity, workflow]
related_files: [agents-md, design-md-spec, gemini-md]
---

Most agent instruction files are inventories: commands, paths, conventions. Astro's is closer to a code review philosophy, and it is short enough that an agent will actually follow it.

The four rules are the whole file. Think before coding: state assumptions and ask when a request is ambiguous. Simplicity first: no speculative abstraction, no configurability nobody requested. Surgical changes: do not improve adjacent code, and remove only the orphans your own change created. Goal-driven execution: turn a task into a verifiable outcome and loop until it passes.

The "every changed line should trace directly to the user's request" test is the one worth stealing. It converts a vague instruction about scope into something a reviewer can check, which is what makes it enforceable.
