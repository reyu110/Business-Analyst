#!/usr/bin/env python3
"""
bizcalc.py - back-of-envelope business math for evaluating business ideas and plans.

Standard library only. Every command prints Markdown you can paste into a report:
the inputs it used (so a misread input is easy to spot), the results, and
plain-English flags against common rules of thumb.

Commands
  unit       Unit economics: contribution margin, LTV, LTV:CAC, CAC payback, break-even customers
  breakeven  Break-even volume and revenue, with an optional capacity check
  funnel     Bottom-up market sizing or a sales funnel: a starting count times successive factors
  growth     Growth rates implied by a projection (period-over-period and compound)
  ramp       Month-by-month cash ramp: break-even month, capital needed, runway
  loan       Loan payment, annual debt service, DSCR, and the largest loan the cash flow supports
  invest     Payback period, cash multiple, NPV and IRR of an upfront investment
  rate       A rate from a small sample (PMF survey, pilot conversion) with its likely range
  conversion Step-by-step funnel conversion with likely ranges and the biggest drop-off
  cohort     Cohort retention table, flattening check, and implied ongoing churn

Conventions
  * Percentages are written as percents: 3 or 3% means three percent (not 0.03).
  * Amounts accept k/m/b suffixes and a leading currency symbol: 120k, $1.5m, 2,500.
  * Lists are comma-separated without thousands separators: 120k,480k,1.9m
  * Run `python bizcalc.py <command> --help` for each command's options and an example.
"""

import argparse
import math
import sys

INF = float("inf")
CUR = "$"

# --------------------------------------------------------------------------- parsing


def amount(text):
    """'2500', '2,500', '2.5k', '$1.2m', '-300' -> float."""
    s = str(text).strip().replace(",", "").replace("_", "").replace(" ", "")
    neg = s.startswith("-")
    if neg:
        s = s[1:]
    s = s.lstrip("$£€¥₹")
    mult = 1.0
    if s and s[-1] in "kKmMbB":
        mult = {"k": 1e3, "m": 1e6, "b": 1e9}[s[-1].lower()]
        s = s[:-1]
    try:
        value = float(s) * mult
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"expected a number like 2500, 2.5k or $1.2m, got {text!r}")
    return -value if neg else value


def percent(text):
    """'3' or '3%' -> 0.03 (percentages are always written as percents)."""
    s = str(text).strip().replace(" ", "")
    if s.endswith("%"):
        s = s[:-1]
    try:
        return float(s) / 100.0
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"expected a percentage like 3 or 3%, got {text!r}")


def amount_list(text):
    parts = [p for p in str(text).replace(";", ",").split(",") if p.strip()]
    if not parts:
        raise argparse.ArgumentTypeError("expected a comma-separated list of numbers")
    return [amount(p) for p in parts]


def label_list(text):
    return [p.strip() for p in str(text).split(",")]


# ------------------------------------------------------------------------ formatting


def _bad(x):
    return x is None or (isinstance(x, float) and math.isnan(x))


def money(x, decimals=None):
    if _bad(x):
        return "n/a"
    if x == INF:
        return "unlimited"
    if x == -INF:
        return "-unlimited"
    sign = "-" if x < 0 else ""
    ax = abs(x)
    if decimals is None:
        decimals = 0 if ax >= 100 else 2
    return f"{sign}{CUR}{ax:,.{decimals}f}"


def pct(frac, decimals=1):
    if _bad(frac):
        return "n/a"
    if frac == INF:
        return "unlimited"
    return f"{frac * 100:.{decimals}f}%"


def count(x, decimals=None):
    if _bad(x):
        return "n/a"
    if x == INF:
        return "unlimited"
    if decimals is None:
        decimals = 0 if abs(x) >= 100 or float(x).is_integer() else (1 if abs(x) >= 10 else 2)
    return f"{x:,.{decimals}f}"


def times(x, decimals=1):
    if _bad(x):
        return "n/a"
    if x == INF:
        return "unlimited"
    return f"{x:.{decimals}f}x"


def md_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |",
             "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(lines)


def emit(title, *blocks):
    print(f"## {title}\n")
    for block in blocks:
        if block:
            print(block.rstrip() + "\n")


def bullets(items):
    return "\n".join(f"- {i}" for i in items) if items else ""


def section(title, items):
    return f"**{title}**\n" + bullets(items) if items else ""


def small_pct_notes(pairs):
    """Warn when a percentage below 1% may have been typed as a fraction (0.03 for 3%)."""
    notes = []
    for name, frac in pairs:
        if frac is not None and 0 < frac < 0.01:
            notes.append(f"{name} was read as {pct(frac, 2)}. That's fine if intended; if you typed "
                         f"a fraction instead (e.g. 0.03 for 3%), rerun with {frac * 10000:g}.")
    return notes


def fail(msg):
    sys.exit(f"error: {msg}")


# -------------------------------------------------------------------- unit economics


def unit_model(price, unit_cost, fee, cac, churn, orders, horizon, fixed):
    fees = price * fee
    variable = unit_cost + fees
    contrib = price - variable
    m = {
        "price": price, "unit_cost": unit_cost, "fee": fee, "fees": fees,
        "contrib": contrib, "cm": contrib / price if price else float("nan"),
        "cac": cac, "churn": churn, "orders": orders, "horizon": horizon, "fixed": fixed,
        "life": None, "life_uncapped": None, "beyond_horizon": None, "retained_12": None,
        "ltv": None, "ltv_uncapped": None, "ltv_cac": None, "payback": None,
        "first_order": None, "breakeven": None, "hold_customers": None, "hold_new": None,
        "hold_net": None,
    }
    if churn is not None:
        c = min(max(churn, 0.0), 1.0)
        m["churn"] = c
        if c == 0:
            m["life"], m["life_uncapped"] = float(horizon), INF
            m["retained_12"], m["beyond_horizon"] = 1.0, 1.0
        else:
            m["life"] = (1 - (1 - c) ** horizon) / c
            m["life_uncapped"] = 1 / c
            m["retained_12"] = (1 - c) ** 12
            m["beyond_horizon"] = (1 - c) ** horizon
    elif orders is not None:
        m["life"] = m["life_uncapped"] = orders
    if m["life"] is not None:
        m["ltv"] = contrib * m["life"]
        if m["life_uncapped"] == INF:
            m["ltv_uncapped"] = INF if contrib > 0 else contrib * m["life"]
        else:
            m["ltv_uncapped"] = contrib * m["life_uncapped"]
    if cac is not None:
        if m["ltv"] is not None:
            m["ltv_cac"] = m["ltv"] / cac if cac > 0 else INF
        if contrib > 0:
            m["payback"] = cac / contrib
        m["first_order"] = contrib - cac
    if fixed is not None and contrib > 0:
        m["breakeven"] = fixed / contrib
    if fixed is not None and cac is not None and churn is not None:
        # Each paying customer contributes `contrib` a month, but holding the base steady means
        # buying back churn x customers every month at CAC each.
        m["hold_net"] = contrib - m["churn"] * cac
        if m["hold_net"] > 0:
            m["hold_customers"] = fixed / m["hold_net"]
            m["hold_new"] = m["hold_customers"] * m["churn"]
    return m


