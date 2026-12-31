---
title: "PayPal MCP"
title_tag: "PayPal MCP server: setup, config and tools"
slug: paypal
excerpt: "PayPal's remote server for payments, invoices, orders and transaction lookups, with a sandbox endpoint for testing."
creator: "PayPal"
transport: "remote"
homepage: "https://mcp.paypal.com/"
tags: [payments, invoices, finance]
related: [stripe, shopify, hubspot]
config: |
  {
    "mcpServers": {
      "paypal": {
        "url": "https://mcp.paypal.com/mcp"
      }
    }
  }
---

PayPal runs a remote MCP server that lets an agent work with payments, invoices, orders, and transaction details in a PayPal account. The production endpoint is `https://mcp.paypal.com/mcp`.

Development should point at the sandbox endpoint, `https://mcp.sandbox.paypal.com`. Sandbox and live data are separate, so confirm which environment your client is connected to before you ask an agent to create or change anything.

Authentication is through the PayPal account. Use it to draft an invoice, look up a payment status, or summarise recent transactions, and keep any live money movement behind a human approval step.
