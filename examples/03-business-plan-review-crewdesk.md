<!-- Example output from the business-analyst skill, generated during testing on 2026-11-27. Market data and prices cited were current then and will change. -->
# Example: Investor-style review of a business plan with planted flaws

**Prompt**

> My cofounder and I are about to raise $150k from friends and family for our startup. Before we send the plan out, can you review it like an investor would and tell us honestly whether it holds up? The plan is attached.
>
> Input file: [business-plan.md](../business-analyst/evals/saas-business-plan-with-flaws/files/business-plan.md)

---

# CrewDesk: Business Plan Evaluation

## Verdict: 🔴 Rethink / pivot · Confidence: Medium

Don't send this plan to friends and family yet. The problem is real and proven — small contractors do pay for scheduling and invoicing software — but that is exactly why the plan's central claim fails: Jobber and Housecall Pro already sell simple field-service apps to small home-service businesses, with entry plans around $39–$79/month, and many others compete too. The projections also don't survive an investor's first read: Year 1 "profit" counts the end-of-year run rate as if it were revenue, churn is a fraction of what tiny businesses typically show, and the marketing budget can't buy the customers in the forecast. There is a credible nearby version — a sharp wedge (flat pricing for 3–10 person crews), proven with paying design partners from Jordan's father's network — but it needs a new plan and evidence before you raise.

## The idea at its best

CrewDesk is the field-service app for the 2–10 person crew: scheduling, dispatch, quotes, invoices, and payments in one mobile app at a flat $49/month with unlimited users, so a growing plumbing or HVAC shop never pays per technician. It's built by two strong engineers with a direct line into the trade through Jordan's father's 20-year plumbing business.

**Lens:** Venture-style startup raising friends-and-family money (the plan targets $11.8M ARR in Year 3), though a profitable bootstrapped software company is the more likely good outcome.
**Assumptions I made:**
- US launch; target customers are plumbing, HVAC, electrical, and handyman firms with 2–10 people.
- Competitor prices come from public listings as of 2026 and change often.
- "ARR" in the plan means end-of-year customers × $49 × 12, which matches its figures.

## Scorecard

| Dimension | Score (1–5) | Why |
|---|---|---|
| Problem & demand | 4 | Real pain, proven by a large market of contractors paying incumbents (evidence rung 3). No CrewDesk-specific evidence yet — no interviews, pilots, or pre-sales are cited. |
| Solution & value proposition | 2 | "Simple and affordable" is what Jobber Core (~$39–$49/month) and Housecall Pro Basic (~$59–$79/month) already offer. Flat unlimited-user pricing is a real wedge against incumbents' multi-user tiers (~$99–$329/month), but it's a pricing tactic, not a product advantage. |
| Market size & timing | 3 | Bottom-up serviceable market is roughly $60–$110M a year — fine for a bootstrapped company, nowhere near the $6B claimed. No clear "why now"; AI routing is a feature incumbents can add. |
| Competition & defensibility | 2 | Crowded with well-funded incumbents (Jobber, Housecall Pro, ServiceTitan, Workiz, FieldPulse, Kickserv, ServiceM8) plus QuickBooks and Square for invoicing. Price is easy to match. |
| Business model & unit economics | 3 | With realistic churn (~3%/month) and CAC (~$400), LTV:CAC is ~2.9× — workable but thin — and ~1.3× in a downside. Payments (1% of volume) could be real upside but aren't in the forecast. |
| Go-to-market & distribution | 2 | Facebook groups, word of mouth, and $2k/month of Google Ads, with no sales or marketing experience on the team, against competitors with large marketing budgets. |
| Founder fit & execution | 3 | Two capable engineers (logistics and fintech backgrounds suit dispatch and payments); real industry access through Jordan's father; no sales, marketing, or support experience. |
| Financial viability | 2 | The forecast overstates revenue and understates costs; with even modest founder pay, $150k runs out around month 5 against a ~22-month path to break-even. |
| Risk & regulation | 3 | Payments need a processing partner and compliance work; the main risks are competitive and financial rather than regulatory. |

