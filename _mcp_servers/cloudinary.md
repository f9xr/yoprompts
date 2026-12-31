---
title: "Cloudinary MCP"
title_tag: "Cloudinary MCP server: setup, config and tools"
slug: cloudinary
excerpt: "Uploads, transforms, analyzes and organizes images and videos in Cloudinary through its official asset-management MCP server."
creator: "Cloudinary"
license: "MIT"
transport: "local + remote"
repo_url: "https://github.com/cloudinary/mcp-servers"
homepage: "https://cloudinary.com/documentation/cloudinary_llm_mcp"
tags: [image generation, video, api]
related: [hugging-face, postman, canva, figma]
config: |
  {
    "mcpServers": {
      "cloudinary-asset-mgmt": {
        "url": "https://asset-management.mcp.cloudinary.com/mcp"
      }
    }
  }
---

Cloudinary publishes a family of official MCP servers for its media platform. The Asset Management server is the main one: it uploads and manages images, videos and raw files, searches assets, organizes folders and tags, generates transformation URLs, and can create derived images or videos when the relevant add-ons are enabled.

The hosted endpoint shown above uses OAuth by default and can also authenticate with API-key headers. Local servers are available through npm packages such as `@cloudinary/asset-management-mcp`, along with separate packages for environment config, structured metadata, analysis and video. Credentials come from the Cloudinary console as `CLOUDINARY_URL` or individual cloud name, API key and API secret variables.

Asset tools can delete or overwrite media, and generation consumes plan credits. Point the server at a staging product environment first and review any destructive or bulk action before it touches production assets.
