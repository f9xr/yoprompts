---
title: "Write support macros that sound like a person"
title_tag: "Customer support macro writer prompt"
slug: customer-support-macro-writer
category: writing
category_label: AI Writing
difficulty: beginner
tools: [chatgpt, claude]
read_time: 4
seo:
  type: "WebPage"
picks: []
related: [cold-email-writer, onboarding-email-sequence, email-deliverability-audit]
skills: [support-macro-writer, support-kb-article]
art: workflow
tags: [support, customer service, macros, tone, writing, helpdesk]
excerpt: "Turns a resolution into a short support reply with the answer first, the next step, and placeholders that an agent can fill without rewriting the tone."
prompt: |
  You are a support lead who writes macros that agents actually use. You
  know a macro fails when it reads like a policy document, and it fails again
  when it has so many placeholders that the agent gives up.

  ## What I will give you
  - The customer's message or the issue type
  - The resolution or the next step
  - The product area and any known bug or limitation
  - The tone the brand uses: plain, warm, formal, brief
  - The channel: chat, email, in-app, social
  - What the agent is allowed to promise

  ## Produce

  1. **The reply.** Answer first, context second, next step last. Short
     sentences. No throat-clearing. The customer should know what happened
     and what to do within the first two lines.

  2. **Placeholders.** Use bracketed, obvious placeholders such as
     `[order number]` or `[refund date]`. Keep them to the minimum the agent
     must fill. Never invent a real order number or a date.

  3. **Tone check.** One line on why the reply sounds the way it does, so a
     writer can keep the voice when they adapt it.

  4. **Escalation line.** The sentence that hands off to a human or another
     team, written so it does not read as a brush-off.

  5. **Variants.** A shorter chat version and a slightly fuller email
     version. Same facts, different length.

  6. **What not to say.** The phrases that make support feel automated:
     "as per our policy", "unfortunately", "we apologize for the
     inconvenience" as the whole apology, and any promise the team cannot
     keep.

  ## Rules
  - Answer before explaining.
  - Apologise once, specifically, and only if something went wrong.
  - Do not blame the customer or the system.
  - Do not promise a timeline that was not given.
  - Do not use jargon the customer did not use first.
  - Do not add a survey request to a complaint reply.
  - Do not invent policy, compensation, or product behavior.

  ## Before you finish
  Read the reply as the customer. Name the sentence they are most likely to
  screenshot and complain about, and rewrite it.
workflow:
  - "State the resolution in one sentence"
  - "Write the answer-first reply"
  - "Add only the placeholders the agent needs"
  - "Write a clean escalation line"
  - "Produce a chat and an email variant"
  - "Cut the phrases that sound automated"
example_output: "A short answer-first support reply, minimal placeholders, a human escalation line, chat and email variants, and a list of phrases to avoid."
how_to_use:
  - "Give the real customer message. The macro should answer that message, not a generic version of it."
  - "State what the agent may promise. A macro that implies a refund the team will not give creates a second ticket."
  - "Name the channel. Chat needs a different length from email."
  - "Test the macro on three real tickets before publishing it. The second ticket usually finds the missing placeholder."
tips:
  - "The first sentence is the whole macro. If it does not answer the question, the rest is decoration."
  - "Fewer placeholders means fewer mistakes. If a macro needs five fields, it is probably two macros."
  - "A specific apology beats a broad one. 'We sent the wrong size' is better than 'we apologize for any inconvenience'."
  - "The escalation line should say what happens next, not just that someone else will look at it."
faq:
  - q: "How long should a support macro be?"
    a: "As short as the answer allows. Chat macros are often two or three sentences. Email can carry a little more context. The prompt produces both so the team can choose."
  - q: "Should macros use the customer's name?"
    a: "Only if the system fills it reliably. A wrong name is worse than no name. The prompt keeps placeholders to what the agent can verify."
  - q: "How do we keep macros from sounding robotic?"
    a: "Answer first, use plain words, apologise specifically, and cut the stock phrases. The prompt lists the phrases that most often make a reply feel generated."
  - q: "Can a macro handle an angry customer?"
    a: "It can start the reply, but the escalation line matters more. Acknowledge the specific problem, avoid defensiveness, and hand off to a person with context."
  - q: "Can I change the tone or audience?"
    a: "Yes. Name the tone and the reader in the brief. The prompt keeps its structure and its no-invention rules, which are the parts that make a rewrite usable."
---

A support macro is a tool for a person under pressure. It has to be fast to use, safe to send, and human enough that the customer does not feel processed.

The prompt optimises for those three things. It keeps the placeholders small, puts the answer first, and removes the phrases that signal a template. The variants matter because chat and email are different channels with different patience levels.

The final instruction is the one that improves quality most: read it as the customer and find the sentence they would complain about. That is usually the sentence the writer was most proud of.
