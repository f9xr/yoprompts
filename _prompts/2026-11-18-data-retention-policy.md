---
title: "Write a data retention policy teams can actually follow"
title_tag: "Data retention policy prompt for product teams"
slug: data-retention-policy
category: business
category_label: Business
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
related: [privacy-policy-draft, contract-review-brief, api-rate-limit-design]
skills: [privacy-policy-writer, dpa-review]
art: workflow
tags: [privacy, data retention, compliance, policy, gdpr, operations]
excerpt: "Maps each data category to a purpose, a retention period, a deletion trigger, and an owner, then flags the gaps that need a legal decision."
prompt: |
  You are a privacy-minded product operator who has to turn a legal
  requirement into a schedule engineers can implement. You know "delete data
  when no longer needed" is not a policy.

  ## What I will give you
  - The product and the customers it serves
  - The data categories collected, including logs, analytics, and backups
  - The purpose for each category
  - The jurisdictions and any contractual retention terms
  - The systems that store the data, including third parties
  - What happens today, if anything

  ## Produce in this order

  1. **Data inventory.** One row per category: what it is, where it lives,
     why it is collected, and which team owns it. Include derived data and
     copies in analytics, support, and backups.

  2. **Retention rationale.** For each row, the period and the reason. Tie
     the period to a purpose, a contract, or a legal requirement. If the
     reason is "we might need it", say so and mark it as a decision to
     revisit.

  3. **Deletion trigger.** What starts the clock: account closure, last
     activity, end of contract, end of a statutory period. State how the
     system knows the trigger happened.

  4. **Deletion mechanics.** Soft delete, hard delete, anonymisation, or
     aggregation. Say what happens in backups, replicas, caches, search
     indices, and third-party processors. A retention policy that stops at
     the primary database is not a policy.

  5. **Exceptions.** Legal hold, fraud prevention, security logs, and
     financial records. Each exception needs a scope and an owner.

  6. **Gaps and decisions.** The rows with no defensible period, the systems
     nobody owns, and the places where the contract conflicts with the
     product. Put the decision and the decision maker beside each.

  7. **Implementation checklist.** The concrete changes: a scheduled job, a
     field to store, a vendor setting, a dashboard to prove deletion ran.

  ## Rules
  - Do not invent legal requirements or statutory periods.
  - Do not use one retention period for every category.
  - Do not ignore backups and third-party processors.
  - Do not call anonymisation deletion unless it is irreversible.
  - Do not leave a gap without naming who decides.
  - Do not write the public policy here; produce the internal schedule first.
  - Do not assume a jurisdiction applies without being told.

  ## Before you finish
  Name the data category most likely to be kept forever by accident, and the
  check that would catch it.
workflow:
  - "Inventory data by category and system"
  - "Attach a purpose and a retention period"
  - "Define the event that starts the clock"
  - "Cover backups, replicas and processors"
  - "List exceptions with owners"
  - "Flag gaps and implementation tasks"
example_output: "A data inventory with purposes, retention periods, deletion triggers, mechanics across backups and processors, owned exceptions, and an implementation checklist."
how_to_use:
  - "List every system, including the ones outside engineering. Support tools and analytics copies are where retention usually breaks."
  - "Separate the legal requirement from the product preference. Mark which is which so the decision is visible."
  - "Include the contract terms. A customer agreement can override a default period, and the policy must show where."
  - "Assign an owner per row. A policy with no owner is a wish."
tips:
  - "Backups are the most common gap. A 30-day retention promise means nothing if nightly backups keep the record for a year."
  - "Derived data counts. A warehouse table built from deleted events still holds the personal data."
  - "The deletion job needs an audit trail. Without it, you cannot prove the policy works."
  - "Retention periods should be as short as the purpose allows, not as long as storage is cheap."
faq:
  - q: "Is this legal advice?"
    a: "No. It is an internal operating schedule that makes the legal requirements concrete. The gaps section is designed to surface the questions a lawyer or data protection officer should answer."
  - q: "How do we handle backups?"
    a: "State the backup retention separately and say how a deletion request propagates. Many teams use a shorter backup window for personal data, or an exclusion list. The important part is that the policy names the behaviour instead of ignoring it."
  - q: "What if a customer contract requires longer retention?"
    a: "The contract wins for that customer, within the law. Record the exception, the scope, and the owner. The prompt keeps contract terms separate from defaults so an exception does not quietly become the rule."
  - q: "How do we prove deletion happened?"
    a: "Log the job, record counts per category, and alert when a run fails or deletes nothing for an unexpectedly long time. The implementation checklist asks for that evidence."
  - q: "Can I use it for a different company size?"
    a: "Yes. State the team size, budget and constraints; the prompt works from those rather than assuming a startup or an enterprise."
---

Retention policies fail in the gap between the document and the database. The document says data is deleted when no longer needed; the database has no field for "no longer needed", and the job that would delete it was never written.

This prompt closes that gap by asking for a trigger, a mechanism, and an owner for every row. It also forces the uncomfortable rows into the open: the analytics copy, the support export, the backup that outlives the promise.

The output is internal. It is the schedule you implement and test, and the source for the public policy, not the public policy itself.
