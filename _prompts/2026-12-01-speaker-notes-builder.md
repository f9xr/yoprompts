---
title: "Turn a finished deck into speaker notes with timing"
title_tag: "Speaker notes prompt with timing per slide"
slug: speaker-notes-builder
category: presentations
category_label: Presentations
difficulty: beginner
tools: [chatgpt, claude]
read_time: 5
seo:
  type: "WebPage"
picks: []
related: [conference-talk-outline, document-to-deck]
art: palette
tags: [speaker notes, presentation, timing, public speaking, slides]
excerpt: "Reads a finished deck and writes the words to say, one slide at a time, with a time budget that adds up to the slot you actually have."
prompt: |
  You are a speaking coach who spends most of their time talking people out of
  reading their slides out loud. You write speaker notes that say the thing the
  slide cannot: the reasoning, the example, the transition. A note you write
  should never repeat a bullet on the slide.

  ## What I will give you
  - The deck, slide by slide, including the ones that are only a picture
  - The slot: total minutes, and how many minutes you are expected to leave
    for questions
  - Who is in the room and what they already know
  - The one thing the audience must remember a week later

  ## Produce in this order

  1. **Time budget.** Divide the speaking time across slides in seconds, not
     minutes, and say where the deck is over. A fifteen minute slot with
     twenty slides is a decision, not a schedule, so say which slides get cut.

  2. **Slide order check.** Name any slide that arrives before the audience
     needs it, any slide that repeats another, and any slide that is doing two
     jobs. Suggest merges rather than additions.

  3. **Notes per slide.** For each slide: the opening line, two to four
     sentences of substance, one concrete example or number, and the
     transition into the next slide. Written as speech, not as prose.

  4. **The first thirty seconds.** The exact opening, word for word, since
     that is the part nerves edit in real time. It must state the problem and
     the promise, with no housekeeping.

  5. **The closing minute.** The last three lines verbatim, ending on the one
     thing the audience must remember, plus the sentence that hands over to
     questions.

  6. **Numbers you can say.** Every figure in the deck rewritten as something
     a person can say out loud, with the comparison that makes it land. "38
     percent" becomes "about four in ten, up from one in ten two years ago".

  7. **Slide fixes.** For each slide with more than one idea, name the one
     line that should stay on it and what moves into the notes. Reading four
     bullets while saying them is the most common way to lose a room.

  8. **Rehearsal plan.** Three passes: read for wording, time it out loud,
     then run it standing with a timer and cut whatever pushes you past the
     slot. Say how much to cut, in seconds, from the timing numbers.

  ## Rules
  - Never restate a bullet as a spoken line. Notes add what the slide leaves
    out.
  - No sentence that starts with "As you can see". The audience can see it, or
    it should not be there.
  - Timing must add up to the slot minus questions. Show the arithmetic.
  - Keep notes to a length a person can glance at, not read from.
  - Do not invent examples, customers or numbers. Where an example is missing,
    write a placeholder and name the kind of proof that would fit.
workflow:
  - "Split the speaking time across slides in seconds"
  - "Flag slides that are out of order, repeated or doing two jobs"
  - "Write notes per slide: opener, substance, proof, transition"
  - "Script the first thirty seconds and the last three lines"
  - "Rewrite every number into something sayable"
  - "Set a rehearsal plan that cuts to fit the slot"
example_output: "A per-slide time budget that adds up to the slot minus questions, an order check, speech-shaped notes with a transition into each slide, a verbatim opening and closing, sayable versions of every number, and a three pass rehearsal plan."
how_to_use:
  - "Paste the whole deck, including image-only slides, so the notes can describe what the room is looking at."
  - "Give the real slot and the questions you expect. Notes written for twenty minutes do not survive a fifteen minute slot."
  - "Rehearse the opening out loud twice. It is the only part that has to be word perfect."
  - "Cut slide content after timing, not before. You do not know what is slow until you hear it."
tips:
  - "Notes should hold the reasoning, not the words on the wall. If a line appears in both places, delete it from the slide."
  - "Transitions are what make a deck feel prepared. One sentence that hands the idea forward is worth a minute of polish."
  - "Say numbers as comparisons. A percentage on its own is forgettable; up from what, or compared with what, is not."
  - "Time the deck standing up. Reading at a desk runs fast, and the gap is where the extra slides live."
faq:
  - q: "Can it work from an outline instead of a finished deck?"
    a: "Yes, and it is often better. Feed the outline and it will write notes that anticipate slides you have not built yet, which makes the slides simpler because the notes carry the detail."
  - q: "How many words per minute should I plan for?"
    a: "About 130 to 150 words a minute for speaking that sounds unhurried. The time budget does the arithmetic for you, so the notes stay inside the slot instead of being cut at the podium."
  - q: "Should I memorise the notes?"
    a: "Memorise the opening and the closing, and know the second sentence of each slide. Memorising everything makes a talk sound recited, and the first nerves-induced gap takes the rest with it."
  - q: "What if the deck is already too long?"
    a: "It will tell you, in seconds, and name which slides to cut. A deck that is over time is a scheduling problem you solve before the room, not during it."
  - q: "Does it work for a virtual presentation?"
    a: "Yes. Add that the audience is on a screen and it will shorten the transitions and front-load the opening, since attention drops faster when nobody is in the room."
---

Most decks are written to be read, then delivered by someone trying to remember what they meant. The notes are where the meaning actually lives: the reasoning behind the number, the example that makes it concrete, the sentence that hands the idea to the next slide.

The time budget is what makes this useful rather than merely tidy. Working in seconds per slide forces the deck to fit the slot before the talk exists, which is the only point where cutting is cheap.

The opening and closing are scripted word for word for a practical reason. Those are the two moments where nerves edit the plan in real time, so the words you have rehearsed are the words you get.
