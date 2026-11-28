<!-- Example output from the business-analyst skill, generated during testing on 2026-11-28. Market data and prices cited were current then and will change. -->
# Example — MVP stage with strong traction: a Series A decision

**Prompt**

> We're Ledgerly: bookkeeping automation for independent veterinary clinics. It connects to the clinic's practice-management system and QuickBooks and handles categorizing, reconciliation, and month-end close. We launched 14 months ago. Here's where we are:
>
> - 220 paying clinics (241 locations) at full list price, $349 per location per month. No friends-and-family accounts; the only discount is 2 months free on annual prepay
> - Monthly logo churn has averaged 1.4% over the last 6 months
> - Clinics still paying, by signup quarter: Q4 2025: 38 -> 35 after 3 months -> 34 after 6 -> 33 after 9 -> 33 after 12; Q1 2026: 46 -> 43 -> 42 -> 42; Q2 2026: 55 -> 52 -> 51; Q3 2026: 62 -> 60; Oct-Nov 2026: 34 so far
> - Sean Ellis survey of active clinic managers: 71 of 118 said they'd be "very disappointed" without Ledgerly
> - About 65% of new clinics come from referrals and our partnership with a regional veterinary association. We tested LinkedIn ads for 3 months: $1,900 per paying clinic
> - MRR is $84k, up from $50k six months ago; gross margin 85%
> - Net burn is $40k a month and we have $1.1M in the bank
> - Team of 7. I ran the front office of a vet clinic for 9 years; my cofounder was an engineer at a payroll software company
>
> We're deciding whether to raise a Series A now and expand into dental and physical-therapy clinics. What's your honest assessment?

---

# Ledgerly: Business Analysis Report

**Stage:** MVP with strong traction — 14 months after launch, approaching growth stage · **Lens:** Venture-scale startup (deciding on a Series A) · **Date:** 28 November 2026
**Based on:** the founders' summary of 14 months of operating data (paying clinics, pricing, churn, quarterly signup cohorts, a manager survey, channel results, MRR, margin, burn, cash, team) and web research on veterinary-practice ownership, competing tools, and the dental and physical-therapy markets (November 2026). The data was not independently verified.

---

## 1. Executive summary

**Verdict:** 🟢 Pursue · **Confidence:** High for the veterinary business, Medium for the expansion · **Decision: Scale.** Raise the Series A to win independent veterinary practices first. Treat dental and physical therapy as a staged experiment funded by the round, not as the round's main use of funds.

**Bottom line.** This is what product-market fit looks like, and the evidence is unusually clean for a company this young. Clinics pay full list price with no friendly accounts. Cohorts lose only a few clinics in the first quarter and then hold, at 87% after a year. 60% of 118 managers would be "very disappointed" without the product, a result whose range sits well above the 40% benchmark. Two-thirds of growth comes from referrals and an association partnership. Even the paid channel pays back in about six months. On today's costs Ledgerly would break even around month 7, so it doesn't need money to survive; a Series A buys speed. The real question is scale. Independent US vet practices are a ~$100M-a-year serviceable market at today's price, so a venture-scale outcome needs a second vertical or a broader product. Expand deliberately, one vertical, after its integrations are proven with design partners.

**Key numbers**

| Metric | Value | Basis |
|---|---|---|
| Paying clinics (locations) | 220 (241), all at full list price | Provided |
| MRR and growth | $84k, up from $50k six months ago (~9% a month) | Provided / calculated |
| Clinics still paying after 12 months (Q4 2025 cohort) | 87% (33 of 38) | Calculated from provided cohorts |
| Product-market-fit survey ("very disappointed") | 60% of 118; 95% range 51–69% | Calculated |
| CAC payback, paid channel ($1,900 per clinic) | 5.9 months | Calculated |
| LTV : CAC, paid channel (5-year cap) | 7.0× (3.4× in the downside case) | Calculated |
| Cash, net burn, runway | $1.1M, $40k a month, ~27 months | Provided / calculated |
| Serviceable market, US independent vet practices | ~$106M a year | Estimated |

