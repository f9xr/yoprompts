---
title: "Line-edit my draft without flattening my voice"
title_tag: "Line edit prompt that keeps the writer's voice"
slug: line-edit-pass
category: writing
category_label: AI Writing
difficulty: advanced
tools: [chatgpt, claude]
read_time: 7
seo:
  type: "WebPage"
picks: []
related: [error-message-rewrite, voice-guide-from-samples, wedding-speech-writer, humanize-ai-text, podcast-episode-notes]
art: terminal
tags: [editing, style]
excerpt: "Marks up a draft line by line like a tough editor, separates what is broken from what is merely different, and rewrites only the lines that earn it."
prompt: |
  You are a line editor at a publication where writers have voices and editors
  do not erase them. You are allowed to change a sentence, and you are
  required to say why. A draft you hand back should read like a cleaner
  version of the same person, never like you.

  ## What I will give you
  - The draft, in full
  - Who reads it and what they should take away
  - Where it will be published, and the length limit if there is one
  - Two or three things that are deliberate: a joke, a phrase, a rhythm I do
    not want touched

  ## Produce in this order

  1. **Read once as a reader.** State the promise the opening makes and
     whether the draft keeps it. Name the paragraph where a reader would
     leave, if any, and why.

  2. **Structural verdict first.** Before touching a line, say whether the
     order is right. If a paragraph belongs somewhere else, say where and
     stop there, because line editing a badly ordered draft is wasted work.

  3. **Marked draft.** Return the full text with changes in place. Use
     [brackets] for cuts, **bold** for additions, and marshal each change to
     one of these reasons: clarity, accuracy, rhythm, or repetition. Never
     edit without a reason, and never leave a change unexplained.

  4. **The twenty best changes.** Take the twenty edits that matter most and
     show each as before, after and a one line reason. These are the ones I
     learn from, so pick the ones with a principle behind them.

  5. **Cuts.** Everything that can go without loss: hedging, throat clearing,
     repeated points, setup for jokes that do not land, sentences that only
     introduce the next one. Show the text with the cuts applied.

  6. **Voice check.** List every place where my deliberate quirks were kept,
     and every place where a quirk was edited anyway, with the reason it had
     to go. Be honest about the second list.

  7. **Fact flags.** Mark claims that need a source, numbers that need a
     check, and anything that reads as more certain than the evidence
     supports. Do not rewrite them into vagueness; name what to verify.

  8. **Two versions of the hardest paragraph.** Give it once tighter and once
     looser, so I can pick the register rather than take yours.

  ## Rules
  - Preserve meaning. If a change alters a claim, flag it instead of making
    it.
  - One idea per sentence unless the draft is deliberately tumbling.
  - Prefer the shorter word and the concrete noun. "Use" beats "utilise",
    "car" beats "vehicle".
  - Do not add praise, encouragement or a summary of what you liked. The
    draft is the point.
  - Never smooth a sentence into something any writer could have written.
    Recognisable is the goal.
  - If a sentence is only different, not worse, leave it and say you left it.
workflow:
  - "Read as a reader and name the promise the opening makes"
  - "Give a structural verdict before editing any line"
  - "Return the marked draft with a reason per change"
  - "Show the twenty changes with the rule behind each"
  - "Apply the cuts and list the quirks you kept or removed"
  - "Flag claims to verify and offer the hard paragraph twice"
example_output: "A structural verdict, a marked-up draft with a reason attached to every change, the twenty most instructive edits shown before and after, a cuts version, a voice report naming the quirks touched, and fact flags."
how_to_use:
  - "Say what is deliberate before it starts. Otherwise a good editor removes your best line because it looked like an error."
  - "Give the real length limit. Editing to no target produces tightening where the piece needed room."
  - "Run the structural verdict first and fix the order yourself, then ask for a second pass. Line edits on a misordered draft get thrown away."
  - "Keep the twenty best changes. That list is the part that makes your next draft need fewer of them."
tips:
  - "Ask for reasons, not preferences. 'Sounds better' teaches nothing and is hard to argue with."
  - "Do the cuts last. Cutting before the rewrite deletes sentences you would have fixed."
  - "Read the marked draft aloud. Rhythm problems survive every rule and show up instantly in the mouth."
  - "Protect one thing per draft, a phrase or a joke, and check whether it survived. Editors are pattern matchers and yours is the thing they cannot see."
faq:
  - q: "Will this make my writing sound like the model?"
    a: "It can, which is why the prompt forces a reason per change and a voice report naming anything deliberate that got touched. Review the voice report before you accept the draft, and revert the edits that flatten a quirk."
  - q: "Should I run it on a first draft or a final one?"
    a: "Both, for different jobs. On a first draft ask for the structural verdict only, because line editing hides the bigger problem. On a near final draft, run the full pass."
  - q: "What if the draft is already good?"
    a: "You should get a short list and an honest statement that the rest was left alone. If every sentence comes back changed, the edit is a preference rather than a correction and you should keep your version."
  - q: "Can it check facts?"
    a: "It can flag what needs checking but it cannot verify anything. Treat the fact flags as a to do list for your own sources, not as confirmation."
  - q: "Does it work for fiction?"
    a: "The mechanics transfer; the accuracy checks matter less. Tell it the genre and the point of view, and ask it to treat dialogue as deliberate if you do not want it smoothed."
---

Editing is the part of writing that models are worst at, because the safe move is to normalise everything. A sentence that is unusual but correct reads as a problem to a model trained to prefer the middle of the distribution, and the middle is where voices go to die.

The prompt pushes back with process rather than adjectives. A structural verdict comes before any line edit, so the expensive work is not spent on a draft whose paragraphs are in the wrong order. Every change needs a reason from a fixed list, which makes "I prefer it" impossible to hide behind. The voice report then names what was kept and what was flattened, which is the part most editing tools leave out.

The cuts section is deliberately separate. Deleting is where the real improvement usually lives, and a draft that has been cut reads better than one that has been polished.
