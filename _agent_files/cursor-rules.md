---
title: "Cursor Rules"
title_tag: "Cursor rules: a curated AGENTS-style rulebook"
slug: cursor-rules
file_type: agents
date: 2026-11-18
excerpt: "A large, community-maintained collection of Cursor project rules: framework-specific .mdc files that tell the editor how to write code for a stack."
creator: "PatrickJS"
creator_url: "https://github.com/PatrickJS"
license: "CC0-1.0"
repo_url: "https://github.com/PatrickJS/awesome-cursorrules"
source_file: "README.md"
tags: [cursor rules, agent instructions, mdc, framework, collection]
related_files: [agents-md, claude-md, ant-design-agents]
---

Cursor project rules are markdown files that live in `.cursor/rules/` and tell the editor how to behave for a project, a file type, or a framework. This repository collects them, which makes it a useful reference even if you do not use Cursor.

The value is in the specificity. A good rule file does not say "write clean React"; it says which state pattern to use, which folder owns which component, and which imports are banned. That level of instruction is what changes generated output, and it is the same principle behind AGENTS.md and DESIGN.md.

The collection also shows the failure mode. A rule file that tries to cover an entire stack becomes a second, worse copy of the documentation. The strongest entries stay narrow: one framework, one set of conventions, a handful of real examples.
