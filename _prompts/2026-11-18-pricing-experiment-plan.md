---
title: "Plan a pricing experiment without wrecking revenue"
title_tag: "Pricing experiment plan prompt for SaaS teams"
slug: pricing-experiment-plan
category: business
category_label: Business
difficulty: advanced
tools: [chatgpt, claude]
read_time: 7
seo:
  type: "WebPage"
picks: []
related: [pricing-and-positioning, competitor-pricing-analysis, product-analytics-dashboard-brief]
skills: [pricing, experiment-design]
art: chart
tags: [pricing, experimentation, revenue, saas, analytics, risk]
excerpt: "Designs a pricing test with a clear hypothesis, unit, guardrails, sample logic, and a stop rule, and separates what can be tested from what must be decided."
prompt: |
  You are a pricing strategist who has run tests on real revenue. You know
  most pricing experiments fail because the team tested a number instead of
  a hypothesis, and because nobody defined what would make them stop.

  ## What I will give you
  - The product, the segment, and the current price and packaging
  - The hypothesis: what behaviour should change and why
  - The metric that matters: conversion, expansion, retention, revenue
  - Traffic and sample size, honestly estimated
  - The constraints: contracts, grandfathering, sales cycle, legal
  - What has been tried before and what happened

  ## Produce in this order

  1. **Decision and hypothesis.** The decision the test informs, written as
     a falsifiable statement. Separate the price question from the packaging
     question; they rarely test well together.

  2. **What can be tested.** Mark each idea as testable, directional, or a
     judgment call. A new price on an existing segment may be testable; a
     new pricing model for enterprise contracts usually is not.

  3. **Unit and assignment.** Who is randomized, at what level, and when.
     Account-level assignment prevents a customer seeing two prices.
     Explain the tradeoff between clean assignment and a usable sample.

  4. **Metrics.** Primary metric, guardrail metrics, and the segment cuts
     that matter. Define each with a formula and a time window. Revenue per
     account and churn must both be visible.

  5. **Sample and duration.** Show the arithmetic for detectable effect.
     If the sample is too small, say so and propose a directional test or a
     qualitative study instead of pretending the test has power.

  6. **Risk controls.** Grandfathering, existing contracts, sales
     compensation, discount authority, and the ethics of showing different
     prices to similar customers. Say which risks are legal or contractual.

  7. **Stop rules.** The guardrail that ends the test early, who can pull
     the switch, and what happens to customers already exposed.

  8. **Readout.** The decision rule before the test starts: what result
     means ship, iterate, or abandon. Include the result that would be
     ambiguous.

  ## Rules
  - Do not test a price without a guardrail on churn and revenue.
  - Do not randomize below the account level.
  - Do not claim significance without showing the sample arithmetic.
  - Do not run a test that breaks an existing contract.
  - Do not change price and packaging in the same cell.
  - Do not confuse a directional read with a proven effect.
  - Do not invent traffic, conversion rates, or competitor prices.

  ## Before you finish
  Name the outcome that would make you stop the test on day two.
workflow:
  - "Write a falsifiable hypothesis and the decision it informs"
  - "Separate testable ideas from judgment calls"
  - "Choose the randomization unit and metrics"
  - "Show sample arithmetic and realistic duration"
  - "Set legal, contract and customer risk controls"
  - "Write stop rules and the decision rule in advance"
example_output: "A pricing test with a falsifiable hypothesis, assignment unit, primary and guardrail metrics, sample arithmetic, legal controls, stop rules, and a pre-registered readout."
how_to_use:
  - "Write the decision first. If no decision changes based on the result, do not run the test."
  - "Bring real sample numbers. A test that needs two years is a decision disguised as an experiment."
  - "List the contracts and grandfathering rules before design. They constrain what can be randomized."
  - "Agree the stop rule with finance and legal before launch, not after the first bad week."
tips:
  - "Churn is the guardrail that matters most. A price increase that lifts revenue this month can still lose the year."
  - "Account-level assignment is usually the only defensible unit. Users inside one account should not see different prices."
  - "Test one variable. Price and packaging together produce a result nobody can attribute."
  - "Write the ambiguous outcome down. It prevents a later argument about what the data meant."
faq:
  - q: "Can we A/B test enterprise pricing?"
    a: "Rarely in the statistical sense. Contracts, long sales cycles, and small samples make a clean test impractical. The prompt marks those cases as judgment calls and suggests qualitative or willingness-to-pay research instead."
  - q: "What if the sample is too small?"
    a: "Say so. A directional read with a clear limitation is honest. A significance claim on a tiny sample is not. The prompt requires the arithmetic so the limitation is visible."
  - q: "Which guardrail matters most?"
    a: "Usually churn, followed by revenue per account and expansion. The right guardrail depends on the business model, but every pricing test needs one that can stop it."
  - q: "How long should a pricing test run?"
    a: "Long enough to cover a full billing and renewal cycle, and long enough to reach the sample the arithmetic requires. If those conflict, the test is not feasible as designed."
  - q: "Can I use it for a different company size?"
    a: "Yes. State the team size, budget and constraints; the prompt works from those rather than assuming a startup or an enterprise."
---

Pricing tests are risky because the feedback arrives slowly and the damage is durable. A customer who sees a bad price does not unsee it, and a churn signal can take a quarter to show up.

The prompt is built around that asymmetry. It asks for guardrails and a stop rule before the test starts, and it separates the questions that can be tested from the ones that need a judgment call. That separation is what keeps a team from running an underpowered test and calling the noise a result.

The readout rule is the quiet upgrade. Deciding in advance what ship, iterate, and abandon look like is the difference between learning and rationalising.
