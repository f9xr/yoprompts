---
title: "Google Sheets MCP"
title_tag: "Google Sheets MCP server: setup, config and tools"
slug: google-sheets
excerpt: "Google's official Sheets server for reading cell values, updating rows and formulas, and adding dimensions over OAuth."
creator: "Google"
transport: "remote"
homepage: "https://developers.google.com/workspace/sheets/api/guides/configure-mcp-server"
tags: [spreadsheets, data, google workspace]
related: [google-drive, airtable, bigquery]
config: |
  {
    "mcpServers": {
      "sheets": {
        "serverUrl": "https://sheetsmcp.googleapis.com/mcp/v1",
        "oauth": {
          "clientId": "YOUR_CLIENT_ID",
          "clientSecret": "YOUR_CLIENT_SECRET"
        }
      }
    }
  }
---

Google's Sheets MCP server lets an agent read spreadsheets and cell values, update values and formulas, and insert dimensions. It is one of the generally available Google Workspace MCP servers, each with its own endpoint. Sheets is at `https://sheetsmcp.googleapis.com/mcp/v1`.

Setup needs an OAuth client ID and secret from a Google Cloud project, with the Sheets API enabled. Google also requires the OAuth client to be marked for use with an AI agent. The server asks the user to approve write actions through a form in clients that support elicitation.

The separate `/mcp/v1self` endpoint serves clients that cannot handle that form. Keep the scope small: read-only access covers most questions, and write access is best limited to the sheets the agent should change.
