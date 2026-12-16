# Handoff: Christmas storybook project

This file lets a new Claude session continue the work. It was written on 2026-12-16.

## The idea
We're selling a personalized Christmas storybook for about €24, delivered as a PDF within an hour. Buyers find it through Meta ads. It's based on a Christmas-film campaign that reportedly made $494k (seen in a hackathon leaderboard and its ad library, mostly German and Swiss ads).

## What exists
| Thing | Where |
|---|---|
| Pitch doc for my brother | https://claude.ai/artifact/GP2RTd4oqN8mNpeSD3mvAH |
| Order page demo (12-spread story, add-ons, order-link flow, ads) | https://claude.ai/artifact/MmNUd14tydGyBe1gDaPi6D, source in `storybook-sample/` |
| Ad-writing skill (12 triggers, prompts) | `skills/ad-trigger-playbook/` and `skills/ad-trigger-playbook.zip` |
| Story art (12 images, GPT Image 2.6, about $0.04 each) | `storybook-sample/art/` |
| 6 ad images, 4:5 at 1088×1360 | `ads/`; the overview is `ads/all-6.jpg` |
| Prompts and a Gemini/Nano Banana script (no key set up yet) | `storybook-sample/prompts.json`, `storybook-sample/generate.py` |

## Decisions so far
- No photo uploads at launch. Buyers build the character from choices instead (hair, skin, pet, name, pronoun). A photo-likeness version is a +€15 upsell.
- Art style: warm 3D animated feature-film look, deep blue nights with gold light. Character descriptions for Mia and Biscuit are in `prompts.json`.
- Proposed add-ons: audio +€12, photo edition +€15, sibling +€9, printed hardback +€29 (ships January), grandparents' copy +€24, next year's story +€19.
- Deadline line used in the ads: "Order by Dec 23. Ready for Christmas Eve."
- Image generation that works: Vercel AI Gateway, model `openai/gpt-image-2.6-flare`, team "Danny's projects". For 4:5 ads, the size must be divisible by 16, so use 1088×1360.

## Still open
- The real brand name. "Our Christmas Story" is a placeholder in the ads and on the page.
- Which market and language to sell in. The ads are in UK English for now.
- Whether my brother is in, and the budget: lean (~€500) or realistic (€2–4k).
- Building the real thing: landing page with the character builder, Stripe checkout, the generation pipeline, private order links (Vercel + Supabase), and the delivery email.
- 9:16 Stories versions of the ads.
- Tracing the competitor's ads in the Meta Ad Library, which has to be done by hand in a browser because Meta blocks automated access.
