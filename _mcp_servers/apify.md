---
title: "Apify MCP"
title_tag: "Apify MCP server: setup, config and tools"
slug: apify
excerpt: "Runs Apify actors from an agent, turning scrapers and browser automation into callable tools with structured output."
creator: "Apify"
license: "MIT"
transport: "local"
repo_url: "https://github.com/apify/actors-mcp-server"
homepage: "https://apify.com"
tags: [scraping, automation, actors, data]
related: [firecrawl, exa, twilio]
config: |
  npx -y @apify/actors-mcp-server
  # environment
  APIFY_TOKEN=your-apify-token
---

Apify hosts a marketplace of actors: scrapers, crawlers, and small browser workflows, each with a defined input and output schema. This server lets an agent discover the relevant actors and run them with structured arguments.

The practical effect is that a one-off scraping task becomes a tool call instead of a code project. The agent can search the actor store, inspect the input schema, run the actor, and read the dataset it produced. Output stays structured, which makes a second reasoning step possible.

Keep the token scoped to the account and project you intend to spend against. Actor runs cost money, and an agent exploring a marketplace can start more runs than a person would. Set a budget and prefer actors you have already tested over a fresh search every time.
