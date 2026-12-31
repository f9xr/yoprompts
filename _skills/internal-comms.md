---
title: "Internal Comms"
title_tag: "Internal Comms — AI agent skill for Writing"
slug: internal-comms
category: writing
date: 2026-10-28
excerpt: "Writes internal updates, leadership notes, FAQs, and status reports in a company's own voice and format."
creator: "Anthropic"
license: "Apache-2.0"
repo_url: "https://github.com/anthropics/skills/tree/main/skills/internal-comms"
tags: [writing, faq]
usage: |
  Use the internal-comms skill to write a launch update for the whole company,
  matching the tone of the last three announcements.
install: |
  npx skills add anthropics/skills@internal-comms
skill_file: |
  ---
  name: internal-comms
  description: A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever asked to write some sort of internal communications (status reports, leadership updates, 3P updates, company newsletters, FAQs, incident reports, project updates, etc.).
  license: Complete terms in LICENSE.txt
  ---

  ## When to use this skill
  To write internal communications, use this skill for:
  - 3P updates (Progress, Plans, Problems)
  - Company newsletters
  - FAQ responses
  - Status reports
  - Leadership updates
  - Project updates
  - Incident reports

  ## How to use this skill

  To write any internal communication:

  1. **Identify the communication type** from the request
  2. **Load the appropriate guideline file** from the `examples/` directory:
      - `examples/3p-updates.md` - For Progress/Plans/Problems team updates
      - `examples/company-newsletter.md` - For company-wide newsletters
      - `examples/faq-answers.md` - For answering frequently asked questions
      - `examples/general-comms.md` - For anything else that doesn't explicitly match one of the above
  3. **Follow the specific instructions** in that file for formatting, tone, and content gathering

  If the communication type doesn't match any existing guideline, ask for clarification or more context about the desired format.

  ## Keywords
  3P updates, company newsletter, company comms, weekly update, faqs, common questions, updates, internal comms
---

Internal Comms is a writing skill for the messages that sit between a decision and a team: status reports, leadership updates, project announcements, incident notes, and FAQs.

It starts from the audience and the decision the reader needs to make, then chooses the format. A leadership update is not a blog post with a different salutation, and an FAQ is not a place to hide an unresolved question.

The skill includes guidance on tone, structure, and what to leave out. Give it real context and a sample of the company's existing voice; the output improves more from that than from a longer list of adjectives.
