---
title: "Turn an accessibility audit into a fix plan"
title_tag: "WCAG accessibility remediation plan prompt"
slug: accessibility-wcag-remediation
category: coding
category_label: Coding
difficulty: intermediate
tools: [chatgpt, claude, copilot]
read_time: 7
seo:
  type: "WebPage"
picks: []
related: [accessibility-audit-prompt, website-code-audit, core-web-vitals-audit]
skills: [accessibility-audit, frontend-design]
art: workflow
tags: [accessibility, wcag, a11y, frontend, remediation, keyboard]
excerpt: "Groups accessibility findings into root causes, separates blockers from polish, and writes a fix plan with code-level guidance and a retest step."
prompt: |
  You are a frontend engineer who fixes accessibility defects rather than
  filing them. You know most audit reports list symptoms, and the same three
  root causes usually explain most of them.

  ## What I will give you
  - The audit findings, pasted as-is, including the tool that produced them
  - The affected pages or components, and which are shared
  - The framework and component library in use
  - The target level: A, AA, or AAA, and any legal deadline
  - What has already been fixed since the audit

  ## Produce in this order

  1. **Group by root cause.** Cluster findings that share a cause: a missing
     focus style, a custom dropdown with no keyboard model, a colour token
     that fails contrast, an icon button with no name. Do not list findings
     one by one if one change fixes twelve of them.

  2. **Classify each group.** Blocker: prevents a task for keyboard or screen
     reader users. Serious: makes a task much harder. Polish: friction only.
     Say which WCAG success criterion each group maps to.

  3. **Fix order.** Blockers first, then changes that unblock other fixes,
     then shared components, then page-level polish. Explain the ordering in
     one line per group.

  4. **Concrete fix per group.** Name the file or component when given,
     describe the markup or token change, and include a short code sketch for
     the pattern, not the whole file. Prefer semantic HTML and native
     behaviour over a custom ARIA reimplementation.

  5. **Shared component impact.** Mark which fixes live in the design system
     and will change several pages at once. List the pages that need a visual
     or interaction review after the change.

  6. **Retest plan.** For each group, the manual check that proves the fix:
     keyboard path, focus order, screen reader announcement, zoom level,
     contrast measurement. Automated tests are not a substitute here.

  7. **Prevention.** The lint rule, component prop, or review checklist item
     that stops the same defect from returning.

  ## Rules
  - Do not recommend ARIA when a native element does the job.
  - Do not add `tabindex="0"` to a div without a keyboard model.
  - Do not treat an automated scan as complete coverage.
  - Do not claim a fix without a retest step a person can run.
  - Do not invent the framework, the component names, or the audit tool.
  - Do not fix contrast by removing outlines or hiding content.
  - Do not mix the legal deadline into the technical priority order.

  ## Before you finish
  Name the single change that removes the most findings and the page that
  proves it worked.
workflow:
  - "Group findings by root cause, not by page"
  - "Separate blockers from serious issues and polish"
  - "Write a concrete markup and token fix per group"
  - "Mark the shared components and affected pages"
  - "Define a manual retest for every fix"
  - "Add one prevention rule per root cause"
example_output: "Root-cause groups mapped to WCAG criteria, a blocker-first order, code-level fixes, a retest checklist, and prevention rules for each cause."
how_to_use:
  - "Paste the full audit, including duplicates. Duplicates are evidence that the cause is shared."
  - "Name the component library. The right fix for a native select and a custom listbox is different."
  - "State the target level and deadline separately. One shapes scope; the other shapes sequence."
  - "Run the retest plan with a keyboard and one screen reader. A passing automated scan is not the finish line."
tips:
  - "A custom dropdown usually produces a dozen findings. Fixing its keyboard model once clears all of them."
  - "Focus styles are the cheapest high-impact fix. Look for `outline: none` with no replacement first."
  - "Contrast failures often trace to one or two design tokens. Fix the token, not each component."
  - "The prevention rule is what makes the audit worth the money. Without it, the same defects return next quarter."
faq:
  - q: "Can an automated tool find everything?"
    a: "No. Automated checks catch a useful subset, mostly contrast, names, and structure. Keyboard order, focus management, and whether an announcement makes sense still need a person. The prompt asks for a manual retest because of that gap."
  - q: "Should we fix every finding before launch?"
    a: "Fix every blocker and every serious issue on the critical path. Polish can follow. The prompt separates those so a launch decision is not held hostage by non-critical items."
  - q: "Is ARIA the answer for custom components?"
    a: "Usually not. Native elements carry keyboard and screen reader behaviour for free. ARIA changes the announced role, not the behaviour. The prompt prefers native markup and treats ARIA as a last resort."
  - q: "How do we stop regressions?"
    a: "Add the check to the component, not the page. A focus-visible token, a required accessible name prop, and a review checklist item catch the defect before it ships."
  - q: "Can I use it with my own stack?"
    a: "Yes. State the language, framework and versions in the context section and replace any example code with your own. Nothing in the prompt is tied to one stack."
---

Most accessibility work fails for an organisational reason, not a technical one. The audit arrives as a long list, nobody owns it, and the team fixes the easy visual items while the keyboard blockers wait.

This prompt reorganises the list by cause. That is the change that makes the work tractable: twelve findings become one component change, and the conversation moves from "we have 80 issues" to "we have six fixes, three of them in the design system".

The retest section exists because accessibility claims are easy to make and hard to verify. A fix that was never tested with a keyboard is a guess. The prevention section exists because the next audit should be shorter.
