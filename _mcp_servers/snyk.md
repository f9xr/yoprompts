---
title: "Snyk MCP"
title_tag: "Snyk MCP server: setup, config and tools"
slug: snyk
excerpt: "Brings Snyk vulnerability scanning into an agent session, so dependencies and first-party code are checked before a change ships."
creator: "Snyk"
license: "Proprietary"
transport: "local"
repo_url: "https://github.com/snyk/cli"
homepage: "https://snyk.io"
tags: [security, vulnerabilities, dependencies, scanning]
related: [git, github, sentry]
config: |
  snyk mcp -t stdio --profile=lite
---

The Snyk MCP server ships inside the Snyk CLI, which means the scanning engine runs locally and reads the files in your working tree. It exposes tools for dependency scans, code scans, container images, infrastructure as code, and secrets, depending on the profile you enable.

The `lite` profile is the right starting point: authentication, dependency scan, and code scan. The `full` profile adds container, IaC, SBOM, and secret scanning, which is useful but gives an agent a much larger tool surface to choose from.

Authenticate first, either through the CLI login or with `SNYK_TOKEN`. Scanning is read-only by default and does not change the repository, so the main risk is noise rather than damage. Run the same scan from the terminal once before trusting the MCP result.
