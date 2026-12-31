---
title: "Todoist MCP"
title_tag: "Todoist MCP server: setup, config and tools"
slug: todoist
excerpt: "Todoist's hosted server for reading, adding and organising tasks, projects, sections and labels over OAuth."
creator: "Doist"
transport: "remote"
homepage: "https://developer.todoist.com/guides"
tags: [tasks, to-do list, productivity]
related: [linear, asana, google-calendar, memory]
config: |
  {
    "mcpServers": {
      "todoist": {
        "url": "https://ai.todoist.net/mcp"
      }
    }
  }
---

Todoist hosts an MCP server at `https://ai.todoist.net/mcp` over Streamable HTTP. An agent can read and add tasks, change due dates, move tasks between projects and sections, and work with templates.

Authentication uses OAuth. Claude connects with a custom connector, and other clients use the URL directly or through `mcp-remote`. Separate endpoints exist for Todoist Comms and Automations if you need them.

Use it to turn a meeting note into tasks in the right project, or to ask what is due this week. Check the project before a bulk change, because one wrong filter can move many tasks at once.
