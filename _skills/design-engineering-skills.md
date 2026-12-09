---
title: "Design Engineering Skills"
title_tag: "Design Engineering Skills — AI agent skill for Design"
slug: design-engineering-skills
category: design
date: 2026-12-09
excerpt: "A twenty-skill bundle for interface motion and craft: choosing easing and duration, reviewing animation, choreography, gestures, and mobile polish."
creator: "Emil Kowalski"
license: "MIT"
repo_url: "https://github.com/emilkowalski/skills"
tags: [motion, animation, design engineering, ui, interaction]
usage: |
  Use the emil animate skill to build the enter animation for this dialog,
  then review-animations to check the easing and duration.
related_skills: [taste-skill, frontend-design, stageshow]
install: |
  npx skills@latest add emilkowalski/skills
---

Design Engineering Skills is a bundle of twenty skills about the small decisions that make an interface feel right, written from experience at Vercel and Linear. The premise is blunt: agents pick the wrong ingredients, such as `ease-in` for an entering element or a solid border where a semi-transparent shadow belongs.

The core skill is `emil-design-eng`. Around it sit `animate` for building motion from scratch, `animate-expo` for React Native gestures and haptics, `review-animations` and `improve-animations` for auditing what exists, `find-animation-opportunities` and `remove-animations` for adding or cutting motion, `choreograph` for sequencing several elements, and `animation-performance` for frame drops.

The rest cover taste and vocabulary: `apple-design` distils WWDC motion guidance, `gestures` covers drag and swipe that track a finger, `mobile-native` fixes the phone-specific papercuts, `pick-ui-library` stops the agent from hand-rolling a component, `break-ui` stress-tests worst-case data, and `fix-layout-shift` records shifts before and after a fix. `learn-taste` writes each correction back into `DESIGN.md` as a rule.

Install the whole bundle, or name one skill to add only that workflow. A Claude Code plugin form is also published, which namespaces the skills under `emil:`.
