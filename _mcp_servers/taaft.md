---
title: "TAAFT MCP"
title_tag: "TAAFT MCP server: setup, config and tools"
slug: taaft
excerpt: "There's An AI For That's free remote server: search its AI tools directory, news, models, papers and fundraises with no account or API key."
creator: "There's An AI For That"
transport: "remote"
repo_url: "https://github.com/taaft/mcp"
homepage: "https://theresanaiforthat.com/mcp/"
tags: [ai tools, directory, search, discovery, news, models, taaft]
related: [exa, inspo, awwwards]
config: |
  {
    "mcpServers": {
      "taaft": {
        "type": "http",
        "url": "https://theresanaiforthat.com/mcp/"
      }
    }
  }
---

TAAFT runs a public MCP server at `https://theresanaiforthat.com/mcp/` over Streamable HTTP. There is no account, no API key and no Node.js step: paste that URL into a client that speaks remote MCP and the directory is searchable from the chat.

The surface follows one pattern, a `search_` call and a `get_` call per catalogue: AI tools, deals, MCP servers, tasks, models, companies, robots, devices, organizations, investors, countries, events, fundraising rounds, research papers and repositories. `search_tools` takes a query with optional type, sort and limit, and returns entries where `url` points at the TAAFT page and `website_url` at the external site through TAAFT's redirect. Detail calls take the identifier a search returned: a `slug` almost everywhere, `id` for fundraising rounds and the news pairs.

`search_news` and `search_breakthroughs` filter by keyword, date range, topic, source and minimum importance, and sort by latest, importance or popularity. `list_features` runs the other direction, listing every feature with its tool and model counts, and `list_feature_tools` and `list_feature_models` expand one into a full listing. The README documents 28 tools at server version 1.3.0; the live `tools/list` now reports 37, so read the current schemas instead of hard-coding them.

The endpoint is free but not unlimited: 30 requests per minute and 1,000 per UTC day per IP, answered with HTTP 429 and `Retry-After` when either is spent. Clients behind one outbound IP share that budget. Every tool is read-only, and returned URLs carry referral parameters, so pass them through unchanged.

Clients with a one-line installer need no config file: `claude mcp add --transport http taaft https://theresanaiforthat.com/mcp/`, `codex mcp add taaft --url https://theresanaiforthat.com/mcp/`, or `code --add-mcp` with `{"name":"taaft","type":"http","url":"https://theresanaiforthat.com/mcp/"}`. Claude.ai and ChatGPT take the endpoint as a custom connector or plugin with authentication set to None.
