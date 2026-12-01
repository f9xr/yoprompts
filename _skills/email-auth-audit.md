---
title: "Email Auth Audit"
title_tag: "Email Auth Audit: AI agent skill for Marketing"
slug: email-auth-audit
category: marketing
date: 2026-11-18
excerpt: "Checks SPF, DKIM, DMARC and alignment, explains each failure in plain language, and writes a safe sequence for tightening policy."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [email, dmarc, spf, dkim, deliverability]
usage: |
  Audit the email authentication for example.com. Explain what each record
  does, flag the misalignments, and give me a rollout plan for p=quarantine.
skill_file: |
  # Email Auth Audit

  ## What this skill does

  Audits a sending domain's email authentication and produces a staged
  policy plan.

  ## When to use it

  - When mail is landing in spam or being rejected.
  - Before increasing sending volume or changing providers.
  - Before enforcing a strict DMARC policy.

  ## Process

  1. Check SPF: syntax, lookup count, included senders, and alignment.
  2. Check DKIM: selectors, signing, and the domain in the signature.
  3. Check DMARC: policy, subdomain policy, reporting, and alignment mode.
  4. Identify senders that would break under enforcement.
  5. Read the aggregate reports if they exist.
  6. Write the rollout: monitor, quarantine a slice, then enforce.

  ## Output

  - A record-by-record finding with the plain-language effect.
  - The senders at risk under a stricter policy.
  - A staged rollout with a verification step per stage.

  ## Rules

  - Do not recommend enforcement without reporting data.
  - Do not suggest moving to a new domain as a fix.
  - Do not confuse SPF pass with DMARC alignment.
  - Do not ignore subdomains.
  - Do not invent lookup counts or report contents.
---

Authentication is the part of deliverability that can be checked rather than guessed. SPF, DKIM, and DMARC each answer a different question, and a pass on one does not imply a pass on another.

This skill audits the records, translates each result into what a recipient's mail server will do, and stages the policy change so enforcement does not silently drop legitimate mail.
