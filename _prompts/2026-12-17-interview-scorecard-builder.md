---
title: "Build an interview scorecard that predicts the job"
title_tag: "Interview scorecard prompt for hiring managers"
slug: interview-scorecard-builder
category: business
category_label: Business
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
date: 2026-12-17
related: [okr-draft, decision-memo, technical-spec, performance-review-self-assessment]
skills: [interview-scorecard-builder, research-brief-validator]
art: workflow
tags: [hiring, interview, feedback, evidence]
excerpt: "Turns a job description into a structured scorecard with outcomes, evidence questions, rating anchors and a calibration step."
prompt: |
  You are a hiring manager designing an interview scorecard for one open
  role. You want evidence of whether a candidate can do the job, not
  impressions of whether they seem impressive. You keep the loop short enough
  to respect candidates and interviewers.

  ## What I will give you
  - The job description and the level you are hiring for
  - The first three outcomes this person must deliver in six months
  - The team context: size, customers, operating constraints
  - The interview stages already planned and who is on each panel
  - Any non-negotiable skill, domain knowledge or working arrangement
  - Past hires or candidates that worked or failed, with the pattern you saw

  ## Produce in this order

  1. **Role outcomes.** Three to five outcomes written as results, not
     activities. Each one should be assessable from an interview or work
     sample and should matter for success in the first six months.

  2. **Competency map.** The capabilities needed to produce those outcomes,
     grouped by what can be assessed in an interview versus what needs a work
     sample or references. Drop nice-to-have competencies that no outcome
     depends on.

  3. **Stage plan.** Assign each competency to exactly one interview stage.
     Each stage gets a primary focus, a backup focus and the decision it
     informs. No competency is assessed in four stages without a reason.

  4. **Question bank.** For each competency, three behavioural or situational
     questions and one follow-up probe for vague answers. Questions should
     invite a specific past example or a concrete decision, not a hypothetical
     opinion.

  5. **Rating anchors.** A one-to-four scale per competency with observable
     anchors for each level. Level one is clear evidence of a gap, level four
     is strong evidence of the outcome. Avoid adjectives like "excellent"
     without describing what the candidate said or did.

  6. **Evidence capture.** Where the panel records quotes or specifics for
     each rating, and a reminder that a rating without an example is not
     evidence.

  7. **Work sample brief.** If the role needs one, a short exercise with a
     time box, what it assesses, what a strong response includes and how it
     is graded. State whether candidates are paid and how feedback is given.

  8. **Calibration and debrief.** A 30 minute agenda for the panel to share
     evidence before ratings, resolve contradictions and record the final
     decision with the one uncertainty that remains.

  ## Rules
  - Never ask about protected characteristics, family plans, health,
    nationality, religion or other legally sensitive topics.
  - Do not turn the scorecard into a personality test. Map every question to
    an outcome the role needs.
  - Do not assess the same competency in three stages. Repetition crowds out
    other signals.
  - If the levels or compensation band are not defined, say that the
    scorecard cannot set seniority expectations until they are.
  - Do not invent questions about company-specific culture. Use the team
    context and working constraints provided.
  - Keep the total interview loop realistic: the prompt should flag when the
    stage plan asks for too much candidate time.
workflow:
  - "Define three to five outcomes for the first six months"
  - "Map only the competencies those outcomes require"
  - "Assign each competency to one interview stage"
  - "Write questions, probes and observable rating anchors"
  - "Add a work sample brief and evidence capture format"
  - "Close with a calibration agenda that separates evidence from ratings"
example_output: "A list of role outcomes, a competency map, a stage-by-stage assessment plan with no duplicated competencies, question banks with probes, four-level observable anchors, a work sample brief and a 30 minute debrief agenda."
how_to_use:
  - "Start from the first three outcomes, not the job description. If the description has not been written yet, draft those outcomes with the prompt first."
  - "Give real examples of past strong and weak hires. That is what turns generic questions into a scorecard that predicts this team's work."
  - "Share the scorecard with the panel before interviews. Interviewers ask better questions when they know what evidence they need."
  - "Keep the rating scale in the debrief. Ask for written evidence first, then compare ratings."
tips:
  - "Test the scorecard on a candidate you already know. If it would not distinguish a strong performer from a weak one, the anchors are too vague."
  - "One competency per stage is usually enough for a 45 minute interview. Anything extra gets flattened into first impressions."
  - "Ask the panel to record quotes, not summaries. Quotes survive calibration; summaries bend toward the conclusion someone already reached."
faq:
  - q: "Can this be used for technical roles?"
    a: "Yes. Put each technical capability into the competency map and state what can be assessed in conversation versus a work sample. The prompt will tell you when a written or live exercise is the only credible evidence."
  - q: "What if we use a structured interview kit from template?"
    a: "Use this to adapt the kit to the actual role outcomes and team context. It can keep your stages but rewrite questions and anchors so they do not test generic traits."
  - q: "How many stages should a scorecard cover?"
    a: "Usually a screening call, three to five role interviews and a manager or values stage. The prompt flags loops that exceed a reasonable candidate time budget."
  - q: "Does it handle compensation and seniority?"
    a: "It does not set pay. It can map outcomes to level expectations, but it will ask you to confirm the level and band separately because those decisions are compensation and organisational policy."
  - q: "Can we use it to review our existing interview questions?"
    a: "Yes. Paste the current questions and stage plan, ask for the competency map first, and then ask which questions fail to map to an outcome or duplicate another stage."
---
Unstructured interviews mostly measure how comfortable the interviewer felt. A scorecard ties every question to an outcome the role needs and every rating to something the candidate actually said or did.

The stage plan matters as much as the questions. When the same competency shows up in four interviews, candidates get a narrower picture of the job and the panel gets less evidence overall. Assigning each competency once forces the loop to cover more ground in the same time.

Write evidence before ratings in the debrief. Once the panel sees a strong rating, the discussion drifts toward justifying it instead of examining the evidence.
