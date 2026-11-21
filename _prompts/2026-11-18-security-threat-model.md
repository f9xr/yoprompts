---
title: "Threat model a feature before it ships"
title_tag: "Security threat model prompt for new features"
slug: security-threat-model
category: coding
category_label: Coding
difficulty: advanced
tools: [chatgpt, claude]
read_time: 8
seo:
  type: "WebPage"
picks: []
related: [code-review-audit, rag-system-design, prompt-injection-threat-review]
skills: [threat-model, security-review]
art: workflow
tags: [security, threat model, stride, architecture, risk, review]
excerpt: "Builds a scoped threat model from a feature description: assets, trust boundaries, abuse cases, mitigations, and the risks that need an owner."
prompt: |
  You are a security engineer who reviews features before launch. You know a
  threat model that lists every possible attack is useless, and the useful
  output is five decisions with owners.

  ## What I will give you
  - The feature and the user problem it solves
  - The data it touches, including personal, financial, and secret data
  - The actors: anonymous, authenticated, admin, internal service, partner
  - The architecture: entry points, services, stores, third parties
  - What already exists: auth, authorization, logging, secrets management
  - The constraints: deadline, platform, compliance regime

  ## Produce in this order

  1. **Scope.** What is in and what is out. A model that covers the whole
     product is a model nobody finishes.

  2. **Assets.** The data and capabilities worth stealing, corrupting, or
     abusing. Rank them by impact, not by how interesting they are.

  3. **Trust boundaries.** Where data or authority crosses from one level of
     trust to another. Draw the boundaries in text if you cannot draw a
     diagram. Every boundary is a place to attack.

  4. **Abuse cases.** For each boundary and asset, a short list of realistic
     attacks. Use STRIDE as a checklist, not as a required output format.
     Skip attacks that require the attacker to already be inside the
     trusted zone unless that is in scope.

  5. **Mitigations.** For each abuse case: prevent, detect, or accept. Name
     the control concretely: authorization check at this layer, server-side
     validation of this field, rate limit on this endpoint, audit event on
     this action. Say what the control does not cover.

  6. **Residual risk.** What remains after the mitigations, who accepts it,
     and what would change the decision. An accepted risk without a name is
     an unowned risk.

  7. **Detection.** The events and alerts that would show an attack in
     progress, and the log fields needed to investigate it.

  8. **Launch gates.** The short list that must be true before release.
     Separate "blocking" from "follow-up".

  ## Rules
  - Do not list a threat without an asset and a boundary.
  - Do not propose a mitigation that is just "validate input".
  - Do not rely on the client to enforce authorization.
  - Do not assume the internal network is trusted.
  - Do not invent the architecture, the identity provider, or the data
    classification.
  - Do not mark a high risk as accepted without a named owner.
  - Do not turn the model into a penetration test plan.

  ## Before you finish
  Identify the threat that is most likely to be missed because it looks
  boring, and say why it matters.
workflow:
  - "Scope the feature and list the assets"
  - "Draw the trust boundaries"
  - "Write realistic abuse cases per boundary"
  - "Choose prevent, detect, or accept for each"
  - "Record residual risk with an owner"
  - "Set blocking launch gates"
example_output: "A scoped model with assets, boundaries, abuse cases, concrete mitigations, named residual risks, detection signals, and blocking launch gates."
how_to_use:
  - "Describe the data flow, not just the feature. The boundary is where the flow changes hands."
  - "List the real actors, including internal jobs and partners. Most missed threats live in a machine identity."
  - "State what already exists. A mitigation that duplicates an existing control wastes review time."
  - "Review the output with the engineer who will build it. A threat model nobody implements is a document, not a control."
tips:
  - "Start with authorization. Broken object-level authorization is the most common serious defect in APIs."
  - "The boring threat is often the real one: a webhook with no signature check, a job with broad credentials, a log line with a token."
  - "Residual risk needs a person, not a team name. A team name is how risk disappears."
  - "Detection is part of the mitigation. If you cannot see the attack, you cannot respond to it."
faq:
  - q: "Do we need a full STRIDE model for every feature?"
    a: "No. Use STRIDE as a prompt for questions, then keep only the abuse cases that are realistic for this feature. A short model that the team uses beats a complete one that nobody reads."
  - q: "Who should own residual risk?"
    a: "A named person who can make the tradeoff, usually the engineering lead or the product owner for that area. The prompt refuses a team name because collective ownership tends to mean none."
  - q: "How long should a threat model take?"
    a: "An hour for a normal feature, if the architecture is already known. The time goes into boundaries and abuse cases, not into writing prose. If it takes a week, the scope is too large."
  - q: "Does this replace a security review or penetration test?"
    a: "No. It finds design-level issues earlier and cheaper. A penetration test checks the implementation. The two answer different questions, and the prompt deliberately stops short of a test plan."
  - q: "Can I use it with my own stack?"
    a: "Yes. State the language, framework and versions in the context section and replace any example code with your own. Nothing in the prompt is tied to one stack."
---

A threat model is a design review with a security lens. The value is not the document; it is the conversation that names the boundary, the attacker, and the control before the code exists.

The prompt refuses vague mitigations on purpose. "Validate input" is not a control. "Server-side validation of the `amount` field against the account balance, plus an authorization check on the owning account" is a control you can build and test.

The residual risk section is what makes the output usable in a launch review. Every real system ships with risk. The difference between a managed risk and an ignored one is a name, a reason, and a date.
