---
title: "Box MCP"
title_tag: "Box MCP server: setup, config and tools"
slug: box
excerpt: "Box's hosted server for searching, reading and organising files in Box over OAuth, with Box AI and metadata tools."
creator: "Box"
transport: "remote"
homepage: "https://developer.box.com/guides/box-mcp/"
tags: [files, storage, documents]
related: [google-drive, notion, filesystem]
config: |
  {
    "mcpServers": {
      "box": {
        "type": "url",
        "url": "https://mcp.box.com",
        "name": "box-remote-mcp",
        "authorization_token": "YOUR_ACCESS_TOKEN"
      }
    }
  }
---

Box hosts an MCP server at `https://mcp.box.com`. An agent can search files, read file content and previews, list folders, ask Box AI about files, and with the write tools on, upload, copy, move and share files and change metadata.

An admin enables MCP in the Box Admin Console and creates Integration Credentials: an OAuth client ID, secret, redirect URI and scopes. The client needs the endpoint, the credentials, the MCP name `box-remote-mcp` and an authorization token. Box says the old self-hosted community server is deprecated, so start new work with the hosted endpoint.

The server follows Box permissions and does not bypass them. Many write tools are off by default, and the read-only file and folder tools are on. Keep it that way until a task needs more, and test in one folder first.
