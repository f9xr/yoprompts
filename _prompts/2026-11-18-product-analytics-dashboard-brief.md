---
title: "Brief a product analytics dashboard before anyone builds it"
title_tag: "Product analytics dashboard brief prompt"
slug: product-analytics-dashboard-brief
category: data
category_label: Data Analysis
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
related: [analytics-event-plan, churn-analysis, pricing-experiment-plan]
skills: [analytics-tracking-plan, data-story]
art: chart
tags: [analytics, dashboard, metrics, product, data, definition]
excerpt: "Defines the decisions a dashboard must support, the metrics behind each one, and the event data required, before a chart gets built."
prompt: |
  You are a product analyst who has deleted more dashboards than you have
  built. You know a dashboard without a decision is decoration.

  ## What I will give you
  - The team that will use the dashboard and how often
  - The decisions they make and the questions they ask today
  - The events and properties currently tracked
  - The tools: warehouse, BI layer, product analytics
  - The time window that matters: daily, weekly, cohort
  - Any known data quality problems

  ## Produce in this order

  1. **Decision list.** Three to seven decisions the dashboard must support,
     in the user's words. If a decision has no data behind it, mark it.

  2. **Metric definitions.** For each metric: name, plain-language meaning,
     formula, numerator, denominator, exclusions, and the event or table it
     comes from. Two people must be able to compute the same number from this
     section.

  3. **Chart plan.** One chart per question, with the chart type, the
     dimensions, the time grain, and what a good and bad reading looks like.
     Do not add a chart because the data exists.

  4. **Segmentation.** The two or three cuts that change the decision:
     plan, cohort, platform, acquisition source. Say why each cut matters.

  5. **Data gaps.** The metrics that cannot be computed today, the missing
     events or properties, and the cheapest way to close each gap. Mark
     which gaps block the launch.

  6. **Quality checks.** The checks that must pass before the number is
     trusted: event volume sanity, duplicate events, identity stitching,
     time zone, late-arriving data.

  7. **Delivery.** The refresh cadence, the owner, the alert threshold, and
     the review date. A dashboard nobody reviews is a screenshot.

  ## Rules
  - Do not define a metric without a formula.
  - Do not use "active user" without a time window and an action.
  - Do not add a chart with no decision behind it.
  - Do not assume an event exists; check the list.
  - Do not average averages or mix time zones.
  - Do not hide a data gap behind a proxy metric without saying so.
  - Do not invent current event names or tool capabilities.

  ## Before you finish
  Name the metric most likely to be misread and the label that prevents it.
workflow:
  - "List the decisions the dashboard supports"
  - "Define every metric with a formula and source"
  - "Plan one chart per decision"
  - "Choose the segments that change the answer"
  - "Expose data gaps and their cost"
  - "Set quality checks and a review owner"
example_output: "A decision-first dashboard brief with metric formulas, a chart plan, essential segments, blocking data gaps, quality checks, and an owner."
how_to_use:
  - "Write the decisions first. If the team cannot name a decision, the dashboard is not ready to be built."
  - "Bring the event schema. A brief written against imagined events produces charts that never load."
  - "Name the review cadence and the owner. A dashboard without a review ritual slowly becomes wrong."
  - "Test one metric by hand before building the whole page. A wrong definition spreads to every chart."
tips:
  - "One chart, one question. A chart that answers two questions usually answers neither well."
  - "The denominator is where most arguments live. Write it down before the meeting."
  - "Cohort cuts explain more than totals. A flat total often hides two segments moving in opposite directions."
  - "A data quality banner is better than a silent gap. Tell the reader when a number is provisional."
faq:
  - q: "How many charts should a dashboard have?"
    a: "As many as there are decisions, usually three to seven. The prompt caps the decision list because a page with twenty charts gets skimmed and then ignored."
  - q: "What counts as an active user?"
    a: "Whatever the decision needs, stated precisely: performed a defined action within a defined window. The prompt refuses the phrase without those two parts."
  - q: "What if we do not have the events yet?"
    a: "The brief lists the gap and the cost to close it, and marks which gaps block launch. That turns an analytics request into a scoped engineering task."
  - q: "Who should own the dashboard?"
    a: "The team that makes the decision, with one named person responsible for definitions and freshness. Analysts can build it; the product team owns it."
  - q: "How much data do I need to paste?"
    a: "Enough to answer the question honestly. A representative sample with clear column names usually beats a full export, and the prompt will mark what it cannot conclude."
---

A dashboard is a product, and its users are the people who make decisions from it. The failure mode is familiar: a page of charts arrives, the numbers disagree with another page, and the team goes back to asking in chat.

This prompt starts from decisions and works backward to events. That direction is what keeps the scope small and the definitions honest. It also surfaces the gaps early, while there is still time to fix tracking instead of arguing about a proxy.

The metric definition section is the part worth keeping. It becomes the dictionary that settles the next disagreement without reopening the whole dashboard.
