# MVP Stage: Early Users and Early Data

Read this when a minimum version is live with real users or customers and there is early usage or sales data.

**What to expect.** Real but thin and noisy data. The analyst's job is to read it accurately — neither dismissing a genuine early signal nor over-reading small numbers and vanity metrics.

## Data to extract (or request)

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

## Read the data like an analyst

1. **Separate vanity from value.** Sign-ups, downloads, page views, waitlist size, followers, press, and "accounts created" say little. Active use, retention, payment at full price, and referrals say a lot.
2. **Retention first.** Build the cohort table (`bizcalc.py cohort`). A curve that flattens at a meaningful level means a core of users keeps getting value — the strongest early product-market-fit signal. A curve still sliding toward zero means no fit yet, however many people signed up. Use the latest period's loss rate (which `cohort` reports) as the churn input for unit economics, instead of an assumed figure.
3. **Check cohort age.** Only judge retention after cohorts have lived through at least 2–3 natural usage cycles (for a weekly-use product, roughly 6–12 weeks; for a monthly one, 3+ months).
4. **Mind the sample size.** Small samples swing wildly: 11 of 24 is 46%, but the plausible range is about 28–65% (`bizcalc.py rate`). Report ranges, not just point estimates, and don't declare product-market fit on a few dozen responses.
5. **Strip out the friendly and the free.** Friends, family, beta testers, design partners with discounts, and free pilots inflate every metric. Recompute the key numbers for arm's-length customers paying full price.
6. **Segment.** Averages hide the segment that loves the product. Break retention and conversion down by customer type, channel, and use case. A strong segment often reveals the beachhead — or the pivot.
7. **Early CAC is not scalable CAC.** Launch spikes, viral posts, press, and the founders' networks don't repeat on demand. Until at least one paid or repeatable channel has been tested, treat CAC as unknown, not zero.
8. **Compare observed with planned.** Put the original assumptions next to the actuals (conversion, churn, CAC, price, sales cycle) and rerun `unit` and `ramp` on the actuals. The gap between plan and reality is itself a key finding.
9. **Funnel before features.** Lay out the funnel with real counts (`bizcalc.py conversion`) and find the biggest drop-off; it's usually where effort should go first.
10. **Runway to the next proof point.** Months of runway = cash ÷ monthly net burn. Compare it with the time needed to reach the next milestone that would justify more investment (for example, two or three more mature cohorts, or a paid channel with a known CAC).

## Product-market-fit signals (stronger in combination)

- The retention curve flattens (users, or revenue for B2B)
- On the Sean Ellis test, at least 40% of active target users say they'd be "very disappointed" if they could no longer use the product — on a sample big enough to mean something
- Growth through word of mouth and inbound demand, not only pushed acquisition
- Customers pay full price, renew, and expand; sales cycles shorten
- Usage frequency matches the natural frequency of the problem
- Customers complain when it breaks, and their feature requests deepen the core use case rather than asking for a different product

## Rough benchmarks for early data

These vary widely by category and change over time; use them to calibrate, not to grade mechanically.
- Consumer mobile apps: day-30 retention in the mid-single digits is common; double digits is strong.
- Engagement (DAU/MAU): around 20%+ is solid for many apps; 50%+ is exceptional.
- Freemium: typically only ~2–5% of free users ever pay. Free trials that don't require a card convert a minority of trial users; requiring a card raises conversion but cuts sign-ups.
- B2B pilots: track pilot-to-paid conversion at full price. Paying customers who leave in the first few months are a red flag.
- See `business-models.md` for model-specific metrics (SaaS churn, marketplace liquidity, e-commerce repeat rate).

## Evaluate the MVP itself

- Did it test the riskiest assumption, and what was actually learned?
- Was it over-built (months of engineering before the first paying customer)?
- Is product quality confounding the signal — too buggy or slow to judge demand?
- Are users clustering on a side feature? That can signal a "zoom-in" pivot.
- How fast is the team learning: how many experiments and iterations since launch, and what changed as a result?

## Pivot types

