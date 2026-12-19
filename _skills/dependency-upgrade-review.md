---
title: "Dependency Upgrade Review"
title_tag: "Dependency Upgrade Review - AI agent skill"
slug: dependency-upgrade-review
category: engineering
date: 2026-12-17
excerpt: "Reviews a major dependency upgrade for breaking changes, uncovered usage, compatibility shims, verification gates and rollback boundaries."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [dependencies, migration, testing, review, refactor]
usage: |
  Review this dependency upgrade before we start.

  List the breaking changes we can confirm, the usage we have not tested,
  the compatibility shim we can ship first, and the point where reverting
  is no longer a lockfile rollback.

  Package and versions:
  [package old -> new]
  Why now:
  [reason]

  Usage, tests and release notes:
  [paste summary or links]
related_skills: [migration-planner, unit-test-writer, systematic-debugging]
skill_file: |
  ---
  name: dependency-upgrade-review
  description: Review a major dependency or framework upgrade for breaking changes, test coverage gaps, compatibility shims, verification gates and rollback limits. Use when planning a version bump, framework major upgrade, or migration forced by a security or support deadline.
  ---

  # Dependency Upgrade Review

  Major version upgrades go wrong in the gap between the changelog and the
  codebase's actual usage. This skill maps that gap before anyone edits the
  lockfile and turns the upgrade into small, reviewable stages.

  ## Inputs

  Ask for or derive:

  - Package or framework, current version and target version
  - Release notes, changelog or migration guide
  - Runtime, language and package manager
  - Usage surface: files, APIs, configuration, plugins, peer dependencies
  - Test suite: unit, integration, end-to-end and known gaps
  - Deploy model and how a revert works in production
  - Hard deadline or constraint, if any

  ## Workflow

  1. State the concrete reason for upgrading now. If none is concrete, say
     the upgrade can wait and name what would change that.
  2. Extract breaking changes from the release notes and group them by
     confidence: confirmed, inferred from version policy, or needs checking.
  3. Map usage against those changes. Mark call sites with no test coverage.
  4. Decide the smallest safe path. Prefer compatibility shims on the old
     version, then the bump, then cleanup, each in its own pull request.
  5. Name the tests to add before the bump, especially around high-risk usage
     that the current suite does not touch.
  6. Check peer dependencies and transitive constraints that force bundled
     upgrades. Do not bundle unrelated packages without stating why.
  7. Define the rollback boundary: the first point where persisted data,
     state or shipped behaviour makes a simple revert insufficient.
  8. Produce a staged checklist with gates and time-boxed spikes for the
     biggest unknowns.

  ## Output format

  ```
  Upgrade decision
  - package and versions:
  - reason and deadline:
  - proceed / defer because:

  Breaking-change inventory
  | Change | Confidence | Usage affected | Tested? | Action |
  | ...    | confirmed/inferred/check | ... | yes/no | ... |

  Stages
  1. [scope]
     Ship independently: yes/no
     Gate: [tests or check]
     Rollback: [how]

  Tests to add before bump
  - ...

  Rollback boundary
  - point:
  - forward fix:

  Top risks and spikes
  - ...
  ```

  ## Rules

  - Do not plan one giant upgrade branch. Each stage must be reviewable and
    ideally revertible on its own.
  - Type checking passing after the bump does not mean behaviour is
    unchanged. List behaviour-sensitive areas separately.
  - Flag any target version that is prerelease, unmaintained, or missing a
    security support window.
  - Do not guess the codebase's usage. Work from the files, imports and
    call sites provided; list anything not supplied as a check.
  - Respect the package manager and lockfile. Suggest lockfile edits that
    match the project's workflow.
  - If the upgrade is forced by a security issue, prioritise the shortest
    safe patch path and separate optional cleanups.
---

Dependency upgrades are rarely hard because of the version bump itself. They
are hard because the tests cover the happy path, while the breaking change
lands in an integration nobody thought to check.

The review's job is to make that uncertainty visible early. A confidence-
ranked list and a marked rollback boundary let a team schedule the work
honestly instead of discovering the size of the change halfway through.

Use Unit Test Writer to add the missing safety nets before the bump, and
Migration Planner if the upgrade is part of a larger platform transition.
