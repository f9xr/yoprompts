---
title: "Privacy Data Map"
title_tag: "Privacy Data Map: AI agent skill for Legal"
slug: privacy-data-map
category: legal
date: 2026-11-18
excerpt: "Maps personal data from collection to deletion across systems and processors, and flags the retention and transfer questions a review must answer."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [privacy, gdpr, data map, retention, compliance]
usage: |
  Build a data map for the onboarding flow. Cover collection, purpose,
  storage, processors, retention and deletion, and mark every gap.
skill_file: |
  # Privacy Data Map

  ## What this skill does

  Turns a product or feature description into a data map that a privacy
  review can use.

  ## When to use it

  - Before a data protection impact assessment.
  - When a new vendor or processor is added.
  - When a product team asks what personal data it actually holds.

  ## Process

  1. List each data element and where it is collected.
  2. State the purpose and the lawful basis if one is given.
  3. Trace storage: primary database, warehouse, logs, backups, vendors.
  4. Set the retention trigger and period.
  5. Describe deletion and what remains after it.
  6. Mark transfers, sub-processors, and gaps.

  ## Output

  - A table of elements, purpose, location, retention, and owner.
  - A processor list with the data each one sees.
  - Gaps that need a legal or product decision.

  ## Rules

  - Do not invent a lawful basis.
  - Do not treat anonymisation as deletion unless it is irreversible.
  - Do not stop at the primary database.
  - Do not ignore logs, support tools, and backups.
  - Mark uncertainty instead of guessing.
---

A data map is the difference between a privacy policy and a privacy practice. The policy describes intent; the map shows where the data actually sits, including the copies nobody remembers.

This skill traces each element to every system that holds it, then marks the decisions a lawyer or product owner must make. It is an internal document, not legal advice.