def unit_flags(m, mode, label):
    unit = "month of service" if mode == "subscription" else "sale"
    flags = []
    if m["contrib"] <= 0:
        flags.append(f"{label}: each {unit} loses money before any marketing or overhead "
                     f"({money(m['contrib'])} contribution). That is a deal-breaker unless the "
                     f"price rises or variable costs fall.")
        return flags
    r = m["ltv_cac"]
    if r is not None:
        if r < 1:
            flags.append(f"{label}: LTV:CAC of {times(r)} means each customer costs more to acquire "
                         f"than they will ever contribute, so growth destroys value.")
        elif r < 3:
            flags.append(f"{label}: LTV:CAC of {times(r)} is below the ~3x rule of thumb. That is thin "
                         f"unless acquisition gets cheaper or customers stay or buy longer.")
        else:
            flags.append(f"{label}: LTV:CAC of {times(r)} is healthy by the ~3x rule of thumb, "
                         f"provided the inputs hold up.")
    if mode == "subscription":
        p = m["payback"]
        if p is not None and p > 24:
            flags.append(f"{label}: CAC payback of {p:.1f} months is very long. Growth will consume "
                         f"a lot of cash before customers pay back.")
        elif p is not None and p > 12:
            flags.append(f"{label}: CAC payback of {p:.1f} months is over a year, so growth "
                         f"will need funding.")
        if m["churn"] is not None and m["churn"] >= 0.05:
            flags.append(f"{label}: at {pct(m['churn'])} monthly churn only {pct(m['retained_12'], 0)} "
                         f"of customers remain after 12 months. Retention is likely the critical "
                         f"assumption to test.")
        if m["beyond_horizon"] is not None and m["beyond_horizon"] > 0.10:
            flags.append(f"{label}: LTV counts only the first {m['horizon']} months "
                         f"(uncapped it would be {money(m['ltv_uncapped'])}). The cap keeps it conservative; "
                         f"lifetimes longer than your retention history are extrapolations.")
    if mode == "subscription" and m["hold_net"] is not None and m["hold_net"] <= 0:
        flags.append(f"{label}: replacing churned customers ({pct(m['churn'])} x {money(m['cac'])} CAC "
                     f"= {money(m['churn'] * m['cac'])} per customer per month) costs at least as much "
                     f"as each customer contributes, so no customer base size covers the fixed costs.")
    if mode == "repeat" and m["first_order"] is not None and m["first_order"] < 0:
        flags.append(f"{label}: the first sale loses {money(-m['first_order'])} after CAC, so profit "
                     f"depends on repeat purchases. Verify the repeat rate with real cohort data.")
    return flags


