<!-- Example output from the business-analyst skill, generated during testing on 2026-11-27. Market data and prices cited were current then and will change. -->
# Example — MVP stage: four months of traction data and a seed-round decision

**Prompt**

> We launched the MVP of ShiftSwap four months ago. It's an app that lets hourly workers at restaurants and retail stores trade shifts with coworkers, with manager approval in one tap. Managers pay $4 per employee per month; workers use it free. Where we are:
>
> - 2,300 worker sign-ups and 61 businesses signed up, mostly from a Product Hunt launch and a TikTok that went viral
> - 14 businesses are paying. 8 of them are restaurants owned by friends of my cofounder, who get 50% off for the first year
> - Monthly active workers by signup cohort: March 900 -> 410 in April -> 260 in May -> 190 in June; April 600 -> 250 -> 150; May 500 -> 210; June 300 (just started)
> - Sean Ellis survey of managers: 11 of 24 said they'd be "very disappointed" without it (46%!)
> - Restaurants retain way better than retail: 11 of the 14 paying businesses are restaurants
> - The average paying business has 22 employees
> - We've spent $0 on marketing
> - $70k in the bank, burning $11k a month, two cofounders full time
>
> We're thinking of raising a $750k seed round now. Is this ready to scale, and should we raise? Give us an honest analysis.

---

# ShiftSwap: Business Analysis Report

**Stage:** MVP — early traction, four months after launch · **Lens:** Venture-style startup (considering a $750k seed round) · **Date:** 27 November 2026
**Based on:** the founders' summary of four months of MVP data (sign-ups, paying businesses, monthly active workers by signup cohort, a manager survey, cash and burn), plus web research on scheduling competitors, their pricing, and US restaurant counts (November 2026). No raw data exports, business-level retention, or product analytics were provided.

---

## 1. Executive summary

**Verdict:** 🟠 Validate before investing · **Confidence:** Low · **Decision: Keep testing — not ready to scale, and don't raise a $750k seed on these numbers.** Spend the next 4–6 months proving three things in restaurants: arm's-length customers keep paying full price, worker usage stabilizes, and one acquisition channel works repeatably. Fund that with lower burn and/or a small angel bridge, then raise on evidence.

**Bottom line.** ShiftSwap has real early signal: workers adopted it fast, 14 businesses pay, and the problem — constant shift swaps handled through group texts — is real and frequent. But the evidence is thinner than the headline numbers suggest. Only 6 of the 14 paying businesses are arm's-length customers paying full price (8 are friends' restaurants at 50% off); the product-market-fit survey rests on 24 answers, which can't distinguish 46% from 28% or 65%; worker retention is still declining (about 23% of the remaining workers left in the latest month); and all growth so far came from a launch, a viral video, and friends, none of which can be repeated on demand. The biggest strategic risk is that shift swapping is a standard feature of scheduling suites — some of them free, and When I Work's whole suite costs less per user than ShiftSwap's single feature. The biggest strength is a bottom-up worker loop that, if it holds, could make acquisition cheap.

**Key numbers**

| Metric | Value | Basis |
|---|---|---|
| Paying businesses | 14 — 6 arm's-length at full price, 8 friends at 50% off | Provided |
| Monthly recurring revenue (MRR) | ~$880 (~$1,232 at list price) | Estimated from provided figures |
| Signed-up businesses that pay | 23% (95% range 14–35%) | Calculated |
| Worker retention, March cohort | 46% → 29% → 21% of sign-ups active in months 1–3 | Calculated |
| Share of remaining workers lost in the latest month | ~23% — slowing, not yet flat | Calculated |
| Product-market-fit survey ("very disappointed") | 46% of 24 managers; plausible range 28–65% | Calculated |
| Customer acquisition cost (CAC) | $0 so far — from one-off spikes and friends; repeatable CAC unknown | Provided / analysis |
| Cash, burn, runway | $70k · $11k/month · ~6–8 months | Provided / calculated |

