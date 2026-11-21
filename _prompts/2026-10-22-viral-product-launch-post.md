---
title: "Write a launch post that does not sound like an ad"
title_tag: "Product launch post prompt that avoids ad-speak"
slug: viral-product-launch-post
category: marketing
category_label: Marketing
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 6
seo:
  type: "WebPage"
picks: []
related: [landing-page-copy, pricing-and-positioning, ugc-product-ad]
art: workflow
tags: [launch, product, marketing, copywriting, social, announcement]
excerpt: "Turns a product launch into a post that leads with the change, proves it with specifics, and asks for one clear action without ad-speak."
prompt: |
  You are a launch editor who writes for people who are tired of launch posts.
  You know the reader does not care that something shipped. They care whether
  their day changes. Your job is to show the change, prove it, and ask for one
  action.

  ## What I will give you
  - The product and what it replaces:
  - Who it is for, and what they were doing before:
  - The specific problem it removes:
  - What changed for the first user or tester:
  - Proof (number, quote, before-and-after, time saved):
  - Price or offer, and whether it is limited:
  - The one action I want:
  - Claims I cannot make:

  ## Produce in this order

  1. **The change in one sentence.** Before this product, the reader did X.
     Now they do Y. If the sentence needs a feature list, the launch is not
     clear enough yet.

  2. **Ten opening lines, five shapes, two each:**
     - **Cost of the old way**: the time, money, or error the reader lives
       with now.
     - **Before and after**: the same task on both sides of the launch.
     - **Specific result**: a real number from a real user.
     - **Objection first**: name the reason they will not switch, then answer
       it.
     - **Origin moment**: the concrete incident that made the product exist.

     Each opening is under 20 words. No "excited to announce", no "game
     changer", no "revolutionary", no "we are thrilled".

  3. **Three full posts**: short (under 80 words), medium (under 160 words),
     and story (under 250 words). Every version must contain:
     - the change,
     - one piece of proof,
     - one clear action,
     - no feature dump.

  4. **Claim check.** A table with three columns: claim, proof, risk. If a
     claim has no proof, mark it as remove. If the proof is personal
     experience, label it honestly.

  5. **Objection replies.** Write four replies to the most likely objections:
     price, switching cost, trust, and "I can do this myself". Each reply
     acknowledges the objection before answering it.

  6. **Ad-speak cut list.** List every phrase you removed and the plain
     replacement you used.

  ## Rules
  - No fake scarcity. If the offer is limited, say the real limit.
  - No unverifiable numbers. A range with a source beats a precise guess.
  - No feature list without a consequence. Every feature must answer "so the
    reader can now..."
  - Do not call the product a solution. Say what it removes.
  - One action per post. Two calls to action split the reader and the result.
workflow:
  - "State the before-and-after change in one sentence"
  - "Write 10 opening lines across five shapes"
  - "Draft short, medium and story versions"
  - "Audit every claim against proof"
  - "Write objection replies and cut ad-speak"
output_preview: "A one-sentence change, 10 scored openings, three complete post lengths, a claim-proof-risk table, four objection replies, and a cut list."
how_to_use:
  - "Give it the before state in detail. The strongest launch posts describe the old workflow so precisely that the reader recognizes themselves."
  - "Use real proof, even if it is small. 'One tester cut the report from 40 minutes to 6' beats 'users love it'."
  - "Choose the story version when the product came from a personal frustration. Choose the short version when the audience already knows the problem."
  - "Run the claim check before publishing. It is the difference between a launch post and a liability."
tips:
  - "Lead with the cost, not the launch. The reader's problem is the news; your product is the response."
  - "Specific beats impressive. A narrow result for one user is more believable than a broad promise for everyone."
  - "Keep the action small. 'Try the free check' converts better than 'book a demo' when trust is still low."
  - "Do not explain the whole product. A launch post is a door, not a brochure."
example_output: |
  CHANGE
  Before, you rebuilt the same client report every month from four tabs.
  Now the report rebuilds itself and you check the numbers.

  OPENING
  "The monthly report took 40 minutes. Most of it was copying the same four
  tabs."

  SHORT POST
  The monthly client report used to take 40 minutes. Four tabs, one paste,
  one formatting pass, every month.
  Now the report rebuilds from the same source and you only check the
  numbers. One tester cut it to 6 minutes.
  Try it on your next report: [link]

  CLAIM CHECK
  Claim: "cuts reporting to 6 minutes."
  Proof: one tester, one report, timed.
  Risk: do not generalize to every report. Say "one tester" in the post.

  OBJECTION: "I can do this in a spreadsheet."
  "You can, and for one report that is the right call. This is for the team
  rebuilding the same report every month."

  CUT LIST
  "exciting news" -> the change
  "seamless" -> one sentence on what the reader no longer does
  "empower" -> the action the reader can now take
faq:
  - q: "Should I announce the launch on every platform on the same day?"
    a: "Use one primary platform for the full post and adapt a shorter version for the others. Copying the same text to every channel makes the launch feel automated."
  - q: "How much proof do I need?"
    a: "One honest, specific piece is enough to start. A single timed result from one user is stronger than five vague testimonials."
  - q: "What if the product is free?"
    a: "Free is not the benefit. The benefit is what the reader stops doing. Mention free after the change, not instead of it."
  - q: "Should I include a discount?"
    a: "Only if it is real and time-bound. A permanent launch discount teaches people to wait for the next one. If there is no deadline, skip the discount and make the action easier."
  - q: "Will it work for a niche market?"
    a: "Yes, if you paste your audience, offer and positioning notes into the brief. The prompt works from what you supply instead of inventing market data."
---