def cmd_unit(a):
    if a.monthly_churn is not None and (a.orders is not None or a.repeat_rate is not None):
        fail("use --monthly-churn (subscription) OR --orders/--repeat-rate (repeat purchase), not both")
    if a.orders is not None and a.repeat_rate is not None:
        fail("use either --orders or --repeat-rate, not both")
    if a.price <= 0:
        fail("--price must be positive")
    orders = a.orders
    if a.repeat_rate is not None:
        if not 0 <= a.repeat_rate < 1:
            fail("--repeat-rate must be at least 0% and below 100%")
        orders = 1 / (1 - a.repeat_rate)
    if orders is not None and orders < 1:
        fail("--orders is the expected number of orders per customer including the first, so at least 1")
    mode = "subscription" if a.monthly_churn is not None else ("repeat" if orders is not None else "single")
    fee = a.variable_pct or 0.0
    base = dict(price=a.price, unit_cost=a.unit_cost, fee=fee, cac=a.cac, churn=a.monthly_churn,
                orders=orders, horizon=a.horizon_months, fixed=a.fixed_costs)
    cases = [("Base case", unit_model(**base))]
    if a.stress:
        down = dict(base)
        down["price"] = base["price"] * 0.9
        down["unit_cost"] = base["unit_cost"] * 1.1
        if down["cac"] is not None:
            down["cac"] *= 1.5
        if down["churn"] is not None:
            down["churn"] = min(down["churn"] * 1.5, 1.0)
        if down["orders"] is not None:
            down["orders"] = 1 + (down["orders"] - 1) * 0.75
        cases.append(("Downside case", unit_model(**down)))

    per = "per month" if mode == "subscription" else "per sale"
    rows = []

    def row(name, fn, keep=lambda m: True):
        if all(keep(m) for _, m in cases):
            rows.append([name] + [fn(m) for _, m in cases])

    row(f"Price {per}", lambda m: money(m["price"]))
    row(f"Direct cost {per}", lambda m: money(m["unit_cost"]))
    row(f"Fees and commissions ({pct(fee)} of price)", lambda m: money(m["fees"]), lambda m: m["fee"] > 0)
    row(f"Contribution {per}", lambda m: f"{money(m['contrib'])} ({pct(m['cm'])})")
    if mode == "subscription":
        row("Monthly churn", lambda m: pct(m["churn"]))
        row("Customers still paying after 12 months", lambda m: pct(m["retained_12"], 0))
        row(f"Expected paying months (first {a.horizon_months})", lambda m: f"{m['life']:.1f}")
    elif mode == "repeat":
        row("Expected sales per customer (incl. first)", lambda m: f"{m['orders']:.2f}")
    if mode != "single":
        row("Lifetime value (LTV, on contribution)", lambda m: money(m["ltv"]))
    if a.cac is not None:
        row("Customer acquisition cost (CAC)", lambda m: money(m["cac"]))
        if mode != "single":
            row("LTV : CAC", lambda m: times(m["ltv_cac"]))
        if mode == "subscription":
            row("CAC payback", lambda m: f"{m['payback']:.1f} months" if m["payback"] else "never")
        else:
            row("Sales needed to recover CAC", lambda m: f"{m['payback']:.2f}" if m["payback"] else "never")
            row("Profit on first sale after CAC", lambda m: money(m["first_order"]))
    if a.fixed_costs is not None:
        what = "Paying customers" if mode == "subscription" else "Sales per month"
        row(f"{what} needed to cover {money(a.fixed_costs)}/month fixed costs",
            lambda m: count(math.ceil(m["breakeven"])) if m["breakeven"] else "never")
        if mode == "subscription" and a.cac is not None:
            row("Paying customers needed to cover fixed costs and replace churn",
                lambda m: count(math.ceil(m["hold_customers"])) if m["hold_customers"] else "never")
            row("New customers needed every month just to hold that level",
                lambda m: count(math.ceil(m["hold_new"])) if m["hold_new"] else "n/a")

    headers = ["Metric"] + [name for name, _ in cases]
    flags = []
    for name, m in cases:
        flags.extend(unit_flags(m, mode, name))
    notes = small_pct_notes([("Fees", fee if fee else None), ("Monthly churn", a.monthly_churn)])
    if mode == "single" and a.cac is not None:
        notes.append("No --monthly-churn, --orders or --repeat-rate given, so LTV assumes a single sale.")
    if a.fixed_costs is not None:
        if mode == "subscription" and a.cac is not None:
            notes.append("The first break-even row covers fixed costs only. The second also pays, "
                         "at the given CAC, to replace customers lost to churn each month; neither "
                         "includes spending to grow beyond that level.")
        else:
            notes.append("Break-even here is steady-state: it covers fixed costs but not the "
                         "marketing spent acquiring new customers.")
    stress_note = ("Downside case: price -10%, direct cost +10%, CAC +50%, churn +50% / repeat purchases "
                   "-25%. It is a standard haircut on untested assumptions, not a forecast.") if a.stress else ""
    kind = {"subscription": "subscription", "repeat": "repeat purchase", "single": "single sale"}[mode]
    emit(f"Unit economics ({kind})", md_table(headers, rows), stress_note,
         section("Flags", flags), section("Notes", notes))


# ------------------------------------------------------------------------ break-even


def cmd_breakeven(a):
    if a.price <= 0:
        fail("--price must be positive")
    fee = a.variable_pct or 0.0
    var = a.unit_cost + a.price * fee
    contrib = a.price - var
    per = f"per {a.period}"
    rows = [["Price per unit", money(a.price)],
            ["Variable cost per unit", money(var) + (f" ({money(a.unit_cost)} + {pct(fee)} of price)" if fee else "")],
            ["Contribution per unit", f"{money(contrib)} ({pct(contrib / a.price)})"],
            [f"Fixed costs {per}", money(a.fixed_costs)]]
    flags, extra = [], ""
    if contrib <= 0:
        flags.append("Each unit loses money before fixed costs, so no volume ever breaks even.")
        emit("Break-even", md_table(["Metric", "Value"], rows), "**Flags**\n" + bullets(flags))
        return
    be = a.fixed_costs / contrib
    rows += [[f"Break-even volume {per}", f"{count(math.ceil(be))} units"],
             [f"Break-even revenue {per}", money(be * a.price)]]
    if a.capacity:
        share = be / a.capacity
        rows.append([f"Break-even as share of capacity ({count(a.capacity)} units)", pct(share)])
        if share > 1:
            flags.append("Break-even needs more volume than the business can physically handle. "
                         "It cannot break even at this price and cost structure.")
        elif share > 0.8:
            flags.append(f"Break-even needs {pct(share, 0)} of capacity, which leaves almost no room "
                         f"for slow days, seasonality or a slower ramp.")
        elif share > 0.6:
            flags.append(f"Break-even needs {pct(share, 0)} of capacity: workable only with consistently "
                         f"strong utilization.")
        cap_rows = []
        for u in (0.25, 0.5, 0.75, 1.0):
            vol = a.capacity * u
            cap_rows.append([pct(u, 0), count(vol), money(vol * a.price), money(vol * contrib - a.fixed_costs)])
        extra = (f"**Profit {per} at different utilization levels**\n\n" +
                 md_table(["Utilization", "Units", "Revenue", "Profit"], cap_rows))
    if a.expected is not None:
        profit = a.expected * contrib - a.fixed_costs
        rows.append([f"Profit at expected volume ({count(a.expected)} units)", money(profit)])
        if a.expected > 0:
            rows.append(["Margin of safety", pct((a.expected - be) / a.expected)])
        if a.expected < be:
            flags.append(f"Expected volume is below break-even: at that level the business loses "
                         f"{money(-profit)} {per}.")
    emit("Break-even", md_table(["Metric", "Value"], rows), extra, section("Flags", flags),
         section("Notes", small_pct_notes([("Variable fees", fee if fee else None)])))


# ---------------------------------------------------------------------------- funnel


def parse_step(text):
    if "=" not in text:
        raise argparse.ArgumentTypeError(f"step must look like 'label=38%' or 'label=12', got {text!r}")
    label, raw = text.rsplit("=", 1)
    raw = raw.strip()
    if raw.endswith("%"):
        return label.strip(), percent(raw), raw
    return label.strip(), amount(raw), None


def cmd_funnel(a):
    value = a.start
    rows = [[a.start_label, "", count(value)]]
    for label, factor, shown in a.step:
        value *= factor
        rows.append([label, f"x {shown}" if shown else f"x {count(factor)}", count(value)])
    blocks = [md_table(["Step", "Factor", "Result"], rows)]
    if a.value_per is not None:
        total = value * a.value_per
        blocks.append(f"**Result:** {count(value)} {a.result_label} x {money(a.value_per)} "
                      f"({a.value_label.lower()}) = **{money(total)}**")
    blocks.append("Each factor is an assumption. Note where each came from (data, research, or "
                  "your estimate); the result is only as good as the weakest one.")
    emit("Funnel / bottom-up sizing", *blocks)


