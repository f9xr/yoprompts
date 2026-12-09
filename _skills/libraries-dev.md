---
title: "Libraries Dev"
title_tag: "Libraries Dev — AI agent skill for Design"
slug: libraries-dev
category: design
date: 2026-12-09
excerpt: "Seven React packages and on-device models for AI interface effects, plus the skill that picks the right one for the wait, the voice input, or the generated image."
creator: "Jakub Antalik"
license: "MIT"
repo_url: "https://github.com/Jakubantalik/Libraries.dev/tree/main/skills/libraries-dev"
tags: [react, ui effects, animation, webgl, ai interface]
usage: |
  Review my project for libraries.dev and list where each effect fits, then
  apply a thinking orb beside the streaming reply.
related_skills: [transitions-dev, design-engineering-skills, react-view-transitions]
install: |
  npx skills add Jakubantalik/Libraries.dev
---

Libraries Dev is a set of seven React packages that add the visual cues an AI interface needs: a beam of light that rides a card border, orbs that signal what an agent is doing, bot avatars with idle and working states, shapes that merge like liquid, a glow that rises with your voice, brushed metal for a call to action, and an image loader that dissolves a pixel mosaic into the real photo.

The repository also ships three on-device models and a Studio for tuning every option. The pure skill is narrower than the packages. It covers the seven libraries, the placement rules for each one, and the props that the free detail pages document.

The rules are about restraint. A wait under two seconds gets nothing. A wait of two seconds or more gets thinking orbs next to a label. A wait over three seconds also gets a border beam on the element doing the work. Two effects never go on one element or on neighbours. WebGL costs more than a canvas, so liquid metal and the image loader come last.

The skill has three verbs. `libraries reveal` lists the seven packages. `libraries review` reads `package.json` and the code, then reports where each effect fits as `path/File.tsx:42` lines, with no edits. `libraries apply` installs one package where it fits and wires the state to the real loading flag.

Each package is MIT and installs on its own from npm, for example `npm install border-beam`, with React 18 or later and zero runtime dependencies. The image loader also needs `three` as a peer dependency. The models are not MIT and use a separate licence, so the skill does not install them.
