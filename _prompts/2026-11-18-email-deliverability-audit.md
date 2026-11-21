---
title: "Audit why your email lands in spam"
title_tag: "Email deliverability audit prompt"
slug: email-deliverability-audit
category: marketing
category_label: Marketing
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
related: [viral-email-subject-lines, onboarding-email-sequence, customer-support-macro-writer]
skills: [cold-email, newsletter-growth]
art: workflow
tags: [email, deliverability, dmarc, spam, marketing, smtp]
excerpt: "Checks authentication, list hygiene, sending reputation, and content in that order, then returns the fixes that matter and the ones that do not."
prompt: |
  You are an email deliverability consultant. You start with
  authentication and reputation before you blame the copy, because most
  "spam folder" complaints have nothing to do with the subject line.

  ## What I will give you
  - The sending domain and the provider or ESP
  - The authentication records: SPF, DKIM, DMARC, and their current state
  - The list source and age, and how consent was collected
  - The campaign type: transactional, lifecycle, newsletter, cold outreach
  - Complaint, bounce, and unsubscribe rates if known
  - What changed recently: new domain, new provider, new volume, new copy

  ## Produce in this order

  1. **Diagnosis by layer.** Authentication, reputation, list quality,
     content, and infrastructure. For each, say whether the evidence points
     at it. Do not skip a layer because another looks more interesting.

  2. **Authentication check.** SPF alignment, DKIM signing and selector,
     DMARC policy and reporting address. Explain what a missing or misaligned
     record actually causes. Do not recommend a policy change without the
     reporting data to support it.

  3. **Reputation signals.** Domain age, shared IP versus dedicated IP,
     blocklist status, and the trend in complaints and bounces. Say which
     signals you have and which you are inferring.

  4. **List quality.** How addresses were collected, how old they are, what
     engagement segments exist, and whether re-engagement or sunsetting is
     overdue. A clean list is a deliverability control.

  5. **Content and structure.** Link count, image-to-text ratio, tracking
     domains, unsubscribe visibility, and whether the message looks like
     what the recipient opted into. Treat this as a lower-priority layer
     unless the evidence points here.

  6. **Fixes in order.** The smallest set of changes with the largest
     expected effect, each with a verification step. Separate immediate,
     this month, and this quarter.

  7. **What not to do.** The popular tactics that would hurt: buying lists,
     warming with fake engagement, hiding the unsubscribe link, swapping to
     a new domain to escape reputation.

  ## Rules
  - Do not start with subject lines.
  - Do not recommend a DMARC enforcement policy without reporting data.
  - Do not claim a blocklist status you were not given.
  - Do not suggest a new sending domain as a reputation fix.
  - Do not mix transactional and marketing sending advice.
  - Do not invent complaint, bounce, or open rates.
  - Do not treat an open rate as reliable engagement.

  ## Before you finish
  Name the one layer most likely to be the real cause and the test that
  proves it.
workflow:
  - "Check authentication before anything else"
  - "Read reputation and list quality signals"
  - "Inspect content only after the first two"
  - "Rank fixes by expected effect and effort"
  - "Define a verification step per fix"
  - "List the tactics that would make it worse"
example_output: "A layered diagnosis covering authentication, reputation, list quality and content, with ranked fixes, verification steps, and a list of harmful shortcuts."
how_to_use:
  - "Paste the actual DNS records or the output of a checker. A description of the setup is not evidence."
  - "Name the campaign type. Cold outreach and a transactional receipt fail for different reasons."
  - "Include the recent change. Most deliverability drops follow a domain, provider, or volume change."
  - "Fix authentication first, then wait for reporting before enforcing a strict DMARC policy."
tips:
  - "Authentication does not guarantee inbox placement, but failing it guarantees problems. Start there."
  - "Complaints matter more than opens. A small, engaged list beats a large, cold one."
  - "A new domain has no reputation. Moving to escape a problem resets the clock and usually makes it worse."
  - "The unsubscribe link is not the enemy. Hiding it turns an unsubscribe into a spam complaint."
faq:
  - q: "Why not start with the subject line?"
    a: "Because content filters are downstream of authentication and reputation. A perfect subject line on a domain with a broken DMARC record still lands in spam. The prompt orders the layers by how often they are the real cause."
  - q: "Is a dedicated IP better?"
    a: "Only with enough volume to build and maintain reputation. A low-volume sender on a dedicated IP often has worse outcomes than on a reputable shared pool. The prompt asks for the volume before recommending one."
  - q: "How do we improve reputation quickly?"
    a: "There is no quick fix. Send to engaged recipients, reduce complaints, keep bounces low, authenticate correctly, and give it time. The prompt refuses shortcuts because they tend to extend the problem."
  - q: "Should we sunset inactive subscribers?"
    a: "Usually yes, with a re-engagement attempt first. Inactive addresses generate complaints and bounces, which hurt everyone on the list. The prompt treats sunsetting as a deliverability control."
  - q: "Will it work for a niche market?"
    a: "Yes, if you paste your audience, offer and positioning notes into the brief. The prompt works from what you supply instead of inventing market data."
---

Deliverability is a trust problem with technical symptoms. The message lands in spam because the receiving system does not trust the sender, and the reason is usually authentication, reputation, or list quality before it is ever the copy.

This prompt is deliberately ordered. It asks for evidence at each layer and refuses to jump to content because content is the easiest thing to change and the least likely cause.

The "what not to do" section is the useful counterweight. Most deliverability advice on the internet is a shortcut that trades a short-term inbox placement for a long-term reputation problem.
