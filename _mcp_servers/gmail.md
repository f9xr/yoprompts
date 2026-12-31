---
title: "Gmail MCP"
title_tag: "Gmail MCP server: setup, config and tools"
slug: gmail
excerpt: "Google's official Gmail server for searching, reading and drafting mail, with OAuth scopes that limit what an agent can change."
creator: "Google"
transport: "remote"
homepage: "https://developers.google.com/workspace/gmail/api/guides/configure-mcp-server"
tags: [email, google workspace, communication]
related: [google-sheets, google-drive, resend]
config: |
  {
    "mcpServers": {
      "gmail": {
        "serverUrl": "https://gmailmcp.googleapis.com/mcp/v1",
        "oauth": {
          "clientId": "YOUR_CLIENT_ID",
          "clientSecret": "YOUR_CLIENT_SECRET"
        }
      }
    }
  }
---

Google's Gmail MCP server lets an agent search and read messages and threads, create drafts, send mail, and change labels. It is one of the generally available Google Workspace MCP servers, each with its own endpoint. Gmail is at `https://gmailmcp.googleapis.com/mcp/v1`.

Setup uses OAuth 2.0. Create an OAuth client in a Google Cloud project, enable the Gmail API and the MCP service, and mark the client for use with an AI agent. The client ID and secret go in the config shown above. The scopes decide what the agent can do, from `gmail.readonly` up to `gmail.modify` and settings access.

Mail is sensitive and a sent message cannot be recalled. Start with read-only or compose scope. Ask the agent to save drafts for review, and add send access only when the workflow needs it.
