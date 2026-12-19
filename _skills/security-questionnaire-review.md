---
title: "Security Questionnaire Review"
title_tag: "Security Questionnaire Review - AI agent skill"
slug: security-questionnaire-review
category: security
date: 2026-12-17
excerpt: "Drafts evidence-backed answers to security questionnaires, separates documentation gaps from missing controls, and flags legal commitments."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [security, compliance, privacy, evidence, policy]
usage: |
  Help me answer this customer security questionnaire.

  For each question: answer only from our evidence, mark compliant, partial
  or gap, name the artefact that supports it, and list remediation with an
  owner and date for anything missing. Flag answers that need legal review.

  Questions:
  [paste questionnaire]

  Evidence and policies we actually have:
  [list reports, policy sections, architecture facts]

  Known gaps:
  [list or "none recorded"]
related_skills: [threat-model, dpa-review, privacy-data-map]
skill_file: |
  ---
  name: security-questionnaire-review
  description: Answer customer security questionnaires from real evidence, marking compliant, partial or gap answers, attaching evidence, and flagging legal commitments. Use when a sales or security team needs a questionnaire response, trust review, or vendor due diligence draft.
  ---

  # Security Questionnaire Review

  A questionnaire is a factual evidence exercise. Every yes is a claim the
  customer may test against a report, a policy or a screenshot. One
  unsupported answer can discredit the rest of the response.

  ## Inputs

  Ask for or confirm:

  - The questionnaire questions and requested format
  - Product architecture, hosting and data flows
  - Existing certifications, reports and policy sections
  - Access model, subprocessors, retention and backup behaviour
  - Incident history relevant to the questions
  - Known gaps and their remediation owners
  - Whether legal must approve contractual or regulatory answers

  ## Workflow

  1. Normalise the questions into a numbered table using the customer's
     original numbering.
  2. Map each question to evidence you were given. If no evidence exists,
     mark the answer unverified or gap.
  3. Choose a status: compliant, partially compliant, gap, or not applicable.
  4. Write the concrete mechanism for technical questions: encryption, access
     review cadence, logging, retention, deletion from backups.
  5. For every partial answer or gap, write the missing piece, the
     remediation, the owner and a realistic target date.
  6. Separate a documentation gap from a missing technical control.
  7. Flag answers that create contractual commitments, breach notification
     promises, regulatory positions or subprocessor obligations for legal.
  8. Write a cover note that names material gaps and points of contact
     without oversharing internal detail.

  ## Output format

  ```
  Questionnaire response
  | # | Question | Answer | Status | Evidence | Owner |
  | ... | ... | ... | compliant/partial/gap/n/a | ... | ... |

  Material gaps and remediation
  - gap:
    risk:
    remediation:
    owner and target:

  Legal review flags
  - row and reason:

  Evidence still needed
  - ...

  Cover note
  ...
  ```

  ## Rules

  - Never mark a planned control as compliant. Use partial or gap and state
    the plan and date.
  - Do not cite a policy, certification or report unless it exists and
    actually covers the claim. Mark unverified otherwise.
  - Do not claim a certification that is in progress as held.
  - Do not expose secrets, internal hostnames, employee names or customer
    data in answers, evidence notes or examples.
  - If the customer asks about a region, framework or feature the product
    does not support, say so plainly.
  - Keep the tone cooperative and direct. A clear gap with a date is better
    than a vague claim that fails procurement review.
  - Escalate anything touching legal terms instead of drafting a commitment.
---

Security questionnaires reward precision and punish optimism. Procurement
teams compare the answers against the reports and policies attached, and
they notice when a certification is described as held while the audit is
still open.

The most useful output is often the remediation list. Repeated gaps across
questionnaires show where the product or documentation needs work, and a
clear owner with a date lets sales answer future deals without improvising.

Pair it with DPA Review for contract data terms and Threat Model when a
control needs a technical design change rather than better documentation.
