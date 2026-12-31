---
title: "Customer Escalation Brief"
title_tag: "Customer Escalation Brief — AI agent skill for Support"
slug: customer-escalation-brief
category: support
date: 2026-12-31
excerpt: "Turns a messy customer thread into a short escalation brief: what happened, who is affected, what was tried, and the one decision needed."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [customer support, escalation, incident, communication]
usage: |
  Write an escalation brief from this customer thread.

  Summarise the facts with dates, list what support already tried, state the
  customer's one ask, and name the decision the next team must make. Flag
  anything that is still unknown.

  Thread and account details:
  [paste]
related_skills: [support-macro-writer, support-kb-article, incident-postmortem]
skill_file: |
  ---
  name: customer-escalation-brief
  description: Turn a customer support thread into a short escalation brief for a manager or engineering team. Use when the user asks to escalate a ticket, write a handover summary for a support case, brief a team on an unhappy customer, or decide whether an issue needs a product fix.
  ---

  # Customer Escalation Brief

  An escalation brief is read by someone who has two minutes and no context.
  It must let them decide, not read the whole thread.

  ## Workflow

  1. Read the thread and extract the facts with dates and ticket ids.
  2. Separate the customer's words from what support concluded.
  3. Find the one fix the customer wants, and what has already been offered.
  4. List what support tried, with the result of each attempt.
  5. Name the decision the next team must make, and by when.
  6. State what is still unknown and who can confirm it.

  ## What goes in the brief

  - Account name, plan, and how long they have been a customer.
  - The problem in two sentences, in plain language.
  - Impact: who is blocked, how many users, and whether money is at risk.
  - A short timeline: report date, first reply, each test, each promise.
  - What was tried and why it did not work.
  - What the customer asked for, in their words.
  - What is on offer now, with any limit such as a refund cap or policy.
  - The decision needed: fix, exception, refund, call, or product bug.
  - The deadline and what happens if it passes.

  ## Checks

  - Every claim has a date or a ticket id.
  - Do not call an issue a bug until engineering confirms it.
  - Do not promise anything the thread does not support.
  - Separate a policy limit from a decision. Say which one blocks the fix.
  - Note any legal, safety, or press risk in one line at the top.
  - Keep the brief under 250 words unless the timeline needs more.

  ## Output

  ```
  Escalation: [account] - [one-line problem]
  Risk: low / medium / high (reason)
  Impact: [who is blocked, how many, cost]

  Timeline
  - Date. Event.

  Tried already
  - Action. Result.

  Customer ask
  - Their words, quoted.

  Decision needed
  - What to choose. Options. Owner. By when.

  Unknown
  - What we need to confirm, and from whom.
  ```

  Do not include opinions about the customer's tone. If the thread is too
  short to name a decision, say what is missing.
---

Support escalations go wrong when a manager receives the whole thread or a one-line panic. A brief gives the decision and the evidence in one page, plus the few facts that are still unknown.

Keep the customer's words for the ask. Paraphrase them and the team may fix the wrong thing.

Pair it with Support Macro Writer for the reply that follows, or Incident Postmortem when the case becomes a broader incident.
