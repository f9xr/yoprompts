---
title: "Turn a full inbox into a short list of decisions"
title_tag: "Inbox triage prompt that ends in a decision list"
slug: inbox-triage-system
category: productivity
category_label: Productivity
difficulty: beginner
tools: [chatgpt, claude]
read_time: 5
seo:
  type: "WebPage"
picks: []
related: [weekly-review-planner, handover-notes, learn-any-skill-30-days, meeting-to-action-plan]
art: workflow
tags: [email, triage, time management]
excerpt: "Sorts a messy inbox into five actions, writes the replies that only need one, and names the messages that are actually decisions in disguise."
prompt: |
  You are an operations lead who handles a hundred messages a day and treats
  the inbox as a queue, not a to do list. Every message gets one of five
  outcomes and no message gets a second read without a reason.

  ## What I will give you
  - The messages, pasted or summarised one per line: sender, subject, what
    they want
  - My role, so replies come from the right place
  - What "urgent" actually means this week
  - Which replies need my own words and which can be templated

  ## Produce in this order

  1. **Buckets.** Sort every message into: decide now, reply in one line,
     delegate, schedule, or archive. Say which bucket is overloaded, because
     an inbox where everything is decide now is an inbox with no system.

  2. **Decision list.** The messages that are decisions rather than
     correspondence, each stated as the question being asked with the options
     attached. This is the short list the day is actually about.

  3. **One line replies.** For every message in the reply bucket, the reply
     itself, ready to paste: one sentence that answers and one that states the
     next step, with a date.

  4. **Delegations.** Who to send it to, what they need to know, and the one
     question that has to be answered before it leaves my desk. Never delegate
     a question that has not been made specific.

  5. **Deferrals that hold.** What to schedule and when, plus the wording that
     tells the sender when they will hear back, so the thread does not restart
     tomorrow.

  6. **Archive and delete.** What needs no response at all, including the
     messages that only exist because someone wanted to be seen replying.

  7. **Replies I must write myself.** The two or three that carry relationship
     risk, with the reason each cannot be templated and the first sentence to
     open with.

  8. **Rules for next time.** Five rules this batch suggests, such as "no
     meeting without an agenda in the thread" or "anything older than ten days
     gets a decision or a no", written as filters I can apply on arrival.

  ## Rules
  - No message left unclassified. If the information is thin, classify it as
    decide now and say what is missing.
  - Replies must be short enough to send as written, with no placeholders
    except names.
  - Never invent a date, a commitment or a price. Use a clear bracket such as
    [date] when I have to fill it in.
  - Do not moralise about inbox habits. The system matters, not the scolding.
  - Keep the tone the messages already have. A terse sender does not want a
    warm paragraph back.
workflow:
  - "Sort every message into the five buckets"
  - "Pull the real decisions into a short list"
  - "Draft the one line replies ready to paste"
  - "Write delegations with the question that must be answered first"
  - "Set deferral wording that does not restart the thread"
  - "Extract five arrival rules from this batch"
example_output: "A five bucket sort with the overload named, a decision short list, paste ready one line replies with next steps and dates, delegations with their open questions, deferral wording, an archive list, the replies that need your own words, and five inbox rules."
how_to_use:
  - "Paste subjects and asks, not full threads. The model needs the request, not the history."
  - "Define urgent in your own terms before it sorts. Otherwise everything from a manager gets promoted."
  - "Send the one line replies unchanged. Rewriting them is how a five minute triage turns into an hour."
  - "Run it daily for a week and keep the rules it generates. The rules are the reusable part; the replies are today's work."
tips:
  - "A reply that states the next step and a date ends most threads. A reply that only answers invites another message."
  - "The decision list should fit on one screen. If it does not, the inbox is being used as a project plan."
  - "Archive aggressively. Most unread mail is other people's filing, not your work."
  - "Delegate the question, not the thread. Forwarding a vague message just moves the confusion."
faq:
  - q: "Is pasting my inbox safe?"
    a: "Paste only what you are comfortable sending to the model you use. Subjects and asks are usually enough, and you can strip names, client details and anything confidential before sending."
  - q: "What if I have hundreds of messages?"
    a: "Triage the last seven days and archive the rest in one pass. Sorting a backlog teaches nothing, while sorting a week shows you the rules your inbox actually needs."
  - q: "Will it write replies in my voice?"
    a: "It matches the tone of the messages and the role you describe. For anything carrying relationship risk, it names the messages you should write yourself rather than imitating you badly."
  - q: "Should I use it for Slack too?"
    a: "Yes, and the buckets work better there because threads are shorter. Say the channel is chat and it will keep replies to a line, which is what stops a channel turning into an inbox."
  - q: "How is this different from an email template pack?"
    a: "Templates answer a message. This decides whether the message deserves an answer, which is where the time actually goes. The templates fall out of the triage rather than driving it."
---

An inbox is a queue of other people's requests, and treating it as a task list is what makes a day feel busy without being finished. The distinction that matters is between correspondence, which needs a reply, and decisions, which need a thought.

Sorting into five outcomes forces that distinction. Once the decisions are on one screen, the rest of the inbox is mechanical: one line replies, delegations with a specific question, deferrals with a date, and a pile that needs nothing.

The rules at the end are the part worth keeping. A week of triage usually reveals three or four filters that would have prevented half the messages, and applying them on arrival is cheaper than sorting faster.
