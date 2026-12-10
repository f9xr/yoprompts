---
title: "Claude SEO"
title_tag: "Claude SEO — AI agent skill for SEO"
slug: claude-seo
category: seo
date: 2026-10-22
featured: true
excerpt: "Open-source SEO plugin for Claude Code that runs 25 sub-skills and 18 specialist agents across technical SEO, content, schema, local search, and AI visibility."
creator: "AgriciDaniel"
license: "MIT"
version: "2.2.0"
repo_url: "https://github.com/AgriciDaniel/claude-seo"
homepage: "https://claude-seo.md"
source_file: "README.md"
file_label: "Bundle README"
tags: [seo, technical seo, schema, content, geo]
usage: |
  /seo audit https://example.com
  /seo page https://example.com/blog/post
  /seo schema https://example.com
install: |
  /plugin marketplace add AgriciDaniel/claude-seo
  /plugin install claude-seo@agricidaniel-claude-seo
  /seo setup
related_skills: [seo-codebase-audit, programmatic-seo, web-performance-audit]
---

Claude SEO is an open-source plugin that turns Claude Code into an SEO analyst with a repeatable workflow. It covers technical SEO, content quality (E-E-A-T), Schema.org markup, sitemaps, Core Web Vitals, local SEO, backlinks, AI search optimization (GEO), ecommerce, hreflang, search experience optimization, topic clustering, and drift monitoring.

Full site audits fan out across specialist agents in parallel, and every recommendation comes with the observation it rests on, its dependencies, and a check for how you would know the fix failed.

Four of the sub-skills carry most of the work and are worth knowing by name. An audit crawls a site and returns a scored report, with blockers separated from quick wins and each finding tied to the page or template that needs work. Local SEO covers the Google Business Profile, NAP consistency, citations, reviews and location pages. Schema detects, validates and generates JSON-LD, and flags markup that no longer earns a rich result. GEO, or generative engine optimization, improves how a page is cited by AI Overviews, ChatGPT, Perplexity and Gemini through entity clarity and passage structure.

The audit works without paid data. Optional DataForSEO and Google API integrations add live search and performance numbers, and the report says which ones were unavailable.

The repository includes deterministic scripts, optional MCP extensions, SPA-aware rendering, and hardened fetchers that reject SSRF and DNS-rebinding attempts.
