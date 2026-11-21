---
title: "Claude API reference"
title_tag: "Claude API reference — AI agent skill for Engineering"
slug: claude-api
category: engineering
date: 2026-11-21
excerpt: "A loaded reference for model ids, pricing, streaming, tool use, caching and token counting, so the agent stops answering API questions from memory."
creator: "Anthropic"
license: "Source-available"
repo_url: "https://github.com/anthropics/skills/tree/main/skills/claude-api"
tags: [claude, api, sdk, tokens, caching]
usage: |
  Use the claude-api skill to check the current model ids and pricing before
  you write the migration script.
install: |
  npx skills add anthropics/skills@claude-api
---

The skill is a reference document with trigger rules. It loads whenever a request mentions Claude, the Anthropic SDK or a provider-neutral LLM task such as tool definitions, caching or token counting, and it tells the agent to read the reference instead of recalling parameter names.

That matters because model ids, pricing and beta headers change faster than model weights. An agent answering from memory will confidently emit a retired model name or a deprecated parameter.

The trigger list is specific: it stays out of the way when another provider is named or when the project clearly imports a different SDK, so it does not hijack unrelated work.
