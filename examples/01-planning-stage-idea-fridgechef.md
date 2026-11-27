<!-- Example output from the business-analyst skill, generated during testing on 2026-11-27. Market data and prices cited were current then and will change. -->
# Example — Planning stage: an app idea with $35k of savings at stake

**Prompt**

> I have an idea for an app and I want an honest opinion before I spend my savings on developers. It's called FridgeChef - you snap a photo of your fridge and pantry, AI figures out what ingredients you have, and it plans a week of meals around them plus a shopping list for whatever's missing. It would cut food waste and save people time. I'm thinking $9.99/month. I'm a marketing manager (8 years, mostly B2B), no technical background, and I have about $35k I could put into building it. Is this a good idea?

---

# FridgeChef: Business Analysis Report

**Stage:** Planning — idea stage, nothing built yet · **Lens:** Profitable small business / side venture funded from personal savings · **Date:** 27 November 2026
**Based on:** the founder's one-paragraph description (concept, $9.99/month price, background, $35k budget) and web research on competing apps, meal-planner pricing, and market-size estimates (November 2026).

---

## 1. Executive summary

**Verdict:** 🔴 Rethink / pivot · **Confidence:** Medium · **Decision: Don't build the MVP yet, and don't spend the $35k on development.** Rework the concept around a specific, underserved segment or a different channel, then validate it with tests that cost under ~$1,000 before writing any code.

**Bottom line.** The problem is real — "what's for dinner?" and wasted groceries are universal and recurring — but the product as described already exists many times over. The App Store has a dozen or more apps that photograph a fridge, identify ingredients, plan meals, and build a shopping list, and general-purpose AI assistants such as ChatGPT and Gemini do much of it from a photo at no extra cost. At $9.99 a month FridgeChef would also cost more than established meal planners ($3–$6 a month) without a clear reason to switch. Consumer-subscription economics make that worse: at typical churn, a subscriber is worth about $93 in lifetime contribution, so paid acquisition barely pays back. The founder's biggest asset is marketing skill — exactly what's needed to find a differentiated angle and test it cheaply.

**Key numbers**

| Metric | Value | Basis |
|---|---|---|
| Price | $9.99/month | Provided |
| Contribution per subscriber-month | ~$7.49 (after 15% store fee and ~$1 AI/hosting cost) | Estimated |
| Monthly churn | ~8% (consumer subscriptions commonly 5–10%+) | Rule of thumb |
| Lifetime value / CAC | ~$93 / ~$40 → LTV:CAC ≈ 2.3× (0.9× downside; ~1.0× at a $4.99 price) | Calculated |
| Subscribers needed to replace a ~$90k salary | ~1,900 active, plus ~150 new every month | Calculated |
| Capital to reach break-even, founder unpaid | ~$47k base case (vs. $35k available) | Calculated |
| Serviceable market (estimate) | ~$39M/year in paid AI meal planning; one research firm puts the whole US meal-planning app market at ~$566M | Estimated / researched |

**What has to be true**
1. ⚠️ **Customers choose FridgeChef over existing apps and general AI assistants.** *Doubtful:* the core feature is widely available.
2. ❓ **People will pay $9.99 a month** — roughly double established meal planners. *Unproven.*
3. ⚠️ **Subscribers stay long enough to repay their acquisition cost.** *Doubtful:* meal planning is a habit people drop; at 8% monthly churn only 37% remain after a year.
4. ❓ **Photo recognition is reliable enough** that people keep scanning. *Unproven:* fridge photos hide items, containers, and quantities.
5. ❓ **Customers can be acquired for about $40.** *Unproven:* consumer app acquisition is expensive, and the founder's experience is in B2B marketing.

**Top strengths:** a universal, recurring problem · a founder with marketing skills · cheap technology that makes testing fast.
**Top risks:** no differentiation from existing apps and free AI · consumer-subscription economics · spending most of the savings before learning anything.

---

## 2. Business overview and stage

**The idea at its best.** FridgeChef turns whatever is in your fridge into a week of dinners: one photo, AI identifies what you have, plans meals that use it up before it spoils, and adds only the missing items to a shopping list. For busy households it removes the nightly decision, cuts food waste, and trims the grocery bill.

