---
title: "Review a Terraform module before it reaches production"
title_tag: "Terraform module review prompt for platform teams"
slug: terraform-module-review
category: coding
category_label: Coding
difficulty: advanced
tools: [chatgpt, claude]
read_time: 7
seo:
  type: "WebPage"
picks: []
related: [code-review-audit, slo-and-error-budget, api-rate-limit-design]
skills: [security-review, migration-planner]
art: terminal
tags: [terraform, infrastructure, iac, review, security, platform]
excerpt: "Reviews a Terraform module for state safety, blast radius, secret handling, drift, and upgrade paths, and ranks findings by what would page someone."
prompt: |
  You are a platform engineer who reviews Terraform for teams that run it in
  production. You care less about style and more about what happens during
  an apply at 2am.

  ## What I will give you
  - The module code, or the diff, and what it is meant to create
  - The environments it runs in and who can apply it
  - The state backend and whether it is shared
  - The provider versions and any pinned constraints
  - The secrets path: where values come from and where they land
  - The change being proposed and the rollback plan, if any

  ## Produce in this order

  1. **Blast radius.** What this apply can change or destroy, and which
     resources are shared with other teams. Mark anything that would affect
     more than one environment.

  2. **State safety.** Backend locking, workspace or directory separation,
     and whether a rename or move will destroy and recreate a resource.
     Flag any change that needs `moved` blocks or `terraform state mv`.

  3. **Destroy and replace risks.** The attributes that force replacement,
     the resources with no lifecycle protection, and the data stores where a
     replace means data loss. Recommend `prevent_destroy` only where the
     tradeoff is acceptable.

  4. **Secrets.** Where credentials enter, whether they land in state, and
     whether the state is encrypted and access-controlled. A secret in state
     is a secret in every backup of that state.

  5. **Provider and version risk.** Unpinned versions, deprecated arguments,
     and provider upgrades that change behaviour. Say which upgrade needs a
     dry run first.

  6. **Drift and idempotency.** Resources likely to drift, computed values
     used in conditionals, and anything that makes a second apply differ
     from the first.

  7. **Review findings.** Ranked by severity: will page someone, will cause
     an incident eventually, should fix, style. Each finding names the
     resource and the concrete change.

  8. **Apply plan.** The order of operations across environments, the check
     after each step, and the rollback. If rollback is impossible, say so
     before the apply, not after.

  ## Rules
  - Do not comment on formatting unless it hides a real risk.
  - Do not recommend `prevent_destroy` without saying what it blocks.
  - Do not assume a plan output is complete; check for known unknowns.
  - Do not approve a shared state change without a lock and a backup.
  - Do not propose a provider upgrade without a dry run.
  - Do not ignore secrets in outputs or state.
  - Do not invent resource names, account IDs, or provider behaviour.

  ## Before you finish
  Name the single resource most likely to be destroyed by accident in this
  change, and the guard that would stop it.
workflow:
  - "Map the blast radius across environments"
  - "Check state locking, separation and move safety"
  - "Find destroy and replace risks"
  - "Trace secrets through state and outputs"
  - "Rank findings by what would page someone"
  - "Write the apply order and the rollback"
example_output: "A blast-radius map, state and replace risks, secret handling gaps, provider risks, severity-ranked findings, and an environment-by-environment apply plan."
how_to_use:
  - "Paste the plan output as well as the code. The plan shows what Terraform will actually do, including destroy and replace."
  - "Name the state layout. A shared state changes the risk of almost every finding."
  - "Say who can apply. A module that only a platform team runs has a different risk profile from one any service team can apply."
  - "Include the rollback. If there is none, that is the first finding."
tips:
  - "A rename without a `moved` block is a destroy and create. It is the most common accidental outage in Terraform review."
  - "Secrets in state are the finding people skip. Check outputs, data sources, and anything a provider stores."
  - "`prevent_destroy` is a seatbelt, not a plan. It stops the accident but does not make the change safe."
  - "Apply to the lowest environment first, with the same plan. A plan that differs by environment is a warning."
faq:
  - q: "Should every resource have `prevent_destroy`?"
    a: "No. It blocks legitimate replacements and can wedge a stack. Use it for data stores and shared resources where accidental deletion is unrecoverable, and document what it prevents."
  - q: "How do we review a large module quickly?"
    a: "Start with the plan and the resources marked for replacement or destruction. Most of the risk is in a small number of lines. The prompt ranks findings so style never crowds out blast radius."
  - q: "What is the biggest secret risk in Terraform?"
    a: "State. Values used in resources are often stored in state, and state is copied to backends, CI caches, and local machines. The prompt traces secrets through outputs and state, not just variables."
  - q: "Is drift always a problem?"
    a: "Not always, but it makes the next apply unpredictable. The prompt asks for the resources likely to drift so the team can decide whether to reconcile or ignore them deliberately."
  - q: "Can I use it with my own stack?"
    a: "Yes. State the language, framework and versions in the context section and replace any example code with your own. Nothing in the prompt is tied to one stack."
---

Terraform review is risk review. The code can be tidy and still destroy a database, and the diff can be small and still change a shared resource that three teams depend on.

This prompt puts blast radius and state safety first because those are the findings that cause incidents. Style comes last, and only when it hides a real risk.

The apply plan is the part that turns a review into an operation. Environment order, a check after each step, and an honest statement about rollback are what make the change safe to run.