**What has to be true**
1. ❓ **Managers will pay for swaps as a standalone product** at ~$88/month for a 22-person location, even though many schedulers include swapping. *Unproven:* only 6 arm's-length payers.
2. ❓ **Restaurants keep paying after the first months.** *Unproven:* business-level retention wasn't reported, and the oldest cohort is three months old.
3. ❓ **Worker usage stabilizes** at a level that keeps managers paying. *Unproven:* losses are slowing (56% → 37% → 23% a month) but not flat.
4. ⚠️ **Customers can be acquired repeatably** for no more than ~$500 each. *Doubtful so far:* no channel has been tested beyond spikes and friends.
5. ⚠️ **Incumbents won't simply make swapping better or free.** *Doubtful:* it's already a standard scheduling feature.

**Top strengths:** a frequent, felt problem · bottom-up worker adoption with viral pull · a lean team that got to paying customers in four months.
**Top risks:** feature-not-product competition from cheaper suites · thin, friend-heavy evidence · ~7 months of runway with no repeatable channel.

---

## 2. Business overview and stage

**The idea at its best.** In restaurants and retail, someone needs to swap a shift almost every day. Today that happens in chaotic group texts, and managers find out late or not at all. ShiftSwap lets a worker post a shift, a qualified coworker claim it, and the manager approve it in one tap — fewer no-shows, less manager time, no surprise overtime. Workers use it free and pull their managers in; managers pay because coverage problems cost them money.

**How it makes money.** Managers pay $4 per employee per month — about $88 a month, or ~$1,056 a year, for the average 22-employee paying location. Workers pay nothing.

**Stage assessment.** This is an **MVP with early traction**: a live product, real users, and paying customers four months after launch. On the evidence ladder it reaches rung 6 (paying customers) and part of rung 7 (retention data) — but much of that evidence comes from friends on discounts, and the retention data is young.

**The founders' position.** Two full-time cofounders, $70k in the bank, $11k monthly burn, considering a $750k seed. The lens is venture-style: the question isn't only "is this a nice business?" but "is there evidence that justifies raising and scaling?"

