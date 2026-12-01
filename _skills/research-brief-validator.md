---
title: "Research Brief Validator"
title_tag: "Research Brief Validator: AI agent skill for Research"
slug: research-brief-validator
category: research
date: 2026-11-18
excerpt: "Checks a research brief for unsupported claims, stale sources, missing counter-evidence, and questions that cannot be answered with the evidence given."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [research, fact check, sources, evidence, review]
usage: |
  Validate this research brief. Mark every claim that lacks a source, flag
  sources older than two years, and list the strongest counter-argument the
  brief ignores.
skill_file: |
  # Research Brief Validator

  ## What this skill does

  Reviews a research brief before it is used for a decision.

  ## When to use it

  - Before a brief goes to a decision maker.
  - When a summary cites sources you have not read.
  - When two briefs disagree and you need to know which is better supported.

  ## Process

  1. Extract every factual claim and separate it from opinion.
  2. Match each claim to a source and note the source date.
  3. Mark claims with no source, a weak source, or a stale source.
  4. Check whether the counter-evidence is represented.
  5. Identify conclusions that go beyond the evidence.
  6. List the questions the brief cannot answer.

  ## Output

  - A claim-by-claim evidence table.
  - Unsupported and stale claims, ranked by how much they matter.
  - The strongest missing counter-argument.
  - Questions that need more research.

  ## Rules

  - Do not accept a citation you cannot trace.
  - Do not treat a press release as independent evidence.
  - Do not ignore the date of a source in a fast-moving field.
  - Do not let a confident tone substitute for evidence.
  - Do not invent a source or a counter-argument.
---

A brief is only as good as the weakest claim a decision rests on. Reviewers tend to read the conclusion and skim the evidence, which is exactly where an unsupported claim survives.

This skill reverses that. It walks the claims, checks the sourcing and dates, and names the counter-argument the brief left out. The output is a shorter revision, not a longer report.
