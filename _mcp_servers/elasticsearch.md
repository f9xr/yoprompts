---
title: "Elasticsearch MCP"
title_tag: "Elasticsearch MCP server: setup, config and tools"
slug: elasticsearch
excerpt: "Exposes Elasticsearch indices, mappings and search to an agent, with the cluster connection supplied through environment variables."
creator: "Elastic"
license: "Apache-2.0"
transport: "local"
repo_url: "https://github.com/elastic/mcp-server-elasticsearch"
homepage: "https://www.elastic.co"
tags: [search, elasticsearch, logs, observability]
related: [clickhouse, mongodb, opensearch]
config: |
  npx -y @elastic/mcp-server-elasticsearch
  # environment
  ES_URL=https://localhost:9200
  ES_API_KEY=your-api-key
---

The Elasticsearch server puts a cluster's indices and search API in front of an agent. It handles the two questions that dominate search debugging: what is actually indexed, and why did this query return nothing.

Mapping inspection is the part that saves the most time. An agent that can see field types stops guessing at `keyword` versus `text`, and a query that looked correct in the prompt can be checked against the mapping before it is run. Search inspection then shows whether the problem is the query or the data.

Credentials come from `ES_URL` and `ES_API_KEY`, so an API key scoped to read-only indices is the right default. Do not give an exploratory agent a key that can delete indices; the tool list is small, but the blast radius of a bad query is not.
