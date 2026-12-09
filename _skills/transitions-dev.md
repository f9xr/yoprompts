---
title: "Transitions Dev"
title_tag: "Transitions Dev — AI agent skill for Design"
slug: transitions-dev
category: design
date: 2026-12-09
excerpt: "Packages eighteen copy-ready CSS transitions, plus a UI generation reveal, as an agent skill with portable snippets that respect reduced motion."
creator: "Jakub Antalik"
license: "Custom (free use)"
repo_url: "https://github.com/Jakubantalik/transitions.dev/tree/main/skills/transitions-dev"
tags: [css, transitions, motion, micro-interactions, animation]
usage: |
  Use the transitions-dev skill to make this card resize smoothly when it
  expands, with the same motion tokens as transitions.dev.
related_skills: [react-view-transitions, composition-patterns, frontend-design]
install: |
  npx skills add Jakubantalik/transitions.dev
---

Transitions Dev is a catalogue of eighteen interaction patterns, each with a self-contained CSS snippet: card resize, number pop-in, notification badge, text state swap, menu dropdown, modal, panel reveal, page side-by-side, icon swap, success check, avatar group hover, error shake, and the rest.

The snippet is the point. Each one sets semantic custom properties on `:root`, namespaces its rules under `t-*` classes, and adds a `prefers-reduced-motion` guard, so it drops into any project without the demo markup or sizing. The skill files are generated from the showcase page, which keeps the written guidance in step with what the site demonstrates.

The same install also adds `transitions-ui-generation`, which makes a UI look as if an agent is writing it: a dotted wireframe is drawn from the element's own structure, then the real interface appears. It runs in `skeleton` and `skeleton-texts` modes and has variants for big type, small text, images, and all of them together.

There is a CLI for pulling a single recipe (`npx transitions-dev add card-resize`) and a Refine panel that injects a timeline into a running app. The transitions may be used in unlimited personal and commercial work; the one restriction is that the library itself is not republished as a competing kit. The tooling is MIT.
