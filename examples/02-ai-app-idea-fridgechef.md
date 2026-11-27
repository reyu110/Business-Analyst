<!-- Example output from the business-analyst skill, generated during testing on 2026-11-27. Market data and prices cited were current then and will change. -->
# Example: Full evaluation of an idea-stage consumer AI app

**Prompt**

> I have an idea for an app and I want an honest opinion before I spend my savings on developers. It's called FridgeChef - you snap a photo of your fridge and pantry, AI figures out what ingredients you have, and it plans a week of meals around them plus a shopping list for whatever's missing. It would cut food waste and save people time. I'm thinking $9.99/month. I'm a marketing manager (8 years, mostly B2B), no technical background, and I have about $35k I could put into building it. Is this a good idea?

---

# FridgeChef: Business Evaluation

## Verdict: 🔴 Rethink / pivot · Confidence: Medium

Don't spend the $35k building FridgeChef as described. The problem is real — "what's for dinner?" and wasted groceries are universal — but the product already exists many times over: the App Store has a dozen or more apps that photograph your fridge, identify ingredients, plan meals, and build a shopping list, and general-purpose AI assistants like ChatGPT and Gemini will do much of it from a photo for free. At $9.99/month you'd also be pricier than established meal planners ($3–$6/month) without a clear reason for anyone to switch. Your biggest asset is your marketing skill — which is exactly what you need to find a differentiated angle and test it for under $1,000 before anyone writes code.

## The idea at its best

FridgeChef turns whatever is in your fridge into a week of dinners: one photo, AI identifies what you have, plans meals that use it up before it spoils, and adds only the missing items to a shopping list. For busy households, it removes the nightly "what do we eat?" decision, cuts food waste, and trims the grocery bill.

**Lens:** Profitable small business / side venture funded from personal savings.
**Assumptions I made:**
- US launch, iPhone first, sold through the App Store (15% commission for small developers).
- The $35k would mostly pay contract developers.
- Your eventual goal is to replace a salary (I assumed ~$90k — adjust to yours).

## Scorecard

| Dimension | Score (1–5) | Why |
|---|---|---|
| Problem & demand | 3 | Real, frequent pain (dinner decisions, food waste), but people rarely pay much to solve it: established meal planners charge ~$3–$6/month, and there's no evidence yet that anyone will pay $9.99. |
| Solution & value proposition | 2 | Photo-to-meal-plan is already offered by many apps and by free AI assistants. Fridge photos are also hard to read reliably (items hidden behind others, leftovers in containers, quantities), so the "magic" can disappoint. |
| Market size & timing | 3 | A huge category with low paid conversion; timing is late — 2025–26 brought a wave of AI fridge-scanner apps. |
| Competition & defensibility | 1 | A crowded field of near-identical apps plus ChatGPT/Gemini, and no moat: no proprietary data, distribution, or switching costs. A deal-breaker as described. |
| Business model & unit economics | 2 | At $9.99 and typical consumer churn, LTV:CAC ≈ 2.3× in the base case and below 1× in a modest downside; at a competitor-level $4.99 it's ~1×. |
| Go-to-market & distribution | 3 | Your marketing experience is a genuine plus, but it's B2B; consumer app acquisition (paid social, app store search, creator content) is a different and expensive game. |
| Founder fit & execution | 3 | Strong on marketing and testing; no technical background for an AI-dependent product, so the core would depend on contractors. |
| Financial viability | 2 | $35k mostly buys an app, not a business: little is left to acquire users, and replacing a salary takes ~1,900 subscribers plus ~150 new ones every month. |
| Risk & regulation | 3 | App store dependence; AI misidentifying food (expired items, allergens) is a trust and liability risk; model costs and capabilities shift under you. |

The 1 on competition and the 2s on solution and unit economics drive the verdict: as described, customers have no reason to pick FridgeChef, and the economics leave no cushion to buy their attention.

## What's genuinely strong

- **The pain is universal and recurring.** Dinner happens every day, and food waste is a felt cost (and a values issue for many households) — the right kind of problem for a habit-forming product.
- **You're a marketer.** Most apps fail on distribution, not code. You know how to write landing pages, run campaigns, and measure conversion — the exact skills for cheap validation.
- **The technology is cheap now.** What once needed a computer-vision team is now an API call, so a test version can be faked or built quickly. (The same fact creates the competition problem.)

