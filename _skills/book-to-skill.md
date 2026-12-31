---
title: "Book to Skill"
title_tag: "Book to Skill — AI agent skill for Skill Building"
slug: book-to-skill
category: meta
date: 2026-12-31
excerpt: "Turns a technical book, PDF or document folder into a structured agent skill with chapter files, a glossary, patterns and a cheatsheet."
creator: "virgiliojr94"
license: "MIT"
repo_url: "https://github.com/virgiliojr94/book-to-skill"
tags: [books, learning, knowledge, research, documentation]
usage: |
  npx skills add virgiliojr94/book-to-skill
  /book-to-skill ./my-book.pdf
  /book-to-skill search "Pro Git"
related_skills: [skill-creator, find-skills, knowledge-base-builder]
---

Book to Skill compiles a technical book, a folder of documents, or a list of files into one agent skill. It does not write a summary. It builds a structure the agent loads on demand: a core `SKILL.md` with mental models and a chapter index, one file per chapter, a glossary, a patterns file and a cheatsheet of decision rules.

It reads PDF, EPUB, DOCX, Markdown, HTML, RTF and MOBI. Run it on a single file, a folder or a glob. The output goes into the cross-agent skills folder, so GitHub Copilot CLI, Claude Code, Codex, OpenCode and other hosts that follow the Agent Skills standard can use the same copy.

A second mode searches for a book through an MCP provider with `/book-to-skill search "title"` and builds the skill from what it finds, without saving the whole book. A standalone pip install of the repository gives the text extractor as a command line tool.

The project is MIT licensed and carries a large test suite that runs in CI. The author notes that answer accuracy of a generated skill is not measured yet, so check a chapter file against the book before you rely on it.
