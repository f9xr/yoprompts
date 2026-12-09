---
title: "Better Interface Skills"
title_tag: "Better Interface Skills — AI agent skill for Design"
slug: better-interface-skills
category: design
date: 2026-12-09
excerpt: "Sixteen review and build skills for interface craft, covering accessibility, layout, typography, colour, motion, UI polish, and interface writing."
creator: "Jakub Krehel"
license: "MIT"
repo_url: "https://github.com/jakubkrehel/skills"
tags: [interface design, accessibility, typography, color, motion, ui]
usage: |
  Use better-interface to review this checkout flow across layout,
  typography, colour, and motion, and return one ranked report.
related_skills: [accessibility-audit, web-design-guidelines, frontend-design]
install: |
  npx skills add jakubkrehel/skills
---

Better Interface Skills splits interface quality into separate crafts, so an agent can work on one at a time or review all of them together. `better-interface` reads a screen, flow, or whole interface across accessibility, layout, writing, typography, colour, UI polish, and motion, then returns a single ranked report.

The focused skills carry exact values rather than principles. `better-ui` gives border radii, optical alignment, shadow, and icon states. `better-motion` sets duration, easing, scale, and distance, with recipes for enters, exits, icon swaps, shared layout animation, and drag. `better-typography` covers the type scale, spacing, font features, wrapping, truncation, and punctuation, and `better-colors` builds palettes, names semantic tokens, converts formats, and measures contrast.

`better-accessibility` checks keyboard and focus behaviour, ARIA, accessible names, forms, screen-reader announcements, motion, and zoom against WCAG 2.2. `better-layout` handles grouping, alignment, reading order, and room for translated text. `better-writing` covers labels, errors, empty states, and confirmations in the product's voice.

The working skills are user-invoked: `interface-review` reviews a branch or pull request for interface regressions, `explain-interface` explains how a live page or animation was built, `break` and `state-machine` render a component under every scenario or state, `variant` builds several versions to pick from, `build-design` builds from a Figma file with the project's own tokens, and `afk` and `upskill` run unattended improvements or propose the skills and hooks a project keeps needing.
