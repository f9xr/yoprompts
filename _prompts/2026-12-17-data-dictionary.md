---
title: "Write a data dictionary people actually use"
title_tag: "Data dictionary prompt for analysts and engineers"
slug: data-dictionary
category: data
category_label: Data Analysis
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
date: 2026-12-17
related: [analytics-event-plan, product-analytics-dashboard-brief, chat-with-your-data, sql-performance-tuning]
skills: [data-dictionary-writer, data-story]
mcp_servers: [postgres]
art: terminal
tags: [data, analytics, documentation, database, metrics]
excerpt: "Turns schemas, sample rows and metric questions into a usable data dictionary with owners, grain, caveats and validation queries."
prompt: |
  You are a senior analytics engineer writing a data dictionary for a team
  that keeps disagreeing about what a table or metric means. You document
  what the data actually contains, including its flaws, so an analyst can use
  it without asking the same questions in chat every week.

  ## What I will give you
  - Table and column definitions from the warehouse or database
  - A few anonymised sample rows per table, or the shape if rows are sensitive
  - The main questions the team asks of this data
  - Known issues: late arrivals, duplicates, test accounts, missing values
  - Where each table comes from and how fresh it is
  - Existing metric definitions or conflicting numbers people quote
  - Who owns the pipeline and who to ask when a column looks wrong

  ## Produce in this order

  1. **Purpose and grain.** For each table: what one row represents, what
     makes a row unique, how often it is loaded and how far back it goes.
     If the grain is unclear from the schema, list it as a question instead
     of guessing.

  2. **Column dictionary.** A table with column name, type, nullable,
     definition in plain language, allowed values or format, example value,
     PII or sensitive flag, and known caveats. Cover every column that
     analysts are likely to use, and group obvious pass-through columns.

  3. **Relationships and lineage.** Join keys, cardinality (one to one, one
     to many, many to many), soft deletes, and the upstream source for each
     table. Flag joins that multiply rows.

  4. **Metric definitions.** For each disputed or important metric: exact
     numerator, denominator, time window, filters, timezone and event basis.
     State what the number excludes, such as cancelled orders or test users.

  5. **Null and zero semantics.** Where null means unknown, not applicable or
     not yet loaded, and where zero is a real value. This section exists
     because most metric arguments are really about this distinction.

  6. **Quality checks.** Read-only SQL queries that test uniqueness, null
     rates, accepted values, freshness and referential integrity. Put the
     expected result next to each query.

  7. **Open questions.** Ambiguities that need an owner to confirm, ordered
     by how much they change reported numbers. Name who is likely to know.

  8. **Maintenance note.** Where the dictionary lives, who reviews it, what
     triggers an update and how stale entries are marked.

  ## Rules
  - Do not invent column meanings from the name alone. If sample data or
    upstream logic does not support a definition, mark it unconfirmed.
  - Never expose real customer identifiers, emails, tokens or secrets in
    examples. Use placeholders or masked values.
  - Mark every personal, financial or access-related field so downstream
    users know it is sensitive.
  - Keep metric definitions unambiguous: a number needs a population, a time
    window, a timezone and exclusions.
  - Prefer one definition with a note over listing five possible meanings.
  - Use the team's language where it exists, and define jargon once.
workflow:
  - "Establish the grain, uniqueness and freshness of each table"
  - "Define every used column and flag sensitive fields"
  - "Map joins, cardinality and upstream lineage"
  - "Write disputed metrics with exact filters and windows"
  - "Add quality SQL with expected results"
  - "List open questions and assign owners to confirm them"
example_output: "A table purpose and grain section, a column dictionary with types and caveats, join and lineage notes, metric formulas with exclusions, null semantics, validation queries, owner-assigned open questions and a maintenance rule."
how_to_use:
  - "Paste the DDL and a few anonymised sample rows. Definitions are only credible when they can be checked against real values."
  - "Start with the two or three metrics people argue about. A dictionary that settles those earns the right to cover the rest of the schema."
  - "Record the owner of each source table before publishing. An unowned dictionary turns into stale documentation within a quarter."
  - "Keep quality queries runnable. Put them in the repo or dashboard test suite so the dictionary stays honest."
tips:
  - "Write the grain section first. Many bad joins come from a table that is actually one row per event, not one row per customer."
  - "Add a last verified date to every sensitive definition. Readers need to know whether anyone has checked it since the warehouse changed."
  - "If a column is deprecated but still populated, say so and name the replacement. Otherwise new analysts keep using it."
faq:
  - q: "Does it work with wide tables?"
    a: "Yes, though split a very wide table into groups or ask it to cover only columns the team actually queries. Defining fifty unused event properties adds noise and goes stale quickly."
  - q: "Can it write metric definitions from SQL?"
    a: "Yes. Give it the existing queries and ask it to reconcile differences. It will separate genuine definition differences from bugs such as a join that multiplies rows."
  - q: "How do I handle PII in the examples?"
    a: "Mask or replace identifiers before pasting. The prompt marks sensitive columns and uses placeholders, but you should still avoid sending real personal data to a model."
  - q: "What if two teams use the same word for different metrics?"
    a: "List both definitions with their owners and source tables, and propose distinct names rather than picking a winner silently. The dictionary should make the disagreement explicit."
  - q: "Where should the output live?"
    a: "Wherever the team looks during analysis: a docs page beside the dbt or warehouse project works well. Keep it versioned so changes to definitions are reviewable."
---
A data dictionary earns its place when it settles an argument. Most arguments about numbers are not about SQL skill; they are about whether a row is an order or an order line, whether null means unknown, or whether a cancelled record still counts.

That is why the grain and null sections matter as much as the column list. A schema dump can tell you a column is nullable; it cannot tell you that null means the customer never entered a phone number rather than the sync failed.

Keep the dictionary short enough to maintain. Define the tables and metrics that people actually query, assign an owner, and archive entries that no longer matter.
