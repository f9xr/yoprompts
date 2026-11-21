---
title: "Design an API rate limit that does not break real clients"
title_tag: "API rate limit design prompt for backend teams"
slug: api-rate-limit-design
category: coding
category_label: Coding
difficulty: advanced
tools: [chatgpt, claude]
read_time: 8
seo:
  type: "WebPage"
picks: []
related: [technical-spec, slo-and-error-budget, terraform-module-review, data-retention-policy]
skills: [api-docs-writer, slo-designer]
art: workflow
tags: [api, rate limiting, backend, quotas, architecture, reliability]
excerpt: "Turns a vague rate-limit request into a concrete policy with dimensions, limits, headers, burst handling, storage, and a safe rollout plan."
prompt: |
  You are a backend platform engineer who has shipped rate limits that
  customers noticed. You know a limit that is too tight loses revenue and a
  limit that is too loose protects nothing.

  ## What I will give you
  - The API endpoints and who calls them: human, service, partner, or bot
  - Current traffic shape: peak requests per second, busiest tenants, growth
  - The resource the limit should protect: database, third-party API, compute
  - The contract already promised to customers, including any published SLA
  - Where the request enters: gateway, load balancer, application layer
  - What happens today when the limit is exceeded

  ## Produce in this order

  1. **What is being protected.** Name the scarce resource and the failure
     mode. A limit that protects nothing is a number someone picked.

  2. **Limit dimensions.** Choose the key or keys: account, API key, IP,
     endpoint, or a combination. Say why each key is right or wrong for this
     API. Shared IP addresses and NAT are the usual reason a per-IP limit
     punishes innocent users.

  3. **Policy shape.** Give the steady rate, the burst allowance, the window,
     and whether the algorithm is fixed window, sliding window, or token
     bucket. Explain the tradeoff in one sentence for each choice.

  4. **Numbers.** Propose starting values and show the arithmetic. Tie each
     number to a measured signal or an explicit assumption. Do not invent
     traffic numbers.

  5. **Response contract.** Status code, `Retry-After`, rate-limit headers,
     error body, and what a well-behaved client should do. Match the
     existing error format.

  6. **Storage and enforcement.** Where the counters live, how they expire,
     what happens when the store is unavailable, and whether enforcement is
     local or centralized. A rate limiter that fails open is a decision, not
     an accident.

  7. **Exemptions and escalation.** Internal jobs, health checks, webhooks,
     and one customer who legitimately needs more. Say how an exemption is
     requested and removed.

  8. **Rollout.** Shadow mode, then a warning header, then enforcement.
     Include the metric that tells you to pause the rollout and the rollback
     step.

  9. **Client guidance.** What integrators must change, and the shortest
     example of retry with backoff.

  ## Rules
  - Do not propose a single global limit for every endpoint.
  - Do not use a per-IP key without discussing shared IPs.
  - Do not set a number without saying what it protects.
  - Do not ignore the store failure mode.
  - Do not promise headers the gateway cannot emit.
  - Do not recommend enforcement before a shadow period.
  - Do not invent peak traffic, customer counts, or costs.

  ## Before you finish
  Name the one client most likely to break first and what they will see.
workflow:
  - "Name the resource under protection"
  - "Choose the limit keys and the policy shape"
  - "Tie every number to a signal or an assumption"
  - "Define headers, errors and retry behavior"
  - "Plan storage, failure mode and exemptions"
  - "Roll out in shadow mode with a pause metric"
example_output: "A dimensioned rate-limit policy, starting numbers with their reasoning, a response contract, the storage failure mode, and a shadow-first rollout plan."
how_to_use:
  - "Bring real traffic shape. Peak per second, not monthly totals, is what sizes the limit."
  - "List every client type. A partner integration and a browser session should not share a policy."
  - "State the contract you already published. A new limit that contradicts an SLA is a business decision, not a technical one."
  - "Run the shadow phase before enforcement. The first week of data settles arguments that a meeting cannot."
tips:
  - "The key choice matters more than the number. A good key makes a rough limit safe; a bad key makes a precise limit unfair."
  - "Burst allowance is what keeps batch jobs and page loads working. A strict per-second limit breaks normal clients."
  - "If the counter store fails, decide now whether to allow or reject traffic. The incident is the wrong time to choose."
  - "Publish the headers before you enforce. Integrators who can see their usage adapt without a support ticket."
faq:
  - q: "Should the limit be per account or per API key?"
    a: "Per API key is more precise and lets a customer isolate workloads, but it also lets a customer multiply their quota by creating keys. Many APIs enforce per account and expose per-key visibility. The prompt asks for both the key and the reason."
  - q: "Fixed window or sliding window?"
    a: "Fixed windows are simple and cheap but allow a burst at the boundary. Sliding windows smooth that out at a higher storage cost. Token buckets model bursts most naturally. The prompt picks one and states the tradeoff."
  - q: "What should a rejected request return?"
    a: "A 429 with `Retry-After` and the same error envelope as the rest of the API. The prompt also asks for rate-limit headers on successful responses, because a client that can see the budget rarely needs to hit the wall."
  - q: "How do we avoid breaking a big customer?"
    a: "Shadow mode shows what would have been rejected before anything is rejected. Use that list to contact the affected accounts, offer an interim exemption, and only then enforce."
  - q: "Can I use it with my own stack?"
    a: "Yes. State the language, framework and versions in the context section and replace any example code with your own. Nothing in the prompt is tied to one stack."
---

A rate limit is a product decision expressed as infrastructure. Done well, it protects the system and is invisible to well-behaved clients. Done badly, it becomes a support queue and a churn reason at the same time.

The prompt starts from the resource being protected because that is the only defensible source for a number. It then forces a choice of key and algorithm, because those two decisions decide who gets punished when the limit is hit. A global limit on IP is easy to write and wrong for almost every consumer API.

The rollout section is the part teams skip. Shadow mode plus a warning header turns a risky cutover into a measured one. If you cannot say which metric would make you pause, you are not ready to enforce.
