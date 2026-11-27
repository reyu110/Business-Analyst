<!-- Example output from the business-analyst skill, generated during testing on 2026-11-27. Market data and prices cited were current then and will change. -->
# Example — Planning stage: investor-style review of a business plan

**Prompt**

> My cofounder and I are about to raise $150k from friends and family for our startup. Before we send the plan out, can you review it like an investor would and tell us honestly whether it holds up? The plan is attached.
>
> Input file: [business-plan.md](../business-analyst/evals/saas-business-plan-with-flaws/files/business-plan.md)

---

# CrewDesk: Business Analysis Report

**Stage:** Planning — pre-launch business plan (Draft v3), raising $150k from friends and family · **Lens:** Venture-style startup, though a profitable bootstrapped software company is the likelier good outcome · **Date:** 27 November 2026
**Based on:** the founders' business plan (executive summary, problem, solution, market, competition, business model, go-to-market, three-year projections, team, use of funds, milestones) and web research on competitors' pricing and US contractor counts (November 2026).

---

## 1. Executive summary

**Verdict:** 🔴 Rethink / pivot · **Confidence:** Medium · **Decision: Don't build or raise on this plan yet — rework the positioning and the numbers, then validate with paying design partners before raising.** Concretely: sign 10 paying crews through Jordan's father's network on a sharp wedge (flat pricing for 3–10 person crews), rebuild the forecast from drivers, and raise only once that evidence exists.

**Bottom line.** The problem is real and proven — small contractors pay for scheduling and invoicing software — which is exactly why the plan's central claim fails: Jobber and Housecall Pro already sell simple field-service apps to small home-service businesses, with entry plans around $39–$79 a month, and many others compete too. The financial projections don't survive an investor's first read: Year 1 "profit" books the end-of-year run rate as revenue, churn is assumed at a fraction of what tiny businesses typically show, the marketing budget can't buy the customers in the forecast, and three people could not serve 20,000 customers. The founders' biggest assets are real: two capable engineers and a direct line into the trade through Jordan's father. A nearby version can work — but it needs a new plan and evidence before friends and family put in $150k.

**Key numbers**

| Metric | Plan | Realistic estimate | Basis |
|---|---|---|---|
| Serviceable market | "$6B (1% of $600B)" | ~$68M/year; ~5,800 customers (~$3.4M ARR) obtainable in 5 years | Bottom-up estimate |
| Price | $49/month, unlimited users | $49/month | Plan |
| Contribution margin | 95% | ~85% after SMS, support, payment fees | Estimated |
| Monthly churn | 0.5% | ~3% (small-business software: 2–5%) | Rule of thumb |
| CAC | $50 | ~$400 | Estimated |
| LTV : CAC | 43× | 2.9× (1.3× downside) | Calculated |
| Year 1 result | +$150k profit | ~$25–45k loss | Recalculated |
| Capital to break-even (with modest salaries) | $150k | ~$283k (~$193k without the $90k contractor) | Calculated |

**What has to be true**
1. ❓ **Crews of 3–10 are unhappy enough with incumbents' per-user pricing to switch** for a flat price. *Unproven — and the plan's only real wedge.*
2. ⚠️ **Customers can be acquired for about $50.** *Doubtful:* incumbents bid on the same keywords; ~$300–$600 is more typical for small-business software.
3. ⚠️ **Fewer than 1 in 100 customers leave each month.** *Doubtful:* very small businesses churn at several times that rate.
4. ❓ **Two engineers can sell.** *Unproven:* the team has no sales or marketing experience.
5. ❓ **Contractors will route payments through CrewDesk** — potentially the most valuable revenue line, missing from the forecast. *Unproven.*

**Top strengths:** a real, paid-for problem · industry access through Jordan's father · two engineers who can build without contractors.
**Top risks:** head-on competition at the same price point · unrealistic acquisition and churn assumptions · a forecast that overstates profit and understates the money needed.

---

## 2. Business overview and stage

**The idea at its best.** CrewDesk is the field-service app for the 2–10 person crew: scheduling, dispatch, quotes, invoices, and payments in one mobile app at a flat $49 a month with unlimited users, so a growing plumbing or HVAC shop never pays per technician. It's built by two strong engineers with a direct line into the trade.

