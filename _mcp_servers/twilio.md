---
title: "Twilio MCP"
title_tag: "Twilio MCP server: setup, config and tools"
slug: twilio
excerpt: "Sends SMS, reads message logs and manages Twilio resources from an agent, so notifications and support replies can be automated."
creator: "Twilio"
license: "MIT"
transport: "local"
repo_url: "https://github.com/twilio-labs/mcp"
homepage: "https://www.twilio.com"
tags: [sms, messaging, notifications, communications]
related: [slack, stripe, apify]
config: |
  npx -y @twilio-alpha/mcp ACCOUNT_SID/API_KEY:API_SECRET
---

Twilio's server exposes the public API to an agent, which in practice means sending messages and reading what happened to them. It covers SMS, WhatsApp, and voice resources through the same credential pair.

The most useful workflow is operational: an alert fires, the agent looks up the account and message history, and it either explains the failure or sends a follow-up. That is a better use than having an agent compose marketing copy, which does not need API access to a messaging provider.

Use an API key rather than the account auth token, and scope it to the smallest product surface that works. Messaging is one of the few tools here with a direct, cash cost per call, so a confirmation step before sending is worth the extra round trip.
