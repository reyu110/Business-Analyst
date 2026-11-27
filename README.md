# Business Analyst: a Claude skill for evaluating business ideas, plans, and MVPs

This skill makes Claude write the report an experienced, independent business analyst would. Give it a business idea, a business plan, a pitch deck, a financial model, your MVP's early numbers, or a business you're thinking of buying. You get back a complete, detailed analysis: whether the business is good, the numbers behind that verdict, and exactly what to do next.

## It evaluates each stage on the right evidence

A pre-launch idea and a live MVP can't be judged the same way, so the skill first identifies the stage:

| Stage | What it evaluates | The decision it answers |
|---|---|---|
| **Planning** (idea, business plan, pre-launch) | How attractive the opportunity is *if* its assumptions hold, how plausible each assumption is against benchmarks (in an assumption register), the quality of the plan, and whether the planned MVP is the cheapest test of the riskiest assumption | Build the MVP: yes, not yet, or no? What has to be proven first? |
| **MVP** (live product, early users or customers) | The real data: cohort retention and whether it's flattening, the conversion funnel, product-market-fit evidence with honest ranges for small samples, metrics with friends, discounts, and vanity numbers stripped out, and actual vs. planned unit economics | Scale, iterate, pivot, or stop? Ready to raise? |
| **Established / acquisition** | Track record, verified earnings, price vs. cash flow, debt coverage | Invest more? Buy, renegotiate, or walk away? |

## The report

Every evaluation produces a full analyst report:

1. **Executive summary:** verdict (🟢 Pursue · 🟡 Pursue with changes · 🟠 Validate before investing · 🔴 Rethink / pivot · ⛔ Don't pursue), confidence, the stage-gate decision, key numbers, and the assumptions that have to be true
2. Business overview and stage
3. Problem and customer analysis
4. Market analysis (bottom-up market size with a top-down cross-check)
5. Competitive analysis (researched live when web search is available)
6. Product and MVP assessment
7. Traction and validation evidence
8. Business model and unit economics
9. Go-to-market assessment
10. Operations, team, and execution
11. Financial analysis (projections review, break-even, capital and runway, downside/base/upside scenarios, funding fit)
12. Risk assessment (risk matrix, pre-mortem, regulatory checklist)
13. SWOT and a ten-dimension scorecard
14. Recommendations and the stage-gate decision
15. Validation plan, 30/60/90-day plan, milestones, and kill criteria
16. Open questions and data requests

It closes with an appendix of assumptions, calculations, sources, and methodology.

Reports typically run 3,000–6,000 words. The executive summary stands on its own for readers who only need the bottom line. If you explicitly ask for a quick take, you get the executive summary, with the full report offered.

## Install

**Claude apps (web, desktop, mobile):** download [`dist/business-analyst.skill`](dist/business-analyst.skill) and upload it in the Skills section of Claude's settings. Skills must be enabled for your account or organization. The file is a standard zip; rename it to `.zip` if the uploader asks for one.

**Claude Code:** copy the skill folder into your personal skills directory:

```bash
git clone https://github.com/reyu110/Business-Analyst.git
```

```bash
cp -r Business-Analyst/business-analyst ~/.claude/skills/
```

**Anywhere else that supports Agent Skills:** the `business-analyst/` folder follows the standard layout (a `SKILL.md` plus `references/` and `scripts/`).

## Use it

You don't need special wording. Claude should reach for the skill when you ask things like:

- "Is a meal-prep subscription for gym-goers in Austin a good business idea?"
- "Here's our business plan. Review it like an investor would." *(attach the PDF, Word doc, or deck)*
- "We launched our MVP three months ago. Here are our numbers. Should we raise a seed round?"
- "Our beta has 400 users and 30 paying. Is this product-market fit?"
- "I'm thinking of buying a car wash for $1.2M that makes $380k a year. Good deal?"
- "Which of these three side hustles should I start?"

For MVP evaluations, share what you have: users or customers by month, retention by signup cohort, conversion to paid (and any discounts), revenue, acquisition costs, survey results with sample sizes, burn, and cash. The report lists anything else it needs.

## Examples

Full reports from testing the skill:

1. [Planning stage: an AI meal-planning app idea, with $35k of savings at stake](examples/01-planning-stage-idea-fridgechef.md)
2. [Planning stage: investor-style review of a SaaS business plan](examples/02-planning-stage-business-plan-crewdesk.md). It catches competitors the plan missed, run rate booked as revenue, implausible churn and acquisition costs, and an MVP budgeted as a full product.
3. [MVP stage: four months of traction data and a seed-round decision](examples/03-mvp-stage-traction-review-shiftswap.md). It separates vanity metrics, reads cohort retention, puts a range on a 24-person product-market-fit survey, and catches a segment signal inflated by friends' discounted accounts.

## What's inside

```
business-analyst/
├── SKILL.md                         # Workflow, analyst principles, stages, verdicts, report outline
├── references/
│   ├── stage-evaluation.md          # Planning vs MVP vs established: evidence, scoring, stage gates
│   ├── report-template.md           # Full report structure with per-section guidance
│   ├── evaluation-framework.md      # Scoring anchors, evidence ladder, verdict rules
│   ├── business-models.md           # 17 business-type playbooks + a venture-scale check
│   ├── financial-analysis.md        # Market sizing, unit economics, projections, early-data analysis
│   ├── red-flags.md                 # Red and green flags, including MVP-stage warning signs
│   └── validation-playbook.md       # Cheap experiments before and after launch
├── scripts/
│   └── bizcalc.py                   # Business math calculator (Python standard library only)
└── evals/                           # Test cases (not included in the packaged skill)
```

## The calculator

`bizcalc.py` handles the arithmetic so reports don't contain math slips. It runs on its own too:

```bash
python3 business-analyst/scripts/bizcalc.py cohort --cohort "Mar=900,410,260,190" --cohort "Apr=600,250,150"
```

Commands:

- **Planning:** `unit` (unit economics, LTV:CAC, customers needed including churn replacement), `breakeven` (with a capacity check), `funnel` (bottom-up market sizing), `growth` (plausibility of projections), `ramp` (cash needed to reach break-even, and runway), `loan` (payments, DSCR, largest supportable loan), `invest` (payback, NPV, IRR)
- **MVP data:** `rate` (a small-sample rate such as a product-market-fit survey, with its likely range against a target), `conversion` (funnel steps with ranges and the biggest drop-off), `cohort` (retention table, flattening check, implied ongoing churn)

Run any command with `--help` to see its options.

## Tests

Calculator unit tests (34):

```bash
python3 -m unittest discover tests
```

The skill's five test cases (planning idea, planning business plan, MVP traction review, acquisition, quick take) live in `business-analyst/evals/` in the format that `claude plugin eval` reads (Claude Code v2.1.269 or later). Running them makes real, billed model calls with and without the skill:

```bash
cd business-analyst && claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

## Limits

- It is decision support, not professional advice. For legal, tax, lending, and licensing specifics, it tells you which professional to ask.
- Benchmarks in the references are rules of thumb. They vary by industry, location, and year, so the skill labels them as such and prefers current data it can look up.
- Without web search, competitor and pricing information comes from Claude's training data and may be out of date. The skill says when this is the case.
- Early data is noisy. The skill shows ranges and data-quality caveats rather than false precision, and its confidence rating reflects how thin the evidence is.
- Its verdicts are only as good as the inputs. Every assumption is listed so you can correct it and rerun the numbers.
