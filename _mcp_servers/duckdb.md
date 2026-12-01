---
title: "DuckDB MCP"
title_tag: "DuckDB and MotherDuck MCP server: setup and tools"
slug: duckdb
excerpt: "Queries local DuckDB files or MotherDuck databases, so an agent can run analytical SQL without moving the data into another store."
creator: "MotherDuck"
license: "MIT"
transport: "local"
repo_url: "https://github.com/motherduckdb/mcp-server-motherduck"
homepage: "https://motherduck.com"
tags: [duckdb, sql, analytics, motherduck]
related: [sqlite, clickhouse, bigquery]
config: |
  uvx mcp-server-motherduck --db-path /data/warehouse.duckdb
---

DuckDB is an analytical database that runs in a single file, which makes it a good fit for an agent that needs to query a CSV, a Parquet export, or a local warehouse without standing up a server. This MCP server opens a database path and exposes SQL execution to the client.

The same server also speaks to MotherDuck. Point `--db-path` at `md:` and authenticate with a token to work against hosted databases. The tool surface is the same, so a prompt written against a local file keeps working when the data moves to the cloud.

The useful guardrail is read-only mode. Analytical queries against an agent-written table can be expensive or destructive, so use a read-only connection for exploration and a separate writable connection for the one step that actually loads data.
