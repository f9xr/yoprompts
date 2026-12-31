---
title: "Zapier MCP"
title_tag: "Zapier MCP server: setup, config and tools"
slug: zapier
excerpt: "Connects an agent to thousands of apps through Zapier, using one remote endpoint and OAuth or a connection token."
creator: "Zapier"
transport: "remote"
homepage: "https://docs.zapier.com/mcp/overview/how-connections-work"
tags: [automation, integrations, workflows]
related: [hubspot, airtable, slack]
config: |
  {
    "mcpServers": {
      "zapier": {
        "url": "https://mcp.zapier.com/api/v1/connect"
      }
    }
  }
---

Zapier's MCP server gives an agent access to actions across thousands of apps from one endpoint: `https://mcp.zapier.com/api/v1/connect`. Instead of installing a server per app, you pick the actions in Zapier and the agent calls them.

Zapier holds the app credentials. Clients on its supported list can sign in with OAuth. Other clients use a connection token, sent as an `Authorization: Bearer` header. Prefer the header over the token in a URL, because URLs end up in logs.

Keep the action list narrow. Each action you enable is something the agent can run against your real accounts.
