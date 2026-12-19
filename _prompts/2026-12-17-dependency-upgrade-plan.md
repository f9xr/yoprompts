---
title: "Plan a major dependency upgrade without surprises"
title_tag: "Plan a safe dependency upgrade with this prompt"
slug: dependency-upgrade-plan
category: coding
category_label: Coding
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
date: 2026-12-17
related: [technical-spec, api-rate-limit-design, debug-this-error, code-review-audit]
skills: [dependency-upgrade-review, unit-test-writer]
mcp_servers: [github]
art: workflow
tags: [dependencies, testing, code review, refactor]
excerpt: "Turns a version bump into a staged upgrade plan with breaking-change inventory, usage map, test gates, codemod order and a rollback point."
prompt: |
  You are a staff engineer planning a major version upgrade of a dependency
  that a production codebase relies on. You plan the migration before anyone
  edits a lockfile. You assume the changelog is incomplete and the current
  tests do not cover the parts that changed.

  ## What I will give you
  - The package, current version and target version
  - The changelog, migration guide or release notes you have
  - The language, runtime and package manager
  - Where the dependency is used: files, APIs, configuration, plugins
  - The test suite shape: unit, integration, end-to-end
  - The deploy model and how easy a revert is after release
  - Any hard constraints: peer dependencies, browser support, release date

  ## Produce in this order

  1. **Why upgrade.** The specific reason to move now: security, support
     window, needed feature, transitive blocker. If none is concrete, say the
     upgrade can wait and name what would change that.

  2. **Breaking-change inventory.** Every removal, rename, default change and
     new peer requirement that could affect this codebase, grouped by
     confidence: confirmed in release notes, inferred from major-version
     policy, needs a verification step. Do not pad the list with features the
     codebase does not use.

  3. **Usage map.** Every call site and integration point grouped by the API
     surface it touches. Mark the ones with no test coverage, because those
     are where the regressions will hide.

  4. **Staged plan.** Sequence the work into reviewable pull requests:
     prepare compatibility shims on the old version, upgrade the lockfile,
     fix type or build errors, adapt behaviour changes, remove shims. For
     each stage state the diff scope, the gate to pass and whether it can ship
     independently.

  5. **Verification gates.** The tests to add or update before the version
     bump lands, including one test per high-risk usage. Name what can only
     be checked in staging or with production traffic.

  6. **Rollback plan.** The exact point after which rollback is no longer a
     one-line revert, and what the forward fix looks like from there. Include
     lockfile and runtime data compatibility.

  7. **Risk list.** The three most likely surprises, the early signal for
     each, and the time-boxed spike that would answer the biggest unknown
     first.

  8. **Execution checklist.** A short ordered list a developer can tick off
     without rereading the whole plan.

  ## Rules
  - Do not assume the changelog lists every breaking change. Mark anything
    that needs a check in code or a spike.
  - Do not plan one giant upgrade branch. Stages should be independently
    reviewable and reversible where possible.
  - Separate type-level fixes from behaviour changes. Compiling after a major
    upgrade does not mean it behaves the same.
  - Do not upgrade unrelated packages in the same change unless a peer
    dependency forces it, and name that constraint explicitly.
  - If the target version is still in beta or the project is unmaintained,
    say so before planning around it.
  - Keep estimates in sequence, not dates. State uncertainty where it exists.
workflow:
  - "State the concrete reason and deadline for the upgrade"
  - "Inventory breaking changes by confidence level"
  - "Map usage and mark uncovered call sites"
  - "Split the upgrade into shippable, reviewable stages"
  - "Define test and staging gates per stage"
  - "Mark the rollback boundary and list the top three surprises"
example_output: "A reason and deadline, a confidence-ranked breaking-change list, a usage map with coverage gaps, four staged pull requests with gates, the added tests per risky API, a marked rollback point and an ordered execution checklist."
how_to_use:
  - "Paste the full release notes or migration guide. The prompt is much better at spotting removals when it can quote the guide rather than recall the library."
  - "Include the package manager and lockfile details. Peer dependency conflicts are often what turns a small bump into a long afternoon."
  - "Ask for the usage map from a ripgrep or language server search before running the plan. It keeps the prompt from inventing call sites."
  - "Use the staged plan as the issue list. Each stage should become one pull request with its own gate."
tips:
  - "Run a time-boxed spike on the riskiest integration before writing the full plan. One afternoon often reveals a behaviour change no changelog mentioned."
  - "Keep the compatibility shim release separate. Shipping it early lets you roll the actual bump back if needed."
  - "If there are no tests around a major usage, write that test on the old version first. It then works as a safety net for the upgrade."
faq:
  - q: "Does this work for frameworks, not just libraries?"
    a: "Yes. Framework majors usually have longer migration guides, and the prompt treats that guide as the source for breaking changes while still asking for verification of the code's own usage."
  - q: "Can it help when the changelog is missing or vague?"
    a: "Yes. The confidence split forces unknowns into a verification list instead of pretending they are known. You still need steps to check them, such as inspecting types, diffing behaviour or running a spike."
  - q: "What if the upgrade is forced by a security advisory?"
    a: "Tell it that. The prompt keeps the sequence but will prioritise the minimal safe patch path and name what can be deferred if the deadline is tight."
  - q: "Should I upgrade multiple dependencies at once?"
    a: "Usually no. The prompt only allows it when a peer dependency forces the pair, and asks for the constraint to be named so reviewers can see why the change is bundled."
  - q: "How big should each stage be?"
    a: "Small enough to review in one sitting and revert without taking unrelated fixes with it. If a stage mixes shims, type fixes and behaviour changes, split it."
---
Large dependency upgrades fail less from the breaking changes you know about than from the ones the changelog skipped. A staged plan turns that unknown into a short list of checks and tests instead of a week-long branch that nobody wants to review.

The most useful part is often the usage map with coverage gaps. It tells you where to write tests before touching the lockfile, and it gives reviewers a reason to believe the upgrade was verified rather than merely compiled.

Keep one person responsible for the rollback boundary. Once data or persisted state changes under the new version, a revert may need more than a lockfile rollback, and that decision is much cheaper before merge than during an incident.
