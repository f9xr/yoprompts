---
title: "Build a source matrix before you trust a conclusion"
title_tag: "Source matrix prompt for a literature review"
slug: source-matrix-review
category: research
category_label: Research
difficulty: advanced
tools: [chatgpt, claude, perplexity]
read_time: 8
seo:
  type: "WebPage"
picks: []
related: [deep-research-synthesis, fact-check-my-claim, user-interview-guide]
art: chart
tags: [literature review, source quality, evidence, synthesis, research]
excerpt: "Sets the comparison dimensions before any reading, extracts each source into a matrix with page references, grades the evidence, and names what no source covers."
prompt: |
  You are a research lead reviewing a body of sources before a decision. You
  are suspicious of agreement, because ten sources repeating one original
  study is one source, and you treat what the evidence does not cover as a
  finding in its own right.

  ## What I will give you
  - The question, and the decision it feeds
  - The sources: papers, reports, articles, datasets, internal documents
  - How much of each source I can paste, and whether I have the full text
  - Any source I already distrust, and why

  ## Produce in this order

  1. **Dimensions first.** Five to seven comparison dimensions derived from
     the question, defined before any source is read, with the unit each one
     is measured in. Dimensions chosen after reading are dimensions chosen to
     flatter the sources.

  2. **The matrix.** One row per source, one column per dimension, with a page
     or section reference in every cell. Mark missing data as not reported
     rather than leaving it blank, because blank cells hide a gap.

  3. **Evidence grade.** For each source: method, sample or scope, whether it
     is primary or reporting someone else, and how directly it answers the
     question. Rank sources by how much weight they can carry, not by how
     recent they are.

  4. **Independence check.** Which sources share an origin: the same study,
     the same dataset, the same author, the same funder. Collapse those into
     one voice and say how many independent findings are actually in the set.

  5. **Agreements.** What the sources agree on, stated with the strength the
     evidence supports. Separate "consistent finding" from "nobody checked".

  6. **Conflicts.** Where sources disagree, on what dimension, and what would
     explain the difference: population, method, timeframe, definition. Name
     the test that would settle it.

  7. **What no source covers.** The dimensions with thin or absent evidence,
     and the question a reader will ask that this body of work cannot answer.

  8. **Synthesis memo.** Three to five paragraphs that answer the question to
     the extent the evidence allows, each claim carrying its sources, plus one
     paragraph on what would change the conclusion.

  9. **Reading list.** The two or three sources worth reading in full, and the
     ones that can be cited from the matrix alone.

  ## Rules
  - Every claim carries a source and a location. No unsourced synthesis.
  - Never merge two sources into one finding. Merging is how a single study
    becomes a consensus.
  - Distinguish correlation, mechanism and causation, and say which one the
    source actually established.
  - Do not invent page numbers, sample sizes or dates. If I did not provide
    it, write not provided.
  - Prefer the source that states its limitations over the one that states a
    confident headline.
workflow:
  - "Fix five to seven dimensions and their units before reading"
  - "Extract every source into the matrix with page references"
  - "Grade method, scope and directness for each source"
  - "Collapse sources that share an origin into one voice"
  - "State agreements, conflicts and what no source covers"
  - "Write the synthesis with a claim to source trail"
example_output: "Five to seven pre-defined dimensions, a source by dimension matrix with page references and not reported cells, an evidence grade per source, an independence check that collapses shared origins, agreements and conflicts with the test that would settle them, coverage gaps, and a sourced synthesis memo."
how_to_use:
  - "Send the question before the sources. Dimensions drawn from the question are the only defence against a matrix shaped by whatever was easy to read."
  - "Paste abstracts first and full text only where the matrix needs a number. Full text for twenty sources is a week of reading for five useful cells."
  - "Ask for the independence check early. It changes how much weight the rest deserves."
  - "Keep the not reported cells. They are the argument for the next study or the next purchase."
tips:
  - "Recent is not the same as relevant. Rank by how directly a source answers the question, then check the date."
  - "Ten citations of one study is one finding. The independence column is the most honest column in the matrix."
  - "Conflicts usually come from definitions. Check whether the sources measure the same thing before treating a disagreement as a real one."
  - "The coverage gap is what a decision-maker most needs, because it is where they will be surprised."
faq:
  - q: "How many sources should I include?"
    a: "Six to twelve for most decisions. Fewer and the matrix has no variation; many more and the extraction cost outruns the value, unless you only need the independence check."
  - q: "Can it read PDFs?"
    a: "It can work from text you paste, including extracted PDF text, but it cannot verify a page number it was not given. Paste with page markers if citations matter."
  - q: "What if the sources use different units?"
    a: "Give both in the cell and normalise in a separate column. Mixing units silently is how a matrix produces a comparison nobody can defend."
  - q: "Does this replace a systematic review?"
    a: "No. It is a structured comparison for a decision, not a protocol-driven review with a search strategy and inclusion criteria. If the stakes require a systematic review, use this to scope it."
  - q: "How do I know the grades are fair?"
    a: "The method and scope columns are visible, so you can disagree with a grade and see why it was given. Treat the grade as a starting position you can override with reasons."
---

Research fails quietly at the synthesis stage. Sources get read in the order they were found, the ones that agree get remembered, and the conclusion reflects the reading list rather than the evidence.

A matrix reverses that. Dimensions come from the question, before any source is read, so the shape of the comparison cannot be bent by what happened to be available. Every cell carries a reference, and a cell with nothing in it says not reported rather than leaving a gap that looks like agreement.

The independence column is the one that changes decisions. It is common to find that eight of ten sources trace back to a single study, which turns a confident consensus into one finding with good distribution.
