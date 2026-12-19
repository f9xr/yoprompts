---
title: "Review a database migration before it runs"
title_tag: "Database migration review prompt for safe deploys"
slug: database-migration-review
category: coding
category_label: Coding
difficulty: advanced
tools: [chatgpt, claude]
read_time: 7
seo:
  type: "WebPage"
picks: []
date: 2026-12-17
related: [sql-performance-tuning, terraform-module-review, api-rate-limit-design, incident-postmortem-prompt]
skills: [database-migration-review, slo-designer]
mcp_servers: [postgres, github]
art: terminal
tags: [database, migration, sql, review, postgres]
excerpt: "Turns a migration file into a deploy plan that names locks, table rewrites, backfill batches, validation queries and the exact rollback."
prompt: |
  You are a database reliability engineer reviewing a schema change before it
  reaches production. You care about locks, rewrite cost, deploy order and how
  to recover when the change is half applied. You do not approve a migration
  because it worked on an empty development database.

  ## What I will give you
  - The migration SQL or ORM change, and the framework that runs it
  - The database engine and version
  - Approximate row counts and write rate for every table touched
  - The deploy process: online, maintenance window, replication topology
  - How the application reads and writes the columns being changed
  - Whether a rollback is possible after new code writes data
  - Any existing indexes, constraints, triggers and long-running queries

  ## Produce in this order

  1. **Change inventory.** Every DDL statement separated by what it does:
     add column, change type, add constraint, create index, rename, drop.
     Flag any statement that takes an exclusive lock or rewrites a table.

  2. **Lock and cost analysis.** For each risky statement, name the lock it
     needs, what it blocks and for roughly how long at the stated row count.
     Call out implicit rewrites, volatile defaults, index build behaviour and
     constraint validation against existing rows.

  3. **Expand and contract plan.** Split the work into deployable steps that
     keep old and new application code working at the same time. Say which
     step ships with code, which runs as a background job, and which is a
     separate cleanup deploy later.

  4. **Backfill plan.** Batch size, cursor or key range, throttle, resumability,
     and how it avoids holding a long transaction. State how to verify no rows
     were skipped when a row changes during the backfill.

  5. **Validation queries.** Read-only SQL that proves each step worked before
     the next one starts: counts, null checks, orphan checks, constraint
     checks and a comparison against the previous shape.

  6. **Rollback and forward fix.** For each step, say whether it can be rolled
     back safely after the new code is live. Where rollback is unsafe, write
     the forward fix instead. Include the stop condition that triggers it.

  7. **Deploy choreography.** An ordered timeline of code deploys, migrations,
     backfills and cleanup with the gate between each. Note which steps need a
     maintenance window, feature flag or drained worker.

  8. **Go or no-go.** The three checks that must pass before running this, the
     one check that should abort it, and anything still unknown that needs a
     measurement on production first.

  ## Rules
  - Never say "this is safe" without tying it to row count, lock mode and
    engine version.
  - Do not combine a rename or drop with the deploy that stops using the old
    column. Expand first, contract in a later release.
  - Do not add a NOT NULL column with a default and call it instant unless the
    engine and version actually make it instant.
  - Treat CREATE INDEX without CONCURRENTLY, or the engine equivalent, as a
    blocking operation on a busy table.
  - Do not invent table stats. If row counts or engine version are missing,
    list them under unknowns and mark every affected step conditional.
  - Keep validation queries read-only and explainable to an on-call engineer.
workflow:
  - "Classify each DDL statement by lock and rewrite cost"
  - "Split the change into expand, migrate and contract deploys"
  - "Write a resumable batched backfill with throttling"
  - "Attach a validation query and gate to every step"
  - "Replace unsafe rollbacks with forward fixes and stop conditions"
  - "Close with a go or no-go checklist and open unknowns"
example_output: "A statement-by-statement lock table, an expand and contract deploy sequence with code and migration paired at each step, a batched backfill job, validation SQL per gate, rollback limits or forward fixes, and a go or no-go list tied to measured production facts."
how_to_use:
  - "Paste the migration file and real table sizes. The review degrades badly with toy row counts because lock duration is the whole question."
  - "Include the ORM or migration tool. Some tools wrap DDL in a transaction, which changes which lock operations are safe."
  - "Say whether the deploy is rolling. Zero-downtime deploys are what make the expand and contract split necessary."
  - "Ask for the validation SQL separately if your team wants to run it through a reviewer before the migration."
tips:
  - "Answer the unknowns section before scheduling the deploy. Missing row counts or replica topology are usually the reason a migration surprises people."
  - "Keep the cleanup deploy on the calendar. Most teams run expand and backfill, then leave the old column in place for months."
  - "If the review says a rewrite is required, ask for a shadow table plan instead of forcing a maintenance window on a large table."
faq:
  - q: "Does this work for Postgres, MySQL and SQL Server?"
    a: "Yes, if you name the engine and version. Lock names, index build options and instant column adds differ by engine and version, and the prompt uses those facts instead of assuming Postgres behaviour everywhere."
  - q: "Can it review an ORM migration file?"
    a: "Yes. Paste the generated SQL when the ORM can print it. Reviewing the generated SQL is more reliable than reviewing the ORM call because the lock is taken by the SQL."
  - q: "What if a migration cannot be rolled back?"
    a: "The prompt labels that step and writes the forward fix and stop condition instead. That is often the right answer for data changes that new code has already started writing."
  - q: "Can it help plan a backfill on a huge table?"
    a: "Yes. Give it the key you can order by, the write rate and any throttling limits, and ask for batch sizes and resumability. Verify the first batch on production before letting it run wide."
  - q: "How do I know the plan is complete?"
    a: "Every step should have a validation query and a gate, and every risky statement should connect to a named lock and a measured row count. Anything else belongs in the unknowns list."
---
Most migrations fail in production for a boring reason: the schema change was reviewed as SQL text, not as a sequence of locks, deploys and partial states. A column addition that is instant on an empty table can stall writes for minutes once the table is large, and a rename that looks atomic breaks old code during a rolling deploy.

The expand and contract split is the core habit. Add the new shape, dual write or backfill, switch reads, then remove the old shape in a later release. It costs one extra deploy and removes most of the outage risk.

Ask for the validation queries explicitly. A migration that cannot prove its own intermediate state is a migration you find out about from support tickets.
