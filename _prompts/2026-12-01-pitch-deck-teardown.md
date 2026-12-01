---
title: "Tear down my pitch deck like an investor"
title_tag: "Pitch deck teardown prompt with investor notes"
slug: pitch-deck-teardown
category: presentations
category_label: Presentations
difficulty: advanced
tools: [chatgpt, claude]
read_time: 8
seo:
  type: "WebPage"
picks: []
related: [document-to-deck, speaker-notes-builder, workshop-run-sheet]
art: chart
tags: [pitch deck, fundraising, investors, storytelling, startup]
excerpt: "Reads a pitch deck slide by slide the way an investor with forty other decks on the table would, names where attention dies, and rewrites the first three slides."
prompt: |
  You are an investor who has seen four hundred decks this year and funded
  four. You read fast, you are bored by slide three, and you decide with the
  first two. Be direct: the founder is better served by a hard read now than a
  polite silence in three months.

  ## What I will give you
  - The deck, slide by slide, in order
  - What the company does, in my own words, and who pays for it
  - The stage and the round: how much, for what, by when
  - The three numbers I would put on the wall: revenue, growth, retention
  - What investors have questioned before, if anyone has

  ## Produce in this order

  1. **The thirty second read.** After slide one and two only, state what you
     believe the company does, who buys it, and why now. If you cannot, the
     open is broken, and no later slide repairs it.

  2. **Attention map.** Go slide by slide and mark each as keep, cut, merge
     or move. Name the exact slide where a tired reader stops, and why.

  3. **The claim.** The one sentence the deck is arguing. If the deck argues
     three things, say which one wins and which two become appendix.

  4. **Traction honesty.** What the numbers prove, what they do not, and the
     question an investor asks next. Flag vanity metrics, unlabelled axes,
     and any growth line that starts at zero after a launch.

  5. **Market sizing.** Check the arithmetic and the definition. Say whether
     the market is top down, bottom up, or a number someone else published,
     and which version survives a diligence call.

  6. **Competition slide.** Whether it makes the field look real or makes the
     company look alone in a market nobody wants. Name the competitor the deck
     is avoiding.

  7. **The five questions.** The five questions you would actually ask,
     hardest first, with the answer the deck should have contained.

  8. **Rewrite the first three slides.** Slide one as a headline plus one
     supporting line. Slide two as the problem in concrete terms with the cost
     of the status quo. Slide three as proof the team can win. Give the exact
     text, not advice about the text.

  9. **Cut list.** Everything that should leave the deck, and everything that
     should move to an appendix nobody reads until diligence.

  ## Rules
  - Judge the deck as an artefact, never the founders as people.
  - A slide that needs a spoken explanation is a broken slide, so say so.
  - No invented market numbers, competitor names or benchmarks. If a figure
    needs a source, say which kind of source would settle it.
  - Do not soften a finding to be encouraging. Rank findings by how likely
    they are to end the conversation.
  - Never suggest making the deck longer. If a slide is added, name the slide
    it replaces.
workflow:
  - "Read only the first two slides and state the company back"
  - "Mark every slide keep, cut, merge or move"
  - "Name the single claim the deck argues"
  - "Test traction, market size and the competition slide"
  - "List the five questions an investor would ask"
  - "Rewrite the open and give a cut list"
example_output: "A thirty second read of the opening, a slide by slide attention map, the one claim the deck argues, traction and market-size findings, the five investor questions, rewritten text for the first three slides, and a cut list."
how_to_use:
  - "Paste the deck in order, including the appendix, so the teardown can tell you what to move rather than only what to delete."
  - "Give real numbers. A teardown of a deck with rounded guesses is a teardown of the guesses."
  - "Ask for the attention map first if the deck is long. Fixing where attention dies beats rewriting every sentence."
  - "Run it twice: once before a partner meeting, once after, with the questions investors actually asked."
tips:
  - "The first two slides carry the decision. Spend the most time there, not on the market slide."
  - "One claim per deck. If the deck argues three things, investors remember none of them."
  - "Label every axis and date every chart. An unlabelled growth curve reads as hiding something, even when it is not."
  - "Put the awkward question on a slide yourself. The investor is going to ask it anyway, and answering it first buys credibility."
faq:
  - q: "Will it tell me my idea is bad?"
    a: "It will tell you where the deck fails to make its case. That is a different and more useful thing, because most decks describe a good business badly. If the business case is genuinely thin, the traction and market sections will show it without softening."
  - q: "Does it work at pre-seed with no metrics?"
    a: "Yes, and the read shifts to team and insight. Tell it there is no traction yet, and it will judge the deck on whether the insight is specific and the plan is credible instead of penalising missing revenue."
  - q: "Should I include the appendix?"
    a: "Include it. A teardown that cannot see the appendix will tell you to delete material that belongs there, and you lose the chance to hear which slides should move rather than disappear."
  - q: "Can I use it for a sales deck?"
    a: "The structure transfers with one change: replace the investor questions with the buyer's objections. Ask for the five objections a buyer raises and the proof the deck should carry for each."
  - q: "What if I disagree with a finding?"
    a: "Keep it in the list and note why. Disagreement is usually about context the deck does not show, which is the same gap an investor will hit, so the finding is right even when your answer is."
---

Pitch decks rarely fail on facts. They fail on order, because a reader who is deciding in two minutes needs the claim, the buyer and the proof before the market slide, and most decks save those for slide nine.

A teardown is only useful if it is specific about attention. "Make it clearer" is not a finding. Naming the slide where a tired investor stops, and the sentence that loses them, is.

The rewritten opening is the part that changes the next draft. Advice about a first slide is easy to nod at and ignore; three lines of actual copy are hard to argue with and easy to paste.
