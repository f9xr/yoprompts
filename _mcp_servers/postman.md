---
title: "Postman MCP"
title_tag: "Postman MCP server: setup, config and tools"
slug: postman
excerpt: "Connects an agent to Postman workspaces, collections, OpenAPI specs and environments to run API workflows and generate code."
creator: "Postman"
license: "Apache-2.0"
transport: "local + remote"
repo_url: "https://github.com/postmanlabs/postman-mcp-server"
homepage: "https://postman.com/product/mcp-server/"
tags: [api, testing, openapi, documentation]
related: [resend, render, cloudflare]
config: |
  {
    "mcpServers": {
      "postman": {
        "url": "https://mcp.postman.com/minimal"
      }
    }
  }
---

Postman's MCP server connects an agent to Postman workspaces, collections, environments and API specifications. It can search and update collections, run API requests and collections, manage environments, and generate client code from API definitions.

The hosted server exposes three tool sets: `/minimal` for essential operations, `/code` for searching API definitions and generating client code, and `/mcp` for the full tool set. The hosted US endpoint supports OAuth or a Postman API key; the EU endpoints and the local `npx @postman/postman-mcp-server` package use an API key.

Collection runs and environment edits change shared team resources, so use a dedicated Postman workspace and a scoped API key. Start with `/minimal` and move to `/code` or `/mcp` only when the task needs those tools, since a larger tool list spends more context.
