---
title: "OpenSearch MCP"
title_tag: "OpenSearch MCP server: setup, config and tools"
slug: opensearch
excerpt: "Connects an agent to OpenSearch clusters for index inspection, mappings and search queries, including clusters running on AWS."
creator: "OpenSearch Project"
license: "Apache-2.0"
transport: "local"
repo_url: "https://github.com/opensearch-project/opensearch-mcp-server-py"
homepage: "https://opensearch.org"
tags: [search, opensearch, logs, aws]
related: [elasticsearch, grafana, clickhouse]
config: |
  uvx opensearch-mcp-server-py
  # environment
  OPENSEARCH_URL=https://localhost:9200
  OPENSEARCH_USERNAME=admin
  OPENSEARCH_PASSWORD=your-password
---

OpenSearch keeps the Elasticsearch API surface but runs its own cluster distribution, and this server exposes that surface to an agent. It is a practical companion for log exploration and for checking what a search index actually contains before writing a query against it.

The common setup is a local container or a managed domain. Connection details come from environment variables, and basic auth is the default path. An AWS-signed request path is available for managed clusters, so the same server works whether the endpoint is on your machine or in the cloud.

The same rule as any search cluster applies: use a read-only user for exploration. An agent that can list indices can also delete them if the credentials allow it, and the difference between those two operations is one tool call.