**How it makes money.** $49 a month per business (unlimited users), plus a planned 1% net on payments processed through the app — which isn't in the forecast.

**Stage assessment.** **Planning, pre-launch.** No product exists yet (MVP planned for Q1 2027), and the plan cites no customer interviews, pilots, or pre-sales. Evidence sits at rung 3 of the ladder: competitors' revenue proves the category, but nothing yet shows that customers would pick CrewDesk. That's normal at this stage. What matters is whether the plan's assumptions are plausible and whether it proves them before spending.

**The founders' position.** Jordan (CEO, 6 years backend engineering in logistics) and Sam (CTO, 4 years full-stack in fintech), raising $150k from friends and family, no salaries planned for three years.

**Assumptions made for this report**
- US launch; target customers are plumbing, HVAC, electrical, and handyman firms with 2–10 people.
- "ARR" in the plan means end-of-year customers × $49 × 12, which matches its figures.
- Competitor prices come from public 2026 listings and change often.

## 3. Problem and customer analysis

**Beachhead customer.** Trade businesses with 3–10 people — big enough to feel scheduling and dispatch pain, small enough that $150–$300 a month for multi-user plans hurts. Plumbing is the natural first trade, given Jordan's father.

**Problem severity.** Real and frequent: scheduling, dispatch, quoting, invoicing, and getting paid happen daily. The plan's "5+ hours a week" and "30+ days to get paid" are plausible but unsourced; interviews should confirm them.

**Buyer vs. user.** The owner buys and usually also works in the field; technicians use the mobile app. The owner's priorities — getting paid faster, fewer missed jobs, less admin at night — should drive the pitch.

