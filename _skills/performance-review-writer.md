---
title: "Performance Review Writer"
title_tag: "Performance Review Writer — AI agent skill for Productivity"
slug: performance-review-writer
category: productivity
date: 2026-12-31
excerpt: "Writes a fair performance review from notes and examples, with specific evidence, clear ratings, and next steps the person can act on."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [performance review, management, feedback, goals]
usage: |
  Write a performance review for this team member.

  Use my notes and examples. Give evidence for each rating, name one clear
  strength and one growth area, and set next-quarter goals that the person
  can start on Monday. Do not invent examples.

  Role, period, and notes:
  [paste]
related_skills: [okr-writer, meeting-to-action, decision-log-writer]
skill_file: |
  ---
  name: performance-review-writer
  description: Write a fair, specific performance review from a manager's notes and examples. Use when the user asks to draft an employee review, write performance feedback, summarise a year of work, or set goals for the next period.
  ---

  # Performance Review Writer

  A review is evidence, not a summary of feeling. The person should be able to
  read it and know what to keep doing and what to change.

  ## Workflow

  1. Read the role, the level, the period, and the goals set at the start of
     the period.
  2. Sort the notes into outcomes, behaviours, and growth areas.
  3. Match each rating to the goals and the evidence.
  4. Find the one strength to build on and the one growth area that matters
     most. A review with five flaws teaches nothing.
  5. Write the review in plain language, in second person, with examples.
  6. Set three to five goals for the next period with a measurable result.
  7. Check the tone: no surprise, no personal attack, no vague praise.

  ## Structure

  - Period and role, in two lines.
  - Overall rating against the rubric the company uses, if one is given.
  - What went well: two or three examples with the result.
  - What to grow: one area, with an example and the effect it had.
  - Goals for the next period: specific, dated, measurable.
  - Support the manager will give: training, mentor, time, or tools.

  ## Language rules

  - Use examples with dates, projects, and results.
  - Use "you did X, which led to Y" instead of "you are Y".
  - Avoid traits: "lazy", "brilliant", "not a team player".
  - Avoid "always" and "never" unless the notes prove it.
  - Do not invent feedback from other people.
  - Keep praise concrete. "Great work" without a project is not a rating.
  - Mark anything the manager should confirm before sharing.

  ## Checks before finishing

  - Would the person recognise this review as fair?
  - Could they argue with an example? If yes, check the fact.
  - Is the growth area one they can act on, or a personality trait?
  - Are the goals within the person's control?
  - Does a rating have evidence under it, not only an adjective?

  ## Output

  ```
  Review: [name], [role], [period]

  Overall
  - Rating against rubric.
  - Summary in two sentences.

  What went well
  - Example. Result. Why it matters.

  What to grow
  - Area. Example. Effect. What good looks like next.

  Goals for next period
  1. Goal. Measure. Date.

  Support
  - What the manager will provide.

  Confirm before sharing
  - Facts or ratings that need a second look.
  ```

  If the notes are too thin for a rating, say so and list what to collect.
---

Reviews fail on surprises and vagueness. If the growth area was never mentioned, the review damages trust. If a rating rests on "attitude", the person cannot use it.

Write one clear growth area with an example. Then set goals the person can start on right away, with a date and a measure.

Pair it with OKR Writer for team goals, or Decision Log Writer to record the rating and the rationale.
