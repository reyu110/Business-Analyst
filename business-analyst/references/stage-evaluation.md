# Stage-Appropriate Evaluation

A business can't be judged the same way before launch and after. Before launch everything is a hypothesis, so the questions are: is the opportunity attractive *if* its assumptions hold, how plausible are those assumptions, and does the plan prove them cheaply before money is committed? Once an MVP is live, data replaces assumptions, and the questions become: what does the evidence actually show, and should the founders scale, iterate, pivot, or stop?

Judging a planning-stage idea on traction it can't have yet, or an MVP on its pitch instead of its numbers, produces wrong verdicts. This file explains how to evaluate each stage on its own evidence.

## Contents
1. Identify the stage
2. Planning phase (idea → business plan → pre-launch)
3. MVP phase (early users and early data)
4. Growth and established businesses
5. How the dimensions are scored at each stage
6. The stage dimension: scoring anchors
7. Stage gates: what each verdict means at each stage

---

## 1. Identify the stage

| Stage | Signals | Central question |
|---|---|---|
| **Planning** — idea, business plan, pre-launch | Nothing in real customers' hands yet. There may be a plan, a deck, a prototype, a waitlist, or interviews. | Is this worth building, and what has to be proven first? |
| **MVP** — early traction | A minimum version is live with real users or customers: an app, a pilot, a concierge or manual service, a pop-up, delivered pre-sales. There's early usage or sales data. | What has the MVP proven or disproven, and what should happen next? |
| **Growth / established** | Repeatable sales, months or years of revenue history, a team; or an existing business for sale. | Is the engine working, and is it worth more investment (or this price)? |

Edge cases:
- A prototype or demo with no real users is still **planning** (late planning, or "pre-MVP").
- A pilot with a handful of paying customers is an **early MVP**: evaluate the data, but expect it to be thin.
- An established company launching a new product: evaluate the *new product* at its own stage, using the company's assets (brand, customers, distribution) as advantages.
- Buying an existing business is evaluated as **established**, with the acquisition lens.

State the stage in the report and why you placed it there. If you can't tell whether real users exist, assume planning, say so, and ask in the open-questions section.

---

## 2. Planning phase

**What to expect.** No traction — and that's fine. Evidence usually sits on rungs 1–4 of the evidence ladder (see `evaluation-framework.md`). Projections are hypotheses, not data. Don't penalize the absence of traction, and don't reward a confident spreadsheet: judge the quality of the reasoning and the evidence behind it.

**What to evaluate:**
1. **Attractiveness if the assumptions hold:** market size, margins, defensibility, fit with the founder's goals.
2. **Plausibility of each critical assumption**, using the assumption register below. *Unproven* is normal at this stage; *implausible* is a problem that must be fixed before building.
3. **Plan quality:** completeness, internal consistency, realism (checklist below).
4. **Founder readiness:** skills, time, capital, and runway to the next milestone.
5. **The validation and MVP plan:** does it prove the riskiest assumptions cheaply before serious money is spent?

### The assumption register

This table is the heart of a planning-phase evaluation. List every assumption the business depends on, and judge each against a benchmark or analogue.

| Assumption | Value in the plan | Benchmark or analogue | Plausibility | Evidence so far | Impact if wrong | How to test it |
|---|---|---|---|---|---|---|
| e.g. Monthly churn | 0.5% | Small-business software: ~2–5% | Implausible | None | High | Track pilot cohort for 3 months |

- **Plausibility:** *Plausible* (in line with benchmarks), *Optimistic* (possible, but toward the best case), or *Implausible* (far outside what comparable businesses achieve, with no special reason given).
- **Evidence so far:** the ladder rung, or "none".
- **Impact if wrong:** High means the business fails or needs a fundamentally different plan.

Typical critical assumptions: who the customer is and that they have the problem; willingness to pay at the planned price; acquisition channel and CAC; conversion rates; retention, churn, or repeat rate; sales-cycle length; unit costs (COGS, labor, rent); timeline to launch; capital needed; regulatory feasibility.

### Plan-quality checklist

