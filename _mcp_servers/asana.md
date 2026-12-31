---
title: "Asana MCP"
title_tag: "Asana MCP server: setup, config and tools"
slug: asana
excerpt: "Asana's hosted V2 server for tasks, projects, portfolios and goals, connected over Streamable HTTP with OAuth."
creator: "Asana"
transport: "remote"
homepage: "https://developers.asana.com/docs/using-asanas-mcp-server"
tags: [project management, tasks, planning]
related: [atlassian, linear, todoist, google-calendar]
config: |
  claude mcp add --transport http \
    --client-id YOUR_CLIENT_ID \
    --client-secret YOUR_CLIENT_SECRET \
    --callback-port 8080 \
    asana https://mcp.asana.com/v2/mcp
---

Asana runs a hosted MCP server at `https://mcp.asana.com/v2/mcp`. An agent can search and read tasks, projects, portfolios and goals, and create or update most of them in the authorizing workspace.

The V2 server requires OAuth with a registered MCP app. Create the app in the Asana developer console, pick MCP app as the type, add your callback URL, and pass the client ID and secret to your client. One session covers one workspace.

The older `/sse` endpoint has been shut down. Use the `/v2/mcp` address. Access follows the permissions of the user who signs in, and tasks can be changed or deleted, so start in a test project.
