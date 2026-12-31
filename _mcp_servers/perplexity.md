---
title: "Perplexity MCP"
title_tag: "Perplexity MCP server: setup, config and tools"
slug: perplexity
excerpt: "Perplexity's hosted search server with tools for search, context, ask, research and reason, using OAuth or an API key."
creator: "Perplexity"
transport: "local + remote"
repo_url: "https://github.com/perplexityai/modelcontextprotocol"
homepage: "https://docs.perplexity.ai/guides/mcp-server"
tags: [search, research, ai]
related: [exa, tavily, firecrawl]
config: |
  {
    "mcpServers": {
      "perplexity": {
        "url": "https://api.perplexity.ai/mcp",
        "headers": {
          "Authorization": "Bearer ${PERPLEXITY_API_KEY}"
        }
      }
    }
  }
---

Perplexity hosts an MCP server at `https://api.perplexity.ai/mcp` over Streamable HTTP. It gives an agent five tools: `perplexity_search`, `perplexity_context`, `perplexity_ask`, `perplexity_research` and `perplexity_reason`. Each one returns an answer with sources.

Clients that support OAuth 2.1 with dynamic client registration can sign in with a Perplexity account. Other clients send an API key as a bearer token, as the config above does. An open-source local server is also available from `perplexityai/modelcontextprotocol` with `PERPLEXITY_API_KEY`. Tool calls are billed to the key or the signed-in organization at standard API rates.

Keep the key out of shared files. Most clients can turn off tools you do not need, so enable only the ones the task uses and watch usage against your rate limits.