A strong plan at this stage has:
- A specific beachhead customer, not "everyone"
- Evidence of the problem from real target customers (interviews, data), not only the founder's own experience
- Named competitors and substitutes, with an honest comparison
- A pricing rationale tied to the value delivered and to the alternatives
- A driver-based financial model: customers from channels × CAC, churn, salaries (including founders'), all variable costs
- Use of funds sized to reach the next milestone, with a buffer
- A defined MVP: the smallest test of the riskiest assumption, with success metrics and thresholds set in advance
- Milestones and decision points
- Regulatory, licensing, and legal requirements identified
- Founder roles, time commitment, and skill gaps acknowledged

### Critiquing the planned MVP

- **Does it test the riskiest assumption** — usually demand, willingness to pay, or the acquisition channel — rather than the most interesting thing to build?
- **Is it minimal?** Could a concierge service, a no-code tool, a landing page with pre-orders, or a manual "Wizard of Oz" version answer the question for a fraction of the cost and time?
- **Are success metrics and thresholds defined before launch?** Without them, any result looks encouraging.
- **Is the budget sized to learn, not to scale?** Spending most of the capital before the first paying customer is a classic failure.
- **Who will the first users be?** If they're friends and family, the MVP will produce flattering, misleading data.

**Confidence at this stage:** Low for a bare idea; Medium for a well-researched plan with customer-discovery evidence and some commitments. High is rarely possible before launch.

---

## 3. MVP phase

**What to expect.** Real but thin and noisy data. The analyst's job is to read it accurately — neither dismissing a genuine early signal nor over-reading small numbers and vanity metrics.

### Data to extract (or request)

- Users or customers over time, and how each group was acquired (channel, cost, share from the founders' network)
- **Activation:** the share who reach the moment the product delivers its value (define it for this product)
- **Retention by cohort:** active users (or revenue, for B2B) per week or month since signup
- **Conversion to paid**, and the price actually paid versus list price (discounts, free pilots)
- Revenue (MRR, orders), revenue per customer, gross margin
- CAC by channel, including founder time spent selling
- Engagement frequency versus how often the problem naturally occurs
- Product-market-fit survey results with sample size, NPS, qualitative feedback, feature requests
- Burn rate, cash, and runway; what has been spent so far
- What changed since launch, and what was learned

When data is missing, evaluate what you have, mark the affected sections as provisional, lower the confidence, and list the exact data needed in the report's data-request section.

### Read the data like an analyst

1. **Separate vanity from value.** Sign-ups, downloads, page views, waitlist size, followers, press, and "accounts created" say little. Active use, retention, payment at full price, and referrals say a lot.
2. **Retention first.** Build the cohort table (`bizcalc.py cohort`). A curve that flattens at a meaningful level means a core of users keeps getting value — the strongest early product-market-fit signal. A curve still sliding toward zero means no fit yet, however many people signed up.
3. **Check cohort age.** Only judge retention after cohorts have lived through at least 2–3 natural usage cycles (for a weekly-use product, roughly 6–12 weeks; for a monthly one, 3+ months).
4. **Mind the sample size.** Small samples swing wildly: 11 of 24 is 46%, but the plausible range is about 28–65% (`bizcalc.py rate`). Report ranges, not just point estimates, and don't declare product-market fit on a few dozen responses.
5. **Strip out the friendly and the free.** Friends, family, beta testers, design partners with discounts, and free pilots inflate every metric. Recompute the key numbers for arm's-length customers paying full price.
6. **Segment.** Averages hide the segment that loves the product. Break retention and conversion down by customer type, channel, and use case. A strong segment often reveals the beachhead — or the pivot.
7. **Early CAC is not scalable CAC.** Launch spikes, viral posts, press, and the founders' networks don't repeat on demand. Until at least one paid or repeatable channel has been tested, treat CAC as unknown, not zero.
8. **Compare observed with planned.** Put the original assumptions next to the actuals (conversion, churn, CAC, price, sales cycle) and rerun the unit economics on the actuals.
9. **Funnel before features.** Lay out the funnel with real counts (`bizcalc.py conversion`) and find the biggest drop-off; it's usually where effort should go first.

### Product-market-fit signals (stronger in combination)

- The retention curve flattens (users, or revenue for B2B)
- On the Sean Ellis test, at least 40% of active target users say they'd be "very disappointed" if they could no longer use the product — on a sample big enough to mean something
- Growth through word of mouth and inbound demand, not only pushed acquisition
- Customers pay full price, renew, and expand; sales cycles shorten
- Usage frequency matches the natural frequency of the problem
- Customers complain when it breaks, and their feature requests deepen the core use case rather than asking for a different product

### Rough benchmarks for early data

These vary widely by category and change over time; use them to calibrate, not to grade mechanically.
- Consumer mobile apps: day-30 retention in the mid-single digits is common; double digits is strong.
- Engagement (DAU/MAU): around 20%+ is solid for many apps; 50%+ is exceptional.
- Freemium: typically only ~2–5% of free users ever pay. Free trials that don't require a card convert a minority of trial users; requiring a card raises conversion but cuts sign-ups.
- Early-stage growth: 5–7% a week was Paul Graham's description of good growth for a Y Combinator startup.
- B2B pilots: track pilot-to-paid conversion at full price. Paying customers who leave in the first few months are a red flag.
- See `business-models.md` for model-specific metrics (SaaS churn, marketplace liquidity, e-commerce repeat rate).

### Evaluate the MVP itself

- Did it test the riskiest assumption, and what was actually learned?
- Was it over-built (months of engineering before the first paying customer)?
- Is product quality confounding the signal — too buggy or slow to judge demand?
- Are users clustering on a side feature? That can signal a "zoom-in" pivot.
- How fast is the team learning: how many experiments and iterations since launch, and what changed as a result?

### Pivot types

When the evidence says the current approach isn't working, name the specific pivot (these follow Eric Ries's *The Lean Startup*): **customer-segment** (same product, different customer), **customer-need** (same customer, different problem), **zoom-in** (one feature becomes the product), **zoom-out** (the product becomes one feature of something larger), **platform**, **business-model or value-capture** (how it charges), **channel**, and **technology** pivots.

### Fundraising readiness

Investors generally look for evidence of retention and growth in a specific segment, not sign-up counts, and their expectations shift with market conditions. If the evidence isn't there yet, the options are: cut burn to extend runway; raise a smaller amount tied to specific proof points; use customer revenue, grants, or revenue-based financing; or keep iterating before raising.

**Confidence at this stage:** Medium with adequate, clean data across several mature cohorts; Low when samples are small, cohorts are young, or the data is contaminated by friends and discounts. High requires substantial, verified data.

---

## 4. Growth and established businesses

Evaluate the track record: revenue history and growth, gross and net margins, cohort retention, CAC and payback by channel at scale, customer concentration, capacity constraints, management depth, and competitive position. The central question is whether the growth engine is repeatable and profitable at the margin, and what the binding constraint is (demand, capacity, capital, or team).

For acquisitions, use section 14 of `business-models.md`. Confidence can be High when the financials are verified.

---

## 5. How the dimensions are scored at each stage

The nine core dimensions apply at every stage, but what counts as evidence changes:

| Dimension | Planning: score on | MVP: score on | Growth: score on |
|---|---|---|---|
| Problem & demand | Plausibility, discovery evidence, market proof | Retention, usage frequency, willingness to pay | Revenue retention, demand trend |
| Solution & value proposition | Strength of the concept vs. alternatives | What users actually do; PMF survey; feature pull | Win rates, NPS, pricing power |
| Market size & timing | Quality of bottom-up sizing | Sizing refined by the segment that's working | Share, growth, saturation |
| Competition & defensibility | Landscape and defensibility logic | Observed switching from competitors; win/loss | Share trends, moat in practice |
| Business model & unit economics | Assumed values vs. benchmarks | Observed prices and margins; early CAC discounted for non-repeatable channels | Actual cohort LTV and CAC by channel |
| Go-to-market & distribution | Channel plan and price fit | Results of channel tests; real CAC | Scalable channels at known cost |
| Founder fit & execution | Readiness and gaps | Learning speed; shipping cadence | Team depth and execution record |
| Financial viability | Capital plan vs. needs | Burn and runway to the next proof point | Profitability and cash generation |
| Risk & regulation | Identification and mitigation plans | Risks that have materialized | Concentration, compliance, key people |

## 6. The stage dimension: scoring anchors

Add a tenth row to the scorecard for the stage-specific dimension.

**Planning → Plan quality & validation readiness**

| 5 | 3 | 1 |
|---|---|---|
| Checklist essentially complete and consistent; driver-based model; MVP scoped to the riskiest assumption with thresholds set; some commitments in hand | Solid basics with gaps: little customer evidence, a model that isn't driver-based, or an MVP that is too big or has no success criteria | Top-down and internally inconsistent; no validation plan; the "MVP" is the full product |

**MVP → Traction & product-market fit**

| 5 | 3 | 1 |
|---|---|---|
| Retention flattening in a clear segment; PMF survey ≥ 40% on an adequate sample; full-price customers; at least one repeatable channel | Encouraging but thin, young, or contaminated data; signal in one segment only; no repeatable channel yet | Retention decaying toward zero; little willingness to pay; growth only from one-off spikes |

**Growth / established → Track record & quality of earnings**

| 5 | 3 | 1 |
|---|---|---|
| Verified multi-year growth and margins; diversified customers; repeatable channels | Mixed history, some concentration, or partly verified numbers | Declining, concentrated, or unverifiable results |

## 7. Stage gates: what each verdict means at each stage

The verdict scale is the same at every stage, but the decision it answers differs. Report both.

| Verdict | Planning: "Build the MVP?" | MVP: "Scale, iterate, pivot, or stop?" | Growth: "Invest more?" / Acquisition: "Buy?" |
|---|---|---|---|
| 🟢 Pursue | **Build it.** Problem confirmed by target customers (rung 4+), commitments in hand (rung 5), sound plan, MVP scoped to test what's left | **Scale.** Flattening retention in a clear segment, adequate PMF evidence, full-price customers, a repeatable channel with CAC that fits the economics | **Invest to grow** / **Buy** at these terms |
| 🟡 Pursue with changes | **Build after fixing** specific plan issues (MVP scope, price, segment, budget) | **Iterate.** Real signal (often in one segment); fix activation, onboarding, pricing, or focus before spending on growth | **Fix the engine first** / **Buy at a different price or terms** |
| 🟠 Validate before investing | **Not yet.** Run the cheap validation tests first. Most plans land here | **Keep testing.** Data is too thin, young, or contaminated to decide; get more target users through the product. Don't scale spending | **Diligence first:** verify before committing |
| 🔴 Rethink / pivot | **Rework the concept** — assumptions implausible or opportunity unattractive as framed; name the nearby version | **Pivot.** The core assumption is disproven or users value something else; name the pivot type | **Restructure** / **Only on very different terms** |
| ⛔ Don't pursue | **Don't build** | **Stop.** No retention or willingness to pay across segments after real attempts, or runway can't reach the next proof point | **Exit** / **Walk away** |