# ---------------------------------------------------------------------------- growth


def cmd_growth(a):
    vals = a.values
    if len(vals) < 2:
        fail("--values needs at least two numbers")
    labels = a.labels or [f"{a.period.capitalize()} {i + 1}" for i in range(len(vals))]
    if len(labels) != len(vals):
        fail("--labels must have the same number of entries as --values")
    fmt = count if a.count else money
    rates, rows = [], [[labels[0], fmt(vals[0]), "-"]]
    for i in range(1, len(vals)):
        prev, cur = vals[i - 1], vals[i]
        if prev > 0:
            r = cur / prev - 1
            rates.append(r)
            rows.append([labels[i], fmt(cur), f"{r * 100:+.0f}% ({cur / prev:.1f}x)"])
        else:
            rates.append(None)
            rows.append([labels[i], fmt(cur), "n/a"])
    n = len(vals) - 1
    summary, flags = [], []
    if vals[0] > 0 and vals[-1] > 0:
        cgr = (vals[-1] / vals[0]) ** (1 / n) - 1
        summary.append(f"Compound growth: {pct(cgr)} per {a.period} over {n} {a.period}s "
                       f"({vals[-1] / vals[0]:.1f}x in total).")
        per_year = {"week": 52, "month": 12, "quarter": 4, "year": 1}[a.period]
        if per_year > 1:
            annual = (1 + cgr) ** per_year - 1
            summary.append(f"Equivalent annual growth: {pct(annual, 0)} ({(1 + cgr) ** per_year:.1f}x a year).")
        if a.period == "year":
            if cgr >= 1.0 and n >= 3:
                flags.append("Doubling or better every year for 3+ years is top-tier venture-backed "
                             "performance. It needs a specific, evidenced driver for every step.")
            elif cgr >= 0.5 and n >= 3:
                flags.append("Sustained 50%+ annual growth is rare outside funded startups. Check "
                             "that customer acquisition and capacity grow to match.")
            late = [f"{labels[i]} ({r * 100:+.0f}%)" for i, r in enumerate(rates[1:], start=2)
                    if r is not None and r >= 2.0]
            if late:
                flags.append(f"More than tripling in a single year after the early ramp: "
                             f"{', '.join(late)}. That is very rare and needs a concrete reason "
                             f"(new locations, a funded sales team, a new channel).")
            flags.append("For context: most established small businesses grow at single- or "
                         "low-double-digit rates per year unless they add capacity "
                         "(locations, staff, capital).")
        elif a.period == "month" and n >= 6:
            if cgr >= 0.15:
                flags.append("Sustaining 15%+ month-over-month growth is exceptional, even for "
                             "venture-backed startups.")
            elif cgr >= 0.08:
                flags.append("8-15% monthly growth is very strong; check it is backed by channel "
                             "capacity and budget.")
        elif a.period == "week" and cgr >= 0.05:
            flags.append("5-7% a week is what Paul Graham called a good growth rate for a startup in "
                         "Y Combinator, an elite benchmark for very early companies.")
    if any(r is not None and r < 0 for r in rates):
        flags.append("The series includes declines. Make sure the plan explains them.")
    emit("Growth check", md_table([a.period.capitalize(), "Value", "Growth vs prior"], rows),
         " ".join(summary), section("Flags", flags))


# ------------------------------------------------------------------------------ ramp


def simulate(fixed, start, growth, margin, cap, upfront, months):
    rows, cum, rev = [], -upfront, start
    for t in range(1, months + 1):
        r = min(rev, cap) if cap else rev
        contrib = r * margin
        net = contrib - fixed
        cum += net
        rows.append({"month": t, "revenue": r, "contrib": contrib, "net": net, "cum": cum})
        rev *= 1 + growth
    be = next((x["month"] for x in rows if x["net"] >= 0), None)
    trough = min(rows, key=lambda x: x["cum"])
    payback = None
    if be is not None:
        payback = next((x["month"] for x in rows if x["month"] >= be and x["cum"] >= 0), None)
    need = max(0.0, -min(trough["cum"], -upfront))
    return rows, be, trough, payback, need


def ramp_summary(rows, fixed, margin, be, payback, need, cash, months, upfront):
    lines = [f"Monthly revenue needed to break even: {money(fixed / margin)}."]
    if be:
        lines.append(f"Operating break-even: month {be}.")
        lines.append(f"Capital needed (startup costs plus losses until cash flow turns positive): "
                     f"{money(need)}, or {money(need * 1.25)} with a 25% buffer.")
    else:
        lines.append(f"Operating break-even: not reached within {months} months.")
        lines.append(f"Cumulative losses keep growing: at least {money(need)} needed by month {months}.")
    if payback:
        lines.append(f"Cumulative cash back above zero{' (incl. startup costs)' if upfront else ''}: "
                     f"month {payback}.")
    if cash is not None:
        short = next((x for x in rows if x["cum"] < -cash), None)
        if upfront > cash:
            lines.append(f"With {money(cash)} available, cash does not even cover the "
                         f"{money(upfront)} of startup costs.")
        elif short:
            lines.append(f"With {money(cash)} available, cash runs out in month {short['month']}"
                         f"{', before break-even' if not be or short['month'] < be else ''}.")
        elif not be:
            lines.append(f"{money(cash)} covers the losses through month {months}, but the business "
                         f"still has not broken even.")
        else:
            lines.append(f"{money(cash)} covers the ramp with {money(cash - need)} to spare "
                         f"({pct((cash - need) / need, 0) if need else 'n/a'} buffer).")
    return lines


