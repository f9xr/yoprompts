---
title: "Hugging Face MCP"
title_tag: "Hugging Face MCP server: setup, config and tools"
slug: hugging-face
excerpt: "Searches Hugging Face models, datasets, Spaces and docs, and can inspect or run Jobs and Sandboxes from a connected agent."
creator: "Hugging Face"
license: "MIT"
transport: "remote"
repo_url: "https://github.com/huggingface/hf-mcp-server"
homepage: "https://huggingface.co/settings/mcp"
tags: [models, ai, search, documentation]
related: [cloudinary, postman, context7]
config: |
  {
    "mcpServers": {
      "huggingface": {
        "url": "https://huggingface.co/mcp"
      }
    }
  }
---

Hugging Face runs an official remote MCP server at `https://huggingface.co/mcp` that connects an agent to the Hub: model and dataset search, Spaces, documentation, and account tools for Jobs and Sandboxes. The server is open source and lives in `huggingface/hf-mcp-server`.

Anonymous connections get read-only discovery tools. Signing in with OAuth, or passing a Hugging Face token as a Bearer token in the `Authorization` header, enables write and compute tools according to the token's scopes. Tool settings can be reviewed at `https://huggingface.co/settings/mcp`.

Because the server can create repositories or launch compute when given a write token, start with a read-only token and add scopes only when the workflow needs them. Large dataset results can fill an agent's context quickly, so ask for summaries or filtered queries first.