**Demand evidence.** Category demand is strong (incumbents' revenue). CrewDesk-specific demand is untested. The plan says "most do not use any software"; many of those businesses rely on QuickBooks, a calendar, and texts — the status quo competitor, and the hardest one to displace.

## 4. Market analysis

**The plan's sizing is the wrong market.** "$600B home-services market × 1% = $6B" counts what homeowners spend on plumbing and repairs, not what contractors spend on software.

**Bottom-up sizing** (estimates; factors marked)

| Step | Basis | Result |
|---|---|---|
| Plumbing/HVAC contractor establishments with employees | ~85,000–93,000 ([Plumbing & Mechanical](https://www.pmmag.com/articles/94318-how-many-phc-contractors-are-there), Census-based) | |
| Electrical contractor establishments | ~70,000–83,000 (2023–24 County Business Patterns, via secondary sources) | |
| Combined, rounded | | ~175,000 |
| × 1.1 for handymen and other trades | Estimate | ~192,500 |
| × 60% not yet on field-service software | Estimate | ~115,500 firms |
| × $588/year | Plan price | **~$68M serviceable market** |
| × 5% realistic 5-year share for a new entrant | Estimate | **~5,800 customers ≈ $3.4M ARR** |

Confirm the counts on data.census.gov (NAICS 238210 and 238220). Nonemployer sole proprietors add many more firms, but they are the most price-sensitive and the least likely to need dispatch.

**Venture check.** At $588 a year, $100M of revenue needs ~170,000 customers — essentially every target firm in the US. Even with payments revenue tripling ARPA, it would need ~57,000. This is a credible profitable-software business, not an obvious venture-scale one, unless payments and expansion change the math.

**Timing.** No specific "why now". AI route optimization is a feature incumbents are adding too. Steady tailwinds: trades are growing, and owners increasingly expect mobile tools.

**Market structure.** Buyers are price-sensitive small businesses with high closure rates; switching costs grow once a firm's customers, jobs, and invoices live in a system (which protects incumbents); rivalry is intense; entry is easy, which makes differentiation hard.

## 5. Competitive analysis

| Competitor | Type | Pricing (public listings, 2026) | Strengths | Weaknesses |
|---|---|---|---|---|
| [Jobber](https://contractortoolstack.com/software/jobber/pricing/) | Direct | Core ~$39–$49/month (1 user); Connect ~$99–$139; Grow ~$149–$249 | Built for small home-service businesses; heavy marketing; payments | Multi-user tiers get expensive |
| [Housecall Pro](https://www.housecallpro.com/llm-info/) | Direct | Basic ~$59–$79/month (1 user); Essentials ~$149–$189 (up to 5 users); MAX ~$299–$329 | Same target market; payments and marketing add-ons | Price jumps with team size |
| ServiceTitan | Direct (upmarket) | Enterprise pricing | Larger contractors; publicly listed | Too heavy for small crews |
| Workiz, FieldPulse, Kickserv, ServiceM8, others | Direct | Varies, small-business price points | Many alternatives | Fragmented |
| QuickBooks, Square invoicing, calendars, texts, paper | Status quo | Low or free | Already in use; no switching | No dispatch or scheduling depth |

**Positioning.** "Simple and affordable" is what the incumbents already claim, and Jobber's entry plan costs about the same as CrewDesk. The genuine wedge is **flat pricing for teams**: a 5-technician crew pays ~$99–$189 a month on incumbents' multi-user tiers versus $49 on CrewDesk. That's a real saving — but a pricing tactic incumbents can match, and one that caps ARPA among the most valuable customers.

**Defensibility.** Low at launch. Over time: switching costs (customer and job history), payments data, and trade-specific depth (pricebooks and workflows for one trade). Relationships in the trade, starting with Jordan's father's network, are a real early advantage.

**Likely competitive response.** If CrewDesk wins crews on price, incumbents can introduce a cheaper team tier or promotions (Jobber has run discounted Grow promotions before). CrewDesk needs a reason to choose it beyond price.

## 6. Product and MVP assessment

**Value proposition.** For a 3–10 person crew, the same core workflow at a fraction of incumbents' team price. Mobile-first and simple are table stakes, not differentiators.

**Critique of the planned MVP.** The plan's MVP is effectively the full product — scheduling, dispatch, quotes, invoices, payments, text reminders, and AI routing — with $90k for a contract developer and design, launching Q1 2027. That's too much, too soon:
- **It doesn't test the riskiest assumptions first.** The biggest unknowns are whether crews will switch for flat pricing, what customers cost to acquire, and whether they stay. None of those need AI routing to test.
- **It isn't minimal.** A first version for 10 design partners could be scheduling + quotes/invoices + payments, built by the founders in 8–12 weeks.
- **The budget contradicts the plan.** "Development will be done by the founders" sits next to $90k for a contract developer. You're both engineers: building it yourselves is the single biggest capital saving available (see section 11).
- **No success metrics are defined.** Set them now: e.g., 10 paying design partners, weekly active use by 80% of them, under 3% monthly churn.

## 7. Traction and validation evidence

**Validation so far:** none cited — no interviews, letters of intent, pilots, or pre-sales. That's not unusual before launch, but it means the plan's numbers are hypotheses.

**Assumption register (summary — the full register is in Appendix A).** The assumptions rated *Implausible* or *High impact with no evidence*:

| Assumption | Plan value | Rating | Why |
|---|---|---|---|
| No direct competitors | — | Implausible | Jobber, Housecall Pro and others target this exact customer |
| Market size | $6B | Implausible | Wrong market (homeowner spend, not software spend) |
| Monthly churn | 0.5% | Implausible | Small-business software commonly 2–5% |
| CAC | $50 | Implausible | Paid search against well-funded incumbents |
| Growth to 20,000 customers in 3 years | 8×, then 5× | Implausible | Not supported by the marketing budget or team |
| Customers will switch for flat pricing | — | Unproven, high impact | The plan's only real wedge; untested |

## 8. Business model and unit economics

**Pricing.** $49 flat with unlimited users is attractive to crews but leaves money on the table with larger ones. Consider tiers by crew size (still far below incumbents) once demand is proven.

**Unit economics** (`bizcalc.py unit`)

| | Plan's assumptions | Realistic base | Realistic downside* |
|---|---|---|---|
| Contribution per customer per month | $41.53 | $41.53 | $36.18 |
| Monthly churn | 0.5% | 3% | 4.5% |
| Customers still paying after 12 months | 94% | 69% | 58% |
| Lifetime value (5-year cap) | $2,157 | $1,162 | $753 |
| CAC | $50 | $400 | $600 |
| LTV : CAC | 43× | 2.9× | 1.3× |
| Months to earn back CAC | 1.2 | 9.6 | 16.6 |

*Downside: price −10%, costs +10%, CAC +50%, churn +50%. Contribution assumes ~$6 per customer per month for hosting, SMS reminders, and support, plus 3% payment fees.

A 43× LTV:CAC would be extraordinary for any software company — a sign the inputs are off, not that the business is exceptional. The realistic case is workable but thin (the rule of thumb for healthy is 3×).

**The upside the plan ignored: payments.** A small crew's customer payments dwarf a $49 subscription. If payments add ~$75 a month of net revenue per customer (assumption: a few hundred dollars a day processed in-app at ~1% net), ARPA rises to ~$124 and LTV:CAC to ~7.9× at the same CAC and churn. This depends on a processing partner, on contractors adopting card payments, and on matching incumbents' payment pricing — but it's where the economics can become strong.

**Sensitivity.** Churn and CAC move the outcome most; payments adoption is the biggest upside lever.

## 9. Go-to-market assessment

**Planned channels:** Facebook groups and forums, word of mouth, Google Ads, $2,000 a month.
- **Google Ads:** expensive here — incumbents with large budgets bid on the same terms.
- **Facebook groups and forums:** good for research and early adopters; rarely a repeatable, scalable channel on their own.
- **Word of mouth:** real in the trades, but it follows a product people love; it can't be the plan.

**The budget can't buy the forecast.** $2,000 a month at $50 buys ~40 customers a month. Year 2 needs ~3,600 new customers (~$180k at the plan's own CAC — the entire Year 2 expense budget) and Year 3 ~16,700 (~$840k, against $220k of total expenses). At a realistic ~$400 CAC, Year 3 acquisition alone would cost ~$6.7M.

**Better early channels:** Jordan's father's network and his suppliers; trade associations and local supply houses (where plumbers buy parts); one-trade, one-metro focus; referral credits from happy crews.

**Sales motion fit.** At $49 a month, self-serve plus light inside sales is right; field sales can't pay back.

## 10. Operations, team, and execution

- **Operations:** a software business with support needs that scale with customers (onboarding, data migration, billing questions). Payments add compliance, risk, and chargebacks.
- **Team:** strong engineering; no sales, marketing, or support experience; real industry access. One founder needs to own sales and customer conversations full-time, or the team needs a trade-savvy partner who can sell.
- **Timeline:** launching in Q1 2027 is feasible for a lean MVP built by the founders; 500 paying customers by Q4 2027 with no proven channel is not; Canada and the UK in 2028 is a distraction.

## 11. Financial analysis

**Use of funds.** $90k product development (contract developer and design), $30k marketing, $20k legal/accounting/insurance, $10k contingency. Missing: founder salaries, payments compliance, support tooling, SMS costs. The $90k development line conflicts with the founders building it themselves.

**Review of the plan's projections**
1. **Run rate booked as revenue.** The table records end-of-year ARR ($294k = 500 × $49 × 12) as Year 1 revenue. Customers ramp from zero in Q1 to 500 in December, so revenue earned during the year is roughly 2,100 customer-months × $49 ≈ **$100–$120k**. Against $144k of expenses, Year 1 is a **~$25–$45k loss**, not a $150k profit. Years 2 and 3 repeat the error.
2. **Growth.** 8× then 5× (40× in two years) is top-decile venture-backed growth, normally paired with a large sales and marketing machine.
3. **Costs that don't scale.** Expenses grow from $144k to $220k while customers grow 40×. Private software companies commonly generate roughly $100k–$250k of ARR per employee, implying something like 50–100 people at $11.8M ARR, not 3.
4. **Gross margin.** 95% omits SMS reminders, payment costs, and support; ~80–85% is more realistic.
5. **No founder salaries** for three years — unrealistic for friends-and-family investors to underwrite, and a risk to the founders' staying power.

**Analyst's base case and scenarios** (`bizcalc.py ramp`; revenue starts at $1k a month and grows 15% a month; modest founder salaries of ~$5k each make fixed costs ~$14k a month; $90k development upfront unless noted)

| Scenario | Key assumptions | Operating break-even | Capital needed (incl. $90k dev) | Without the $90k contractor | Covered by $150k? |
|---|---|---|---|---|---|
| Downside | Growth halved (7.5%/month), costs +10% | Not within 36 months | $500k+ | $410k+ | No |
| Base | 15%/month growth, subscription only | ~Month 22 | ~$283k | ~$193k | No — cash runs out ~month 5 |
| Upside | Payments lift revenue ~2.5× from the start | ~Month 15 | ~$195k | ~$105k | Only without the contractor |
| Plan's own budget | No salaries; ~$4.5k/month costs | ~Month 13 | ~$119k | ~$29k | Yes — if founders live on nothing for two years |

**What this means.** $150k is enough only if the founders take no pay for about two years or skip the contractor *and* payments work. Building the product themselves is the single most powerful lever: it cuts capital needs by ~$90k in every scenario.

**Funding fit.** Friends and family can fund validation — a lean MVP, design partners, and channel tests. Venture investors will expect the evidence in section 15 first. Customer revenue and small-business software economics favor a capital-efficient, bootstrapped path unless payments change the scale.

## 12. Risk assessment

| Risk | Likelihood | Impact | Fatal or fixable | Mitigation |
|---|---|---|---|---|
| Head-on competition at incumbents' price point | High | High | Fatal as positioned; fixable by repositioning | Flat team pricing + one-trade depth; prove the wedge with design partners |
| Acquisition costs far above plan | High | High | Fixable | Industry channels (supply houses, associations, referrals) before paid ads |
| Churn far above plan | High | Medium | Manageable | Annual plans, onboarding and data import, focus on firms past their first year |
| Capital runs out before traction | High | High | Fixable | Founders build; lean MVP; milestone-based spending |
| Team can't sell | Medium | High | Fixable | One founder owns sales; trade-savvy advisor |
| Payments compliance and fraud | Medium | Medium | Manageable | Use an established payments partner; start simple |
| Friends-and-family relationships strained by losses | Medium | High (personal) | Manageable | Honest risk disclosure; raise only what validation needs |

**Pre-mortem — the three most likely ways this fails within 18 months**
1. The founders spend the $90k building a full product with a contractor, launch to little interest, and can't acquire customers affordably against Jobber's and Housecall Pro's marketing.
2. Early customers churn at small-business rates, and the forecast's growth never materializes — the money runs out around month 5–9.
3. Incumbents answer flat pricing with promotions, erasing the one differentiator.

**Regulatory and legal checklist:** payments (use a licensed processor and follow card-network rules); consent for automated text reminders to homeowners; data privacy and security for customer records; terms of service and data-processing agreements; incorporation and properly documented friends-and-family investment (a lawyer should draft the instrument).

## 13. SWOT and scorecard

| | Helpful | Harmful |
|---|---|---|
| **Internal** | **Strengths:** two capable engineers; a direct line into the trade; low-cost build potential | **Weaknesses:** no sales experience; no customer evidence; projections with fundamental errors; full-product MVP |
| **External** | **Opportunities:** crews priced out of multi-user tiers; payments revenue; one-trade depth; supply-house and association channels | **Threats:** well-funded incumbents at the same price; high churn among tiny businesses; incumbents matching on price |

**Scorecard** (planning-stage scoring: plausibility and plan quality)

| Dimension | Score (1–5) | Why |
|---|---|---|
| Problem & demand | 4 | A real, paid-for problem proven by incumbents' revenue; no CrewDesk-specific evidence yet |
| Solution & value proposition | 2 | "Simple and affordable" matches incumbents; flat team pricing is the only real wedge |
| Market size & timing | 3 | ~$68M serviceable — fine for a bootstrapped company, nowhere near $6B; no clear "why now" |
| Competition & defensibility | 2 | Crowded with well-funded incumbents; price is easy to match |
| Business model & unit economics | 3 | Realistic LTV:CAC ~2.9×; payments could make it strong but aren't modeled |
| Go-to-market & distribution | 2 | Planned channels are expensive or unscalable; budget inconsistent with the forecast |
| Founder fit & execution | 3 | Strong engineers with industry access; no sales experience |
| Financial viability | 2 | Forecast overstates profit; $150k insufficient with any founder pay |
| Risk & regulation | 3 | Manageable; competition dominates |
| **Plan quality & validation readiness** (stage) | 2 | Top-down sizing, inconsistent budget, no customer evidence, full product as MVP, no success criteria |

The 2s on solution, competition, go-to-market, and plan quality drive the verdict: as written, the plan takes on incumbents at their own price without evidence, a channel, or credible numbers.

## 14. Recommendations and stage-gate decision

**The decision: rework the concept and plan — don't build the full product or raise $150k on this version.** Build after the wedge is validated with paying design partners.

**Prioritized recommendations**
1. **Reposition honestly around one wedge.** Replace "no competitors" with: "Jobber and Housecall Pro cost $150–$300 a month once you have a crew; CrewDesk is $49 flat for the whole team." Then prove that crews care enough to switch.
2. **Sign 10 paying design partners before raising.** Use Jordan's father's network to get 10 crews paying full price or a paid pilot.
3. **Build it yourselves, small.** Drop the $90k contractor. Ship scheduling, quotes/invoices, and payments for the design partners in 8–12 weeks.
4. **Make payments central.** Model payment volume × adoption × net margin; it may matter more than the subscription.
5. **Rebuild the forecast from drivers.** New customers = marketing spend ÷ CAC + referrals; revenue = average customers × price; include churn, founder salaries, support, and SMS; show downside and upside cases.
6. **Assign sales.** One founder owns customer conversations and sales full-time.
7. **Drop international expansion** from the plan.

**Pivot options:** a **customer-segment** pivot to one trade done deeply (e.g., plumbing-specific pricebooks and workflows), or to an underserved community (e.g., Spanish-speaking contractors) — each to be validated.

**What would change the verdict.** Upward to 🟡 Build after fixes: 15 interviews confirming the per-user pricing pain, and 10 paying design partners. Downward to ⛔: crews won't switch even at a large discount, and design partners can't be signed with an insider's help.

## 15. Validation plan and milestones

| # | Assumption tested | Test | Success threshold (set in advance) | Cost | Time |
|---|---|---|---|---|---|
| 1 | Crews of 3–10 are unhappy with per-user pricing | 15 interviews through Jordan's father's network: current tools, cost, last time they considered switching | ≥ 8 of 15 pay for a competitor or describe the pain unprompted; ≥ 5 agree to a paid pilot | $0 | 3 weeks |
| 2 | They'll pay $49/month | Pre-sell a 3-month pilot ($147 upfront) to interviewees and their referrals | ≥ 10 paying design partners | $0 | 4–6 weeks |
| 3 | CAC can stay under ~$400 | $1,000 of ads plus 200 cold emails to one trade in one metro, leading to a pricing page | ≥ 5 paid sign-ups from ads (≈$200 CAC) and ≥ 3% email reply rate | ~$1,000 | 4 weeks |
| 4 | Customers stay and use it | Track the design-partner cohort monthly | ≤ 3% monthly churn and ≥ 80% weekly active after 3 months | $0 | 3 months |
| 5 | Payments adoption | Offer in-app card payments to design partners | ≥ 50% of partners process payments in-app within 60 days | $0 | 2 months |

**30 / 60 / 90 days**
- **Days 1–30:** interviews; reposition the one-pager; start building the lean MVP.
- **Days 31–60:** pre-sell pilots; launch with design partners; run the ads and outreach test.
- **Days 61–90:** measure usage, churn, and payments adoption; rebuild the plan with real numbers.

**Milestones that unlock the raise:** 10+ paying design partners at full price, weekly active use by ≥ 80% of them, a measured CAC from at least one channel, and a driver-based forecast. Then raise — probably less than $150k for this stage, from friends and family who've seen the evidence.

**Kill criteria:** if 10 paying crews can't be signed within about two months *with an industry insider's help*, the wedge isn't there — rethink the segment before raising anything.

## 16. Open questions and data requests

**Questions that would change the assessment**
1. **Has any contractor seen a demo or committed money?** Pilots would raise both demand and confidence immediately.
2. **What do Jordan's father and his peers use today, and what do they dislike about it?** That's the positioning.
3. **How much of a typical crew's revenue could flow through CrewDesk payments?** It could change the economics substantially.
4. **Will one of you sell full-time?** Distribution is the biggest gap.
5. **What will friends and family be told about risk?** Most early-stage startups fail; a frank risk section protects relationships as well as money.

**Data requested:** interview notes; a list of target firms in the first metro; quotes from a payments partner; the founders' personal runway (how long each can go without salary).

---

## Appendix

### A. Assumptions register

| Assumption | Value in plan | Benchmark or analogue | Plausibility | Evidence so far | Impact if wrong | How to test |
|---|---|---|---|---|---|---|
| Competitors | "None direct" | Jobber, Housecall Pro, others target this customer | Implausible | Research contradicts | High | Already disproven; reposition |
| Market size | $6B | Bottom-up ~$68M serviceable | Implausible | — | Medium | Census counts by NAICS |
| Price | $49 flat | Jobber Core ~$39–$49; team tiers $99–$329 | Plausible | None | High | Pre-sell pilots |
| Gross margin | 95% | ~80–85% after SMS, support, payments | Optimistic | None | Low | Track costs per customer |
| Monthly churn | 0.5% | Small-business software ~2–5% | Implausible | None | High | Design-partner cohort |
| CAC | $50 | Small-business software via paid search: hundreds of dollars | Implausible | None | High | $1k ads + outreach test |
| Marketing budget | $2k/month | Needs ~$180k (Year 2) at the plan's own CAC | Implausible | — | High | Driver-based forecast |
| Growth | 500 → 4,000 → 20,000 customers | Top-decile venture growth needs large GTM spend | Implausible | None | High | Channel tests |
| Team size | 3 people at 20,000 customers | ~$100–250k ARR per employee | Implausible | — | Medium | Headcount plan |
| Founder salaries | $0 for 3 years | Unsustainable | Implausible | — | High | Personal runway check |
| Payments revenue | 1% of volume, not modeled | Incumbents monetize payments | Plausible upside | None | Medium (upside) | Payments adoption test |
| Development | Founders build *and* $90k contractor | Two engineers | Inconsistent | — | High (capital) | Decide: founders build |

### B. Calculations

All from `bizcalc.py`: `unit --price 49 --unit-cost 6 --variable-pct 3` with the plan's CAC and churn (50, 0.5%) and realistic values (400, 3%, `--stress`); `unit --price 124 --unit-cost 8 --variable-pct 3 --cac 400 --monthly-churn 3` for the payments upside; `growth --values 294k,2.352m,11.76m` (8× then 5×); `funnel --start 175k` with ×1.1, 60%, and 5% steps, `--value-per 588` (~$3.4M ARR); `ramp --fixed-costs 14k --start-revenue 1k --growth 15 --margin 85 --upfront 90k --cash 150k --stress` (base and downside), `--start-revenue 2.5k --margin 90` (upside), and `--fixed-costs 4.5k` (plan's budget). Year 1 revenue: ~2,100 customer-months × $49 from the plan's own milestones (100 customers by Q2, 500 by Q4).

### C. Sources

- [Contractor Tool Stack — Jobber pricing review (September 2026)](https://contractortoolstack.com/software/jobber/pricing/) and [Jobber pricing page](https://getjobber.com/pricing-plans/)
- [Housecall Pro pricing information](https://www.housecallpro.com/llm-info/) and [Capterra — Housecall Pro pricing](https://www.capterra.com/p/140363/HouseCall-Pro/pricing/)
- [Plumbing & Mechanical — how many PHC contractors are there](https://www.pmmag.com/articles/94318-how-many-phc-contractors-are-there)
- [US Census Bureau — 2023 County Business Patterns release](https://www.census.gov/newsroom/press-releases/2025/2023-county-business-patterns.html); electrical-contractor counts via [secondary summaries](https://manufacturingleadgeneration.com/manufacturing-establishments-by-state/) (verify on data.census.gov)

### D. Methodology

This is a planning-stage evaluation, so the plan was judged on the plausibility of its assumptions and the quality of its reasoning, not on traction it can't yet have. Each critical assumption was compared with benchmarks and rated plausible, optimistic, or implausible. Ten dimensions were scored from 1 to 5, including the stage dimension (plan quality and validation readiness). The verdict follows deal-breakers and the weakest critical links rather than an average, and confidence reflects that the main findings rest on verified competitor data and the plan's own numbers, while demand for CrewDesk itself is untested.
