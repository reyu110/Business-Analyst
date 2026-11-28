# bizcalc.py Command Reference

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
