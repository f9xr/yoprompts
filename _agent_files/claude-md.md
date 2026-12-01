---
title: "CLAUDE.md"
title_tag: "CLAUDE.md: the Claude Code repository guide"
slug: claude-md
file_type: agents
date: 2026-11-18
excerpt: "Anthropic's own CLAUDE.md: the security rules, workflow permissions and review checks that apply when an agent edits the Claude Code repository."
creator: "Anthropic"
creator_url: "https://github.com/anthropics"
license: "Source-available"
repo_url: "https://github.com/anthropics/claude-code"
source_file: "CLAUDE.md"
tags: [agent instructions, claude code, security, github actions, repository]
related_files: [agents-md, gemini-md, cursor-rules]
---

This is the file Claude Code reads when it works on its own repository, which makes it an unusually direct example of the genre. It is not a general style guide. It is a list of things that have gone wrong and the rules that prevent them from going wrong again.

The first section is the most useful. Workflows that call Claude run on a runner with an egress firewall, a network allow list, and an explicit permission mode. The file says which parts must not move, how to add a host, and which workflow fails when the rules are broken. A reader who wants to write an AGENTS.md for a security-sensitive repository can copy the shape: name the control, name the file that enforces it, and name the check that catches a regression.

It also shows a useful limit. The file warns that the automated hardening check cannot see a job that calls Claude another way, so a human still has to look. That honesty is worth copying. An agent instruction file is strongest when it says where it stops being authoritative.
