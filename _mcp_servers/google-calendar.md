---
title: "Google Calendar MCP"
title_tag: "Google Calendar MCP server: setup, config and tools"
slug: google-calendar
excerpt: "Google's official Calendar server for listing calendars, checking free time and creating or updating events over OAuth."
creator: "Google"
transport: "remote"
homepage: "https://developers.google.com/workspace/calendar/api/guides/configure-mcp-server"
tags: [calendar, scheduling, google workspace]
related: [gmail, todoist, asana]
config: |
  {
    "mcpServers": {
      "calendar": {
        "serverUrl": "https://calendarmcp.googleapis.com/mcp/v1",
        "oauth": {
          "clientId": "YOUR_CLIENT_ID",
          "clientSecret": "YOUR_CLIENT_SECRET"
        }
      }
    }
  }
---

Google's Calendar MCP server lets an agent list calendars, look up events, check free and busy time, and create or update events. It is one of the generally available Google Workspace MCP servers. Calendar is at `https://calendarmcp.googleapis.com/mcp/v1`.

Setup uses OAuth 2.0 with a client ID and secret from a Google Cloud project, the same way as the other Workspace servers. Mark the OAuth client for use with an AI agent. Scopes range from `calendar.calendarlist.readonly` and `calendar.events.readonly` to `calendar.events` for write access.

An agent that can write events can move meetings and invite people. Grant read-only scope for scheduling questions. For write access, let the agent propose events and confirm each change before it goes to the calendar.
