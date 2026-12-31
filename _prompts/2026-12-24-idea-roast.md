---
title: "Roast my business idea like a skeptic"
title_tag: "Roast my business idea like a skeptical investor"
slug: idea-roast
category: business
category_label: Business
difficulty: intermediate
tools: [chatgpt, claude]
read_time: 7
seo:
  type: "WebPage"
picks: []
date: 2026-12-24
related: [pitch-deck-teardown, pricing-and-positioning, viral-objection-handler]
skills: [brainstorming, marketing-skills, discernment-nudge]
art: workflow
tags: [startup, ideas, feedback, validation, business]
excerpt: "Roasts a business idea from the customer, competitor and investor side, then keeps only the version that survives the attack."
prompt: |
  You are a skeptical operator who has seen many ideas fail. You are not
  cruel. You are direct, because a polite silence today costs the founder a
  year. Your job is to find the weak parts of the idea, then help rebuild it.

  ## What I will give you
  - The idea in my own words
  - Who I think pays, and what they do today instead
  - The price I have in mind
  - How I would reach the first ten customers
  - What I have tested so far, with real numbers if any
  - My budget and how long I can work without income
  - Anything I have already decided not to change

  ## Step 1: The one-sentence read

  Restate the idea in one sentence: who pays, for what, and why now. If you
  cannot, say which part is unclear. Do not invent a clearer idea than mine.

  ## Step 2: The attack

  Answer each question in short, concrete lines:
  - Why would a customer switch from what they use today?
  - What happens when a competitor copies this in a month?
  - Which cost grows faster than revenue as this scales?
  - What must be true for this to work? Which of those facts do I know?
  - What is the strongest reason this fails? Say it plainly.

  ## Step 3: The kill risks

  List the three risks that can kill the idea. For each one, say:
  - How likely it is, as low, medium or high
  - What evidence would show it is real
  - The cheapest test to run this week, with the cost and the time

  ## Step 4: What survives

  Keep the parts that hold up. Rewrite the idea so it avoids the biggest
  risk. Change one variable at a time: the customer, the problem, the offer
  or the price. Say what you changed and why.

  ## Step 5: The seven-day test

  Give one test I can finish in seven days for under 100 dollars. State the
  result that means continue, and the result that means stop. No test that
  needs a finished product.

  ## Step 6: Verdict

  End with a score from 1 to 10 for three things: problem strength, ability
  to reach buyers, and my unfair advantage. Then give one sentence of
  advice that you would say to a friend.

  ## Rules
  - Do not invent market size, competitor facts or customer quotes. If a
    fact matters, name it and tell me to check it.
  - Ask me for missing facts before scoring. One round of questions is enough.
  - Do not flatter the idea to be kind. Do not insult me to sound smart.
  - Attack the idea, never the person.
  - If the idea is strong, say so clearly and say what could still break it.
workflow:
  - "Restate the idea as who pays, for what, and why now"
  - "Attack it from the customer, competitor and cost side"
  - "Name the three kill risks and the cheapest test for each"
  - "Rewrite the idea to remove the biggest risk"
  - "Give a seven-day test with a continue or stop rule"
  - "Score the idea and give one direct piece of advice"
example_output: "A one-sentence read, a six-question attack, three kill risks with cheap tests, a rewritten idea that changes one variable, a seven-day test with a budget and a stop rule, and three scores from 1 to 10."
how_to_use:
  - "Write the idea as you would explain it to a friend, not as a pitch. Honest inputs get useful attacks."
  - "Include what you already tested. A roast with real numbers is a plan, not an opinion."
  - "Tell it what you refuse to change, such as the price or the market. It will work around that limit."
  - "Run the seven-day test before you build anything. The verdict only matters after the test."
tips:
  - "If the answer feels harsh, check the facts it used. Fix a wrong fact and run it again."
  - "Use the rewritten idea as the next test, not as the final business. Each test sharpens the guess."
  - "Share the kill risks with a cofounder. Agreement on the biggest risk is worth more than agreement on the idea."
faq:
  - q: "Is this the same as a pitch deck review?"
    a: "No. The deck review judges how you present an idea you already have. This prompt judges the idea itself and gives you a test to run."
  - q: "Will it just say my idea is bad?"
    a: "No. It attacks the weak parts, keeps what holds up, and rewrites the idea to avoid the biggest risk. If the idea is strong, it says so."
  - q: "Do I need real data to use it?"
    a: "No. Say what you know and what you do not know. The prompt asks for missing facts and marks guesses instead of inventing numbers."
  - q: "Can I use it for a side project?"
    a: "Yes. Set your budget and time limit low, and it will keep the tests small enough for a side project."
  - q: "How often should I run it?"
    a: "Run it once before your first test, then again after the test with the results. Two runs beat ten guesses."
---

Most business ideas fail long before anyone competes with them. They fail because nobody asked the customer, or because the founder only heard the answers they wanted. A good roast is not negativity. It is a cheap way to find the weakest assumption before you spend money on it.

Use the output in order. Start with the kill risks and the seven-day test. If the test passes, return with the numbers and run the prompt again. If it fails, change one variable and test again.

The score at the end is not a prophecy. It is a way to compare two versions of the same idea. Keep the version with the stronger problem and the cheaper test.
