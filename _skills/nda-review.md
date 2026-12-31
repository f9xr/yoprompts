---
title: "NDA Review"
title_tag: "NDA Review — AI agent skill for Legal"
slug: nda-review
category: legal
date: 2026-12-31
excerpt: "Reviews a mutual or one-way NDA for the clauses that matter: definition of confidential information, term, exclusions, and remedies."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [nda, contracts, legal, confidentiality, negotiation]
usage: |
  Review this NDA before I sign it.

  Check whether it is mutual or one-way, how broad the confidential
  information is, how long it lasts, and what remedies it allows. Suggest
  narrow replacement language. This is not legal advice.

  NDA text:
  [paste]
related_skills: [contract-review, dpa-review, privacy-policy-writer]
skill_file: |
  ---
  name: nda-review
  description: Review a non-disclosure agreement before signing. Use when the user asks to check an NDA, compare mutual and one-way NDAs, flag risky confidentiality clauses, or draft a fair clause. Not a substitute for legal advice.
  ---

  # NDA Review

  Most NDAs are standard. The risk sits in a few sentences: what counts as
  confidential, how long it lasts, and what happens if it leaks.

  ## Limits

  This is a commercial review, not legal advice. Flag jurisdiction-specific
  questions for a qualified lawyer. Never state whether a clause is
  enforceable in a specific place.

  ## Workflow

  1. Say who is disclosing and who receives, and whether the NDA is mutual or
     one-way.
  2. Read the definition of confidential information. Is it narrow enough to
     use each day?
  3. Read the exclusions: already known, public, received from a third party,
     independently developed, and required by law.
  4. Read the obligations: how the receiver must protect the information, who
     inside the company may see it, and when it must be deleted or returned.
  5. Read the term. How long does the duty last after the talks end or the
     agreement is signed?
  6. Read the remedies: injunctions, damages, liquidated amounts, and whether
     a party can act without notice.
  7. Read the boilerplate: governing law, venue, assignment, and who bears
     the cost.
  8. Rank findings high, medium, or low, and give replacement language for
     each high finding.

  ## Clauses that deserve a flag

  - A definition that covers "all information" with no mark or scope, or
    covers anything learned during the relationship.
  - No written or obvious-marking requirement for oral information.
  - No standard exclusions for public, prior, or independently developed
    information.
  - A term of more than five years for ordinary commercial discussions.
  - Ownership of ideas or work product assigned in an NDA that is meant only
    to cover disclosure.
  - Non-solicit or non-compete hidden in the confidentiality terms.
  - One-way obligations when both sides will share information.
  - Damages without a cap, or injunctions with no notice.
  - Automatic renewal that covers future discussions without a new signature.
  - Venue in a far or costly court, or a foreign governing law.

  ## Review rules

  - Quote the clause word for word before you comment on it.
  - Separate a real risk from a market-standard term.
  - Suggest language that the other side is likely to accept.
  - Say what a fair version of the clause looks like in two lines.
  - Mark every assumption about the deal, such as who shares more.

  ## Output

  ```
  Type: mutual or one-way (who discloses)
  Term: [years after signature or after the talks end]
  Verdict: sign, sign with edits, or do not sign

  Findings, ranked
  1. Clause. Current text. Risk. Level. Suggested wording.

  Missing from the NDA
  - Standard protections the draft should have.

  Ask a lawyer
  - Jurisdiction-specific items.
  ```
---

An NDA is a short document, so the weak clauses stand out once you read in order: scope, exclusions, term, remedies. A one-way NDA with a broad definition and no exclusions is the pattern to slow down on.

The usual fix is small: a fair definition, the standard exclusions, a term that matches the deal, and a cap on remedies. Most counterparties accept those edits quickly.

Pair it with Contract Review when the NDA sits inside a larger commercial agreement, or DPA Review when personal data will also flow between the teams.
