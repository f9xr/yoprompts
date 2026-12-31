---
title: "Cash Runway Plan"
title_tag: "Cash Runway Plan — AI agent skill for Finance"
slug: cash-runway-plan
category: finance
date: 2026-12-31
excerpt: "Builds a 13-week cash plan from real inflows and outflows, shows the runway under three scenarios, and names the week cash runs low."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [cash flow, runway, finance, forecasting, budget]
usage: |
  Build a 13-week cash runway plan.

  Use my current balance, expected inflows, and real outflows with their due
  dates. Show the low point in each of three scenarios and name the actions
  that move it.

  Balance, commitments, and income:
  [paste]
related_skills: [budget-forecast, unit-economics-review, financial-model-review]
skill_file: |
  ---
  name: cash-runway-plan
  description: Build a weekly cash flow and runway plan for a small business or startup from real bank and invoice data. Use when the user asks about runway, cash flow forecasting, 13-week cash plans, how long the money lasts, or when to cut costs before cash runs out.
  ---

  # Cash Runway Plan

  Profit is an opinion. Cash is a date. The plan answers one question: which
  week does the balance go below the safety line?

  ## Workflow

  1. Confirm the starting cash: bank balance today, minus cleared payments
     not yet debited.
  2. List expected inflows by week: invoices with due dates, recurring
     revenue, and only the money that is likely to arrive.
  3. List outflows by week: payroll, rent, software, suppliers, tax, loan
     payments, and one-off costs.
  4. Put due dates on the calendar, not just months. A payment due on the
     29th is in the fourth week, not somewhere in the month.
  5. Build the running balance for 13 weeks.
  6. Repeat under three scenarios: base, late receipts, and a cost change.
  7. Name the lowest week and the size of the gap.
  8. List actions that change the low point, with the week they take effect.

  ## Scenarios

  - Base: invoices paid on time, costs as planned.
  - Late receipts: top customers pay 30 days late, or the largest invoice
    slips a quarter.
  - Stress: base plus one real risk, such as losing the biggest client or a
    price rise you cannot pass on.

  Do not invent a growth rate for the base case. Use the signed and recurring
  amounts the user gave you, and mark anything projected as an assumption.

  ## Rules

  - Collect receipts, not promises. If an inflow is uncertain, put it in a
    separate line.
  - Keep tax and payroll separate from operating costs.
  - Do not average quarterly costs across weeks when the payment lands in one
    week.
  - State the currency and do not convert it silently.
  - Do not give investment, tax, or legal advice. Flag those questions.
  - Say what data is missing, such as the due dates of the three largest
    invoices.

  ## Output

  ```
  Opening cash: [amount], safety line: [amount]

  Week-by-week (13 weeks)
  | Week | Opening | In | Out | Closing | Note |

  Scenarios
  - Base low point: week N, [amount]
  - Late receipts low point: week N, [amount]
  - Stress low point: week N, [amount]

  Actions
  1. Action. Cash effect. Week it lands. Owner.

  Missing data
  - What is needed before the numbers can be trusted.
  ```
---

A runway plan that uses monthly totals hides the week a tax bill and payroll land together. Putting every large payment on its due week is what makes the low point visible.

Three scenarios beat one forecast. The late-receipts case often moves the low point earlier than the stress case, and it is the easier one to plan for.

Pair it with Budget Forecast for the operating plan, or Financial Model Review when the forecast feeds an investor conversation.
