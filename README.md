# Business Analyst: a Claude skill for evaluating business ideas and plans

This skill makes Claude act like an experienced, independent business analyst. Describe an idea, attach a business plan, pitch deck, or financial model, or name a business you're thinking of buying, and it tells you honestly whether the idea is good, backs that up with numbers, and gives you a cheap way to find out for sure.

## What you get

- **A clear verdict** with a confidence level: 🟢 Pursue · 🟡 Pursue with changes · 🟠 Validate before investing · 🔴 Rethink / pivot · ⛔ Don't pursue
- **A scorecard** across nine dimensions: problem and demand, solution, market, competition, unit economics, go-to-market, founder fit, financial viability, and risk
- **The numbers:** bottom-up market size, unit economics (customer acquisition cost, lifetime value, payback), break-even, capital needed, and a downside case
- **The competitive landscape**, researched live when web search is available
- **The risks most likely to kill it**, ranked, each marked as fatal or fixable
- **A validation plan:** cheap tests with success thresholds set in advance, so you learn for hundreds of dollars before spending thousands

It adapts to the question: a one-line idea gets a quick assessment of about 500 words; a full plan, a fundraise, or an acquisition gets a full report; several ideas get a side-by-side comparison. It judges each idea against your goal, because a great lifestyle business can still be a poor venture-capital pitch.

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
- "I'm thinking of buying a car wash for $1.2M that makes $380k a year. Good deal?"
- "Which of these three side hustles should I start? I have $5k and weekends free."
- "Does my financial model make sense?" *(attach the spreadsheet)*
- "Poke holes in my startup idea."

## Examples

Real outputs from testing the skill:

1. [Quick gut check: a mobile dog-grooming van as a side business](examples/01-quick-gut-check-mobile-grooming.md)
2. [An AI meal-planning app idea, with $35k of savings at stake](examples/02-ai-app-idea-fridgechef.md)
3. [Investor-style review of a SaaS business plan](examples/03-business-plan-review-crewdesk.md), which catches competitors the plan missed, run-rate booked as revenue, unrealistic churn, and an underfunded budget
4. [Buying a laundromat with an SBA loan](examples/04-buying-a-laundromat.md): debt coverage after paying for management and equipment, lease risk, and due diligence

## What's inside

```
business-analyst/
├── SKILL.md                         # Workflow, analyst principles, verdict scale, output formats
├── references/
│   ├── evaluation-framework.md      # 9 dimensions, 1–5 scoring anchors, evidence ladder, verdict rules
│   ├── business-models.md           # 17 business-type playbooks + a venture-scale check
│   ├── financial-analysis.md        # Market sizing, unit economics, break-even, projection sanity checks
│   ├── red-flags.md                 # Red and green flags investors look for
│   └── validation-playbook.md       # Cheap experiments, customer interviews, due diligence
├── scripts/
│   └── bizcalc.py                   # Business math calculator (Python standard library only)
└── evals/                           # Test cases (not included in the packaged skill)
```

## The calculator

`bizcalc.py` handles the arithmetic so the analysis doesn't make math slips. It runs on its own too:

```bash
python3 business-analyst/scripts/bizcalc.py unit --price 49 --unit-cost 6 --variable-pct 3 --cac 400 --monthly-churn 3 --fixed-costs 15k --stress
```

Commands: `unit` (unit economics, LTV:CAC, and customers needed including churn replacement), `breakeven` (with a capacity check), `funnel` (bottom-up market sizing), `growth` (plausibility of projections), `ramp` (cash needed to reach break-even, and runway), `loan` (payments, DSCR, and the largest supportable loan), and `invest` (payback, NPV, IRR). Run any command with `--help` to see its options.

## Tests

Calculator unit tests:

```bash
python3 -m unittest discover tests
```

The skill's test cases live in `business-analyst/evals/` in the format that `claude plugin eval` reads (Claude Code v2.1.269 or later). Running them makes real, billed model calls with and without the skill:

```bash
cd business-analyst && claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

## Limits

- It is decision support, not professional advice. For legal, tax, lending, and licensing specifics, it tells you which professional to ask.
- Benchmarks in the references are rules of thumb. They vary by industry, location, and year, so the skill labels them as such and prefers current data it can look up.
- Without web search, competitor and pricing information comes from Claude's training data and may be out of date. The skill says when this is the case.
- Its verdicts are only as good as the inputs. It states every assumption it makes so you can correct it and rerun the numbers.
