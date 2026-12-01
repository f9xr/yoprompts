---
title: "LLM Cost Budget"
title_tag: "LLM Cost Budget: AI agent skill for Data"
slug: llm-cost-budget
category: data
date: 2026-11-18
excerpt: "Estimates token cost per feature, models the effect of caching and routing, and writes a budget with the levers that actually move the number."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [llm, cost, tokens, budget, inference]
usage: |
  Estimate the monthly cost of this support assistant at 20,000 conversations.
  Show input, output, retries and caching separately, and list the cheapest
  two levers.
skill_file: |
  # LLM Cost Budget

  ## What this skill does

  Builds a transparent cost model for an LLM feature and ranks the levers
  that reduce it.

  ## When to use it

  - Before pricing a feature that calls a model per user action.
  - When usage grows and the bill is no longer a rounding error.
  - When choosing between models for the same job.

  ## Process

  1. Define one unit of work: a conversation, a document, a request.
  2. Estimate input and output tokens per unit, with the context size.
  3. Add retries, tool calls, and evaluation overhead.
  4. Multiply by realistic volume, not peak volume.
  5. Model caching, prompt trimming, routing, and batching separately.
  6. Show the result as a range with the assumptions attached.

  ## Output

  - A cost table per unit and per month.
  - The assumptions behind each number.
  - A ranked list of levers by savings and effort.
  - The metric that should trigger a re-check.

  ## Rules

  - Do not invent token counts or model prices.
  - Do not use peak traffic as the monthly average.
  - Do not ignore retries and failed calls.
  - Do not compare models on price alone; include quality and latency.
  - Show the range, not a single confident number.
---

LLM cost estimates go wrong in the same two places: the token count is a guess and the volume is a peak. The result is a number that looks precise and is wrong by an order of magnitude.

This skill keeps the arithmetic visible and separates the levers. That makes the conversation about the assumption, not about the final figure.
