---
title: "Time MCP"
title_tag: "Time MCP server: timezone-aware dates for agents"
slug: time
excerpt: "Gives an agent the current time in a chosen timezone and converts between zones, so schedules and deadlines stop drifting."
creator: "Model Context Protocol"
license: "MIT"
transport: "local"
repo_url: "https://github.com/modelcontextprotocol/servers/tree/main/src/time"
tags: [time, timezone, scheduling, dates]
related: [sequential-thinking, memory, fetch]
config: |
  uvx mcp-server-time --local-timezone=Europe/London
---

Time looks trivial until an agent schedules a meeting for the wrong day. A model has no clock, and its sense of "now" is whatever the conversation implies. This server supplies the actual current time and converts between IANA time zones.

It covers the two jobs that matter in practice: what time is it in a given zone, and what does this timestamp become in another zone. The second job is where daylight saving makes hand arithmetic fail.

Set the local timezone when you start the server. Without it, the server guesses from the host, which is correct on a workstation and often wrong in a container. Pair it with a calendar or messaging server rather than using it alone.
