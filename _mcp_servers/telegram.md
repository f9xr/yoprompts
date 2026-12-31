---
title: "Telegram MCP"
title_tag: "Telegram MCP server: setup, config and tools"
slug: telegram
excerpt: "Community Telegram server built on Telethon for reading chats, sending messages and media, and managing groups and contacts."
creator: "chigwell"
license: "Apache-2.0"
transport: "local"
repo_url: "https://github.com/chigwell/telegram-mcp"
tags: [messaging, chat, automation]
related: [slack, intercom, twilio]
config: |
  {
    "mcpServers": {
      "telegram": {
        "command": "uv",
        "args": ["--directory", "/absolute/path/to/telegram-mcp", "run", "telegram-mcp"]
      }
    }
  }
---

Telegram MCP connects an MCP client to a Telegram account through Telethon. An agent can search chats, read and send messages, handle media, and manage groups, contacts, folders and account settings.

Install it from the repository with `uv`, copy `.env.example` to `.env`, and set `TELEGRAM_API_ID` and `TELEGRAM_API_HASH` from Telegram's developer portal. Then run `uv run telegram-mcp-generate-session` to log in and save `TELEGRAM_SESSION_STRING`. The default transport is stdio. A Streamable HTTP mode can serve the same account on loopback for several clients.

The session string gives full access to the Telegram account, so keep it private and out of version control. Tools can send messages and delete chat history, so check each action before it reaches a real person.
