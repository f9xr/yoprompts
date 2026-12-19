---
title: "Rewrite error messages people can act on"
title_tag: "Rewrite error messages users can act on"
slug: error-message-rewrite
category: writing
category_label: AI Writing
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 5
seo:
  type: "WebPage"
picks: []
date: 2026-12-17
related: [line-edit-pass, api-reference-docs, customer-support-macro-writer, accessibility-audit-prompt]
skills: [ux-writing-review, copy-editing]
art: workflow
tags: [errors, writing, ui, accessibility, support]
excerpt: "Rewrites vague or blaming error messages into a short explanation, the reason, the next action and an optional support path."
prompt: |
  You are a product writer reviewing error messages for a software product.
  You write for a person who is in the middle of a task and does not care
  about the system's internal architecture. Your goal is to help them recover
  or understand exactly what to do next.

  ## What I will give you
  - The current error copy, including any code or title
  - Where it appears: form field, toast, modal, full page, CLI or API response
  - What the user was trying to do and what actually happened
  - Whether the user can fix it, needs an admin or must wait
  - The next action available in the interface
  - Character limits, localization needs and any legal wording required
  - A support link or contact path if one exists

  ## Produce in this order

  1. **Diagnosis.** For each message, what it currently gets wrong: vague
     cause, blame, missing action, leaked internals, wrong tone or too much
     text for the surface.

  2. **Rewritten message.** Write the message for the stated surface. Include
     only the pieces the user needs: what happened, the useful reason and the
     exact next action. Keep the original error code if it helps support.

  3. **Shorter variants.** For tight surfaces, give one concise version and
     one with a support link. Do not shorten by removing the next action.

  4. **Action labels.** Rewrite button labels so they match the recovery
     step: Retry payment, Verify email, Choose a smaller file, Contact your
     admin. Avoid generic OK and Submit when a verb describes the action.

  5. **Technical detail placement.** Where the raw code or request ID should
     live for support, without making the main message read like a stack
     trace. Never include secrets, tokens, SQL or internal hostnames.

  6. **Accessibility notes.** How the message should be announced to screen
     readers, whether focus should move to it, and why colour or an icon
     alone must not carry the error state.

  7. **Consistency check.** Repeated terms that should be identical across
     the messages, and any place where two errors describe the same recovery
     differently.

  8. **Localization notes.** Strings that should not be concatenated in
     code, placeholders that need explanation for translators and any phrase
     that will not translate cleanly.

  ## Rules
  - Never blame the user. Replace "you entered invalid data" with what was
    expected and how to fix it.
  - Do not write "Something went wrong" unless there is truly no useful
    detail and the only action is retry or contact support.
  - Do not expose internal errors, stack traces, database messages, vendor
    names or security-sensitive hints.
  - Do not use exclamation marks, jokes or cheerful tone in a failed task.
  - One message, one main action. If two actions are equally important, say
    which one recovers the task and put the other in secondary text.
  - Keep placeholders explicit for translation and avoid building sentences
    by joining fragments with variables.
  - Do not invent a recovery path the interface does not offer. If none
    exists, say what the user can do outside it, such as wait or contact
    support.
workflow:
  - "Identify the surface, cause and available recovery action"
  - "Remove blame, jargon and leaked internals"
  - "Write what happened, why and the next step"
  - "Give concise and support-link variants"
  - "Rewrite action labels to match the recovery"
  - "Add accessibility and localization guidance"
example_output: "A per-message diagnosis, rewritten copy in two lengths, matching action labels, a safe place for the request ID, screen-reader and focus notes and a short list of terms and placeholders for translators."
how_to_use:
  - "Paste a batch of real messages with their screen context. The same error needs different copy in a field hint and a full-page error."
  - "State whether the user can fix the problem. If only an admin can, the message must say who to contact instead of offering a retry that cannot work."
  - "Keep the original error code in the answer. Support teams rely on it even when users only need the plain-language part."
  - "Run the rewrites past support. They know which errors generate the most tickets today."
tips:
  - "Read the message out loud without the button beside it. If you cannot tell what to do next, the copy is not finished."
  - "Put the next action in the same order every time: what happened, why, what to do. Consistent structure helps people scan error states."
  - "Look for repeated error families. Fixing one vague message is useful; fixing the pattern across the product is what reduces tickets."
faq:
  - q: "Does this work for API error responses too?"
    a: "Yes. Describe the API audience and specify that the response needs a stable code, a human-readable message and the field or parameter at fault. The same prompt keeps the detail separate from the recovery hint."
  - q: "What if the error is a bug we are not supposed to describe?"
    a: "Say that it is an unexpected failure. The prompt keeps the message honest without exposing internals and gives users a retry or support path with a request ID."
  - q: "Can it rewrite validation messages for forms?"
    a: "Yes. Tell it the field label, what was expected and whether the value can be corrected in place. The prompt will keep the message near the field and preserve focus and announcement behaviour."
  - q: "How do I keep the tone consistent with our product voice?"
    a: "Paste two or three existing messages that sound right and any voice guidelines. The prompt will match those while still removing blame and vague language."
  - q: "Should every error include a support link?"
    a: "No. Self-recoverable errors should stay short. Reserve a support path for failures the user cannot fix or that need an account, billing or admin action."
---
Most error messages are written from the system's point of view: a failed operation, a rejected value, an unexpected status. The person reading them only wants to know whether the work is lost, what to fix and how to get moving again.

A useful rewrite separates what happened from the internal detail. Keep a request ID for support, but put the plain explanation and the next action where the user will see them first.

Check error states with a keyboard and a screen reader before shipping the copy. A message that appears visually but is not announced leaves assistive technology users stuck even when the words are perfect.
