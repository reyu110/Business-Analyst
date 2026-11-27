# Financial Analysis Guide

The numbers a real analyst runs on any business idea or plan, how to run them, and how to catch the errors that hide in founders' projections.

## Contents
1. Principles for back-of-envelope math
2. Market sizing (bottom-up)
3. Unit economics
4. Break-even and capacity
5. Capital required and runway
6. Owner economics
7. Sanity-checking projections
8. Downside and sensitivity analysis
9. Borrowing and debt coverage
10. Reading early (MVP) data
11. bizcalc.py command reference

---

## 1. Principles for back-of-envelope math

- **Round numbers, stated assumptions.** The goal is a decision, not precision. "~700 customers × $1,500/yr ≈ $1M" beats a spreadsheet with false precision.
- **Show the formula.** The person should be able to change one assumption and see the result move.
- **Label sources.** For every input, say whether it came from the person, from research (cite it), or is your estimate.
- **Triangulate.** Estimate important numbers two ways (bottom-up and top-down; capacity and demand). If they disagree wildly, find out why.
- **Use the person's numbers first, then stress them.** Evaluate their plan on its own terms, then show what happens under more conservative assumptions.

## 2. Market sizing (bottom-up)

**Bottom-up:** count the reachable target customers, then multiply by what each would spend per year.

> Market = number of target customers × annual revenue per customer

Build from countable things: businesses in a category and region (census or business-registry data, industry associations, licensing registries), households, people in a profession, students, registered vehicles, existing customers of a complementary product.

- **TAM** (total addressable market): everyone who could conceivably buy.
- **SAM** (serviceable): the segment this offer and its channels can actually serve — geography, segment, price point, language.
- **SOM** (obtainable): the share realistically won in 3–5 years given competitors and the founder's capacity to acquire customers.

**Reality check on SOM:** early on, share is limited by acquisition capacity, not by market size. Annual new customers ≈ marketing budget ÷ CAC, or salespeople × deals each can close, or seats × turns. If the plan's SOM implies acquiring 5,000 customers a year on a $20k marketing budget, that's the finding.

**Local businesses — trade-area method:** people or households within the realistic catchment × share who buy this category × purchase frequency × average ticket × realistic share against nearby competitors. Then check against physical capacity: the smaller of demand and capacity is the ceiling.

**Top-down (cross-check only):** start from an industry figure and narrow it down. Never use "if we get just 1% of a $50B market" as the case — it says nothing about whether anyone will buy, and it's usually the wrong market (the customers' total revenue, not their spend on this kind of product).

Use `bizcalc.py funnel` to lay out the chain of factors as a table.

## 3. Unit economics

**Contribution margin per unit** = price − all variable costs per unit.
Variable costs include: product or COGS, packaging, shipping and fulfillment, payment processing (roughly 3% of card revenue is a reasonable planning figure in the US), platform or marketplace fees, sales commissions, royalties, a returns and refunds allowance, and per-unit support costs. *Contribution margin % = contribution ÷ price.*

**Customer acquisition cost (CAC)** = all sales and marketing spend in a period ÷ new customers in that period. Include ad spend, sales salaries and commissions, agency fees, tools, free trials, discounts, and referral bonuses.
- *Blended* CAC (including free/organic customers) looks better than *paid* CAC. Paid CAC is the one that scales.
- Early customers (friends, warm network, early adopters) are cheaper than later ones. Expect CAC to rise as the business moves beyond them.

**Customer lifetime value (LTV)** — always on margin, not revenue:
- Subscription: LTV = monthly contribution × expected paying months. Expected months ≈ 1 ÷ monthly churn; cap the horizon (3–5 years) to stay conservative, especially with no retention data.
- Repeat purchase: LTV = contribution per order × expected orders per customer. If each purchase has the same chance r of being followed by another, expected orders = 1 ÷ (1 − r).

