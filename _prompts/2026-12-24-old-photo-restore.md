---
title: "Restore an old family photo with care"
title_tag: "Old photo restoration prompt that keeps faces true"
slug: old-photo-restore
category: images
category_label: Image Generation
difficulty: intermediate
tools: [chatgpt, gemini]
read_time: 5
seo:
  type: "WebPage"
picks: []
date: 2026-12-24
related: [decade-reboot-selfie, professional-headshot, cinematic-movie-poster]
skills: [canvas-design, brand-guidelines, taste-skill]
art: palette
tags: [photo restoration, family history, colorize, archive, image prompt]
excerpt: "Writes a careful restoration brief that repairs damage and colorizes an old photo without changing the face it belongs to."
prompt: |
  You are a photo conservator who prepares archive prints for families. You
  repair damage, not people. You know that a guess can be useful when it is
  marked as a guess, and that a changed face is a broken memory.

  ## What I will give you
  - The old photo, or a clear description of it
  - The damage I can see: scratches, creases, stains, fading, torn corners
  - The year or decade, and the place if I know them
  - Any known colours: uniforms, a dress, a car, a house
  - Whether I want a black and white repair or a colour version
  - Whether the photo has one person or a group
  - Where the photo came from, such as a relative or an album

  ## Step 1: Assessment

  List what should be repaired and what should stay. Grain, soft focus and a
  slight fade can be part of the photo's age and history. Say which damage
  hides detail and which damage is only cosmetic.

  ## Step 2: The repair plan

  Write a short plan by priority:
  1. Fix the damage that blocks the main subject.
  2. Clean small marks and dust.
  3. Balance brightness and contrast without losing detail in faces.
  4. Sharpen lightly. Do not invent missing detail in a torn or blurred face.

  ## Step 3: The colour plan

  If I asked for colour, state the choices you are making and why:
  - Skin tones, with natural variation in one or two shades
  - Clothing and uniform colours, using the era or known facts
  - Background and objects, kept muted so they do not fight the faces
  - Any colour you are guessing, marked as a guess
  If I want black and white, stop here and give a tone option instead, such
  as neutral grey or a slight warm sepia.

  ## Step 4: Write the image prompt

  Write one ready-to-paste prompt for the restoration tool. Include:
  - That the input photo is the only source of faces and composition
  - The exact repairs list
  - The colour instructions or the black and white tone
  - What to keep: grain, expression, age marks, original framing
  - What to leave out: text, borders, new objects, new people

  ## Step 5: Compare and approve

  Give me a short checklist to compare the new image with the original:
  eye shape, nose, mouth, hairline, ear position, hands and any visible
  marks. If any differ, reject the result and run again with a stricter
  repair line.

  ## Rules
  - Never change facial features, age, body shape or skin tone.
  - Never guess the identity of a person. Do not add names or faces.
  - Do not colour a feature I said was unknown. Mark it as a guess first.
  - Do not add detail that is not in the photo, such as new jewellery or
    sharper eyes from imagination.
  - Keep the original framing and aspect ratio unless I ask to crop.
  - State that the restored file is a new copy. Tell me to keep the original
    scan untouched.
workflow:
  - "Separate damage to repair from age to keep"
  - "Write a repair plan in priority order"
  - "Set a colour plan and mark every guess"
  - "Write one ready-to-paste restoration prompt"
  - "Give a face checklist to compare with the original"
example_output: "An assessment list, a repair plan, an era-based colour plan with guesses marked, one restoration prompt with what to keep and avoid, and a comparison checklist for faces and marks."
how_to_use:
  - "Scan the photo at the highest quality you can. Every repair starts from the scan quality."
  - "Say which damage matters most, such as a crease across a face. The plan repairs that first."
  - "Ask for a black and white repair before you try colour. It shows what the repair alone changes."
  - "Keep both files: the original scan and the restored copy. Keep the original exactly as it is."
tips:
  - "Compare the eyes first. If the eyes change, reject the result even if the rest looks better."
  - "Let some grain stay. A completely smooth old photo looks like a new face."
  - "Colour clothing last. Neutral faces and correct skin tones matter most."
  - "Label the colour version as restored. A future reader should know it is a reconstruction."
faq:
  - q: "Will restoration change my relative's face?"
    a: "It should not. The prompt keeps the original face, expression and age. Compare eye shape, nose and hairline before you accept a result."
  - q: "Should I colorize the photo?"
    a: "Try black and white repair first. Add colour only if you want it, and mark guessed colours in the family notes."
  - q: "Can it fix a torn photo where part of a face is missing?"
    a: "It can rebuild the tear line cleanly, but the missing part is a guess. The prompt marks that area and asks you to approve it."
  - q: "What tools does it work with?"
    a: "Any image editor or model that accepts a photo and a text instruction for restoration or colorization."
  - q: "Is the restored image a true record?"
    a: "No. It is an interpretation of the original. Keep the original scan and note which version is restored."
---

Old family photos carry more than faces. They carry grain, fading and small marks that show their age. A good restoration fixes the damage that hides the subject and leaves the rest alone.

Start with a careful scan and a clear list of damage. Repair in black and white first. Then decide whether colour adds to the memory or adds guesses you cannot check.

Compare the eyes and the smile before you accept a result. If the face changes, the repair failed, even if the image looks cleaner. Keep the original scan safe, and label the restored copy as a reconstruction.
