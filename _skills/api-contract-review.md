---
title: "API Contract Review"
title_tag: "API Contract Review: AI agent skill for Engineering"
slug: api-contract-review
category: engineering
date: 2026-11-18
excerpt: "Compares two API contract versions, separates breaking from compatible changes, and writes the migration note clients actually need."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [api, openapi, versioning, breaking changes, contract]
usage: |
  Review this OpenAPI diff. List breaking changes first, then compatible
  additions, and write the migration note for client teams.
skill_file: |
  # API Contract Review

  ## What this skill does

  Reviews an API contract change and returns a breaking-change assessment
  that a client team can act on.

  ## When to use it

  - Before merging a change to an OpenAPI, GraphQL, or protobuf contract.
  - When an API version is being bumped and the changelog is not written.
  - When a client asks whether an upgrade is safe.

  ## Process

  1. Compare old and new request shapes, response shapes, status codes,
     error bodies, and default values.
  2. Classify each change: breaking, compatible, or ambiguous.
  3. For every breaking change, name the affected call and the failure a
     client will see.
  4. Write the migration note: what to change, the order, and the
     deprecation window.
  5. List the tests that would catch a client regression.

  ## Output

  - Breaking changes with the exact field or endpoint.
  - Compatible changes, briefly.
  - Migration steps in order.
  - Open questions that need a product decision.

  ## Rules

  - Removing or renaming a field is breaking.
  - Adding a required request field is breaking.
  - Making a response field nullable is breaking for strict clients.
  - Do not call a change compatible without checking the error path.
  - Do not invent deprecation dates or client timelines.
---

An API contract is a promise, and most breaking changes are accidental: a field is renamed for consistency, a default changes, a response stops being nullable. The client finds out in production.

This skill reads the diff as a client would and classifies each change by the failure it causes. It then writes the note that usually gets skipped, the one that tells a client team what to change and in what order.
