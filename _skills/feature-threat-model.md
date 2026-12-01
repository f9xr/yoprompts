---
title: "Feature Threat Model"
title_tag: "Feature Threat Model: AI agent skill for Security"
slug: feature-threat-model
category: security
date: 2026-11-18
excerpt: "Runs a fast, scoped threat model for one feature: assets, trust boundaries, abuse cases, controls, and the risks that need an owner."
creator: "F9XR Team"
license: "CC BY 4.0"
version: "1.0.0"
tags: [security, threat model, stride, review, risk]
usage: |
  Threat model the invite flow described below. Keep it to one page, name
  the owner for every residual risk, and give me the blocking launch gates.
skill_file: |
  # Feature Threat Model

  ## What this skill does

  Produces a short, decision-oriented threat model for a single feature.

  ## When to use it

  - Before building a feature that touches identity, money, or personal data.
  - Before exposing an internal service to a new actor.
  - When a design review needs a security section.

  ## Process

  1. Scope the feature and list the assets it touches.
  2. Mark the trust boundaries where data or authority changes hands.
  3. Write realistic abuse cases at each boundary.
  4. For each case, choose prevent, detect, or accept.
  5. Record residual risk with a named owner.
  6. Set the blocking launch gates.

  ## Output

  - One-page model with assets, boundaries, and abuse cases.
  - A control per case, with what it does not cover.
  - Residual risks and owners.
  - A short launch-gate list.

  ## Rules

  - Do not list a threat without an asset and a boundary.
  - Do not offer "validate input" as a mitigation.
  - Do not trust the internal network.
  - Do not accept a high risk without a person's name.
  - Do not expand into a full penetration test plan.
---

The useful threat model is the one that fits in a design review. A page of generic threats trains the team to skim; five decisions with owners change what gets built.

This skill keeps the scope to one feature and pushes every finding toward a control or an owned risk. The output is short by design.