**LTV:CAC:** below 1 destroys value; 1–3 is thin; 3+ is the common rule of thumb for healthy. (Well above 5 in a funded startup can mean it's under-investing in growth.)

**CAC payback** = CAC ÷ monthly contribution per customer. The longer the payback, the more cash growth consumes.

**Holding a subscriber base steady costs money too.** With churn, a business must keep buying customers just to stand still. The customer base needed to cover fixed costs *and* replace churned customers is:

> Customers needed = fixed costs ÷ (monthly contribution − monthly churn × CAC), and new customers needed each month = that number × churn

If churn × CAC is greater than or equal to the monthly contribution, no customer base size ever covers the fixed costs. `bizcalc.py unit` reports both numbers when given `--monthly-churn`, `--cac`, and `--fixed-costs`.

**First-order profit** (e-commerce, one-off services) = contribution on the first sale − CAC. If negative, the business depends on repeat purchases — which need evidence, not hope.

**Cohorts:** with real data, look at retention and revenue by the month customers joined, not overall averages, which hide decay.

Use `bizcalc.py unit` (with `--stress` for a downside case).

## 4. Break-even and capacity

**Fixed costs:** rent, salaries (including a salary for the owner), insurance, software, utilities, loan payments, accounting and legal, baseline marketing.

> Break-even units = fixed costs ÷ contribution per unit
> Break-even revenue = fixed costs ÷ contribution margin %

- **Capacity check:** express break-even as a share of realistic capacity (seats × turns, billable hours, production hours). Above roughly 70–80% leaves very little room for slow days, seasonality, or a slow ramp.
- **Margin of safety** = (expected sales − break-even sales) ÷ expected sales.
- **Stepped costs:** the next hire, a second location, or a bigger space steps fixed costs up — break-even moves.

Use `bizcalc.py breakeven --capacity ... --expected ...`.

## 5. Capital required and runway

**Startup costs checklist:** equipment; build-out or leasehold improvements; rent and utility deposits; initial inventory; licenses, permits, and inspections; legal and accounting setup; insurance; website, software, and technology; branding and signage; pre-launch marketing; pre-opening wages and training; working capital.

**The valley:** most businesses lose money for months while revenue ramps. Capital required is:

> Capital required = startup costs + cumulative losses until monthly cash flow turns positive + a contingency buffer

A 20–30% buffer is a common prudent margin, more for first-time founders, construction, or hardware. Ramps are usually slower than planned.

**Working capital:** inventory bought before it's sold, customers paying in 30–60 days while suppliers want cash upfront, and seasonal swings can drain a profitable business of cash.

**Runway** = cash available ÷ monthly net burn. Startups raising venture money commonly aim for 18–24 months of runway per round, because raising takes longer than expected.

Use `bizcalc.py ramp` (with `--cash` for runway and `--stress` for a downside case).

## 6. Owner economics

Essential for small businesses, side hustles, and acquisitions — and often the deciding factor.

- **What will the owner actually earn?** Owner's salary plus profit, after taxes.
- **Opportunity cost:** compare with their current salary and benefits (health insurance, retirement match, paid leave), plus the return their savings could earn elsewhere.
- **Effective hourly rate** = owner's total take ÷ hours actually worked. Many new businesses pay the owner less per hour than their old job for the first few years. That can be a good, conscious trade — or a trap nobody noticed.
- **Payback on their investment:** how long until they recover the money they put in?
- **Personal exposure:** personal guarantees on leases and loans, home equity, retirement funds, family savings.

## 7. Sanity-checking projections

When the person supplies a forecast or financial model, check:

1. **Driven, not typed.** Revenue should equal customers × price × frequency, with new customers coming from channels that have stated costs. Numbers typed into the revenue line are a red flag.
   - **Run rate is not revenue.** End-of-year ARR (or December revenue × 12) is not what the business earned that year. When customers ramp up during the year, revenue earned ≈ the *average* number of paying customers × price × 12 — often half the year-end run rate or less. Plans that book run rate as revenue overstate profit, sometimes turning a loss into a "profit".
2. **Growth realism.** Compare with benchmarks:
   - For very early startups, Paul Graham described 5–7% *a week* as a good growth rate during Y Combinator — an elite benchmark for brief, early periods.
   - "T2D3" (3×, 3×, 2×, 2×, 2× annual growth) is an often-cited path for exceptional venture-backed SaaS.
   - Established small businesses generally grow at single- or low-double-digit rates a year unless they add capacity (locations, staff, equipment).
   - `bizcalc.py growth` computes the implied rates and flags extreme ones.
3. **Costs scale with revenue.** More customers mean more support, fulfillment, staff, and software. A model whose costs stay flat while revenue grows 10× is wrong.
4. **Marketing ties to customers.** New customers × CAC should roughly equal the marketing budget. A $2,000/month budget doesn't acquire 400 customers a month at a $50 CAC.
5. **Margins match the industry** (see `business-models.md`). A restaurant at 25% net margin or a reseller at 80% gross margin needs an explanation.
6. **Headcount matches workload.** Who answers the support tickets for 10,000 customers?
7. **Cash vs. profit timing.** Inventory, receivables, and annual prepayments shift cash away from when profit is booked.
8. **Commonly missing items:** founder salaries, payroll taxes and benefits, income taxes, payment fees, refunds, returns and chargebacks, insurance, accounting and legal, software subscriptions, equipment replacement, debt payments, contingency.
9. **Conversion assumptions.** Online stores commonly convert ~1–3% of visitors; cold email reply rates are commonly in the low single digits. A plan assuming far better needs evidence.
10. **Internal consistency.** Do the deck, the model, and the narrative tell the same story?

## 8. Downside and sensitivity analysis

- **Base case:** the person's numbers (or your best estimates).
- **Downside case:** apply a standard haircut to the riskiest assumptions — for example CAC +50%, conversion or sales ramp at half speed, price −10%, costs +10–20%, timeline 1.5–2× longer. These are analyst conventions for stress-testing untested assumptions, not predictions.
- **Sensitivity:** find the one or two variables that move the outcome most. That's where validation should focus. Say it concretely: "If churn is 8% instead of 4%, LTV halves and LTV:CAC falls from 3.2 to 1.6 — so retention is the assumption to test first."
- A plan that only works in the base case is fragile; a plan that survives the downside case is robust. Either is a key finding.

## 9. Borrowing and debt coverage

> Annual debt service = all loan payments (principal + interest) in a year
> DSCR = cash flow available for debt service ÷ annual debt service

- Use cash flow *after* a market-rate salary for any work the owner does and after a reserve for replacing equipment.
- Lenders commonly look for ~1.25× or better (some accept ~1.15×). Below 1.0× the business can't cover its payments.
- Most small-business loans require personal guarantees, so the owner's personal assets are at risk.

Use `bizcalc.py loan` — it also reports the largest loan the cash flow supports at 1.25× and 1.5× coverage. Use `bizcalc.py invest` for payback, NPV, and IRR on a purchase price or large upfront investment.

---

## 10. Reading early (MVP) data

At the MVP stage, observed numbers replace assumptions — but early data is small and noisy, so read it with care (the full approach is in `stage-evaluation.md` section 3).

- **Ranges, not point estimates.** A rate from a small sample (a product-market-fit survey, pilot-to-paid conversion, trial conversion) has a wide plausible range. 11 "very disappointed" out of 24 is 46%, but the 95% range runs from about 28% to 65%, so it neither confirms nor rules out the 40% benchmark. `bizcalc.py rate` gives the range and compares it with a target.
- **Funnels with real counts.** Lay out each step (visitors → sign-ups → activated → paying) with actual counts and step-by-step conversion; the biggest drop-off is usually where effort should go first. `bizcalc.py conversion`.
- **Cohort retention.** Group users by the period they started and track the share still active in each later period. Average the cohorts weighted by size, look at the share of remaining users lost each period, and check whether that loss is shrinking toward a stable core (flattening) or still sliding. The latest loss rate is a better churn input for unit economics than any assumption. `bizcalc.py cohort`.
- **Arm's-length, full-price numbers.** Recompute conversion, retention, and revenue excluding friends, family, beta testers, and discounted or free pilots. If those customers are most of the base, say the evidence is mostly untested.
- **Observed vs. planned.** Put the plan's assumptions next to the actuals and rerun `unit` and `ramp` on the actuals. The gap between plan and reality is itself a key finding.
- **Runway to the next proof point.** Months of runway = cash ÷ monthly burn. Compare it with the time needed to reach the next milestone that would justify more investment (for example two or three more mature cohorts, or a repeatable paid channel).

## 11. bizcalc.py command reference

Run from the skill's `scripts/` directory (or give the full path). Percentages are written as percents (`3` = 3%), amounts accept `k`/`m`/`b` suffixes, and every command echoes its inputs, so check the table for a misread value. Add `--currency £` (or any symbol) to change the currency shown.

```bash
# Subscription unit economics with a downside case
python bizcalc.py unit --price 49 --unit-cost 6 --variable-pct 3 --cac 400 \
  --monthly-churn 3 --fixed-costs 15k --stress

# Repeat-purchase unit economics (35% chance of buying again after each order)
python bizcalc.py unit --price 65 --unit-cost 22 --variable-pct 3 --cac 45 --repeat-rate 35 --stress

# Break-even with a capacity check (e.g. a café: units = transactions per month)
python bizcalc.py breakeven --fixed-costs 28k --price 14 --unit-cost 4.5 --variable-pct 3 \
  --capacity 4500 --expected 3000

# Bottom-up market sizing
python bizcalc.py funnel --start 120k --start-label "Households within 5 miles" \
  --step "Own a dog=38%" --step "Pay for walking=15%" --step "Choose us=10%" \
  --value-per 1500 --value-label "Annual spend per customer" --result-label customers

# Growth implied by a projection
python bizcalc.py growth --values 120k,480k,1.9m,6m --period year

# Cash ramp: break-even month, capital needed, runway
python bizcalc.py ramp --fixed-costs 20k --start-revenue 5k --growth 12 --margin 65 \
  --upfront 80k --cash 150k --stress

# Loan payment and debt service coverage
python bizcalc.py loan --principal 365k --rate 11 --years 10 --cash-flow 118k

# Payback, NPV and IRR of an investment or acquisition
python bizcalc.py invest --investment 425k --cash-flows 60k,60k,60k,60k,60k \
  --discount-rate 12 --exit-value 300k

# A small-sample rate with its likely range, against a target (e.g. the 40% PMF benchmark)
python bizcalc.py rate --successes 11 --trials 24 --target 40 --label "Very disappointed (Sean Ellis survey)"

# Funnel conversion with real counts
python bizcalc.py conversion --step "Visitors=4000" --step "Sign-ups=320" --step "Activated=140" --step "Paying=18"

# Cohort retention: start size, then active users in each later period
python bizcalc.py cohort --cohort "Mar=900,410,260,190" --cohort "Apr=600,250,150" --cohort "May=500,210" --period month
```

Key options:
- `unit`: `--price` (per sale, or per customer per month), `--unit-cost`, `--variable-pct` (fees as % of price), `--cac`, then one of `--monthly-churn` (subscription), `--orders` (expected sales per customer, including the first) or `--repeat-rate`; optional `--fixed-costs` (monthly), `--horizon-months` (LTV cap, default 60), `--stress`.
- `breakeven`: `--fixed-costs`, `--price`, `--unit-cost`, `--variable-pct`, optional `--capacity`, `--expected`, `--period`.
- `funnel`: `--start`, `--start-label`, repeated `--step "label=38%"` (a share) or `--step "label=12"` (a multiplier), optional `--value-per`, `--value-label`, `--result-label`.
- `growth`: `--values` (oldest first), `--period week|month|quarter|year`, optional `--labels`, `--count` (values are counts, not money).
- `ramp`: `--fixed-costs` (monthly), `--start-revenue` (month 1), `--growth` (monthly %), `--margin` (contribution %), optional `--max-revenue`, `--upfront`, `--cash`, `--months`, `--stress`.
- `loan`: `--principal`, `--rate` (annual %), `--years`, optional `--cash-flow` (annual).
- `invest`: `--investment`, `--cash-flows` (years 1..N), optional `--discount-rate`, `--exit-value`.
- `rate`: `--successes`, `--trials`, optional `--target` (%), `--label`.
- `conversion`: repeated `--step "label=count"` in funnel order.
- `cohort`: repeated `--cohort "label=start,later1,later2,..."`, `--period day|week|month`, optional `--percent` (values are retention percentages starting at 100).
