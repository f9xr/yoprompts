---
title: "Data Dictionary Writer"
title_tag: "Data Dictionary Writer - AI agent skill"
slug: data-dictionary-writer
category: data
date: 2026-12-17
excerpt: "Documents tables and metrics with grain, owners, null semantics, PII flags, caveats and validation queries so analysts stop guessing."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [data, analytics, documentation, database, metrics]
usage: |
  Write a data dictionary for these tables and metrics.

  Include the grain of each table, a column dictionary with PII flags and
  caveats, metric definitions with exact filters and windows, null meaning,
  validation queries and an owner for each open question.

  Tables and sample rows:
  [paste schema and masked samples]

  Metrics people argue about:
  [list]

  Known data issues:
  [list]
related_skills: [data-story, analytics-tracking-plan, sql-optimizer]
skill_file: |
  ---
  name: data-dictionary-writer
  description: Write a usable data dictionary for tables and metrics, covering row grain, column meaning, PII flags, null semantics, metric formulas, validation SQL and owners. Use when documenting a warehouse, onboarding analysts, or resolving conflicting metric definitions.
  ---

  # Data Dictionary Writer

  A data dictionary is useful when it settles a real question: what one row
  means, whether null is unknown, which filter a metric applies. A schema
  dump is not a dictionary, and documentation that only restates column
  names will be ignored.

  ## Inputs

  Ask for or confirm:

  - DDL, schema or table list with types
  - Anonymised sample rows or value distributions
  - Questions the team asks of the data
  - Known quality issues, duplicates, late data and test accounts
  - Load frequency, coverage window and upstream source
  - Disputed metrics and existing definitions
  - Table and pipeline owners

  ## Workflow

  1. Write the purpose and grain for each table. State what makes a row
     unique. If it cannot be determined, list it as an open question.
  2. Build the column dictionary: type, nullable, plain-language meaning,
     accepted values, masked example, PII flag and caveat.
  3. Document joins and cardinality. Flag joins that can multiply rows and
     soft-delete or status filters needed before counting.
  4. Write metric definitions with numerator, denominator, time window,
     timezone, filters and exclusions.
  5. Explain null and zero semantics. Distinguish unknown, not applicable,
     not yet loaded and real zero.
  6. Add read-only validation queries for uniqueness, null rate, accepted
     values, freshness and referential integrity, with expected results.
  7. List open ambiguities ordered by impact on reported numbers and name a
     likely owner for each.
  8. Add a maintenance rule: where the dictionary lives, who reviews it and
     how stale entries are marked.

  ## Output format

  ```
  Table: ...
  - purpose:
  - grain and unique key:
  - freshness and coverage:
  - owner:

  Columns
  | Column | Type | Null | Meaning | Values/format | Example | PII | Caveat |

  Relationships
  - join keys, cardinality, row-multiplication warnings

  Metrics
  ### Metric name
  - numerator:
  - denominator:
  - window and timezone:
  - filters and exclusions:
  - owner:

  Null semantics
  - ...

  Quality queries
  ```sql
  ...expected: ...
  ```

  Open questions
  - question, impact, owner
  ```

  ## Rules

  - Do not guess a column meaning from its name. If evidence is missing, mark
    it unconfirmed.
  - Never put real customer identifiers, emails, tokens or secrets in
    examples. Use masked placeholders.
  - Mark personal, financial and access-related fields as sensitive.
  - Every metric needs a population, time window, timezone and exclusions.
  - Do not list five possible definitions for a term. Give one confirmed
    definition and put alternatives under open questions with owners.
  - Keep quality SQL read-only and explain the expected result.
  - Prefer documenting the commonly used tables and metrics thoroughly over
    a shallow dump of the whole schema.
---

Most metric arguments are really disagreements about grain or nulls. Once the
dictionary states that one row is an order line and null means the sync never
arrived, half the debate disappears before anyone writes SQL.

The quality queries keep the document honest. A definition that is not tested
for duplicates, freshness or accepted values will drift as the warehouse
changes, and the dictionary becomes another outdated document.

Pair it with SQL Optimizer when validation queries need tuning, or Data Story
when the definitions are ready to support a chart or report.