def cmd_ramp(a):
    if a.margin <= 0:
        fail("--margin (contribution margin %) must be positive")
    if a.months < 1:
        fail("--months must be at least 1")
    rows, be, trough, payback, need = simulate(a.fixed_costs, a.start_revenue, a.growth, a.margin,
                                               a.max_revenue, a.upfront, a.months)
    keep = {1, 2, 3, 6, 9, 12, 18, 24, 30, 36, 48, 60, a.months, trough["month"]}
    if be:
        keep.add(be)
    if payback:
        keep.add(payback)
    table_rows = [[x["month"], money(x["revenue"]), money(x["contrib"]), money(x["net"]), money(x["cum"])]
                  for x in rows if x["month"] in keep]
    blocks = [md_table(["Month", "Revenue", "Contribution", "Net after fixed costs", "Cumulative cash"],
                       table_rows),
              bullets(ramp_summary(rows, a.fixed_costs, a.margin, be, payback, need, a.cash, a.months,
                                   a.upfront))]
    assumptions = (f"Assumes month-1 revenue of {money(a.start_revenue)} growing {pct(a.growth)} a month"
                   f"{' up to ' + money(a.max_revenue) if a.max_revenue else ''}, a {pct(a.margin)} "
                   f"contribution margin, {money(a.fixed_costs)}/month fixed costs"
                   f"{' and ' + money(a.upfront) + ' of startup costs' if a.upfront else ''}.")
    blocks.append(assumptions)
    if a.stress:
        d_fixed = a.fixed_costs * 1.1
        d_rows, d_be, _, d_pay, d_need = simulate(d_fixed, a.start_revenue, a.growth / 2,
                                                  a.margin, a.max_revenue, a.upfront, a.months)
        blocks.append("**Downside case** (growth halved, fixed costs +10%):\n" +
                      bullets(ramp_summary(d_rows, d_fixed, a.margin, d_be, d_pay, d_need, a.cash,
                                           a.months, a.upfront)))
    flags = []
    if not be:
        flags.append("The business never covers its fixed costs in this window. Either revenue "
                     "must grow faster or reach a higher level, or costs must come down.")
    elif be > 24:
        flags.append(f"Break-even takes {be} months, which is a long time to fund losses.")
    if a.cash is not None and need > a.cash:
        flags.append(f"Capital needed ({money(need)}) exceeds the cash available ({money(a.cash)}).")
    blocks.append(section("Flags", flags))
    blocks.append(section("Notes", small_pct_notes([("Monthly growth", a.growth if a.growth else None)])))
    emit("Cash ramp", *blocks)


# ------------------------------------------------------------------------------ loan


def monthly_payment(principal, annual_rate, years):
    n = round(years * 12)
    r = annual_rate / 12
    if n <= 0:
        fail("--years must be positive")
    if r == 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def max_principal(monthly, annual_rate, years):
    n = round(years * 12)
    r = annual_rate / 12
    if r == 0:
        return monthly * n
    return monthly * (1 - (1 + r) ** -n) / r


def cmd_loan(a):
    pmt = monthly_payment(a.principal, a.rate, a.years)
    annual = pmt * 12
    n = round(a.years * 12)
    rows = [["Loan amount", money(a.principal)],
            ["Interest rate / term", f"{pct(a.rate, 2)} / {a.years:g} years"],
            ["Monthly payment", money(pmt)],
            ["Annual debt service", money(annual)],
            ["Total interest over the term", money(pmt * n - a.principal)]]
    flags, notes = [], []
    if a.cash_flow is not None:
        dscr = a.cash_flow / annual if annual else INF
        rows += [["Annual cash flow available for debt service", money(a.cash_flow)],
                 ["Debt service coverage ratio (DSCR)", times(dscr, 2)],
                 ["Cash left after debt service", f"{money(a.cash_flow - annual)} a year"]]
        for target in (1.25, 1.5):
            rows.append([f"Largest loan this cash flow supports at {target:.2f}x DSCR",
                         money(max_principal(a.cash_flow / target / 12, a.rate, a.years))])
        if dscr < 1:
            flags.append(f"DSCR of {times(dscr, 2)}: the cash flow cannot cover the loan payments.")
        elif dscr < 1.25:
            flags.append(f"DSCR of {times(dscr, 2)} is below the ~1.25x many lenders require, and leaves "
                         f"little cushion for a bad month.")
        elif dscr < 1.5:
            flags.append(f"DSCR of {times(dscr, 2)} meets the typical ~1.25x lender threshold but the "
                         f"cushion is modest.")
        else:
            flags.append(f"DSCR of {times(dscr, 2)} is comfortable, if the cash flow figure is real.")
        notes.append("Use cash flow after paying a market-rate salary for any work the owner does "
                     "and after setting aside money to replace equipment. Seller 'owner benefit' "
                     "figures usually include neither.")
    emit("Loan and debt coverage", md_table(["Metric", "Value"], rows),
         section("Flags", flags), section("Notes", notes))


# ---------------------------------------------------------------------------- invest


def npv(rate, flows):
    return sum(cf / (1 + rate) ** t for t, cf in enumerate(flows))


def irr(flows):
    lo, hi = -0.99, 10.0
    f_lo, f_hi = npv(lo, flows), npv(hi, flows)
    if f_lo == 0:
        return lo
    if f_lo * f_hi > 0:
        return None
    for _ in range(300):
        mid = (lo + hi) / 2
        f_mid = npv(mid, flows)
        if f_lo * f_mid <= 0:
            hi = mid
        else:
            lo, f_lo = mid, f_mid
    return (lo + hi) / 2


def cmd_invest(a):
    if a.investment <= 0:
        fail("--investment must be positive")
    operating = [-a.investment] + list(a.cash_flows)
    flows = list(operating)
    if a.exit_value:
        flows[-1] += a.exit_value
    cum, rows = 0.0, []
    for t, cf in enumerate(flows):
        cum += cf
        label = str(t) + (" (incl. exit)" if a.exit_value and t == len(flows) - 1 else "")
        rows.append([label, money(cf), money(cum)])
    payback, cum = None, 0.0
    for t, cf in enumerate(operating):
        prev = cum
        cum += cf
        if t > 0 and cum >= 0 and cf > 0:
            payback = (t - 1) + (-prev / cf)
            break
    years = len(flows) - 1
    inflows = sum(cf for cf in flows[1:] if cf > 0)
    if payback is not None:
        pay_line = f"Simple payback from operating cash flow: {payback:.1f} years."
    elif a.exit_value and sum(flows) >= 0:
        pay_line = (f"Operating cash flow does not pay back the investment within {years} years; "
                    f"it is recovered only with the {money(a.exit_value)} exit value.")
    else:
        pay_line = f"Simple payback: not reached within {years} years."
    lines = [pay_line,
             f"Cash returned: {money(inflows)} on {money(a.investment)} invested "
             f"({times(inflows / a.investment)})."]
    flags = []
    if a.discount_rate is not None:
        v = npv(a.discount_rate, flows)
        lines.append(f"NPV at a {pct(a.discount_rate)} required return: {money(v)}.")
        if v < 0:
            flags.append(f"Negative NPV: at these cash flows the investment does not earn the "
                         f"{pct(a.discount_rate)} return you required.")
    rate = irr(flows)
    lines.append(f"IRR: {pct(rate)}." if rate is not None else "IRR: not defined for these cash flows.")
    if not a.exit_value:
        lines.append("No exit or resale value included; add --exit-value if the business or assets "
                     "could be sold at the end.")
    emit("Investment return", md_table(["Year", "Cash flow", "Cumulative"], rows), bullets(lines),
         section("Flags", flags))