**Assumptions made for this report**
- None of the 14 paying businesses has cancelled yet (business-level churn wasn't reported).
- The 22-employee average applies to both the friendly and the arm's-length accounts, so MRR ≈ 8 × 22 × $2 + 6 × 22 × $4 = **$880**.
- "Monthly active workers" means workers who used the app at least once that month.
- Survey respondents were managers at signed-up businesses; how many were paying, or friends, is unknown.

## 3. Problem and customer analysis

**Beachhead customer.** Independent and small-group restaurants with roughly 10–50 hourly staff, high turnover, and frequent swaps, where the general manager or owner approves changes. Restaurants supplied 11 of the 14 paying accounts (but see the friends caveat in section 7).

**Problem severity.** High frequency (weekly or daily), moderate cost per incident (manager time, understaffed shifts, overtime, no-shows), and painful because it happens at the worst moments. The current alternatives are group texts, paper, or the swap feature in a scheduling app — all free or already paid for.

**Buyer vs. user.** Workers are the users and the growth engine; managers are the buyers. That split matters: workers value convenience, but managers pay for coverage, compliance, and less hassle. The pitch and the metrics should center on the manager's outcomes — fill rate of posted shifts, approval time, no-shows prevented.

**Demand evidence.** 61 businesses signed up (weak), 14 pay (good), 6 of them at arm's length and full price (thin). The survey is inconclusive. Overall: a credible problem, with willingness to pay at full price still largely untested.

## 4. Market analysis

**Market size** (all figures estimates; factors marked)

| Level | Calculation | Result |
|---|---|---|
| TAM — every US restaurant worker at $4/month | ~15.7M restaurant and foodservice employees (National Restaurant Association) × $48/year | ~$754M/year |
| SAM — locations a standalone swap tool can realistically serve | ~750k active US restaurant locations (Orbital, 2026) × 50% independent with 10–50 staff (estimate) × 20% whose swap pain isn't solved by their current scheduler (estimate) = 75,000 × $1,056 | ~$79M/year |
| SOM — realistic 5-year share | ~2% of SAM ≈ 1,500 locations | ~$1.6M ARR |

Retail adds to all three, but the retail signal so far is weaker. The cross-check is the venture test: **$100M of annual revenue at ~$1,056 per location needs ~95,000 paying locations** — 10–13% of all US restaurant locations paying for a single feature their scheduler may already include. That isn't credible for a standalone swap tool, so the venture case depends on the product expanding (see pivot options in section 14).

**Trends and timing.** Restaurant labor is tight and turnover high, which keeps swaps frequent. "Fair workweek" or predictive-scheduling rules in several large cities and Oregon make well-documented, employee-initiated changes more valuable — a possible wedge worth checking with an employment lawyer. There's no technology "why now": swap features have existed for years.

**Market structure.** Buyers (independent restaurants) are price-sensitive and close at high rates; substitutes are free; barriers to entry are low; and rivalry is high. A structurally tough market for a single-feature product, though friendlier to a product that becomes part of how a restaurant runs.

## 5. Competitive analysis

| Competitor | Type | Offering | Pricing (2026 listings) | Strengths | Weaknesses |
|---|---|---|---|---|---|
| [When I Work](https://resources.rework.com/tools/workforce-management/best-when-i-work-alternatives) | Scheduling suite | Scheduling, time clock, team app — shift swaps are a core feature | ~$2.50/user/month; free plan discontinued | Swaps built in; cheaper per user than ShiftSwap | Generic, not restaurant-specific |
| [7shifts](https://www.capterra.com/p/123038/7shifts-Restaurant-Scheduling/pricing/) | Restaurant scheduling suite | Scheduling, labor compliance, tips, payroll | Free plan (1 location, up to 15 staff); paid ~$40–$150/location/month | Restaurant focus, POS integrations | Swap availability by tier not confirmed |
| [Homebase](https://wf.joinhomebase.com/blog/7shifts-alternatives) | Scheduling suite | Scheduling, time clock, messaging | Free scheduling for one location; paid from ~$30/location | Free entry point; strong SMB brand | Generic across industries |
| [Sling](https://wf.joinhomebase.com/blog/sling-alternatives) (part of Toast) | Scheduling suite | Scheduling and messaging | Free for up to 30 users | Inside the Toast ecosystem | Less depth for complex teams |
| [Deputy](https://zapier.com/de/blog/best-employee-scheduling-software/) | Scheduling suite | Scheduling, timesheets, compliance | ~$5–$9/user/month | Multi-location and compliance depth | Pricier |
| Group texts, WhatsApp, paper | Status quo | Ad hoc | Free | Universal, zero friction | No audit trail; chaos |

*Prices come from third-party 2026 roundups and vary by source; check vendor pages before quoting them to investors.*

**Positioning.** ShiftSwap charges more per employee for one feature than When I Work charges for a full scheduling suite, and several suites have free tiers. That only works if ShiftSwap is (a) dramatically better at the swap moment, (b) used by businesses with no scheduler at all (competing with group texts, where willingness to pay is lowest), or (c) solving something the suites don't, such as swaps across locations. Knowing which of these describes the 6 arm's-length payers is the single most important strategic question (section 16).

**Defensibility.** Network effects inside one location are weak and local. Network effects *across* locations — workers picking up shifts at sister restaurants or nearby businesses — would be stronger, and lead toward a staffing-marketplace model.

**Likely competitive response.** Swapping is already in incumbents' products. If ShiftSwap's approach is clearly better, incumbents can copy the UX within a release cycle and offer it free to protect their suites.

## 6. Product and MVP assessment

**Value proposition.** One-tap approval and fast coverage are genuinely better than group texts. Against a suite's built-in swap feature, the advantage is narrower and needs proving.

**Did the MVP test the right things?** It proved that workers will download and try it (2,300 sign-ups) and that *some* managers will pay. It hasn't yet tested what matters most for a raise: whether arm's-length managers pay full price, keep paying, and can be acquired repeatably.

**What users actually do.** Unknown. Key product metrics are missing: swaps posted and filled per location per week, time to fill, manager approval time, open-shift fill rate, and how many workers per location are active. These are the numbers that show whether the manager gets value.

**Quality and speed.** Shipping a working two-sided product and reaching paying customers in four months shows good execution speed. Product quality (bugs, app-store ratings) wasn't shared and may affect retention.

## 7. Traction and validation evidence

**Metrics dashboard**

| Area | Metric | Actual | What good looks like | Read |
|---|---|---|---|---|
| Acquisition | Worker sign-ups | 2,300, mostly from Product Hunt and one viral TikTok | Steady, repeatable inflow | Vanity until active; one-off sources |
| Acquisition | Businesses signed up | 61 | — | Weak signal on its own |
| Activation | Workers active in their first full month | 44% (weighted average) | Define "aha" (first completed swap) and track it | Reasonable start |
| Retention | Workers still active by month 3 (March cohort) | 21% | Curve flattening, monthly loss under ~10% | Not flat yet |
| Revenue | Signed-up businesses that pay | 23% (95% range 14–35%) | — | Encouraging, small sample |
| Revenue | Paying at full price, arm's length | 6 businesses | Dozens | Thin |
| Revenue | MRR | ~$880 | Growing ~15%+ a month, from arm's-length accounts | Early |
| Referral | Organic growth | One viral spike | Repeating word of mouth | Unproven |
| Product-market fit | "Very disappointed" | 46% of 24 (range 28–65%) | ≥ 40% on a meaningful sample | Inconclusive |

**Cohort retention** (monthly active workers ÷ sign-ups in that cohort)

| Cohort | Sign-ups | Month 1 | Month 2 | Month 3 |
|---|---|---|---|---|
| March | 900 | 46% | 29% | 21% |
| April | 600 | 42% | 25% | |
| May | 500 | 42% | | |
| **Weighted average** | 2,000 | 44% | 27% | 21% |

The share of remaining workers lost each month fell from 56% to 37% to 23%. That's the right direction — decay is slowing — but the curve hasn't flattened, the month-3 figure comes from a single cohort, and none of the cohorts is old enough to show where it settles. If roughly 23% a month continued, only about a fifth of today's month-3 users would remain six months later. One caveat cuts the other way: the March cohort includes Product Hunt users, many of whom are probably not hourly workers at all, so retention among real target users may be better than this table shows. Separating them is a priority.

**Funnel (businesses)**

| Step | Count | Conversion from previous step (95% range) |
|---|---|---|
| Signed up | 61 | — |
| Paying | 14 | 23% (14–35%) |
| Paying full price, arm's length | 6 | 43% (21–67%) |

**Product-market-fit survey.** 11 of 24 managers said they'd be "very disappointed" — 46%, above the 40% benchmark on its face. But with 24 answers the plausible range runs from about 28% to 65%, so the sample can't tell whether the true figure is above or below 40%; reaching a ±10-point range needs about 96 responses. Bias likely pushes the true figure down: if the eight friendly restaurant owners answered, they are the most likely to say they'd be disappointed.

**Segments.** "Restaurants retain way better than retail" may well be true, but the evidence is contaminated: **8 of the 11 paying restaurants are friends on discounts.** Among arm's-length customers, it's 3 restaurants and 3 retail stores. Restaurants remain the logical beachhead (higher swap frequency, the founders' network), but the segment advantage needs re-measuring without the friends.

**Data-quality caveats**
- Friends and discounts dominate paying revenue (8 of 14 accounts).
- Cohorts are young (three months at most), with month 3 from a single cohort.
- The survey sample is small and probably friendly.
- Launch and viral spikes mixed non-target users into early cohorts.
- Business-level retention, usage per location, and revenue churn were not reported.

## 8. Business model and unit economics

**Pricing.** At $4 per employee, a typical 22-person location pays ~$88/month — more than When I Work's whole suite on a per-user basis, and far more than the free tiers. Per-employee pricing also penalizes the larger locations that have the most swaps. Worth testing: a flat per-location price (for example $39–$59), a free tier for small teams, or charging for outcomes (filled open shifts) instead of seats.

**Unit economics** (`bizcalc.py unit`; price observed at list, everything else estimated)

| Metric | Base case | Downside case* |
|---|---|---|
| Price per location per month | $88 | $79 |
| Contribution per month (after ~$3 hosting/SMS and 3% payment fees) | $82 (94%) | $74 (93%) |
| Monthly churn of paying businesses (estimate — not yet observed) | 4% | 6% |
| Lifetime value (LTV) | $1,881 | $1,195 |
| Customer acquisition cost (CAC, estimate) | $500 | $750 |
| LTV : CAC | 3.8× | 1.6× |
| Months to earn back CAC | 6.1 | 10.2 |
| Paying locations needed to cover the $11k/month burn | 134 | 150 |
| …including replacing churned customers | 177 | 386 |
| New paying locations needed every month just to hold that level | 8 | 24 |

*Downside: price −10%, costs +10%, CAC +50%, churn +50%.

The margin is excellent, so the economics rest almost entirely on two unknowns: **what a paying restaurant costs to acquire** once friends and viral moments run out, and **how long restaurants keep paying** (restaurants close often, which drives churn up). In the downside case, covering today's burn takes 386 paying locations — about 28 times the current count.

## 9. Go-to-market assessment

**Channels so far.** Product Hunt (mostly the wrong audience), one viral TikTok (can't be repeated on demand), and the cofounder's network (doesn't scale). No paid, outbound, or partner channel has been tested, so the true CAC is unknown, not $0.

**The interesting loop.** Workers use the app free, invite coworkers, and — when they change jobs, which happens often in restaurants — may bring it to their next employer. If "workers bring in new businesses" can be measured and encouraged (for example with a "get your manager on ShiftSwap" flow), it could become a low-cost acquisition channel. It's the most promising GTM hypothesis and should be tested deliberately.

**Sales motion fit.** At ~$88/month per location, field sales don't pay back. The motion has to be self-serve plus light inside sales, worker-led referral, or partners (restaurant associations, payroll and POS resellers, multi-location groups where one deal covers many locations).

**Path to the first 100 arm's-length restaurants.** Concentrate on one metro area: worker-referral campaigns, outreach to restaurant groups, and in-person visits during slow hours. Track CAC including founder time.

## 10. Operations, team, and execution

- **Operations** are light (software, support, SMS). Watch SMS costs as usage grows and get proper consent for text notifications (US rules on automated texts apply).
- **Team:** two full-time cofounders who shipped fast. Roles weren't described; someone needs to own sales and growth full-time, since that's now the bottleneck.
- **Timeline:** proving retention needs 2–3 more months of cohort data, and a channel test needs 6–8 weeks — feasible within the runway if burn stays flat, but with little margin.

## 11. Financial analysis

**Current position.** MRR of ~$880 against an $11k monthly burn means a net burn of about $10k/month. Runway is about 7 months at today's revenue, or 7–8 months if MRR grows 15% a month.

**Analyst's base case** (`bizcalc.py ramp`: MRR starts at $880 and grows 15% a month, 94% contribution margin, $11k/month costs)

| Scenario | MRR growth | Operating break-even | Capital needed to get there | With $70k |
|---|---|---|---|---|
| Downside (growth halved, costs +10%) | 7.5%/month | Not within 36 months | $298k+ | Runs out ~month 7 |
| Base | 15%/month | ~Month 20 (~$11.7k MRR, ~134 full-price locations) | ~$136k (~$170k with a 25% buffer) | Runs out ~month 8 |
| Upside | 25%/month | ~Month 13 | ~$87k (~$109k with a buffer) | Runs out ~month 8 |

**What this means.** Even in the upside case, $70k runs out before break-even, so ShiftSwap needs more capital. The question is how much and when. Raising $750k now, on ~$880 of MRR and unproven retention, would probably be hard and, if it happened, expensive in dilution. It would also tempt the team to spend on growth before the product retains customers — scaling a leaky bucket.

**Funding fit.**
- *Now:* cut burn where possible and/or raise a small bridge (on the order of $100–$150k from angels or a pre-seed fund) sized to reach specific milestones within 9–12 months.
- *After the milestones* (section 15): a seed round raised on evidence, at better terms.
- Revenue-based financing doesn't fit yet (too little revenue); small grants rarely fit software like this.

**Returns lens.** The standalone-swap market (~$79M serviceable, estimated) supports a nice business but not a venture outcome. Venture-scale returns depend on expanding the product — another reason to answer the feature-versus-product question before raising.

## 12. Risk assessment

| Risk | Likelihood | Impact | Fatal or fixable | Mitigation |
|---|---|---|---|---|
| Swapping stays a bundled feature of cheaper or free suites | High | High | Potentially fatal for a standalone tool | Find what payers get that suites don't; integrate with suites; or expand the product |
| No repeatable acquisition channel | High | High | Fixable | Test the worker-referral loop and one outbound channel now, with a CAC ceiling |
| Runway ends before proof points | High | High | Fixable | Cut burn; raise a small, milestone-based bridge |
| Friendly accounts churn at full price | Medium | Medium | Fixable | Move them to full price at renewal and learn early |
| Restaurant closures drive churn | Medium | Medium | Manageable | Multi-location groups, annual plans |
| Pricing above the market | High | Medium | Fixable | Test per-location pricing and a free small-team tier |
| Compliance: text-message consent, worker data privacy, overtime and scheduling laws | Medium | Medium | Manageable | Consent flows, privacy policy, overtime alerts; legal review |

**Pre-mortem — the three most likely ways this fails within 18 months**
1. The team raises or spends on growth while worker and manager retention keep sliding, and the money runs out with a few hundred mostly inactive locations.
2. 7shifts, Homebase, or another suite improves or frees up its swap feature, and arm's-length managers decide they don't need a second app.
3. The friendly restaurants churn once discounts end, revealing that willingness to pay at full price was never there.

**Regulatory and legal checklist:** consent for automated text messages; worker data privacy (state privacy laws, data-processing terms); overtime triggered by swaps (federal and state wage rules); predictive-scheduling ("fair workweek") rules in cities where customers operate; standard SaaS terms and data-security commitments. An employment lawyer can confirm which apply.

## 13. SWOT and scorecard

| | Helpful | Harmful |
|---|---|---|
| **Internal** | **Strengths:** fast execution; frequent, felt problem; bottom-up worker adoption; high gross margin; restaurant network | **Weaknesses:** single-feature product priced above suites; thin, friend-heavy revenue; no repeatable channel; short runway; no clear sales owner |
| **External** | **Opportunities:** restaurants (and multi-location groups) as a beachhead; cross-location shift coverage; worker-referral loop; scheduling-law compliance as a wedge | **Threats:** incumbents bundling or freeing swaps; restaurant closures; price-sensitive buyers; investors wary of single-feature tools |

**Scorecard** (MVP-stage scoring: observed data where available)

| Dimension | Score (1–5) | Why |
|---|---|---|
| Problem & demand | 3 | Frequent, real pain and 23% of signed-up businesses pay — but only 6 at arm's length, and the survey is inconclusive |
| Solution & value proposition | 2 | Better than group texts; not clearly better than suites that bundle swaps for less |
| Market size & timing | 3 | ~$79M serviceable for a standalone tool (estimate); large only if the product expands |
| Competition & defensibility | 2 | Crowded, with incumbents bundling the feature; local network effects are weak |
| Business model & unit economics | 3 | 94% margin; LTV:CAC ~3.8× *if* CAC ≈ $500 and churn ≈ 4% — both unobserved |
| Go-to-market & distribution | 2 | No repeatable channel; growth came from spikes and friends; worker loop unmeasured |
| Founder fit & execution | 3 | Shipped fast and reached paying customers; sales ownership and restaurant expertise unclear |
| Financial viability | 2 | $880 MRR against $11k burn; ~7 months of runway; needs $87k–$136k+ more to break even |
| Risk & regulation | 3 | Compliance manageable; competitive risk dominates |
| **Traction & product-market fit** (stage) | 2 | Retention slowing but not flat; small, contaminated samples; survey inconclusive |

The weakest links — the product's position against bundled suites, the lack of a repeatable channel, and the quality of the traction evidence — drive the verdict. None is fatal yet, but each needs evidence before money goes into growth.

## 14. Recommendations and stage-gate decision

**The decision: keep testing — don't scale spending, and don't raise $750k now.** Raise on milestones instead (section 15). If the next 4–6 months show flattening retention, full-price restaurants that stay, and a channel with known CAC, the case for a seed round becomes strong and the terms better.

**Prioritized recommendations**
1. **Fix the measurements first (week 1–2).** Report business-level retention, swaps and fills per location per week, and worker retention by segment — with friends and Product Hunt users separated out. Every later decision depends on this.
2. **Find out why the 6 arm's-length customers pay.** Interview all of them: do they use a scheduler? What would they do without ShiftSwap? This answers the feature-versus-product question.
3. **Move the friendly accounts to full price** at renewal (or sooner, with notice). Their response is the cleanest willingness-to-pay test you have.
4. **Focus on restaurants in one metro area** for 90 days; pause retail acquisition.
5. **Test pricing:** a flat per-location price and a free tier for small teams, on new sign-ups only.
6. **Test two channels with a CAC ceiling of ~$500:** a worker-led "bring your manager" referral flow, and outbound to multi-location restaurant groups.
7. **Extend runway:** cut burn where possible and raise a small, milestone-based bridge.

**Pivot options** (to test only if the evidence points there)
- **Customer-segment pivot:** multi-location restaurant groups, with swaps and open-shift coverage *across* locations — a problem single-location suites handle less well, and larger contracts.
- **Zoom-out pivot:** become a full scheduling product for restaurants. It's large but very crowded; only sensible if the swap experience is clearly loved.
- **Customer-need / platform pivot:** use the worker network to fill open shifts across businesses (a staffing marketplace). Bigger market, but heavier operations, worker-classification and regulatory issues, and established competitors.

**What would change the verdict.** Upward to 🟡 Iterate or 🟢 Scale: monthly worker losses below ~10% in restaurant cohorts, 40+ arm's-length restaurants paying full price with low churn, and a channel with CAC under ~$500. Downward to 🔴 Pivot: friendly accounts cancel at full price, a larger survey comes in well below 40%, and arm's-length managers say their scheduler's swap feature is good enough.

## 15. Validation plan and milestones

| # | Assumption tested | Test | Success threshold (set in advance) | Cost | Time |
|---|---|---|---|---|---|
| 1 | Paying customers get real value | Business-level dashboard: swaps posted and filled per location per week, retention of paying businesses | ≥ 80% of paying locations active weekly; no more than 1 cancellation among arm's-length accounts | Engineering time | 2 weeks to build, then ongoing |
| 2 | Willingness to pay at full price | Move the 8 friendly accounts to full price | ≥ 6 of 8 stay | $0 | Next renewal / 60 days |
| 3 | Why arm's-length managers pay | Interviews with all 6, plus 10 who signed up but didn't pay | A clear, repeated reason the suites don't cover | $0 | 3 weeks |
| 4 | Worker retention stabilizes | Cohort tracking for restaurant workers only, excluding Product Hunt sign-ups | Monthly loss of remaining workers ≤ 10% by month 4–5 | $0 | 3 months |
| 5 | Product-market fit | Sean Ellis survey of 60+ active managers (not friends) | Lower end of the 95% range ≥ 30% and point estimate ≥ 40% | $0 | After test 2 |
| 6 | Repeatable channel | Worker-referral flow + outbound to 50 restaurant groups in one metro | ≥ 15 new arm's-length paying locations at ≤ $500 CAC (founder time costed) | ~$3–5k | 8 weeks |
| 7 | Pricing | Flat per-location price vs. per-employee, on new sign-ups | Conversion holds or improves with ARPA ≥ ~$50 | $0 | 6–8 weeks |

**30 / 60 / 90 days**
- **Days 1–30:** build the business-level dashboard, separate friends and non-target users, interview the 6 + 10 managers, announce full-price renewals, start the referral flow.
- **Days 31–60:** run outbound to restaurant groups in one metro; launch the pricing test; begin a small angel bridge conversation with the milestones below as the use of funds.
- **Days 61–90:** run the larger manager survey; review cohorts and channel CAC against the thresholds; make the scale / iterate / pivot call.

**Milestones that would justify a seed round:** roughly 40–60 arm's-length restaurants paying full price; paying-business churn at or below ~3–4% a month over a quarter; restaurant-worker retention flattening; a product-market-fit survey at or above 40% on a meaningful sample; and one channel delivering customers at a known CAC that pays back within ~6–8 months.

**Kill criteria:** if, after 90 days, arm's-length customers won't pay full price, worker retention keeps sliding toward zero, and no channel produces customers under ~$500, stop investing in the standalone product and either pivot or wind down before the cash is gone.

## 16. Open questions and data requests

**Questions that would change the assessment**
1. **Do the 6 arm's-length payers already use a scheduler?** If not, you compete with group texts; if so, you're winning against bundled features — very different stories.
2. **How many of the 14 paying businesses have cancelled or downgraded?** Business-level churn is the most important missing number.
3. **What share of active workers came from Product Hunt** versus real restaurant and retail staff?
4. **How much time did the founders spend winning each paying customer?** That's the real CAC today.
5. **Are you open to a smaller round?** It changes the recommended funding path.

**Data requested:** monthly active workers by cohort *and* by business type, excluding friends and non-target sign-ups; paying businesses by month with cancellations; swaps posted, filled, and approved per location per week; survey respondents tagged (paying or not, friend or not); app-store ratings and support tickets; cost and time per acquired business.

---

## Appendix

### A. Assumptions register

| Input | Value | Source | Confidence |
|---|---|---|---|
| Paying businesses | 14 (8 friends at 50% off) | Provided | High |
| Employees per paying business | 22 average, applied to both groups | Provided / assumed | Medium |
| MRR | ~$880 | Estimated | Medium |
| Paying-business churn | 4% a month (downside 6%) | Estimated — not reported | Low |
| CAC | ~$500 (downside $750) | Estimated — not yet tested | Low |
| Hosting, SMS, support per location | ~$3 a month | Estimated | Medium |
| Payment fees | 3% of revenue | Rule of thumb | Medium |
| MRR growth | 15% a month base (7.5% downside, 25% upside) | Estimated | Low |
| US restaurant workforce | ~15.7M | Researched (National Restaurant Association) | High |
| US restaurant locations | ~750k active | Researched (Orbital, 2026) | Medium |
| Serviceable share | 50% × 20% | Estimated | Low |

### B. Calculations

All from `bizcalc.py`: `rate --successes 11 --trials 24 --target 40` (46%, 95% range 27.9–64.9%); `conversion --step "Businesses signed up=61" --step "Paying=14" --step "Paying full price (arm's length)=6"`; `cohort --cohort "Mar=900,410,260,190" --cohort "Apr=600,250,150" --cohort "May=500,210"` (weighted 44% / 27% / 21%; monthly loss 56% → 37% → 23%); `unit --price 88 --unit-cost 3 --variable-pct 3 --cac 500 --monthly-churn 4 --fixed-costs 11k --stress`; `ramp --fixed-costs 11k --start-revenue 880 --margin 94 --cash 70k` at 15% growth with `--stress`, and at 25% growth; `funnel --start 750k` for the serviceable market. MRR: 8 × 22 × $2 + 6 × 22 × $4 = $880.

### C. Sources

- [National Restaurant Association — 2026 State of the Industry](https://restaurant.org/research-and-media/media/press-releases/persistent-cost-increases-and-enduring-demand-will-shape-the-restaurant-industry-in-2026/) and [total restaurant industry jobs](https://restaurant.org/research-and-media/research/restaurant-economic-insights/economic-indicators/total-restaurant-industry-jobs/)
- [Orbital — US restaurant industry data, 2026](https://withorbital.com/data/restaurant-industry-statistics/)
- [Rework — When I Work alternatives (pricing, free plan change)](https://resources.rework.com/tools/workforce-management/best-when-i-work-alternatives)
- [Capterra — 7shifts pricing](https://www.capterra.com/p/123038/7shifts-Restaurant-Scheduling/pricing/) and [Workstream — 7shifts pricing](https://www.workstream.us/blog/7shifts-pricing?hs_amp=true)
- [Homebase — 7shifts alternatives](https://wf.joinhomebase.com/blog/7shifts-alternatives) and [Sling alternatives](https://wf.joinhomebase.com/blog/sling-alternatives) (a competitor's comparisons; treated with caution)
- [Zapier — best employee scheduling software](https://zapier.com/de/blog/best-employee-scheduling-software/)

### D. Methodology

This is an MVP-stage evaluation, so observed data was weighted above the founders' interpretation of it. Small-sample rates are shown with 95% Wilson ranges; retention is read from cohorts weighted by size; and friendly, discounted, and non-target users are separated wherever the data allows. Ten dimensions were scored from 1 to 5 against stage-specific anchors. The verdict follows deal-breakers and the weakest critical links rather than an average, and confidence reflects how thin, young, and contaminated the data is. Figures marked as estimates are the analyst's assumptions and should be replaced with real data as it arrives.
