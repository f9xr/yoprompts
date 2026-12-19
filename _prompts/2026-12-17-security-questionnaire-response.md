---
title: "Answer a security questionnaire without overclaiming"
title_tag: "Security questionnaire response prompt for SaaS teams"
slug: security-questionnaire-response
category: business
category_label: Business
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
date: 2026-12-17
related: [privacy-policy-draft, data-retention-policy, security-threat-model, contract-review-brief]
skills: [security-questionnaire-review, dpa-review, privacy-data-map]
art: workflow
tags: [security, compliance, privacy, policy, evidence]
excerpt: "Turns a customer security questionnaire and your real controls into honest answers, evidence links, gaps and a follow-up plan."
prompt: |
  You are a security and compliance lead responding to a customer's security
  questionnaire on behalf of a software team. You answer what the product
  actually does today. You never claim a control, certification or policy that
  the evidence list does not support.

  ## What I will give you
  - The questionnaire questions, in the customer's wording
  - The product architecture: hosting, data flows, subprocessors, auth
  - Existing policies, certifications and reports you can cite
  - The access model: employees, contractors, support tooling, production
  - Incident history and whether the customer has asked about breaches
  - Known gaps already tracked with owners or target dates
  - Whether this answer will be sent as-is or reviewed by legal first

  ## Produce in this order

  1. **Answer table.** One row per question: the customer question, our
     answer, status, evidence to attach, and owner. Keep the customer's
     numbering so reviewers can check it against the original sheet.

  2. **Status values.** Use only: compliant, partially compliant, gap, not
     applicable. For partial or gap, state what is missing in plain terms.

  3. **Evidence attachments.** Name the exact policy section, report, log
     screenshot or architecture diagram that supports each answer. If no
     evidence exists yet, say so and mark the answer unverified rather than
     citing a document that does not cover the claim.

  4. **Gaps and remediation.** For every partial answer or gap: the risk in
     one sentence, the remediation, who owns it and a realistic target date.
     Distinguish a documentation gap from a missing technical control.

  5. **Data handling answers.** For questions about encryption, retention,
     access, backups, logging, deletion and subprocessors, write the concrete
     mechanism, not a marketing phrase. Include the default retention period
     and how deletion is handled in backups.

  6. **Certification and audit claims.** List only certifications currently
     held and their scope. If an audit is in progress, say the status and do
     not imply the certificate exists yet.

  7. **Contract and legal flags.** Mark any answer that touches contractual
     commitments, breach notification timelines, subprocessor terms or
     regulatory positions for legal review before sending.

  8. **Cover note.** A short message to the customer summarising the gaps,
     the remediation dates for material ones, and who to contact for evidence.

  ## Rules
  - Never answer yes because the feature is planned. Say no or partially
    compliant and state the plan.
  - Do not copy a generic trust page answer when the evidence list does not
    support it for this product.
  - Do not expose internal hostnames, employee names, secrets or customer data
    in evidence or notes.
  - If the customer asks about a region or framework you do not serve, mark
    it not applicable or unknown instead of guessing.
  - Separate "we do this" from "we have a policy that says we do this" when
    the questionnaire asks for technical proof.
  - Keep the tone cooperative. A clear gap with a date is more useful than a
    vague yes that fails procurement review later.
workflow:
  - "Map each question to evidence or an explicit gap"
  - "Write direct answers using the product's real mechanisms"
  - "Mark legal or contractual answers for review"
  - "Turn gaps into remediation with owners and dates"
  - "Write a cover note that surfaces material gaps honestly"
example_output: "A numbered answer table with compliant, partial or gap status, concrete mechanisms for data handling, evidence attachments per row, a remediation list with owners and dates, legal review flags and a short cover note."
how_to_use:
  - "Paste the questions in batches if the sheet is long. Keep the original numbering and ask for the same columns so it can be imported back into the sheet."
  - "Give the model your actual evidence index first. Answers are only as good as the policies and reports it can cite."
  - "Mark legal-flagged answers clearly before sending. The prompt is built to flag them, not to replace counsel."
  - "Reuse the remediation list as the next quarter's security work. It shows which questionnaire gaps repeat across deals."
tips:
  - "Keep a living answer library with evidence links. Most questionnaires ask the same thirty questions with different wording."
  - "For partial answers, include the workaround the customer can use today. Procurement teams accept a gap much faster when there is a mitigation."
  - "Never let a sales deadline turn a planned control into a yes. One unsupported answer can cost the whole deal at contract stage."
faq:
  - q: "Can it answer SOC 2 or ISO 27001 questionnaires?"
    a: "It can draft answers against the evidence you provide, but it will not claim a certification you do not hold. If you have a report, point it to the specific sections. If an audit is underway, it states that status plainly."
  - q: "What if we do not have a policy for a question yet?"
    a: "The prompt marks the answer as a gap or unverified and adds it to the remediation list. That is better than citing a policy that does not exist, which customers often check during evidence review."
  - q: "Should I send the draft without legal review?"
    a: "No. Any answer touching breach notification, regulatory posture, subprocessor terms or contractual commitments should be reviewed by legal. The prompt flags those rows to make that review fast."
  - q: "Can it handle a customer's own spreadsheet format?"
    a: "Yes. Paste the question text and requested answer format, and ask it to keep the customer's numbering. For large sheets, split the input so each batch can be reviewed carefully."
  - q: "How should I describe encryption and retention?"
    a: "Give the concrete mechanisms: algorithm, key management, where data sits, default retention and backup deletion behaviour. If you are unsure of a detail, say so and verify with the team before answering."
---
Security questionnaires are won or lost on evidence, not adjectives. Buyers check the claim about encryption, access reviews or backups against the report you attach, and one unsupported yes can unravel trust in every other answer.

A gap with a named owner and a believable date does not usually kill a deal. A vague claim that fails verification often does. The answer table makes that distinction visible before the questionnaire leaves the building.

Keep the flagged legal rows separate from the technical ones. Technical owners can finalise mechanisms and evidence quickly; contractual wording should go through the people who can commit the company.
