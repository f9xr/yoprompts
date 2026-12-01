---
title: "BigQuery MCP"
title_tag: "BigQuery MCP server: setup, config and tools"
slug: bigquery
excerpt: "Runs BigQuery SQL and lists datasets through Google's MCP Toolbox, with credentials supplied by the local environment."
creator: "Google"
license: "Apache-2.0"
transport: "local"
repo_url: "https://github.com/googleapis/genai-toolbox"
homepage: "https://cloud.google.com/bigquery"
tags: [bigquery, sql, analytics, google cloud]
related: [snowflake, datadog, duckdb]
config: |
  ./toolbox --tools-file tools.yaml
---

BigQuery is where a lot of warehouse data already lives, and Google's MCP Toolbox is the supported way to expose it to an agent. The toolbox reads a YAML file that declares a BigQuery source and the queries it may run, then starts a local MCP server.

The tools file is the important part. Rather than handing the agent an open SQL surface, you declare named queries with parameter schemas. The agent asks for `revenue_by_month` and supplies a date range; it does not invent a join across tables it has never seen.

Authentication uses Application Default Credentials, so `gcloud auth application-default login` on a workstation is usually enough. Cost control comes from the declared queries: a query that scans a terabyte is a line in a file you reviewed, not a token the model produced at runtime.