The 2s on solution, competition, and go-to-market drive the verdict: as positioned, CrewDesk takes on incumbents at their own price point without a channel that reaches customers more cheaply than theirs.

## What's genuinely strong

- **A real, paid-for problem.** Contractors demonstrably pay for this category; you're not inventing demand.
- **Industry access.** Jordan's father ran a plumbing business for 20 years: that's a design partner, a likely first customer, and introductions to his peers, suppliers, and trade associations. Most software founders in this space don't have it.
- **Technical capability.** Two engineers can build and iterate without paying contractors (which makes the $90k development line puzzling — see below).
- **A plausible wedge.** Flat pricing with unlimited users targets a known pain: incumbents' prices jump as crews grow.

## What could kill it

1. **Head-on competition with incumbents — fatal as positioned.** The plan says there are "no direct competitors offering a simple, affordable solution for small contractors." But [Jobber's Core plan](https://contractortoolstack.com/software/jobber/pricing/) lists at roughly $39–$49/month and [Housecall Pro's Basic](https://www.housecallpro.com/llm-info/) at $59–$79/month — both built for small service businesses, with a decade of features (QuickBooks sync, payments, marketing tools) and large marketing budgets. Investors will check this in minutes. *Fixable only by repositioning* to a segment or workflow the incumbents serve badly.
2. **Customer acquisition — serious.** A $50 CAC from Facebook groups and Google Ads is very unlikely for business software when incumbents bid on the same keywords. The budget also can't produce the growth: $2,000/month at $50 buys ~40 customers a month, yet Year 2 needs ~3,600 new customers (~$180k at the plan's own CAC — equal to the entire Year 2 expense budget) and Year 3 needs ~16,700 (~$840k, against $220k of total expenses). At a more realistic ~$400 CAC, Year 3 acquisition alone would cost ~$6.7M.
3. **Churn — serious.** 0.5% monthly churn means 94% of customers stay a full year. Software sold to very small businesses more commonly loses 2–5% a month (partly because small businesses close). At 3%, expected customer lifetime (capped at five years) falls from ~52 to ~28 months, and LTV from ~$2,160 to ~$1,160.
4. **The financials — serious but fixable.** Year 1 shows a $150k profit that is really a loss; there are no founder salaries for three years; three people would be serving 20,000 customers. Details below.
5. **Runway — serious.** If the founders draw even modest pay, $150k lasts about five months on this budget.

## The numbers

**Assumptions**

| Input | Plan says | Realistic estimate | Source of the estimate |
|---|---|---|---|
| Price | $49/month | $49/month | Plan |
| Direct cost per customer (hosting, SMS reminders, support) | ~$0 (95% gross margin) | ~$6/month + 3% payment fees | My estimate; SMS and support scale with customers |
| Monthly churn | 0.5% | ~3% | Rule of thumb for very small business customers: 2–5% |
| CAC | $50 | ~$400 | My estimate for small-business software sold via paid search against incumbents |
| Founder salaries | $0 for 3 years | ~$5k/month each | My assumption — modest, but not zero |

