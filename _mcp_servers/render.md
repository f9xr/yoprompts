---
title: "Render MCP"
title_tag: "Render MCP server: setup, config and tools"
slug: render
excerpt: "Manages Render services, deploys, logs, metrics, Postgres and Key Value stores through Render's hosted MCP server."
creator: "Render"
license: "Apache-2.0"
transport: "remote"
repo_url: "https://github.com/render-oss/render-mcp-server"
homepage: "https://render.com/docs/mcp-server"
tags: [hosting, deployment, infrastructure, observability]
related: [vercel, netlify, github]
config: |
  {
    "mcpServers": {
      "render": {
        "url": "https://mcp.render.com/mcp"
      }
    }
  }
---

Render hosts an official MCP server at `https://mcp.render.com/mcp` for inspecting and operating Render resources. It can list and create services, trigger deploys, read logs and metrics, manage environment variables, and run read-only queries against Render Postgres databases or inspect Key Value instances.

Authentication can use browser-based OAuth or a Render API key sent as a Bearer token. Tools are scoped to the workspace the credential can access. The server is also available as a local Docker image from `render-oss/render-mcp-server`, though Render recommends the hosted endpoint.

An agent connected to production infrastructure can restart or redeploy services. Check the workspace before issuing changes, keep destructive actions behind human review, and prefer a scoped API key over a broad account token for unattended use.
