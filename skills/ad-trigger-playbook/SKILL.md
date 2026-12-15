---
name: ad-trigger-playbook
description: Writes static Meta (Facebook + Instagram) ad concepts and ready-to-paste image prompts for any product, using 12 creative triggers taken from a high-volume seasonal gift campaign (deadline + promise, borrowed packaging, phone-screen wraps, buyer call-outs, reaction quotes and more). Use when the user wants Meta or Instagram ad ideas, ad creatives, image-ad prompts, a creative brief for paid social, localized ad copy, or a daily budget review for Meta ad sets, or when they say "use the ad-trigger-playbook skill".
---

# Ad Trigger Playbook

Takes the user from a product to a launch plan in seven steps. Run them in order and finish each step before starting the next. The user may jump straight to a later step (for example "localize this winning ad" or "review my numbers"). Then run only that step, asking only for the inputs it needs.

Reference files (read each one when its step comes up):
- `references/triggers.md`: the 12 triggers and the style rules. Read before Step 3.
- `references/image-prompts.md`: the templates for the standard ad image and the phone-screen ad. Read before Steps 4 and 5.
- `references/launch.md`: the launch rules and the daily-review rules. Read before Step 7.

## How to work with the user

- Give one step per message. End each step by saying what comes next and asking whether to continue.
- Write every prompt you give the user in a fenced code block so they can copy it in one click.
- Never invent proof (reviews, numbers, customer quotes). If the brief has none, leave proof out of the ads, or mark the line `[needs real quote]`.
- Concepts must be genuinely different ideas. A new headline on the same picture doesn't count.

## Step 1: Product brief

If the user gave a product link, read the page yourself (with web fetch or a browser, if you have one). Fill in every field the page answers and mark it "(from the site)". If you can't open the link, ask the user to paste the page text or screenshots. If they gave only a one-line description, start from that.

Then ask about each missing field, one question at a time. For fields the page already answered, only ask the user to confirm. The two answers that matter most are **THE RESULT** and the **DEADLINE**.

Fields:
- PRODUCT: what it is, in one sentence a 60-year-old would understand.
- PRICE: the price and any offer.
- THE RESULT: what the buyer literally sees, holds or receives. Make it visual ("a film with their names in the opening credits", not "a personalised experience").
- PERSONALISATION: what changes for each customer (names, photos, city, pet, date…). Write "none" if nothing does.
- DEADLINE: the last day to order and still get it in time, and the moment it's for. Write "none" if there isn't one.
- WHO PAYS vs WHO RECEIVES: list both.
- BUYER SEGMENTS: 5–8 specific groups.
- MARKETS: countries, languages, and any dialect worth using.
- PROOF: reviews, reactions, numbers, real customer quotes.
- FIRST STEP: the low-commitment call to action (free preview, see your poster, try it free).
- BRAND: name, colours, logo description.

Print the finished brief as a labelled list.

**Fit check:** If DEADLINE, PERSONALISATION and WHO RECEIVES are all "none" or "the buyer", tell the user plainly that triggers 1, 6, 8 and 12 will be weaker for this product. Suggest substitutes, such as an evergreen occasion, a launch-price deadline, or showing the product in a customer's hands.

## Step 2: Share the triggers

Read `references/triggers.md` and give the user a short summary of the 12 triggers, one line each, so they know the vocabulary. Don't paste the whole file unless they ask for it.

## Step 3: 20 concepts

Write 20 static ad concepts for Meta that follow these rules:
- Each concept uses exactly ONE trigger, and the 20 concepts cover all 12 triggers at least once.
- Each concept targets ONE buyer segment from the brief.
- The finished result is visible inside every image (names on a screen, the product in someone's hands). Never describe the product in abstract words.
- The headline is at most 8 words and sounds the way a person talks. The subline is at most 10 words.
- The bottom strip always holds the brand name, the CTA from the brief, and the deadline line (if there is a deadline).
- At least 3 concepts use trigger 4 (phone-screen wrap), and at least 3 use trigger 6 (call out the buyer).
- No two concepts share both a scene and a headline structure.

Output a table with the columns **# · Trigger · Buyer · Headline · Subline · Scene** (one sentence describing what we see) **· Why it stops the scroll** (one line). Then pick the 6 strongest concepts and give a one-line reason for each pick.

## Step 4: Image prompts for the top 6

Read `references/image-prompts.md`. For each of the 6 picks, fill in the standard ad template completely, so no `[brackets]` are left. Use the phone-screen template for concepts built on trigger 4. Give each prompt its own code block, headed with the concept number and headline.

Tell the user which image model to use: GPT Image or Nano Banana (or whichever current image model renders text best). Text accuracy matters most here, so suggest generating 2–4 versions and choosing the one where every word is spelled correctly. Make the 4:5 version first, then the 9:16 Stories version from the same card.

## Step 5: Phone-screen versions

If the top 6 picks don't already include one, write at least one lock-screen prompt and one input-field prompt (and a notes-list prompt if it fits), using the phone-screen template. Each one is tested as its own ad set.

## Step 6: Localize

Do this step if the brief lists more than one market or a dialect. Use the user's winning lines, or the top concepts if they haven't launched yet. For each market, write the headline, subline, CTA and deadline line the way a local would actually say them:
- Use the local dialect or regional word where people use it every day (for example Swiss German vs standard German, "heuer" in Austria, Québécois vs French).
- Where a concept allows it, swap in a famous local place: "Fell in love in [CITY]?"
- Keep each line about the same length so it fits the same card, and use the local date format.
- Flag any line that only works in one market.

Output one table per market with the columns **Headline · Subline · CTA · Deadline line · Note**. Keep the picture the same and change only the words.

## Step 7: Launch and daily review

Read `references/launch.md`. Give the user the launch structure. Then offer the daily review: they paste yesterday's numbers for each ad set, along with their break-even return on ad spend (ROAS), and you apply the rules in that file. Remind them these are rules of thumb from one campaign, not guarantees. They should set their own budgets based on what they can afford to lose.
