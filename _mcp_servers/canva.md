---
title: "Canva MCP"
title_tag: "Canva MCP server: setup, config and tools"
slug: canva
excerpt: "Canva's remote server for creating, editing, searching and exporting designs, with tools for assets, folders and comments."
creator: "Canva"
transport: "remote"
homepage: "https://www.canva.dev/docs/mcp/"
tags: [design, images, content]
related: [figma, cloudinary, google-drive]
config: |
  {
    "mcpServers": {
      "canva": {
        "url": "https://api.canva.com/connect/v1/mcp"
      }
    }
  }
---

Canva runs a remote MCP server at `https://api.canva.com/connect/v1/mcp`. An agent can generate designs, search and read the design library, edit designs, upload assets, manage folders, export files in formats such as PDF and PNG, and add comments.

Access is set up in the Canva Developer Portal. Create an app, turn on Canva MCP under Outside Canva, and add your redirect URLs. The app gives you a client ID and client secret, and each user signs in with OAuth. Some features, such as resizing and brand kits, need a paid Canva plan.

Tools such as `generate-design` and `export-design` use plan credits, and edits change real designs. Point the server at a test folder first, and review any change to a shared brand design.