**How it makes money.** A $9.99 monthly subscription, sold through the app stores.

**Stage assessment.** **Planning — idea stage.** Nothing is built and nothing has been tested with customers, so the evidence sits at rungs 1–3 of the ladder: the founder's conviction plus market proof that people use meal-planning apps. That's normal for an idea. The questions are whether the opportunity is attractive if the assumptions hold, how plausible those assumptions are, and whether there's a cheap way to test them.

**The founder's position.** A marketing manager with 8 years of mostly B2B experience, no technical background, and about $35k of savings to invest. Keeping the job while testing is assumed (and recommended).

**Assumptions made for this report**
- US launch, iPhone first, sold through the App Store (15% small-developer commission).
- The $35k would mostly pay contract developers (~$25k), with ~$10k left for marketing.
- The eventual goal is to replace a salary (~$90k assumed — adjust to yours).

## 3. Problem and customer analysis

**Beachhead customer.** As described, "anyone who cooks" — too broad to reach affordably. Higher-value candidates: households managing a medically restricted diet or serious allergies; families feeding several people on a tight budget; people who batch-cook or meal-prep weekly.

**Problem severity.** Frequent (daily) and mildly painful: decision fatigue, wasted food, extra grocery trips. Real, but people rarely pay much to solve it — the main established meal planners charge a few dollars a month, and many people use free recipe sites or simply improvise.

**Buyer vs. user.** Usually the same person — the household's main cook — which keeps the sale simple.

**Demand evidence.** Category demand is proven (people use and pay for meal planners). Demand for *this* product at *this* price is untested.

## 4. Market analysis

**Bottom-up sizing** (illustrative estimates — the factors are assumptions, not data)

| Step | Factor | Result |
|---|---|---|
| US households | ~130 million | 130,000,000 |
| Plan meals and would try an AI planner | 10% (estimate) | 13,000,000 |
| Would pay for one | 5% (estimate) | 650,000 |
| × average annual spend on a paid meal app | ~$60 | **~$39M a year** |

**Top-down cross-check.** Research firms' estimates vary widely: one puts the US meal-planning app market at about [$566M in 2025](https://www.snsinsider.com/reports/meal-planning-app-market-11549), while global estimates for 2025 range from roughly $380M to $1.5B. These reports use different definitions, so treat them as order-of-magnitude only. Either way, the market is large enough; the constraint is winning share in it.

**Realistic share.** 10,000 subscribers at $9.99 — about 1.5% of the bottom-up paying pool — would be ~$1.2M a year. That's a meaningful business, and it would take a large, sustained marketing effort to reach.

**Trends and timing.** Interest in reducing food waste and grocery costs is a tailwind. But timing is late for the core feature: 2025–26 brought a wave of AI fridge-scanner apps, and general AI assistants added image understanding.

**Market structure.** Consumers have endless free substitutes (high buyer power); app stores take a cut and control discovery (supplier power); entry is nearly free with AI APIs; rivalry is intense. Structurally a tough market for an undifferentiated app.

## 5. Competitive analysis