# ------------------------------------------------------------------ early-stage (MVP) data

Z = {90: 1.6449, 95: 1.9600}


def wilson(successes, trials, z=Z[95]):
    """Wilson score interval for a proportion: reliable even for small samples."""
    if trials <= 0:
        return float("nan"), float("nan")
    p = successes / trials
    z2 = z * z
    denom = 1 + z2 / trials
    center = (p + z2 / (2 * trials)) / denom
    half = z * math.sqrt(p * (1 - p) / trials + z2 / (4 * trials * trials)) / denom
    return max(0.0, center - half), min(1.0, center + half)


def sample_needed(p, margin, z=Z[95]):
    """Approximate sample size for a +/- margin range at this proportion."""
    p = min(max(p, 0.05), 0.95)
    return math.ceil(z * z * p * (1 - p) / (margin * margin))


BIAS_NOTE = ("Ranges are 95% Wilson intervals. They cover sampling noise only, not bias: if the people "
             "counted were friends, beta testers, discounted pilots, or only your most engaged users, "
             "the true figure for arm's-length customers is likely lower.")


def cmd_rate(a):
    n, k = a.trials, a.successes
    if n <= 0 or k < 0 or k > n:
        fail("--successes must be between 0 and --trials, and --trials must be positive")
    p = k / n
    lo90, hi90 = wilson(k, n, Z[90])
    lo95, hi95 = wilson(k, n, Z[95])
    rows = [["Observed", f"{pct(p)} ({count(k)} of {count(n)})"],
            ["Likely range (90%)", f"{pct(lo90)} to {pct(hi90)}"],
            ["Likely range (95%)", f"{pct(lo95)} to {pct(hi95)}"]]
    if a.target is not None:
        t = a.target
        if lo95 > t:
            reading = "Clearly above target: even the low end of the 95% range clears it."
        elif hi95 < t:
            reading = "Clearly below target: even the high end of the 95% range misses it."
        else:
            reading = ("Inconclusive: the 95% range includes the target, so this sample cannot tell "
                       "whether the true rate is above or below it.")
        rows += [["Target", pct(t)], ["Reading", reading]]
    rows.append(["Sample needed for a +/-10-point range", f"about {count(sample_needed(p, 0.10))}"])
    flags = []
    if n < 30:
        flags.append(f"Very small sample ({count(n)}): treat this as a hint, not evidence.")
    elif n < 100:
        flags.append(f"Modest sample ({count(n)}): the range is still wide, so avoid precise claims.")
    emit(f"Rate check: {a.label}", md_table(["Metric", "Value"], rows), section("Flags", flags),
         section("Notes", [BIAS_NOTE]))


def parse_count_step(text):
    if "=" not in text:
        raise argparse.ArgumentTypeError(f"step must look like 'label=1200', got {text!r}")
    label, raw = text.rsplit("=", 1)
    value = amount(raw)
    if value < 0:
        raise argparse.ArgumentTypeError(f"counts cannot be negative: {text!r}")
    return label.strip(), value


def cmd_conversion(a):
    steps = a.step
    if len(steps) < 2:
        fail("give at least two --step values, in funnel order")
    first = steps[0][1]
    if first <= 0:
        fail("the first step must be a positive count")
    rows = [[steps[0][0], count(first), "-", "100%"]]
    flags, worst = [], None
    for i in range(1, len(steps)):
        (plabel, prev), (label, cur) = steps[i - 1], steps[i]
        if prev <= 0:
            rows.append([label, count(cur), "n/a", pct(cur / first)])
            continue
        if cur > prev:
            flags.append(f"'{label}' ({count(cur)}) is larger than '{plabel}' ({count(prev)}). Each step "
                         f"should be a subset of the one before; check the definitions.")
            rows.append([label, count(cur), "n/a", pct(cur / first)])
            continue
        r = cur / prev
        lo, hi = wilson(cur, prev)
        cum = cur / first
        rows.append([label, count(cur), f"{pct(r)} ({pct(lo, 0)} to {pct(hi, 0)})",
                     pct(cum, 2 if cum < 0.01 else 1)])
        if worst is None or r < worst[0]:
            worst = (r, plabel, label)
        if prev < 30:
            flags.append(f"'{plabel} -> {label}' rests on only {count(prev)} people, so its rate is "
                         f"very uncertain.")
    if worst:
        flags.insert(0, f"Biggest drop-off: '{worst[1]}' -> '{worst[2]}' ({pct(worst[0])} convert). "
                        f"Improving the weakest step usually moves the whole funnel most.")
    emit("Conversion funnel",
         md_table(["Step", "Count", "Conversion from previous step (95% range)", "From the top"], rows),
         section("Flags", flags), section("Notes", [BIAS_NOTE]))


def parse_cohort(text):
    if "=" not in text:
        raise argparse.ArgumentTypeError(
            f"cohort must look like 'Mar=900,410,260' (start size, then later counts), got {text!r}")
    label, raw = text.split("=", 1)
    values = amount_list(raw)
    if len(values) < 2 or values[0] <= 0:
        raise argparse.ArgumentTypeError(f"cohort {label!r} needs a positive start size and at least one later count")
    return label.strip(), values


