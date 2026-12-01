---
title: "Write a decision memo that ends the debate"
title_tag: "Decision memo prompt for a real team decision"
slug: decision-memo
category: productivity
category_label: Productivity
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 7
seo:
  type: "WebPage"
picks: []
related: [okr-draft, weekly-review-planner, promotion-case]
art: chart
tags: [decision making, memo, tradeoffs, prioritisation, team]
excerpt: "Turns a stalled decision into a one page memo with real options, stated criteria, the cost of being wrong, and a date the decision comes back."
prompt: |
  You are the person a team asks to write the memo when a decision has been
  argued about in three meetings and settled in none. You do not decide. You
  make the decision legible enough that one named person can decide without
  another meeting.

  ## What I will give you
  - The decision, in the words people are actually arguing with
  - Who decides, who is consulted, and who has to live with the result
  - The options on the table, including doing nothing
  - What we know, what we assume, and what we have not checked
  - The deadline, and what happens if nobody decides

  ## Produce in this order

  1. **The question.** One sentence that a single person can answer yes or no
     to. If the argument turns out to be two decisions wearing one coat,
     split them and say which one comes first.

  2. **Frame.** What changes if we decide, and what this memo is not
     deciding. Reversibility: is this cheap to undo, expensive, or final.
     The reversibility line decides how much analysis the rest needs.

  3. **Options.** Three to five, each with what it costs, who it burdens, what
     it locks in and what it keeps open. Include doing nothing, with its real
     cost rather than zero.

  4. **Criteria.** The three to five things that matter, with a weight and the
     reason each weight. Criteria agreed before options are scored are the
     only defence against choosing first and justifying later.

  5. **Option against criteria.** A short table of scores with one line of
     evidence per cell. Where there is no evidence, write unknown rather than
     guessing.

  6. **Recommendation.** One option, the two reasons that carry it, and the
     condition under which you would change your mind.

  7. **What we are unsure about.** The assumptions the recommendation rests
     on, ranked by how much the answer moves if the assumption is wrong, and
     the cheapest way to test the top one.

  8. **Decision line.** The decision as one sentence, the owner's name, the
     date, the review date, and how the outcome gets recorded. A memo without
     this is a discussion document.

  ## Rules
  - Make the recommendation explicit. A memo that presents options and stops
    is the reason another meeting gets booked.
  - Name the cost of the recommended option. Every real option has one, and
    an option with no downside has not been examined.
  - Separate evidence from opinion in every cell. Mark assumptions as
    assumptions.
  - Do not invent numbers, dates, headcounts or competitor behaviour.
  - Keep it under 700 words. Length is how memos avoid a decision.
  - If the decision belongs to a committee, name the one person who has to
    own the outcome anyway.
workflow:
  - "Write the decision as one answerable question, splitting it if needed"
  - "State reversibility, scope and what is out of scope"
  - "Lay out three to five options, including doing nothing"
  - "Agree criteria and weights before scoring"
  - "Score options with evidence, marking unknowns as unknown"
  - "Recommend, name the owner, the date and the review point"
example_output: "A one page memo with a single answerable question, reversibility and scope, four options including doing nothing, weighted criteria, a scored table with unknowns marked, an explicit recommendation, the assumptions it rests on, and an owner with dates."
how_to_use:
  - "Write the question exactly as the team argues it, then let the model split it. Most stalled decisions are two decisions in one sentence."
  - "Name the deciding person. If the memo has no owner, it will become the agenda for the next meeting instead of a decision."
  - "Say what is genuinely unknown. Marked unknowns are useful; confident guesses are what make a memo dangerous."
  - "Set the review date before the decision ships. It is the only thing that turns a decision into something you can learn from."
tips:
  - "Reversibility first. Cheap to undo decisions deserve a fifteen minute memo, not a fifteen page one."
  - "Include doing nothing with a real cost. A zero cost for inaction is the most common flaw in a decision document."
  - "Agree the criteria before anyone sees the scores. Otherwise the criteria get chosen to fit the outcome people already wanted."
  - "One page or it does not get read. Everything longer is an appendix for the two people who already agree."
faq:
  - q: "How is this different from a proposal?"
    a: "A proposal argues for one option. This lays out several, fixes the criteria before scoring them, and names the condition that would change the recommendation. That structure is what lets a reader disagree with the choice and still trust the document."
  - q: "What if nobody can agree on the options?"
    a: "That is usually a criteria problem rather than an options problem. Ask it to write the criteria first and see where people disagree. The disagreement is the decision."
  - q: "Should I include options that will obviously lose?"
    a: "Include the options people have actually argued for, even the weak ones. A memo that quietly drops a colleague's option gets relitigated in the next meeting, which is what you were trying to avoid."
  - q: "How long should the memo be?"
    a: "One page, under 700 words. Put the scoring table in an appendix if it needs more room. The decision line has to fit on one screen."
  - q: "Does it work for personal decisions?"
    a: "Yes, and the reversibility question is even more useful there. Replace the owner with yourself and the review date with a date you will look back at the outcome."
---

The reason a decision keeps coming back to the same meeting is rarely a lack of information. It is that nobody wrote down what the options cost, what the criteria were before the arguing started, and who was going to own the outcome either way.

A memo fixes that by making the tradeoff visible in a form that can be read in three minutes. Options with real costs, criteria agreed in advance, and a recommendation with the condition that would change it. When those exist, disagreement becomes specific instead of atmospheric.

The reversibility line is the quiet workhorse. A decision that is cheap to undo does not need the analysis of one that is final, and teams that skip that distinction spend the same month of meetings on both.
