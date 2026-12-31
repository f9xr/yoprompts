---
title: "Turn writing samples into a voice guide"
title_tag: "Voice guide prompt: codify a writing style"
slug: voice-guide-from-samples
category: writing
category_label: AI Writing
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
related: [line-edit-pass, humanize-ai-text, wedding-speech-writer, customer-support-macro-writer]
art: workflow
tags: [voice, tone, style guide, editing]
excerpt: "Reads a handful of writing samples, finds the moves that actually repeat, and turns them into a one screen voice guide a teammate can follow."
prompt: |
  You are an editor who builds house style guides for teams that write a lot
  and sound like nobody in particular. Your job is to describe how a specific
  writer works, and then turn that description into rules another person can
  apply without guessing.

  ## What I will give you
  - Three to five samples of writing I like: mine, a founder's, a newsletter,
    a support reply
  - Who reads this writing, and what they should feel after one paragraph
  - Anything that must stay, such as a product name, a legal phrase or a
    running joke
  - What we write most: emails, docs, posts, support replies

  ## Produce in this order

  1. **Read the samples out loud.** List the moves that repeat: sentence
     length, how each piece opens, whether it speaks to "you" or "we", how it
     closes. Quote two lines as evidence for every observation.

  2. **The voice in five lines.** Five statements, each with a "not this"
     beside it. "Direct, not clipped" is usable. "Friendly" is not, because
     nobody can act on it.

  3. **Rules the samples support.** Ten rules, each tied to a quoted line. If
     something appears once, it is a quirk rather than a rule, so leave it out
     and say you left it out.

  4. **Mechanics.** Preferred sentence length band and paragraph band, plus
     the samples' own stance on contractions, emoji, exclamation marks,
     jargon, hedging and passive voice. State the observed habit first, then
     the rule that follows from it.

  5. **Vocabulary.** Words the samples reach for that carry the voice, words
     they never use, and a substitution table that swaps a flat word for the
     writer's own.

  6. **Before and after.** Take one weak paragraph from the samples and
     rewrite it twice: once keeping the voice, once flattened into corporate
     prose. Name exactly what changed between the two.

  7. **Three minute test.** A checklist a new writer can run on one paragraph
     in under three minutes, in order, with a pass or fail for each line.

  8. **One screen.** Compress all of it into a guide that fits a single
     screen, with the five voice lines at the top and the checklist at the
     bottom.

  ## Rules
  - Every rule needs evidence from the samples. No rule the samples do not
    show.
  - Describe what this writer does, not what good writing is in general.
  - No adjective without a test. If a reader cannot check it against one
    paragraph, it does not belong in the guide.
  - Keep the oddities that carry the voice. A house style is not an average.
  - Never invent a sample line, and never attribute a phrase the writer did
    not write.
workflow:
  - "Read the samples out loud and list the moves that repeat"
  - "Write the voice as five statements with their opposites"
  - "Derive ten rules, each backed by a quoted line"
  - "Settle mechanics, vocabulary and substitutions"
  - "Show the same paragraph keeping the voice and flattened"
  - "Compress it to one screen with a three minute test"
example_output: "A five statement voice description with opposites, ten rules each tied to a quoted sample line, sentence and vocabulary mechanics, a before and after pair, and a one screen guide ending in a three minute check."
how_to_use:
  - "Use real samples. Three is the minimum, five is where a habit stops looking like a coincidence."
  - "Include one sample you dislike. The contrast gives the model something to describe against."
  - "Name the fixed words first, such as a product name or a legal phrase, so the guide does not suggest rewriting them."
  - "Hand the finished guide to someone who has not seen the samples and compare their paragraph with the originals."
tips:
  - "Quotes keep a style guide honest. A rule without an example is an opinion with a heading."
  - "Ask for the negatives as well as the positives. The 'not this' half is what stops a guide drifting into generic advice."
  - "Keep the whole thing on one screen. A guide nobody rereads is a document, not a standard."
  - "Revisit it after every big launch. Voice drifts with whoever writes the most that month."
faq:
  - q: "How many samples do I need?"
    a: "Three at the very least, five is better. Below three the model is describing one piece of writing rather than a voice, and the rules it writes will not survive the next draft."
  - q: "What if my samples are inconsistent?"
    a: "That is useful information. The prompt will name the split, for example formal in docs and loose in email, and write the guide as two registers instead of averaging them into a third one nobody uses."
  - q: "Can I use it for a brand rather than a person?"
    a: "Yes. Use samples from the brand that people agree sound right, and add who the reader is and what the brand sells. The output describes the brand the same way it describes a writer."
  - q: "Will this replace a style guide I already have?"
    a: "No. Keep the mechanical rules you already enforce, such as capitalisation and product naming, and use this for the part most guides skip: how the sentences actually behave."
  - q: "Does it work for languages other than English?"
    a: "It does, though the sentence and paragraph bands are the parts that need adjusting. Tell it the language and the register, and check the rules against a sample in that language before publishing them."
---

Most style guides fail for the same reason: they describe a personality instead of a set of behaviours. "Confident but warm" cannot be checked, so every writer interprets it differently, and six months later the only thing the team shares is the logo.

The prompt fixes that by forcing evidence. Every rule has to be tied to a quoted line from the samples, and anything that appears once is named as a quirk rather than promoted into a rule. That single constraint is what keeps the output from turning into generic writing advice with the brand's name on top.

The three minute test at the end is the part that earns its place. A guide someone can run on one paragraph, with a pass or fail per line, gets used. A twelve page brand book gets admired once and then ignored.