**What has to be true**
1. ✅ **Clinics get enough value to pay and stay.** *Supported:* full-price customers, flat cohorts, 60% survey result.
2. ✅ **Customers can be acquired affordably and repeatably.** *Supported:* referrals and the association drive ~65% of growth; paid search pays back in ~6 months.
3. ❓ **Growth continues past the early adopters** at a CAC that holds. *Unproven at larger scale:* the paid channel was tested for only three months.
4. ❓ **The integration-led model transfers to dental and physical therapy.** *Unproven:* different practice-management systems, buyers, and competitors.
5. ⚠️ **Practice-management vendors and QuickBooks keep their integrations open and don't build the same product.** *A real dependency to manage.*

**Top strengths:** a clean product-market-fit signal on adequate samples · efficient, referral-led growth · a founder who ran a clinic front office for nine years.
**Top risks:** a vet-only market too small for venture scale · dependence on third-party integrations · consolidation turning independent clinics into corporate ones that leave.

---

## 2. Business overview and stage

**The idea at its best.** Independent vet clinics run their books through practice-management software that doesn't speak accounting, plus an office manager or outside bookkeeper who stitches it together each month. Ledgerly connects the practice-management system to QuickBooks and does the categorizing, reconciliation, and month-end close automatically. That saves the office manager hours, cuts bookkeeping fees, and gives the owner timely numbers.

**How it makes money.** $349 per clinic location per month, about $382 per paying clinic (241 locations across 220 clinics); annual prepay earns two months free.

**Stage assessment.** **MVP with strong traction, approaching growth stage.** It reaches the top rung of the evidence ladder: paying customers at full price with retention data across five quarterly cohorts. The sample sizes are adequate (118 survey responses; 201 clinics in cohorts with at least one quarter of history).

**The founders' position.** A team of seven; the CEO spent nine years running a vet clinic's front office and the cofounder was an engineer at a payroll software company. $1.1M in the bank. The decision is whether to raise a Series A and expand into dental and physical-therapy clinics. The lens is venture-scale.

**Assumptions made for this report**
- Churn, cohort, and survey figures are accurate as reported.
- Gross margin (85%) covers hosting, data, and customer support.
- Operating costs are ~$111k a month (85% of MRR plus the $40k net burn).
- The $1,900 paid CAC is the cost of the marginal customer; blended CAC is lower but wasn't provided.

## 3. Problem and customer analysis

**Beachhead customer.** Independent small-animal veterinary practices with one to three locations, where an office manager or practice owner handles the books with an outside bookkeeper or accountant.