**1. Market size: the $6B is the wrong market.** $600B is what homeowners spend on home services, not what contractors spend on software. Bottom-up instead: Census-based counts put plumbing and HVAC contractor establishments at roughly [85,000–93,000](https://www.pmmag.com/articles/94318-how-many-phc-contractors-are-there), before adding electrical contractors and handymen — call it ~180,000 target firms with employees (my estimate; confirm on data.census.gov for NAICS 238210 and 238220).

| Step | Result |
|---|---|
| Target firms (estimate) | 180,000 |
| × $588/year subscription | ~$106M total |
| × ~60% not yet on field-service software | ~$64M serviceable |
| × 5% realistic share for a new entrant in 5 years | **~5,400 customers ≈ $3.2M ARR** |

That would be a very good small company — but it's a quarter of the Year 3 forecast, five years out.

**2. Unit economics** (`bizcalc.py unit`)

| | Plan's assumptions | Realistic base | Realistic downside* |
|---|---|---|---|
| Contribution per customer per month | $41.53 | $41.53 | $36.18 |
| Monthly churn | 0.5% | 3% | 4.5% |
| Lifetime value (5-year cap) | $2,157 | $1,162 | $753 |
| CAC | $50 | $400 | $600 |
| LTV : CAC | 43× | 2.9× | 1.3× |
| Months to earn back CAC | 1.2 | 9.6 | 16.6 |

*Downside: price −10%, costs +10%, CAC +50%, churn +50%.

A 43× LTV:CAC would be extraordinary for any software company — a sign the inputs are off, not that the business is exceptional. The realistic case is workable but thin (the rule of thumb for healthy is 3×).

**3. Year 1 profit is really a loss.** The table books end-of-year ARR ($294k = 500 customers × $49 × 12) as Year 1 revenue. But customers ramp from zero in Q1 to 500 in December, so revenue actually earned during the year is roughly 2,100 customer-months × $49 ≈ **$100–$120k**. Against $144k of expenses, Year 1 is a **~$25–$45k loss** — with the founders unpaid — not a $150k profit. Years 2 and 3 have the same error.

**4. Growth.** ARR grows 8× in Year 2 and 5× in Year 3 (40× in two years, per `bizcalc.py growth`). That is top-decile venture-backed growth, which normally comes with a large sales and marketing machine — not three people and a few thousand dollars of ads. Private SaaS companies commonly run at roughly $100k–$250k of ARR per employee, implying something like 50–100 people at $11.8M ARR, not 3.

**5. Runway** (`bizcalc.py ramp`: $90k development upfront; revenue starts at $1k/month and grows 15% a month; 85% contribution margin)

| Scenario | Monthly fixed costs | Break-even | Capital needed | With $150k |
|---|---|---|---|---|
| Plan's budget (no salaries) | ~$4.5k | Month 13 | ~$119k | Covers it with ~$30k spare — *if* 15% monthly growth holds and the founders live on nothing for two years |
| Modest founder pay (~$5k each) | ~$14k | Month 22 | ~$283k (~$354k with a 25% buffer) | **Runs out around month 5** |
| Downside (growth halved, costs +10%) | ~$15.4k | Not within 36 months | $500k+ | Runs out around month 5 |

**6. Other inconsistencies investors will spot.**
- "Development will be done by the founders" sits next to $90k for a contract developer.
- The 95% gross margin leaves out SMS reminders (a per-message cost), payment costs, and customer support.
- The payments line (1% of volume processed) isn't in the revenue forecast at all — and it may be the most valuable part of the model, since a crew's payment volume dwarfs a $49 subscription. It will need a processing partner, and incumbents already monetize payments heavily.
- Expanding to Canada and the UK in 2028 with three people is a distraction.

## Competitive landscape

| Competitor | Entry pricing (public listings, 2026) | Notes |
|---|---|---|
| [Jobber](https://contractortoolstack.com/software/jobber/pricing/) | Core ~$39–$49/month (1 user); Connect ~$99–$139; Grow ~$149–$249 | Built for small home-service businesses; heavy marketing |
| [Housecall Pro](https://www.housecallpro.com/llm-info/) | Basic ~$59–$79/month (1 user); Essentials ~$149–$189 (up to 5 users); MAX ~$299–$329 | Same target market; payments and marketing add-ons |
| ServiceTitan | Enterprise pricing | Larger contractors; publicly listed |
| Workiz, FieldPulse, Kickserv, ServiceM8, others | Varies | Many alternatives at small-business price points |
| QuickBooks, Square, Google Calendar, texts, paper | Low or free | The status quo — CrewDesk's real competitor among the smallest firms |

Where CrewDesk could win: the 3–10 person crew that outgrows single-user plans but balks at $150–$300/month team tiers; a single trade served in depth (plumbing-specific price books and workflows); or an underserved community (e.g., Spanish-speaking contractors). Each needs validating.

## How to make it stronger

1. **Reposition around one wedge.** Replace "no competitors" with an honest comparison — "Jobber and Housecall Pro cost $150–$300 a month once you have a crew; CrewDesk is $49 flat for the whole team" — then prove that segment cares enough to switch.
2. **Sign 10 paying design partners before raising.** Use Jordan's father's network to get 10 crews paying full price or a paid pilot. It is the single strongest thing you can show friends and family.
3. **Model payments explicitly.** Average payment volume per crew × adoption × your net margin per dollar processed; it may matter more than the subscription.
4. **Rebuild the forecast from drivers.** New customers = marketing spend ÷ CAC + referrals; revenue = average customers during the year × price; include churn, founder salaries, support, and SMS costs; show a downside case.
5. **Close the sales gap.** One founder should own sales and customer conversations, or bring in a trade-savvy advisor who can sell.
6. **Drop international expansion** until the US wedge works.

## Validation plan: test before you invest

| # | Riskiest assumption | Cheapest test | Success looks like (set in advance) | Cost / time |
|---|---|---|---|---|
| 1 | Crews of 3–10 are unhappy enough with incumbents' per-user pricing to switch | 15 interviews through Jordan's father's network: current tools, what they pay, the last time they considered switching | ≥ 8 of 15 pay for a competitor or describe the pain unprompted; ≥ 5 agree to a paid pilot | ~$0, 3 weeks |
| 2 | They'll pay $49/month | Pre-sell a 3-month pilot ($147 upfront) to interviewees and their referrals | ≥ 10 paying design partners | ~$0, 4–6 weeks |
| 3 | CAC can stay under ~$400 | $1,000 of Google Ads plus 200 cold emails to one trade in one metro area, leading to a landing page with pricing | ≥ 5 paid sign-ups from ads (≈ $200 CAC) and a ≥ 3% reply rate on email | ~$1,000, 4 weeks |
| 4 | Customers stay | Track the design-partner cohort monthly | ≤ 3% monthly churn, and ≥ 80% using it weekly after 3 months | Ongoing, 3 months |

## Next steps

- **Weeks 1–2:** interviews through Jordan's father's network; draft a repositioned one-page summary.
- **Weeks 3–6:** pre-sell pilots and run the ads and outreach test; build only what the pilots need (you're both engineers, so skip the $90k contractor).
- **Then:** rewrite the plan with real numbers and raise — probably less money, with far more credibility.
- **Kill criteria:** if you can't sign 10 paying crews within about two months *with an industry insider helping*, the wedge isn't there — rethink the segment before raising anything.

## Questions that would change this assessment

1. **Has any contractor used a demo or committed money?** Real pilots would raise demand and confidence immediately.
2. **What do Jordan's father and his peers use today, and what do they hate about it?** That's your positioning.
3. **How much of a typical crew's revenue could flow through CrewDesk payments?** It could change the economics substantially.
4. **Will one of you sell full-time?** Distribution is the biggest gap.
5. **What will friends and family be told about risk?** Most early-stage startups fail; a frank risk section protects relationships as well as money.

---
*Sources: [Jobber pricing review (Contractor Tool Stack, Sept 2026)](https://contractortoolstack.com/software/jobber/pricing/); [Jobber pricing page](https://getjobber.com/pricing-plans/); [Housecall Pro pricing information](https://www.housecallpro.com/llm-info/); [Capterra — Housecall Pro pricing](https://www.capterra.com/p/140363/HouseCall-Pro/pricing/); [Plumbing & Mechanical — how many PHC contractors are there](https://www.pmmag.com/articles/94318-how-many-phc-contractors-are-there). Benchmarks (churn, CAC, ARR per employee) are rules of thumb; verify current figures.*