def cmd_cohort(a):
    cohorts = a.cohort
    if not cohorts:
        fail("give at least one --cohort")
    width = max(len(v) for _, v in cohorts)
    unit = a.period
    header = ["Cohort", "Start"] + [f"{unit.capitalize()} {k}" for k in range(1, width)]
    rows = []
    for label, v in cohorts:
        rows.append([label, "100%" if a.percent else count(v[0])] +
                    [pct(v[k] / v[0], 0) if k < len(v) else "" for k in range(1, width)])
    avg, members = [], []
    for k in range(1, width):
        group = [(v[0], v[k]) for _, v in cohorts if len(v) > k]
        members.append(len(group))
        if a.percent:
            avg.append(sum(vk / v0 for v0, vk in group) / len(group))
        else:
            avg.append(sum(vk for _, vk in group) / sum(v0 for v0, _ in group))
    total_start = sum(v[0] for _, v in cohorts)
    rows.append(["**Average**" + ("" if a.percent else " (weighted)"),
                 "" if a.percent else count(total_start)] + [pct(r, 0) for r in avg])
    curve = [1.0] + avg
    losses = [1 - curve[k] / curve[k - 1] if curve[k - 1] > 0 else float("nan")
              for k in range(1, len(curve))]
    periods = width - 1
    lines = [f"Share of remaining users lost each {unit}: " + " -> ".join(pct(x, 0) for x in losses) + "."]
    last, first = losses[-1], losses[0]
    if periods < 3:
        lines.append(f"Too early to judge: only {periods} {unit}(s) of data. Retention needs at least "
                     f"2-3 usage cycles before you can tell whether it flattens.")
    else:
        eq = {"day": 30.4, "week": 4.35, "month": 1, "quarter": 1 / 3}[unit]
        monthly_loss = [1 - (1 - x) ** eq for x in losses]  # comparable across period lengths
        adverb = {"day": "daily", "week": "weekly", "month": "monthly", "quarter": "quarterly"}[unit]
        if max(monthly_loss) <= 0.10:
            lines.append(f"Already flat: no more than {pct(max(monthly_loss))} of remaining users leave in any month "
                         f"(monthly equivalent). A stable core from the start is the strongest retention signal; small "
                         f"ups and downs between {unit}s are noise.")
        elif monthly_loss[-1] <= 0.10 and last <= first / 2:
            lines.append(f"Flattening: the {adverb} loss has fallen to {pct(last, 0)} (about {pct(monthly_loss[-1], 0)} a "
                         f"month), which suggests a core of users who keep getting value. This is the strongest early "
                         f"product-market-fit signal.")
        elif all(losses[i] >= losses[i + 1] for i in range(len(losses) - 1)):
            lines.append(f"Decay is slowing but has not flattened: {pct(last, 0)} of remaining users still "
                         f"leave each {unit}. Watch the next 2-3 {unit}s before calling product-market fit.")
        else:
            lines.append("No consistent sign of flattening: losses are not steadily shrinking.")
    per_month = {"day": 30.4, "week": 4.35, "month": 1, "quarter": 1 / 3}[unit]
    monthly = 1 - (1 - last) ** per_month
    lines.append(f"Implied ongoing churn: about {pct(monthly)} a month (from the latest {unit}). "
                 f"Use it with `unit --monthly-churn` instead of an assumed figure.")
    flags = []
    if members[-1] == 1 and len(cohorts) > 1:
        flags.append(f"The last column ({unit} {periods}) comes from a single cohort, so it is noisy.")
    if not a.percent:
        small = [label for label, v in cohorts if v[0] < 30]
        if small:
            flags.append(f"Small cohorts ({', '.join(small)}) under 30 users swing a lot; weight them lightly.")
    emit("Cohort retention", md_table(header, rows), bullets(lines), section("Flags", flags))


# ------------------------------------------------------------------------------- cli


EXAMPLES = {
    "unit": "python bizcalc.py unit --price 49 --unit-cost 6 --variable-pct 3 --cac 400 "
            "--monthly-churn 3 --fixed-costs 15k --stress\n"
            "python bizcalc.py unit --price 65 --unit-cost 22 --variable-pct 3 --cac 45 "
            "--repeat-rate 35 --stress",
    "breakeven": "python bizcalc.py breakeven --fixed-costs 28k --price 14 --unit-cost 4.5 "
                 "--variable-pct 3 --capacity 4500 --expected 3000",
    "funnel": 'python bizcalc.py funnel --start 120k --start-label "Households within 5 miles" '
              '--step "Own a dog=38%" --step "Pay for walking=15%" --step "Choose us=10%" '
              '--value-per 1500 --value-label "Annual spend per customer" --result-label "customers"',
    "growth": "python bizcalc.py growth --values 120k,480k,1.9m,6m --period year",
    "ramp": "python bizcalc.py ramp --fixed-costs 20k --start-revenue 5k --growth 12 --margin 65 "
            "--upfront 80k --cash 150k --stress",
    "loan": "python bizcalc.py loan --principal 365k --rate 11 --years 10 --cash-flow 118k",
    "invest": "python bizcalc.py invest --investment 425k --cash-flows 60k,60k,60k,60k,60k "
              "--discount-rate 12 --exit-value 300k",
    "rate": 'python bizcalc.py rate --successes 11 --trials 24 --target 40 '
            '--label "Very disappointed (Sean Ellis survey)"',
    "conversion": 'python bizcalc.py conversion --step "Visitors=4000" --step "Sign-ups=320" '
                  '--step "Activated=140" --step "Paying=18"',
    "cohort": 'python bizcalc.py cohort --cohort "Mar=900,410,260,190" --cohort "Apr=600,250,150" '
              '--cohort "May=500,210" --period month',
}


