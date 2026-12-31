---
title: "Resend MCP"
title_tag: "Resend MCP server: setup, config and tools"
slug: resend
excerpt: "Sends and receives email, manages contacts, broadcasts and domains through Resend's hosted or local MCP server."
creator: "Resend"
license: "MIT"
transport: "remote"
repo_url: "https://github.com/resend/resend-mcp"
homepage: "https://resend.com/"
tags: [email, api, automation]
related: [postman, gmail, cloudinary, stripe]
config: |
  {
    "mcpServers": {
      "resend": {
        "url": "https://mcp.resend.com/mcp"
      }
    }
  }
---

Resend hosts an MCP server at `https://mcp.resend.com/mcp` for sending and receiving email, managing contacts and broadcasts, and working with domains and templates. Remote clients authenticate with OAuth through the browser, so no API key needs to be stored in the config file.

For headless or unattended setups, the same endpoint accepts a Resend API key as a Bearer token in an `Authorization` header. The open-source server can also run locally with `npx resend-mcp` and a `RESEND_API_KEY` environment variable.

Email actions have real-world consequences: a test send can reach a customer and a broadcast cannot be unsent. Give the agent a narrow sender domain and review any campaign before it goes to a full audience.