| Alternative | Type | What it offers | Pricing | Strengths | Weaknesses |
|---|---|---|---|---|---|
| ChatGPT, Gemini and other assistants | Substitute | Photo of the fridge → meal ideas, plans, lists | Free tiers or already paid for | Flexible; no new app | Not purpose-built; no shopping integration |
| [Fridge AI](https://apps.apple.com/app/id6739216407), [Fridge Vision](https://apps.apple.com/us/app/id6751152490), [RecipeScan](https://apps.apple.com/app/id6758753386), [SnapChef](https://apps.apple.com/app/id6783267721), [Chef.AI](https://apps.apple.com/app/id6473223355), [CookAI](https://apps.apple.com/us/app/-/id6745277023), [Recipez](https://apps.apple.com/us/app/id6765974915) | Direct | Fridge-photo ingredient recognition, weekly plans, shopping lists (Recipez sends lists to Walmart) | Free tiers and subscriptions | Already exist with nearly identical features | Unproven accuracy; crowded |
| [Plan to Eat](https://learn.plantoeat.com/doc/how-much-does-plan-to-eat-cost), [Mealime](https://adapty.io/paywall-library/mealime-meal-plans-recipes/), [Prepear](https://fortune.com/article/best-meal-planning-apps/), Paprika | Indirect | Recipes, plans, lists | ~$3–$6/month (Prepear Gold $9.99) | Established habits, recipe libraries, saved data | No photo-based inventory |
| Grocery delivery and meal kits | Substitute | Planning plus the food | Per order | Solves the whole job | Costly |

**Positioning.** As described, FridgeChef has no point of difference that customers can't already get, often for free. Where a FridgeChef-like product could win: a segment with a sharp constraint general tools handle badly (medical diets, severe allergies, strict budgets tied to local store prices), or a partner that pays for the outcome (a grocer, insurer, or food-waste program).

**Defensibility.** None today — no proprietary data, distribution, or switching costs. Possible over time: a niche community, partnerships, or proprietary data on what households actually buy and waste.

**Likely competitive response.** Little needs to happen: the features already exist. If FridgeChef found a winning niche, other apps could copy the feature quickly — so the moat would have to be the audience and the partnerships, not the code.

## 6. Product and MVP assessment

**Value proposition.** Convenient, but only marginally better than what users can already do with free AI tools or existing apps.

**Critique of the implied MVP.** The plan implicitly makes the MVP a full app built by contractors for most of the $35k. That's backwards for this stage:
- **It doesn't test the riskiest assumptions first** — willingness to pay, retention, and acquisition cost — none of which need a finished app.
- **It isn't minimal.** A concierge version (households text a fridge photo; you reply with a plan drafted by an off-the-shelf AI model and checked by you) tests the value in a week for almost nothing.
- **No success metrics are defined.** Without thresholds set in advance, any launch will look "promising".
- **The budget is sized to build, not to learn** — and it doesn't reach break-even even in an optimistic case (section 11).

## 7. Traction and validation evidence

**Validation so far:** none — no interviews, waitlist, or pre-sales. Expected at the idea stage, but it means every number below is a hypothesis.

**Assumption register (summary — the full register is in Appendix A).** The assumptions rated *Doubtful/Implausible* or *High impact with no evidence*:

| Assumption | Value | Rating | Why |
|---|---|---|---|
| Customers choose FridgeChef over alternatives | — | Implausible as described | Nearly identical apps and free AI assistants exist |
| Price | $9.99/month | Optimistic | About double established meal planners |
| Monthly churn | ~8% assumed | Plausible but high impact | Consumer subscriptions commonly lose 5–10%+ a month |
| CAC | ~$40 | Unproven, high impact | Consumer app acquisition is expensive; untested |
| Recognition accuracy | Implicitly "good enough" | Unproven, high impact | Fridge photos are hard to read reliably |

## 8. Business model and unit economics

**Pricing.** $9.99 sits at the top of the range; established planners charge $3–$6. A premium needs a premium reason — a niche with higher stakes could supply one.

**Unit economics** (`bizcalc.py unit`; all inputs estimated)

| | Base case | Downside case* |
|---|---|---|
| Contribution per subscriber per month | $7.49 | $6.54 |
| Subscribers still paying after 12 months | 37% | 22% |
| Lifetime value (LTV) | $93 | $54 |
| Customer acquisition cost (CAC) | $40 | $60 |
| LTV : CAC | 2.3× | 0.9× |
| Months to earn back CAC | 5.3 | 9.2 |
| Active subscribers to cover $8k/month (≈ $90k salary + tools) | 1,068 | 1,223 |
| …including replacing churned subscribers | 1,865 | never |
| New subscribers needed every month to hold that level | 150 | — |

*Downside: price −10%, costs +10%, CAC +50%, churn +50%.

At a competitor-level price of $4.99, contribution falls to $3.24 and **LTV:CAC drops to ~1.0×** — a dollar of ads buys a dollar back. In the downside case, replacing churned subscribers costs more than they contribute, so no subscriber base covers a salary.

**Sensitivity.** Churn and price dominate: halving churn roughly doubles LTV; dropping to a competitive price halves it.

## 9. Go-to-market assessment

**Channels available.** Paid social and app-store search ads (expensive for consumer subscriptions), short-form content (food content performs well), creators and influencers, partnerships (grocers, dietitians, health programs), and app-store optimization.

**Fit with the founder.** Marketing skill is the founder's strongest asset, but B2B and consumer acquisition differ: consumer apps live on creative testing, virality, and store rankings. The B2B background fits a partnership route (selling to grocers or health programs) unusually well.

**Path to the first 100 / 1,000 subscribers.** 100 is achievable through content, communities, and a niche focus. 1,000+ paying subscribers at a sustainable CAC is the real test, and it needs a channel competitors don't already own.

## 10. Operations, team, and execution

- **Operations:** light — an AI model API, hosting, app-store accounts, customer support, and content.
- **Team:** no technical cofounder, so the core product would be outsourced and every iteration costs money. A technical partner, or no-code tools for the first versions, reduces that dependence.
- **Timeline:** a contracted app takes months; a concierge test takes days. Validation should come first.

## 11. Financial analysis

**Use of funds (implied).** ~$25k development, ~$10k marketing. Missing: ongoing AI and hosting costs, app-store fees, design, iteration after launch, legal (privacy policy, terms), and any pay for the founder.

**What the $35k buys.** $10k of marketing at a $40 CAC buys ~250 subscribers — about $1,900 a month of contribution at the peak, shrinking with churn. The budget buys a test, and better tests cost about 3% of it.

**Analyst's projection and scenarios** (`bizcalc.py ramp`: $25k development upfront; revenue starts at $300 a month; 75% contribution margin; $2,500 a month of fixed costs including ~$2,000 of marketing; founder unpaid)

| Scenario | Monthly revenue growth | Operating break-even | Capital needed | With $35k |
|---|---|---|---|---|
| Downside | 10% (and costs +10%) | Not within 24 months | $71k+ | Runs out around month 5 |
| Base | 20% | ~Month 15 (~$3,300 MRR, ~450 subscribers) | ~$47k (~$58k with a 25% buffer) | Runs out around month 5 |
| Upside | 30% | ~Month 11 | ~$40k | Runs out around month 5 |

**What this means.** Even in the upside case, the $35k runs out before break-even — and break-even here means covering a small marketing budget, not paying the founder. Replacing a salary needs ~1,900 subscribers (section 8). This is a side project with a long, uncertain path to meaningful income, not a near-term salary replacement.

**Funding fit.** Personal savings should fund validation (under ~$1,000), not development. If tests succeed in a niche, a small build (no-code or a lean contractor scope) can follow. Venture capital is unlikely to fund a me-too consumer AI app without strong traction.

## 12. Risk assessment

| Risk | Likelihood | Impact | Fatal or fixable | Mitigation |
|---|---|---|---|---|
| No differentiation from existing apps and free AI | High | High | Fatal as described | Niche, channel, or partner angle; test before building |
| Subscribers churn quickly | High | High | Fixable only with a stronger habit or need | Concierge test of week-4 retention |
| Acquisition costs exceed lifetime value | High | High | Fixable with a cheaper channel | Content and partnership tests with CAC ceilings |
| Photo recognition disappoints | Medium | High | Partly fixable | A confirm-ingredients step; test 30 real photos |
| Allergen or food-safety error | Low | High | Manageable | Clear disclaimers, user confirmation, conservative suggestions |
| Savings spent before learning | High | High (personal) | Fixable | Validate first; cap spending until thresholds are met |
| App store rule or fee changes | Medium | Medium | Manageable | Web sign-up option where allowed |

**Pre-mortem — the three most likely ways this fails within 18 months**
1. The app launches into a crowded store, users try it once or twice, and few pay when free AI does the same thing.
2. Paid ads bring subscribers who cancel within two months; every dollar of marketing returns about a dollar.
3. The development budget is gone before the product finds a niche, with no money left to iterate.

**Regulatory and legal checklist:** privacy policy and data handling for photos and household data (state privacy laws; app-store requirements); clear disclaimers that suggestions aren't medical or allergy advice; subscription billing and cancellation rules (app-store policies and consumer-protection rules on automatic renewals); trademark check on the name "FridgeChef".

## 13. SWOT and scorecard

| | Helpful | Harmful |
|---|---|---|
| **Internal** | **Strengths:** marketing skill; B2B experience suited to partnerships; low-cost testing possible | **Weaknesses:** no technical skills; no differentiation; budget sized for building, not learning |
| **External** | **Opportunities:** niche diets and allergies; food-waste and grocery-savings tailwinds; partnerships with grocers or health programs | **Threats:** free AI assistants; a dozen-plus look-alike apps; consumer churn; app-store dependence |

**Scorecard** (planning-stage scoring: plausibility and plan quality)

| Dimension | Score (1–5) | Why |
|---|---|---|
| Problem & demand | 3 | Real, frequent pain; people rarely pay much to solve it; no evidence yet |
| Solution & value proposition | 2 | Photo-to-meal-plan already exists in many apps and free AI; recognition reliability uncertain |
| Market size & timing | 3 | Large category with low paid conversion; timing late for the core feature |
| Competition & defensibility | 1 | Crowded, near-identical competitors and free substitutes; no moat — a deal-breaker as described |
| Business model & unit economics | 2 | LTV:CAC ~2.3× base, under 1× downside; ~1× at a competitive price |
| Go-to-market & distribution | 3 | Marketing skill is a real asset; consumer acquisition is expensive and untested |
| Founder fit & execution | 3 | Strong at marketing; dependent on contractors for the core product |
| Financial viability | 2 | $35k doesn't reach break-even even in the upside; salary replacement is distant |
| Risk & regulation | 3 | App-store dependence and food-safety disclaimers manageable |
| **Plan quality & validation readiness** (stage) | 2 | No validation plan or success metrics; the "MVP" is a full contracted app |

The 1 on competition, with the 2s on solution and unit economics, drives the verdict: as described, customers have no reason to choose FridgeChef, and the economics leave no room to buy their attention.

## 14. Recommendations and stage-gate decision

**The decision: rework the concept — don't build this version, and keep the $35k.** Test a differentiated angle cheaply first.

**Prioritized recommendations**
1. **Pick a painful niche before picking features.** A higher-stakes segment (a medically restricted diet, a family's allergies, strict budgets) may justify $9.99+ and is easier to reach.
2. **Build an audience before an app.** Run a short-video account or newsletter around the niche ("dinners from what's left in the fridge") — cheaper than ads, and a channel competitors don't have.
3. **Consider selling to businesses.** Grocers, meal-kit companies, health insurers, and food-waste programs have budgets and customers; a white-label tool fits a B2B marketer.
4. **Fake it before you build it.** Run the concierge test with an off-the-shelf AI model behind the scenes.
5. **If you build, build small** — a no-code or template MVP for a few thousand dollars.

**Pivot options:** a **customer-segment** pivot (a niche diet or allergy community), or a **business-model** pivot (business-to-business-to-consumer through grocers or health programs).

**What would change the verdict.** Upward to 🟠 or 🟡: a niche where 20+ people pre-pay and week-4 concierge retention tops 50%, or a partner willing to pay for a pilot. Downward to ⛔: no segment pays and retention collapses in the concierge test.

## 15. Validation plan and milestones

| # | Assumption tested | Test | Success threshold (set in advance) | Cost | Time |
|---|---|---|---|---|---|
| 1 | A specific segment will pay $9.99/month | Niche landing page with pricing and refundable pre-orders, plus $300–$500 of targeted ads | ≥ 3% of visitors pre-order and ≥ 20 paid pre-orders (implies CAC ≈ $25 or less) | ~$500 | 2 weeks |
| 2 | People keep using it weekly | Concierge test: 20 households text a fridge photo weekly; you reply with a plan | ≥ 60% still sending photos in week 4; ≥ 50% would pay | ~$0–$200 | 4 weeks |
| 3 | Organic reach is possible | 3–4 short videos a week for a month | ≥ 300 waitlist sign-ups from organic content | Time | 4 weeks |
| 4 | Recognition is good enough | 30 real fridge photos through an off-the-shelf vision model | ≥ 85% of visible items correct after one confirmation step | < $50 | 1 week |
| 5 | A business partner would pay | Pitch 10 grocers, meal-kit firms, or health programs on a pilot | ≥ 1 paid pilot or signed letter of intent | Time | 6 weeks |

**30 / 60 / 90 days**
- **Days 1–30:** choose the niche; run tests 1, 2, and 4; start the content test.
- **Days 31–60:** finish the content test; pitch partners; interview the concierge users who stayed and those who dropped.
- **Days 61–90:** decide — build a small no-code MVP for the winning niche, pursue a partner pilot, or stop.

**Milestones that unlock building:** 20+ paid pre-orders in one niche, ≥ 50% week-4 retention in the concierge test, and a channel producing sign-ups at an estimated CAC under ~$25–$40.

**Kill criteria:** if no niche produces 20 paid pre-orders and week-4 retention of at least 50% within 60 days, don't build — redirect the marketing strengths toward a B2B version or a different idea.

## 16. Open questions and data requests

1. **Do you have access to a specific audience or partner** — a community, a grocer, a dietitian network? Distribution is the scarcest asset here.
2. **Is there a niche you know personally** (a diet, a family situation)? That could create the differentiation the generic version lacks.
3. **What does this need to earn, and by when?** A side project and a salary replacement need very different thresholds.
4. **How much of the $35k could you lose without real hardship?** That sets how much risk is appropriate.
5. **Have you tried the existing apps and ChatGPT for this?** Your honest answer to "why would I switch?" is the product's positioning.

---

## Appendix

### A. Assumptions register

| Assumption | Value | Benchmark or analogue | Plausibility | Evidence so far | Impact if wrong | How to test |
|---|---|---|---|---|---|---|
| Customers prefer FridgeChef | — | Dozen-plus look-alike apps; free AI | Implausible as described | None | High | Niche landing page; concierge test |
| Price | $9.99/month | Established planners $3–$6 | Optimistic | None | High | Pre-order test at full price |
| App-store commission | 15% | Small-developer rate | Plausible | Researched rule | Low | Check current terms |
| AI + hosting cost | ~$1/subscriber/month | API pricing for a few scans a week | Plausible | Estimate | Low | Measure in the concierge test |
| Monthly churn | ~8% | Consumer subscriptions 5–10%+ | Plausible | None | High | Week-4 concierge retention |
| CAC | ~$40 | Consumer subscription apps | Unproven | None | High | Landing-page ad test |
| Recognition accuracy | "Good enough" | Fridge photos are hard | Unproven | None | High | 30-photo test |
| Budget | $35k (≈$25k build) | A concierge test costs < $1k | Mis-sized for the stage | — | High (personal) | Validate first |

### B. Calculations

All from `bizcalc.py`: `unit --price 9.99 --unit-cost 1 --variable-pct 15 --cac 40 --monthly-churn 8 --fixed-costs 8k --stress` and `--price 4.99`; `funnel --start 130m --step "Plan meals and would try an AI planner=10%" --step "Would pay for one=5%" --value-per 60`; `ramp --fixed-costs 2.5k --start-revenue 300 --margin 75 --upfront 25k --cash 35k --months 24` at 20% growth (with `--stress`) and at 30% growth.

### C. Sources

- App Store listings linked in section 5 (searched November 2026)
- [Plan to Eat pricing](https://learn.plantoeat.com/doc/how-much-does-plan-to-eat-cost); [Adapty paywall library — Mealime](https://adapty.io/paywall-library/mealime-meal-plans-recipes/); [Fortune — best meal planning apps](https://fortune.com/article/best-meal-planning-apps/)
- [SNS Insider — meal planning app market](https://www.snsinsider.com/reports/meal-planning-app-market-11549); [QYResearch — meal planning app](https://www.qyresearch.com/reports/5579022/meal-planning-app) (estimates vary widely)

### D. Methodology

This is a planning-stage evaluation of an idea, so it judges how attractive the opportunity would be if its assumptions held, how plausible those assumptions are against benchmarks and competitors, and how well the plan would test them — not traction the idea can't have yet. Ten dimensions were scored from 1 to 5, including plan quality and validation readiness. The verdict follows deal-breakers (here, competition) rather than an average. Confidence is Medium because the competitive picture is verified by research, while demand for a differentiated version is untested.