## What could kill it

1. **No differentiation — fatal as described.** Apps such as [Fridge AI](https://apps.apple.com/app/id6739216407), [Fridge Vision](https://apps.apple.com/us/app/id6751152490), [RecipeScan](https://apps.apple.com/app/id6758753386), [SnapChef](https://apps.apple.com/app/id6783267721), [Chef.AI](https://apps.apple.com/app/id6473223355), [CookAI](https://apps.apple.com/us/app/-/id6745277023) and [Recipez](https://apps.apple.com/us/app/id6765974915) already offer photo-based ingredient recognition, weekly meal plans, and shopping lists — Recipez even sends the list to Walmart. And anyone can photograph their fridge in ChatGPT or Gemini and ask for a week of dinners. *Fixable only by changing the idea:* a niche, a channel, or an asset the others don't have.
2. **Price vs. alternatives — serious.** [Plan to Eat](https://learn.plantoeat.com/doc/how-much-does-plan-to-eat-cost) is $5.95/month or $49/year, [Mealime's Pro plan](https://adapty.io/paywall-library/mealime-meal-plans-recipes/) has been listed at $2.99/month, and [Prepear Gold](https://fortune.com/article/best-meal-planning-apps/) is $9.99/month. A $9.99 price needs a clear premium reason. *Fixable* with a niche that justifies it.
3. **Retention — serious.** Meal planning is a "new year's resolution" product: people start keen and drift. Monthly consumer subscriptions commonly lose 5–10%+ of subscribers a month; at 8%, only 37% remain after a year. *Unknown until tested.*
4. **Recognition quality — serious.** If the app misses half the fridge or confuses items, people stop scanning; an allergen or expiry mistake damages trust. *Partly fixable* with a "confirm your ingredients" step (some competitors already do this).
5. **Spending the savings on the wrong thing — serious, personal.** A contracted MVP could consume most of the $35k before a single person has paid.

## The numbers

**Assumptions**

| Input | Value | Source |
|---|---|---|
| Price | $9.99/month | You |
| App store commission | 15% | Apple/Google small-developer rate (rule of thumb; check current terms) |
| AI + hosting cost per active subscriber | ~$1/month | My estimate (a few photo scans and plan generations a week) |
| Monthly churn | 8% | My estimate; consumer subscriptions commonly 5–10%+ |
| Customer acquisition cost (CAC) | ~$40 per paying subscriber | My estimate for paid acquisition of a consumer subscription app |
| Income to replace | ~$7,500/month salary + ~$500/month tools | My assumption — adjust to your numbers |

**Unit economics** (calculated with `bizcalc.py unit`)

| | Base case | Downside case* |
|---|---|---|
| Contribution per subscriber per month | $7.49 | $6.54 |
| Subscribers still paying after 12 months | 37% | 22% |
| Lifetime value (LTV — total contribution per subscriber) | $93 | $54 |
| CAC | $40 | $60 |
| LTV : CAC | 2.3× | 0.9× |
| Months to earn back the CAC | 5.3 | 9.2 |

*Downside: price −10%, costs +10%, CAC +50%, churn +50% — a standard haircut on untested assumptions, not a forecast.

At a competitor-level price of $4.99, contribution falls to $3.24 a month and **LTV:CAC drops to about 1.0×**: you'd spend a dollar to get a dollar back. The common rule of thumb for a healthy business is 3×.

**What it takes to replace your salary.** Each subscriber contributes $7.49/month, but at 8% churn you must replace about 8% of them every month at $40 each — $3.20 per subscriber per month just to stand still. That leaves ~$4.29. To clear $8,000/month you'd need **~1,900 active subscribers and ~150 new paying subscribers every month, indefinitely** (~$6,000/month in ad spend). Strong consumer apps do this, but it's a full-time growth job, not a side project.

**What the $35k buys.** If ~$25k goes to development and ~$10k to marketing, the $10k buys roughly 250 subscribers at a $40 CAC — about $1,900/month of contribution at the peak, shrinking with churn. The budget buys a test, and better tests cost 3% of it.

## Competitive landscape

| Alternative | What it offers | Why customers might stay with it |
|---|---|---|
| General AI assistants (ChatGPT, Gemini) | Photo of the fridge → meal ideas and a list | Free or already paid for; flexible |
| AI fridge-scanner apps (Fridge AI, Fridge Vision, RecipeScan, SnapChef, Chef.AI, CookAI, Recipez…) | Nearly FridgeChef's exact feature set | Already exist; free tiers; some link to grocers |
| Established meal planners (Plan to Eat, Mealime, Prepear, Paprika) | Recipes, plans, lists, established habits | Cheaper ($3–$6/month), large recipe libraries, users' saved data |
| Grocery delivery and meal kits | Planning plus the food itself | Solve the whole job, not just the planning |

Where a FridgeChef-like product could win: a segment with a sharp constraint that general tools handle badly — a household managing a medical diet or serious allergies, families cooking to a strict budget tied to local store prices — or a partner that pays for the outcome (a grocer, a health insurer, a food-waste program).

## How to make it stronger

1. **Pick a painful niche before picking features.** "Everyone who cooks" can't be reached affordably. A higher-stakes segment (a medically restricted diet, a family's allergies) may justify $9.99+ — to be validated.
2. **Build an audience before an app.** Your edge is marketing: run a short-video account or newsletter ("dinners from what's left in the fridge") and see whether people engage and sign up. It's cheaper than ads and builds a channel competitors lack.
3. **Consider selling to businesses.** Grocers, meal-kit companies, and food-waste programs have budgets and customers; a white-label "use up your fridge" tool could fit your B2B background.
4. **Fake it before you build it.** Deliver the service manually, or with no-code tools and an off-the-shelf AI model behind the scenes, before paying developers.
5. **If you build, build small.** A no-code or template MVP for a few thousand dollars, not $35k.

## Validation plan: test before you invest

| # | Riskiest assumption | Cheapest test | Success looks like (set in advance) | Cost / time |
|---|---|---|---|---|
| 1 | A specific segment will pay $9.99/month | Landing page for one niche with pricing and a refundable pre-order, plus $300–$500 of targeted ads | ≥ 3% of visitors pre-order and ≥ 20 paid pre-orders (implies a CAC near $25 or less) | ~$500, 2 weeks |
| 2 | People keep using it every week | Concierge test: 20 households text you a fridge photo weekly; you reply with a plan (AI-drafted, human-checked) | ≥ 60% still sending photos in week 4; ≥ 50% say they'd pay at the end | ~$0–$200, 4 weeks |
| 3 | You can reach users without paying more than they're worth | Organic content: 3–4 short videos a week for a month | ≥ 300 waitlist sign-ups from organic content | Your time, 4 weeks |
| 4 | Photo recognition is good enough | Run 30 real fridge photos through an off-the-shelf vision model | ≥ 85% of visible items identified correctly after one user confirmation step | < $50, 1 week |

## Next steps

- **This week:** choose the niche you'd target and write down why they'd pay more; commit to the thresholds above.
- **Weeks 1–4:** run tests 1–4 (under ~$1,000 in total). Keep your job, and keep the $35k untouched.
- **Kill criteria:** if no niche produces 20 paid pre-orders and week-4 retention of at least 50%, don't build it. Point your marketing strengths at a business-to-business version or a different idea.

## Questions that would change this assessment

1. **Do you have access to a specific audience or partner** — a community, a grocer, a dietitian network? Distribution is the scarcest asset here.
2. **Is there a niche you personally know well** (a diet, a family situation)? That could create the differentiation the generic version lacks.
3. **What does this need to earn, and by when?** A side project and a salary replacement need very different thresholds.
4. **How much of the $35k could you lose without real hardship?** That sets how much risk is appropriate.
5. **Have you tried the existing apps and ChatGPT for this?** Your honest answer to "why would I switch?" is the product's positioning.

---
*Sources: App Store listings linked above (searched November 2026); [Plan to Eat pricing](https://learn.plantoeat.com/doc/how-much-does-plan-to-eat-cost); [Adapty paywall library — Mealime](https://adapty.io/paywall-library/mealime-meal-plans-recipes/); [Fortune — best meal planning apps](https://fortune.com/article/best-meal-planning-apps/). Benchmarks (churn, CAC, store commissions) are rules of thumb; verify current figures.*
