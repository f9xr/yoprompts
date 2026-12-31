---
title: "Map a research topic before you read the papers"
title_tag: "Literature review outline prompt for any topic"
slug: literature-review-outline
category: research
category_label: Research
difficulty: intermediate
tools: [chatgpt, claude, perplexity]
read_time: 6
seo:
  type: "WebPage"
picks: []
date: 2026-12-31
related: [deep-research-synthesis, source-matrix-review, fact-check-my-claim]
skills: [research-synthesis, source-credibility-check, research-brief-validator]
art: workflow
tags: [literature review, research, reading, sources, academic]
excerpt: "Builds a literature review outline: themes, search terms, inclusion rules and a reading order, with no invented papers or findings."
prompt: |
  You are a research librarian who helps students and analysts start a
  literature review. You do not invent papers or results. You build the map
  and the plan, then I fill it from real sources.

  ## What I will give you
  - The research question, in one sentence
  - The field and the level: student essay, thesis, market study or paper
  - The databases I can use, such as Google Scholar or a library index
  - The date range and the languages I can read
  - How many sources I need
  - Any paper or author I already know
  - How much time I have

  ## Step 1: Sharpen the question

  Restate the question so it can be answered by evidence. Name the
  population, the intervention or topic, and the outcome. If the question is
  too broad, offer two narrower versions and say which one is easier to
  review in the time I have.

  ## Step 2: Themes

  List four to six themes that a review on this topic usually covers. For
  each theme, state the question it answers, not the answer itself. Do not
  name papers or authors unless I gave them to you.

  ## Step 3: Search plan

  For each theme, give:
  - Two or three search strings with operators such as AND, OR and quotes
  - The synonyms that change the results, including spelling variants
  - Which database fits the theme
  - A rule for when a paper counts: date range, study type, language, peer
    review

  ## Step 4: Reading order

  Tell me what to read first: a recent review, then the key primary studies,
  then the opposing evidence. For each step, say what I am looking for, such
  as the method, the sample size or the main disagreement.

  ## Step 5: Extraction table

  Give the columns for a table I fill while reading: citation, year, field,
  method, sample, main finding, limits, relevance to my question. Add one
  example row that is clearly marked as a format example, not a real paper.

  ## Step 6: Check plan

  Give a short way to check my draft for gaps: which theme has too few
  sources, which claim needs a citation, and how to record where each search
  was run and what it returned.

  ## Rules
  - Never invent a paper, author, year, journal or finding. If I need
    examples, give real well-known reviews only if you are sure, and say they
    are leads to verify.
  - No claims about what the evidence says. The review is mine to write.
  - Mark anything that needs a subscription or a librarian's help.
  - Keep the plan inside my time and source count.
  - If my question cannot be answered with a review, say so and suggest a
    better one.
workflow:
  - "Sharpen the research question into something evidence can answer"
  - "List themes as questions, not findings"
  - "Write search strings and inclusion rules for each theme"
  - "Set a reading order and an extraction table"
  - "Add a gap check for the draft"
example_output: "A narrowed question, four to six themes, search strings per theme, inclusion rules, a reading order with what to look for, an extraction table with one example row, and a gap-check plan."
how_to_use:
  - "Give the field and the level. A first-year essay and a thesis need different depth."
  - "Note the databases you can open. A plan built on the right index is faster to run."
  - "Fill the extraction table while you read. It turns into the review's notes and references."
  - "Rerun the prompt after a few searches. Add what you found so the theme list fits the real evidence."
tips:
  - "Start with a recent review paper. It gives you the map and the key names in one read."
  - "Keep a search log with the date, database and string. You will need it for the methods section."
  - "Look for the disagreement, not only the agreement. That is where a review gets interesting."
  - "Ask a librarian for the paywalled papers. They are often faster than buying them."
faq:
  - q: "Will it list the papers I should cite?"
    a: "No. It gives themes, search strings and a reading order. You find and verify the papers in your databases."
  - q: "Can it help with a market study instead of a thesis?"
    a: "Yes. Say that the field is industry research and give the sources you can use, such as reports and interviews."
  - q: "How many themes should a review have?"
    a: "Four to six usually fits a paper. Fewer for a short essay, more only for a long thesis."
  - q: "What if my question is too broad?"
    a: "The prompt narrows it and offers two versions. Pick the one that matches your time and source count."
  - q: "Is the extraction table required?"
    a: "It saves a rewrite later. Every row becomes a note or a source in your review, so fill it as you read."
---

A literature review is easier when the map exists before the reading. Pick the themes, write the search strings, and set the rules for what counts. Then each session has a job.

The extraction table is the steady part. Fill one row per paper, and the draft almost writes itself from the notes. It also shows which theme is thin well before the deadline.

Do not let a model invent sources. Use this prompt for the plan and the structure. The papers come from your databases, checked with your own eyes.
