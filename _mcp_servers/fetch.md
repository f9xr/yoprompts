---
title: "Fetch MCP"
title_tag: "Fetch MCP server: setup, config and tools"
slug: fetch
excerpt: "The reference MCP server that fetches a URL and converts it to markdown, so an agent can read a page without a full browser."
creator: "Model Context Protocol"
license: "MIT"
transport: "local"
repo_url: "https://github.com/modelcontextprotocol/servers/tree/main/src/fetch"
tags: [fetch, http, markdown, research]
related: [filesystem, playwright, time]
config: |
  uvx mcp-server-fetch
---

Fetch is the smallest useful MCP server: give it a URL, get the page back as markdown. It follows the page's `robots.txt` rules by default and can start from a raw HTML string when the content is already in hand.

It is the right choice when a page is mostly text and the agent only needs to read it. Playwright is the right choice when the page renders with JavaScript, requires a click, or needs a screenshot. Reaching for the browser for a static article wastes time and tokens.

The server has options for a user agent, a maximum length, and a proxy. The defaults are sensible, but a long documentation page often returns a truncated body, so ask the agent to request the next chunk or increase the limit before blaming the model for missing detail.
