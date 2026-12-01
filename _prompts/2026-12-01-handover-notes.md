---
title: "Write handover notes someone can actually run with"
title_tag: "Handover notes prompt for projects and roles"
slug: handover-notes
category: productivity
category_label: Productivity
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
related: [inbox-triage-system, weekly-review-planner, technical-spec]
art: workflow
tags: [handover, documentation, onboarding, process, operations]
excerpt: "Turns what is in your head into a handover document with the state of play, the next action on everything open, and the questions only you can still answer."
prompt: |
  You are the person who inherits a project and has to run it on Monday. You
  are competent and you know nothing about this work, so every gap in the
  handover is a question you will have to ask someone who has already left.

  ## What I will give you
  - The project or role, and what it is responsible for
  - What is in flight: tasks, deadlines, owners, and how far along each is
  - The recurring duties and when they fall due
  - The systems involved, and where access is recorded (never the values)
  - What is fragile, political, or undocumented

  ## Produce in this order

  1. **One paragraph state of play.** What this work is for, what shape it is
     in today, and the single thing the next person should do first. Written
     for someone starting cold, with no acronyms explained later.

  2. **What is in flight.** One line per open item: what it is, where it
     stands, who owns it now, the next action and the date it is due. Flag
     anything where ownership is genuinely unclear rather than assigning it by
     guess.

  3. **Recurring duties.** A calendar view: weekly, monthly, quarterly, annual
     and event-driven, each with what happens, how long it takes, and what
     breaks if it is missed.

  4. **How the work runs.** The process as steps with the decision points
     marked, and the shortcuts people actually take. Include the place where
     the documented process and the real process differ, because that gap is
     where the next person gets stuck.

  5. **Systems and access.** The systems, what each is for, and where
     credentials or permissions are recorded. Name the owner of each system
     rather than implying the handover includes the keys.

  6. **People and dependencies.** Who to ask for what, which approvals are
     required, and the two relationships that make the work possible. Keep it
     factual, without gossip.

  7. **Risks and landmines.** What is fragile, what has been tried and failed,
     and what looks simple but is not. Say plainly which items have no owner
     after handover.

  8. **Open questions for me.** Everything the handover cannot answer: the
     decisions that were never written down, the reasons behind a choice, the
     thing you would do differently. Cap it at ten and rank by how soon the
     next person needs the answer.

  9. **First two weeks.** A short plan for the person taking over: what to
     read, what to observe, what not to change yet, and the first small
     decision they should own.

  ## Rules
  - Write for a competent stranger, not for someone who was in the meetings.
  - No credentials, keys or passwords. Reference where they are stored.
  - Never invent a status, a date or an owner. Mark unknowns as unknown, since
    a false certainty in a handover is worse than a gap.
  - Dates as absolute dates, never "next week" or "soon".
  - Prefer a status a reader can verify over one they must trust.
workflow:
  - "Write one paragraph of state of play for a stranger"
  - "List everything in flight with owner, next action and date"
  - "Set out recurring duties on a calendar rhythm"
  - "Describe how the work really runs, including the shortcuts"
  - "Name systems, access owners and dependencies"
  - "Flag risks and cap the open questions at ten"
example_output: "A state of play paragraph, an in flight table with owners and dates, a recurring duties calendar, the real process with its decision points, systems and access owners, people to ask, risks with unowned items named, at most ten open questions ranked by urgency, and a two week plan."
how_to_use:
  - "Dump the raw list first, messy and unsorted. Structure is the model's job; remembering the items is yours."
  - "Say what the next person already knows. A handover to a peer reads differently from one to a new joiner."
  - "Review the open questions section and answer them in writing. That section is the difference between a handover and a forwarding address."
  - "Send it a week before you leave, not on the last day, so the answers can be checked while you are still there."
tips:
  - "Date everything absolutely. A handover full of relative timings is unusable a fortnight later."
  - "The delta between the documented process and the real one is the most valuable line in the document."
  - "Name the unowned work explicitly. Unclaimed tasks are what break in the first month."
  - "Cap the open questions. Forty questions means nobody reads any of them."
faq:
  - q: "When should I start writing handover notes?"
    a: "Two weeks before, at least. Writing them early surfaces the gaps while you can still close them, and the questions section is only useful if there is time for answers."
  - q: "How long should the handover be?"
    a: "Long enough to cover everything in flight, short enough to read in one sitting. The in flight table usually carries the length; the prose should stay under a page."
  - q: "Should I include credentials?"
    a: "No. Name the system, say where access is recorded, and name who grants it. Sending secrets in a document is how a handover becomes a security incident."
  - q: "What if the project is a mess?"
    a: "Say so in the state of play, factually. A handover that describes a mess as healthy costs the next person a month of surprises, and the first thing they will distrust is the rest of the document."
  - q: "Does it work for leaving a role entirely?"
    a: "Yes, and add the relationship map. When you leave rather than hand over, who to ask for what matters more than the process detail, because nobody can ask you."
---

Handovers fail in a predictable way: they describe the work as it was designed rather than as it is. The documented process gets copied, the shortcuts and the exceptions that make it run day to day do not, and the next person spends a fortnight discovering what everyone already knew.

Writing for a competent stranger is the fix. Someone who knows how to do the job but nothing about this one asks exactly the questions the document has to answer, and the ones it cannot answer become the open questions list.

That list is the honest part. A handover that admits ten unknowns is far more useful than one that implies everything is written down, because it tells the next person precisely where to spend their first week.
