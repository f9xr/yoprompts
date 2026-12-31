---
title: "Intercom MCP"
title_tag: "Intercom MCP server: setup, config and tools"
slug: intercom
excerpt: "Intercom's hosted server for conversations, contacts and company data, with US and EU endpoints and OAuth or tokens."
creator: "Intercom"
transport: "remote"
homepage: "https://developers.intercom.com/docs/guides/mcp"
tags: [customer support, conversations, crm]
related: [slack, telegram, hubspot, notion]
config: |
  {
    "mcpServers": {
      "intercom": {
        "url": "https://mcp.intercom.com/mcp"
      }
    }
  }
---

Intercom hosts a remote MCP server that gives an agent access to workspace data through the authenticated remote MCP standard. It covers conversations, contacts, and the related support context an agent needs to help a team.

The endpoint depends on your workspace region: `https://mcp.intercom.com/mcp` for US-hosted workspaces and `https://mcp.eu.intercom.com/mcp` for EU-hosted ones. The legacy `/sse` path is deprecated, so use `/mcp`.

OAuth is the recommended sign-in. A bearer token works for clients that cannot complete the OAuth flow. Actions follow the permissions of the authorizing user, so review what the token can reach before you connect it.
