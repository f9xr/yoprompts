---
title: "Interview Scorecard Builder"
title_tag: "Interview Scorecard Builder - AI agent skill"
slug: interview-scorecard-builder
category: business
date: 2026-12-17
excerpt: "Builds a structured interview scorecard with role outcomes, one stage per competency, observable rating anchors and a calibration debrief."
creator: "F9XR Team"
license: "MIT"
version: "1.0.0"
tags: [hiring, interview, feedback, evidence]
usage: |
  Build an interview scorecard for this role.

  Start from the three outcomes the person must deliver in six months, map
  only the competencies those need, assign each to one interview stage, and
  write questions with a probe and four-level rating anchors.

  Role, level and team:
  [describe]

  Outcomes for the first six months:
  [list]

  Existing stages and panel:
  [describe]
related_skills: [prd-writer, research-brief-validator, okr-writer]
skill_file: |
  ---
  name: interview-scorecard-builder
  description: Build an interview scorecard from role outcomes, with a competency map, stage plan, behavioural questions, probes and observable rating anchors. Use when a hiring manager needs structured interviews, a scorecard, or a debrief plan for a role.
  ---

  # Interview Scorecard Builder

  An interview should collect evidence of whether a person can deliver the
  outcomes the role needs. A scorecard makes every question and every rating
  answer to one of those outcomes.

  ## Inputs

  Ask for or confirm:

  - Role, level and team context
  - Three to five outcomes expected in the first six months
  - Interview stages already planned and who is on each panel
  - Non-negotiable skills or domain knowledge
  - Patterns from past hires or candidates who succeeded or struggled
  - Total candidate time the company is willing to ask for

  If outcomes are missing, draft them from the job description and ask the
  hiring manager to confirm before designing questions.

  ## Workflow

  1. Write outcomes as results in the role, not activities. Each must be
     assessable through interview evidence or a work sample.
  2. Derive the competencies required to produce those outcomes. Drop
     nice-to-have traits that no outcome depends on.
  3. Split competencies by assessment method: interview, work sample or
     reference. Assign each interview competency to exactly one stage.
  4. For each competency, write three questions that ask for a specific past
     example or decision, plus one probe for vague answers.
  5. Write four observable rating anchors per competency. Level four is
     strong evidence of the outcome, level one is clear evidence of a gap.
  6. If a work sample is needed, define the time box, what it measures,
     grading criteria and candidate feedback.
  7. Design a debrief agenda that collects evidence before ratings and
     records the remaining uncertainty.
  8. Check the whole loop for legal sensitivity, duplicated competencies
     and excessive candidate time.

  ## Output format

  ```
  Role outcomes
  1. ...

  Competency map
  | Competency | Outcome supported | Assessed by | Stage |
  | ... | ... | interview / sample / reference | ... |

  Stage plan
  ### Stage name (duration, panel)
  - focus competency:
  - backup competency:
  - decision informed:

  Question bank
  ### Competency
  - Q: ...
    Probe: ...
  - ...

  Rating anchors
  | Level | Observable evidence |
  | 1 | ... |

  Work sample (if needed)
  - task:
  - time box:
  - grading:

  Debrief agenda
  - ...
  ```

  ## Rules

  - Never include questions about protected characteristics, family plans,
    health, nationality or religion.
  - Do not assess one competency in several stages without a stated reason.
  - Anchors must describe what the candidate said or did. Avoid labels like
    "great culture fit".
  - Keep total candidate time realistic. Flag loops that exceed the stated
    budget.
  - Do not set compensation or seniority policy. Ask the user to confirm
    level and band separately.
  - Record evidence before rating in the debrief. Ratings are conclusions,
    not evidence.
  - Base questions on the supplied team context, not invented company culture.
---

Unstructured interviews mostly measure how confident a panel feels about a
candidate. A scorecard narrows that to observable evidence tied to the work
the role actually needs in its first six months.

The stage plan prevents the common failure where four interviewers test the
same strength. Assigning each competency to one stage spreads coverage and
keeps the loop respectful of candidate time.

Pair it with Research Brief Validator when designing work samples that need
fair grading, or PRD Writer when the role outcomes themselves still need
sharpening.