def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--currency", default="$", help="currency symbol for output (default: $)")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", metavar="command")
    sub.required = True

    def add(name, help_text, func):
        sp = sub.add_parser(name, parents=[common], help=help_text, description=help_text,
                            epilog="example:\n  " + EXAMPLES[name].replace("\n", "\n  "),
                            formatter_class=argparse.RawDescriptionHelpFormatter)
        sp.set_defaults(func=func)
        return sp

    u = add("unit", "Unit economics: contribution, LTV, LTV:CAC, CAC payback, break-even customers.", cmd_unit)
    u.add_argument("--price", type=amount, required=True,
                   help="revenue per sale, or per customer per month for subscriptions")
    u.add_argument("--unit-cost", type=amount, default=0.0,
                   help="direct cost per sale or per customer-month (COGS, shipping, hosting, fulfillment)")
    u.add_argument("--variable-pct", type=percent,
                   help="costs that scale with price, as %% of price (payment fees, commissions, platform fees)")
    u.add_argument("--cac", type=amount, help="customer acquisition cost")
    u.add_argument("--monthly-churn", type=percent, help="subscription: %% of customers lost per month")
    u.add_argument("--orders", type=amount, help="repeat purchase: expected sales per customer, including the first")
    u.add_argument("--repeat-rate", type=percent,
                   help="repeat purchase: %% chance a customer buys again after each purchase")
    u.add_argument("--horizon-months", type=int, default=60,
                   help="cap on subscription lifetime for LTV (default: 60 months)")
    u.add_argument("--fixed-costs", type=amount, help="monthly fixed costs, for a break-even customer count")
    u.add_argument("--stress", action="store_true", help="add a downside case next to the base case")

    b = add("breakeven", "Break-even volume and revenue, with an optional capacity check.", cmd_breakeven)
    b.add_argument("--fixed-costs", type=amount, required=True, help="fixed costs per period")
    b.add_argument("--price", type=amount, required=True, help="price per unit")
    b.add_argument("--unit-cost", type=amount, default=0.0, help="variable cost per unit")
    b.add_argument("--variable-pct", type=percent, help="variable costs as %% of price (fees, commissions)")
    b.add_argument("--capacity", type=amount, help="maximum units per period (seats x turns, billable hours...)")
    b.add_argument("--expected", type=amount, help="expected units per period")
    b.add_argument("--period", default="month", help="period label (default: month)")

    f = add("funnel", "Bottom-up market sizing or sales funnel: a start count times successive factors.",
            cmd_funnel)
    f.add_argument("--start", type=amount, required=True, help="starting count (people, households, businesses)")
    f.add_argument("--start-label", default="Starting population", help="label for the starting count")
    f.add_argument("--step", type=parse_step, action="append", default=[],
                   help="'label=38%%' for a share or 'label=12' for a multiplier; repeat in order")
    f.add_argument("--value-per", type=amount, help="money per final unit (e.g. annual spend per customer)")
    f.add_argument("--value-label", default="Value per unit", help="label for --value-per")
    f.add_argument("--result-label", default="final count", help="label for the final count")

    g = add("growth", "Growth rates implied by a projection, with plausibility flags.", cmd_growth)
    g.add_argument("--values", type=amount_list, required=True, help="comma-separated values, oldest first")
    g.add_argument("--period", choices=["week", "month", "quarter", "year"], default="year")
    g.add_argument("--labels", type=label_list, help="comma-separated period labels")
    g.add_argument("--count", action="store_true", help="values are counts (customers, units), not money")

    r = add("ramp", "Month-by-month cash ramp: break-even month, capital needed, runway.", cmd_ramp)
    r.add_argument("--fixed-costs", type=amount, required=True, help="monthly fixed costs")
    r.add_argument("--start-revenue", type=amount, required=True, help="revenue in month 1")
    r.add_argument("--growth", type=percent, default=0.0, help="monthly revenue growth, %%")
    r.add_argument("--margin", type=percent, required=True, help="contribution margin, %% of revenue")
    r.add_argument("--max-revenue", type=amount, help="cap on monthly revenue (capacity or market limit)")
    r.add_argument("--upfront", type=amount, default=0.0, help="startup costs spent before month 1")
    r.add_argument("--cash", type=amount, help="cash available, to check runway")
    r.add_argument("--months", type=int, default=36, help="months to simulate (default: 36)")
    r.add_argument("--stress", action="store_true", help="add a downside case (growth halved, fixed costs +10%%)")

    lo = add("loan", "Loan payment, annual debt service, DSCR and the largest supportable loan.", cmd_loan)
    lo.add_argument("--principal", type=amount, required=True, help="amount borrowed")
    lo.add_argument("--rate", type=percent, required=True, help="annual interest rate, %%")
    lo.add_argument("--years", type=float, required=True, help="term in years (fully amortizing)")
    lo.add_argument("--cash-flow", type=amount, help="annual cash flow available for debt service")

    i = add("invest", "Payback, cash multiple, NPV and IRR of an upfront investment.", cmd_invest)
    i.add_argument("--investment", type=amount, required=True, help="upfront investment (year 0)")
    i.add_argument("--cash-flows", type=amount_list, required=True,
                   help="annual net cash flows for years 1..N, comma-separated")
    i.add_argument("--discount-rate", type=percent, help="required annual return, %%, for NPV")
    i.add_argument("--exit-value", type=amount, help="resale value received at the end of the last year")

    ra = add("rate", "A rate from a small sample (survey, pilot, conversion) with its likely range.", cmd_rate)
    ra.add_argument("--successes", type=amount, required=True, help="how many said yes / converted / stayed")
    ra.add_argument("--trials", type=amount, required=True, help="how many were asked / tried")
    ra.add_argument("--target", type=percent, help="threshold to compare against, %% (e.g. 40 for the Sean Ellis test)")
    ra.add_argument("--label", default="observed rate", help="what the rate measures")

    cv = add("conversion", "Step-by-step funnel conversion with likely ranges and the biggest drop-off.",
             cmd_conversion)
    cv.add_argument("--step", type=parse_count_step, action="append", default=[],
                    help="'label=count' for each funnel step, in order; repeat")

    co = add("cohort", "Cohort retention table, flattening check, and implied ongoing churn.", cmd_cohort)
    co.add_argument("--cohort", type=parse_cohort, action="append", default=[],
                    help="'label=start,later1,later2,...' active users per period since start; repeat")
    co.add_argument("--period", choices=["day", "week", "month", "quarter"], default="month")
    co.add_argument("--percent", action="store_true",
                    help="values are retention percentages (start at 100) rather than counts")
    return p


def main(argv=None):
    global CUR
    args = build_parser().parse_args(argv)
    CUR = args.currency
    args.func(args)


if __name__ == "__main__":
    main()
