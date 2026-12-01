---
title: "Git MCP"
title_tag: "Git MCP server: setup, config and tools"
slug: git
excerpt: "Lets an agent inspect history, diffs, branches and commits in a local repository, and stage changes only when the tool allows it."
creator: "Model Context Protocol"
license: "MIT"
transport: "local"
repo_url: "https://github.com/modelcontextprotocol/servers/tree/main/src/git"
tags: [git, repositories, history, diffs]
related: [github, gitlab, snyk]
config: |
  uvx mcp-server-git --repository /path/to/repo
---

The Git server gives an agent direct access to a local repository: status, log, diff, show, branch listing, and commit history. That is enough to answer questions that usually end in a vague guess, such as which change introduced a regression or which files a branch touched.

It is deliberately scoped to one repository per process. Run a second server with a second path when the agent needs to compare two checkouts, and keep the path narrow so the agent cannot wander into unrelated working trees.

The server can stage and commit if the client exposes those tools. The safer pattern is to let the agent read and propose, then run the write step yourself after reviewing the diff. History is cheap to query and expensive to rewrite, so give the agent read access first.