When the evidence says the current approach isn't working, name the specific pivot (these follow Eric Ries's *The Lean Startup*): **customer-segment** (same product, different customer), **customer-need** (same customer, different problem), **zoom-in** (one feature becomes the product), **zoom-out** (the product becomes one feature of something larger), **platform**, **business-model or value-capture** (how it charges), **channel**, and **technology** pivots.

## Fundraising readiness

Investors generally look for evidence of retention and growth in a specific segment, not sign-up counts, and their expectations shift with market conditions. If the evidence isn't there yet, the options are: cut burn to extend runway; raise a smaller amount tied to specific proof points; use customer revenue, grants, or revenue-based financing; or keep iterating before raising.

**Confidence at this stage:** Medium with adequate, clean data across several mature cohorts; Low when samples are small, cohorts are young, or the data is contaminated by friends and discounts. High requires substantial, verified data.

## Experiments after launch

The questions shift from "does anyone want this?" to "why do some stay and others leave?" (more experiment types are in `validation-playbook.md`):

- Activation: change onboarding for new sign-ups only and compare their cohort with earlier ones.
- Retention: interview 5–10 retained users and 5–10 who left; look for the segment or use case that separates them.
- Pricing: charge full price to new customers (end the discounts) and measure conversion and early churn.
- Channel: a paid test with a fixed budget and a CAC ceiling taken from the unit economics, to find out what customers cost once the founders' network runs out.
- Focus: concentrate for 4–6 weeks on the best-performing segment and compare its funnel and retention with the average.

## Red flags and green flags at this stage

Beyond the data-reading traps above (vanity metrics, tiny samples, friendly customers, one-off growth), watch for:

- **Scaling spend or raising a large round before retention is proven** in any segment.
- **An over-built MVP:** months of engineering and most of the budget spent before the first paying customer.
- **No defined success metrics,** so every result is read as encouraging.

**Green flags:** cohort retention that flattens at a healthy level, a product-market-fit survey at or above 40% on a meaningful sample, customers paying full price and referring others, and a segment that clearly loves the product.

## How each dimension is scored at this stage

The nine core dimensions apply at every stage, but what counts as evidence changes. At this stage:

| Dimension | Score on |
|---|---|
| Problem & demand | Retention, usage frequency, willingness to pay |
| Solution & value proposition | What users actually do; PMF survey; feature pull |
| Market size & timing | Sizing refined by the segment that's working |
| Competition & defensibility | Observed switching from competitors; win/loss |
| Business model & unit economics | Observed prices and margins; early CAC discounted for non-repeatable channels |
| Go-to-market & distribution | Results of channel tests; real CAC |
| Founder fit & execution | Learning speed; shipping cadence |
| Financial viability | Burn and runway to the next proof point |
| Risk & regulation | Risks that have materialized |

## The stage dimension: Traction & product-market fit

Add a tenth row to the scorecard for this stage-specific dimension.

| 5 | 3 | 1 |
|---|---|---|
| Retention flattening in a clear segment; PMF survey ≥ 40% on an adequate sample; full-price customers; at least one repeatable channel | Encouraging but thin, young, or contaminated data; signal in one segment only; no repeatable channel yet | Retention decaying toward zero; little willingness to pay; growth only from one-off spikes |

## Stage gate: "Scale, iterate, pivot, or stop?"

The verdict scale is the same at every stage; at this stage each verdict answers this decision. Report both.

| Verdict | Decision at this stage |
|---|---|
| 🟢 Pursue | **Scale.** Flattening retention in a clear segment, adequate PMF evidence, full-price customers, a repeatable channel with CAC that fits the economics |
| 🟡 Pursue with changes | **Iterate.** Real signal (often in one segment); fix activation, onboarding, pricing, or focus before spending on growth |
| 🟠 Validate before investing | **Keep testing.** Data is too thin, young, or contaminated to decide; get more target users through the product. Don't scale spending |
| 🔴 Rethink / pivot | **Pivot.** The core assumption is disproven or users value something else; name the pivot type |
| ⛔ Don't pursue | **Stop.** No retention or willingness to pay across segments after real attempts, or runway can't reach the next proof point |