**Problem severity.** Monthly and painful: reconciling practice-software invoices, card deposits, refunds, and inventory into accounting is manual and error-prone. Accounting software has no native concept of patients, fee schedules, or wellness plans, so someone has to map that data by hand or through an integration ([Remote Books Online](https://www.remotebooksonline.com/blog/what-is-the-best-accounting-software-for-a-veterinary-clinic-business)). The cost of the problem shows up as bookkeeping fees, staff hours, late closes, and owners flying blind.

**Buyer vs. user.** The practice owner pays; the office manager uses it daily and is the champion. The CEO's background in exactly this role is a significant advantage in product and sales.

**Demand evidence.** Strong: payment at full price, retention, referrals, and a survey result that holds up to its sample size (section 7).

## 4. Market analysis

**Market size** (estimates; factors marked)

| Step | Basis | Result |
|---|---|---|
| US veterinary practices | ~32,000 (estimate; confirm with Census data for veterinary services) | 32,000 |
| × independent, not corporate-owned | ~72%: corporate groups own roughly a quarter of primary-care practices ([Frontiers in Veterinary Science, 2025](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2025.1558745/full)); other estimates put it near 30% ([CBS News](https://www.cbsnews.com/news/vet-care-services-pet-parents-vetique-veg-bond-vet)) | ~23,000 practices |
| × ~1.1 locations per practice | Ledgerly's own mix (241 ÷ 220) | ~25,300 locations |
| × $4,188 a year per location | List price | **~$106M a year serviceable market** |

Ledgerly's 241 locations are about 1% of it: plenty of room to grow in veterinary alone.

**The venture-scale check.** At ~$4,600 a year per clinic, $100M of annual revenue needs about 21,800 clinics — essentially every independent vet practice in the US. Veterinary alone can build an excellent, profitable company. A venture-scale outcome needs a second vertical (dental, physical therapy), more products per clinic (payroll, payables, benchmarking, financing), or both. That is why the expansion question matters for the Series A.

**Adjacent markets.** Both are much larger by business count, but the counts aren't comparable to the vet figure: about 178,000–181,000 dental businesses ([IBISWorld](https://www.ibisworld.com/industry-statistics/number-of-businesses/dentists-united-states/)), with the American Dental Association noting a shift toward larger practices and dental support organizations ([ADA](https://www.ada.org/resources/research/health-policy-institute/dental-practice-research)); about 152,000 physical-therapist businesses and 7,400 rehab centers ([IBISWorld](https://www.ibisworld.com/industry-statistics/number-of-businesses/physical-therapists-united-states)), under different definitions.

**Timing.** Consolidation is the key trend. Corporate groups now hold about half of veterinary revenue, mostly through specialty and emergency practices. Independents remain the majority of general practices, but each acquisition can remove a customer.

## 5. Competitive analysis

| Alternative | Type | What it offers | Strengths | Weaknesses vs. Ledgerly |
|---|---|---|---|---|
| Outside bookkeepers and CPA firms serving vets (e.g. [B. Terrell Group](https://www.bterrell.com/industry/healthcare/veterinary-practices)) | Status quo / substitute | Human bookkeeping and advice | Trusted, full-service | Slower, costlier, manual month-end |
| QuickBooks connectors (e.g. [QBIS Sync](https://quickbookintegration.com/ezyvet-quickbooks-integration) for ezyVet, Vetspire, Provet) | Indirect | Syncs invoices and payments into QuickBooks | Cheap, simple | Data sync only; no categorizing, reconciliation, or close |
| Practice-management systems with QuickBooks links (e.g. [Digitail](https://digitail.com/?p=1417), VetBadger) | Indirect / potential direct | Native accounting sync inside the practice software | Already in the clinic | Accounting is a side feature for them, not their focus |
| General bookkeeping software and services | Substitute | Generic automation | Broad, well funded | No veterinary data model |

**Positioning.** Ledgerly owns the gap between "sync the data" and "hire a bookkeeper": vertical automation that finishes the job. The customers' behavior (full price, referrals, low churn) says the gap is real.

**Defensibility.** Integrations with several practice-management systems, a veterinary-specific categorization model trained on clinic data, an association partnership, and switching costs once the books run through it. Durable, but every one of those integrations sits on someone else's platform.

**Likely competitive response.** Practice-management vendors are the most likely to respond: by building deeper accounting features, or by restricting data access to favor their own partners. Ledgerly should secure formal partner agreements with the main practice-management vendors now, while it's a growth driver for them rather than a threat.

## 6. Product and MVP assessment

**Value proposition.** It replaces manual month-end work with automation, specific to veterinary data. Customers' willingness to pay full price at $349 per location suggests the time saved is substantial.

**What was built, and did it test the right things?** The product has passed the MVP's tests: clinics adopt it, pay for it, keep paying, and refer peers. The next product questions are about breadth, which practice-management systems it supports and which accounting tasks it covers, and about accuracy at scale.

**Quality and accuracy.** Bookkeeping errors have consequences (tax filings, lender reporting). Track an accuracy metric, such as the share of transactions corrected by the customer or accountant, and keep professional liability (errors and omissions) insurance in place.

## 7. Traction and validation evidence

**Metrics dashboard**

| Area | Metric | Actual | What good looks like | Read |
|---|---|---|---|---|
| Acquisition | Share of new clinics from referrals and the association | ~65% | A majority from low-cost channels | Excellent |
| Acquisition | Paid CAC (LinkedIn test, 3 months) | $1,900 per clinic | Payback under ~12 months | Good: ~6-month payback |
| Retention | Clinics still paying after 12 months | 87% (Q4 2025 cohort) | Curve flattening | Flat |
| Retention | Monthly logo churn (6-month average) | 1.4% | ~1–2% for small-business software | Good |
| Revenue | MRR | $84k, ~9% monthly growth | Sustained growth | Strong |
| Revenue | Pricing | Full list price; only annual-prepay discount | Little discounting | Strong |
| Product-market fit | "Very disappointed" | 60% of 118 (51–69%) | ≥ 40% on a meaningful sample | Clearly above |

**Cohort retention** (clinics still paying, by signup quarter)

| Cohort | Signed up | After 3 months | 6 months | 9 months | 12 months |
|---|---|---|---|---|---|
| Q4 2025 | 38 | 92% | 89% | 87% | 87% |
| Q1 2026 | 46 | 93% | 91% | 91% | |
| Q2 2026 | 55 | 95% | 93% | | |
| Q3 2026 | 62 | 97% | | | |
| **Weighted average** | 201 | 95% | 91% | 89% | 87% |

Clinics that churn mostly leave in the first quarter; after that the curve is flat, with no more than about 2% of remaining clinics leaving in any month-equivalent period. The latest cohort data implies ongoing churn under 1% a month, better than the 1.4% six-month average. The 12-month column comes from a single cohort of 38, so treat it as directional.

**Product-market-fit survey.** 71 of 118 managers (60%) said they'd be "very disappointed". With this sample the 95% range is about 51% to 69%, entirely above the 40% benchmark.

**Data-quality caveats.** All figures are self-reported. Blended CAC (including the association partnership) wasn't provided. The paid-channel test ran for only three months.

## 8. Business model and unit economics

**Pricing.** $349 per location is modest against what clinics spend on bookkeeping help. Per-location pricing scales naturally with multi-location practices. There's room to test price increases for new customers, or a higher tier that includes payroll reconciliation or financial reporting.

**Unit economics** (`bizcalc.py unit`; observed price, margin, churn, and paid CAC)

| | Base case | Downside case* |
|---|---|---|
| Revenue per clinic per month | $382 | $344 |
| Contribution per clinic per month (85% margin) | $325 | $281 |
| Monthly churn | 1.4% | 2.1% |
| Clinics still paying after 12 months | 84% | 78% |
| Lifetime value (5-year cap) | $13,240 | $9,628 |
| CAC (paid channel) | $1,900 | $2,850 |
| LTV : CAC | 7.0× | 3.4× |
| CAC payback | 5.9 months | 10.2 months |

*Downside: price −10%, costs +10%, CAC +50%, churn +50%.

Even the downside clears the ~3× rule of thumb. The economics hold up because margins are high and customers stay: an acquired clinic is a durable asset. At the cohort-implied churn (~0.9% a month), lifetime value would be higher still.

## 9. Go-to-market assessment

- **Referrals and the association partnership (~65% of new clinics):** the most efficient channels, and a sign of genuine customer enthusiasm. Replicate the association model with other state and regional veterinary associations, and with veterinary purchasing groups.
- **Paid acquisition:** proven viable at ~6-month payback; run it longer and across more targeting to confirm CAC holds at higher spend.
- **Practice-management partnerships:** listing in vendors' integration marketplaces and co-marketing could become the largest channel and protects the integrations at the same time.
- **Sales motion fit:** at ~$4,600 a year per clinic, inside sales and self-serve fit; field sales would only make sense for multi-location groups.
- **Next 1,000 clinics:** reachable through associations plus partner marketplaces. The constraint is coverage of the major practice-management systems.

## 10. Operations, team, and execution

- **Operations:** integration maintenance, data accuracy, customer support, and security. Bookkeeping data is sensitive financial data, so security controls and a SOC 2 report (an independent security audit) will be expected by larger customers and partners.
- **Team:** strong founder-market fit (clinic operations plus payroll software engineering) and evident execution. Gaps for the next stage: a sales and partnerships leader, an accounting or controller-level expert for accuracy and product depth, and, if expanding, someone with dental or PT operations experience.
- **Timeline:** scaling vet is execution of a proven model. A new vertical realistically needs 6–12 months to build integrations and sign design partners before it shows comparable metrics.

## 11. Financial analysis

**Current position.** MRR is $84k at an 85% gross margin, about $71k of gross profit a month. Operating costs are about $111k a month, giving a net burn of $40k. With $1.1M in the bank, that's ~27 months of runway at today's burn.

**Path to break-even on today's costs** (`bizcalc.py ramp`, costs held flat at ~$111k a month)

| Scenario | MRR growth | Operating break-even | Additional cash used | Cash left from $1.1M |
|---|---|---|---|---|
| Downside (growth halved, costs +10%) | 4.5% a month | ~Month 14 | ~$368k | ~$730k |
| Base | 9% a month | ~Month 7 (~$131k MRR) | ~$131k | ~$970k |

**What this means.** Ledgerly is close to "default alive": it can reach profitability on its current cash even if growth halves. That puts the founders in a strong negotiating position. A Series A is a choice to accelerate, not a necessity, and it should be priced and sized accordingly.

**Use of a Series A.** Most of the money should fund what is already working:
1. More practice-management integrations (to cover most independent clinics).
2. A partnerships and sales team to replicate the association channel nationally.
3. Product breadth: payroll reconciliation, payables, reporting.
4. A bounded allocation for one new-vertical pilot (section 14).

Raising on vet momentum alone is credible. Pitching dental and PT as the plan before any evidence weakens the story, because those segments have different software ecosystems and buyers.

**Funding fit.** Venture capital fits if the founders want a venture-scale outcome, which needs expansion. Otherwise a capital-efficient path (growing from revenue into profitability) is available, a strong option many companies never have.

## 12. Risk assessment

| Risk | Likelihood | Impact | Fatal or fixable | Mitigation |
|---|---|---|---|---|
| Practice-management vendors restrict data access or build their own accounting automation | Medium | High | Fixable if addressed early | Formal partner agreements; multiple integrations; become their preferred accounting partner |
| Intuit changes QuickBooks APIs or terms | Low–medium | High | Manageable | Support a second accounting platform; monitor terms |
| Consolidation: acquired clinics move to corporate systems and churn | Medium | Medium | Manageable | Track churn caused by acquisitions; build a multi-location offering for smaller groups |
| Vet market too small for venture expectations | High | Medium (strategic) | Fixable through expansion or product breadth | Prove the second vertical before betting the company on it |
| Expansion splits focus and slows vet growth | Medium | Medium | Fixable | Separate pod, capped budget, clear gates |
| Bookkeeping errors at scale | Medium | Medium | Manageable | Accuracy metrics, human review on exceptions, errors-and-omissions insurance |
| Data security incident | Low | High | Manageable | SOC 2, encryption, access controls |

**Pre-mortem: the three most likely ways this disappoints within 18 months**
1. The Series A funds three verticals at once, and dental and PT integrations consume engineering while vet growth stalls.
2. A major practice-management vendor launches its own bookkeeping automation and limits access for others.
3. Paid acquisition at higher spend costs far more than the three-month test suggested, so growth slows once referrals plateau.

**Regulatory and legal checklist:** data-processing agreements and security commitments for financial data; clear terms on responsibility for bookkeeping accuracy (Ledgerly is not the clinic's accountant); privacy obligations for any client data that passes through; if expanding into healthcare-adjacent dental or PT data, check whether patient information touches the product (US health-privacy rules could apply) and design to avoid it.

## 13. SWOT and scorecard

| | Helpful | Harmful |
|---|---|---|
| **Internal** | **Strengths:** clean product-market-fit evidence; referral-led growth; high margin; deep vet-operations expertise; near break-even | **Weaknesses:** narrow vertical; dependence on integrations; small team for the next stage |
| **External** | **Opportunities:** national association partnerships; practice-management marketplaces; product breadth; dental and PT | **Threats:** practice-management vendors building or restricting; consolidation; generic bookkeeping software improving |

**Scorecard** (MVP-stage scoring: observed data)

| Dimension | Score (1–5) | Why |
|---|---|---|
| Problem & demand | 5 | Full-price customers, flat retention, referrals, 60% survey result on 118 responses |
| Solution & value proposition | 4 | Vertical automation that finishes the job; depth versus connectors and bookkeepers not independently verified |
| Market size & timing | 3 | ~$106M a year serviceable in vet; strong for a company, small for venture without expansion |
| Competition & defensibility | 4 | Integrations, vertical data, partnerships; exposed to practice-management vendors |
| Business model & unit economics | 5 | 85% margin, LTV:CAC 7.0× on paid CAC, ~6-month payback |
| Go-to-market & distribution | 4 | Two efficient channels proven; paid channel tested only briefly |
| Founder fit & execution | 5 | Nine years in clinic operations plus payroll software engineering; strong execution |
| Financial viability | 5 | ~27 months of runway; break-even reachable on current cash |
| Risk & regulation | 3 | Platform dependency and consolidation are real but manageable |
| **Traction & product-market fit** (stage) | 5 | Flat cohorts, survey above 40% on an adequate sample, full price, repeatable channel |

No dimension is weak enough to block the verdict. The 3s, market size and risk, shape *how* to scale (expansion strategy, platform agreements) rather than *whether* to.

## 14. Recommendations and stage-gate decision

**The decision: scale.** Raise a Series A sized to dominate independent veterinary practices, with a bounded, gated experiment in one new vertical. If the founders prefer not to raise, the business can reach profitability on its own; that path is viable too.

**Prioritized recommendations**
1. **Lock in the platforms.** Sign partner agreements with the leading practice-management vendors, and list in their marketplaces.
2. **Replicate the association channel.** Target five more state or regional veterinary associations in the next two quarters.
3. **Extend the paid test** to six months at higher spend, with a CAC ceiling of ~$2,500 (payback under ~8 months).
4. **Broaden the product for existing clinics:** payroll reconciliation and reporting raise revenue per clinic, which also helps the venture-scale math.
5. **Run one expansion pilot, dental or physical therapy, not both.** Pick the vertical whose practice-management systems are easiest to integrate. Sign 10 design partners at full price before building beyond them.
6. **Measure accuracy and consolidation churn** as board-level metrics.

**What would change the verdict.** Downward: paid CAC rising above ~$3,000 at scale, a major practice-management vendor closing its API, or churn rising as clinics get acquired. Upward confidence on expansion: a pilot vertical showing retention and survey results similar to vet within ~9 months.

## 15. Validation plan and milestones

| # | Assumption tested | Test | Success threshold (set in advance) | Cost | Time |
|---|---|---|---|---|---|
| 1 | Paid acquisition scales | Run paid channels for 6 months at 3× the test budget | CAC ≤ $2,500 and payback ≤ 8 months | ~$60–90k | 6 months |
| 2 | Association model replicates | Partner with 5 more veterinary associations | ≥ 3 sign on; each drives ≥ 10 clinics in 6 months | Team time | 6 months |
| 3 | Practice-management partnerships hold | Formal agreements with the top vendors used by customers | Signed agreements covering ≥ 80% of customers' systems | Team time | 3–6 months |
| 4 | The model transfers to a second vertical | 10 paying design partners in dental or PT | 10 at full price; ≥ 90% still paying after 6 months; survey ≥ 40% | ~$150–250k (integrations) | 9 months |
| 5 | Revenue per clinic can grow | Launch a second module to existing clinics | ≥ 20% adoption within 6 months | Product time | 6 months |

**30 / 60 / 90 days**
- **Days 1–30:** begin partner talks with practice-management vendors; prepare the Series A narrative around vet traction; choose the pilot vertical.
- **Days 31–60:** expand the paid test; approach two more associations; recruit pilot design partners.
- **Days 61–90:** close the round (if raising); hire a partnerships lead; start the pilot integration.

**Milestones for the next stage (growth):** $150k+ MRR, net revenue retention above 100%, a paid CAC proven at scale, and a second vertical's design partners retaining like vet.

**Kill criteria for the expansion pilot:** if, after nine months, the pilot vertical can't sign 10 full-price design partners, or retention is clearly below vet's, stop and reinvest in veterinary and product breadth.

## 16. Open questions and data requests

1. **What is blended CAC, including the association partnership?** It may be far below $1,900.
2. **How much of churn comes from clinics being acquired?** That shows how consolidation affects the market.
3. **Which practice-management systems do customers use, and what are the integration terms?** It sets the platform risk.
4. **What do customers spend on bookkeeping today?** It supports pricing and a higher tier.
5. **What outcome do the founders want?** A venture-scale company or a profitable independent one; both are open.

**Data requested:** monthly cohort data by practice-management system; churn reasons; net revenue retention by cohort; CAC by channel including partnership costs; accuracy metrics.

---

## Appendix

### A. Assumptions register

| Input | Value | Source | Confidence |
|---|---|---|---|
| Paying clinics / locations | 220 / 241 | Provided | High |
| Price | $349 per location per month (~$382 per clinic) | Provided / calculated | High |
| Gross margin | 85% | Provided | Medium |
| Monthly churn | 1.4% (cohort-implied ~0.9%) | Provided / calculated | Medium |
| Paid CAC | $1,900 | Provided (3-month test) | Medium |
| MRR growth | ~9% a month (from $50k to $84k in 6 months) | Calculated | Medium |
| Operating costs | ~$111k a month | Calculated (85% × $84k + $40k) | Medium |
| US veterinary practices | ~32,000 | Estimated | Low |
| Corporate-owned share | ~25–30% of general practices | Researched | Medium |

### B. Calculations

All from `bizcalc.py`: `rate --successes 71 --trials 118 --target 40` (60.2%, 95% range 51.2–68.5%); `cohort --period quarter` on the four cohorts with at least one quarter of history (weighted 95% / 91% / 89% / 87%; already flat); `unit --price 382 --unit-cost 57.3 --cac 1900 --monthly-churn 1.4 --fixed-costs 111.4k --stress`; `ramp --fixed-costs 111.4k --start-revenue 84k --growth 9 --margin 85 --cash 1.1m --stress`; `funnel --start 32k --step "Independent, not corporate-owned=72%" --step "Locations per practice=1.1" --value-per 4188`. Growth: ($84k ÷ $50k)^(1/6) − 1 ≈ 9.0% a month. Venture check: $100M ÷ ($382 × 12) ≈ 21,800 clinics.

### C. Sources

- [Frontiers in Veterinary Science (2025): corporate ownership of veterinary practices](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2025.1558745/full)
- [CBS News: corporate ownership of vet clinics](https://www.cbsnews.com/news/vet-care-services-pet-parents-vetique-veg-bond-vet)
- [QBIS Sync: ezyVet QuickBooks integration](https://quickbookintegration.com/ezyvet-quickbooks-integration); [Digitail](https://digitail.com/?p=1417)
- [Remote Books Online: accounting software for veterinary clinics](https://www.remotebooksonline.com/blog/what-is-the-best-accounting-software-for-a-veterinary-clinic-business); [B. Terrell Group: veterinary practices](https://www.bterrell.com/industry/healthcare/veterinary-practices)
- [IBISWorld: dentists in the US](https://www.ibisworld.com/industry-statistics/number-of-businesses/dentists-united-states/); [IBISWorld: physical therapists in the US](https://www.ibisworld.com/industry-statistics/number-of-businesses/physical-therapists-united-states); [ADA Health Policy Institute](https://www.ada.org/resources/research/health-policy-institute/dental-practice-research)

### D. Methodology

This is an MVP-stage evaluation of a company approaching the growth stage, so observed data was weighted above narrative. Small-sample rates are shown with 95% Wilson ranges, and retention is read from size-weighted cohorts. Ten dimensions were scored from 1 to 5 against MVP-stage anchors. The verdict follows the decision rules: no deal-breakers, strong evidence at the top of the evidence ladder, and the weakest links shaping how to scale rather than whether to. Confidence is High for the veterinary business because the samples are adequate and consistent, and Medium for the expansion, which is untested.
