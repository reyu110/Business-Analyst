"""Tests for business-analyst/scripts/bizcalc.py. Run: python -m unittest discover tests"""

import argparse
import contextlib
import io
import math
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "business-analyst" / "scripts"))
import bizcalc  # noqa: E402


def run(*argv):
    """Run the CLI and return (stdout, exit_code)."""
    out = io.StringIO()
    code = 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
        try:
            bizcalc.main(list(argv))
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else 1
    return out.getvalue(), code


class Parsing(unittest.TestCase):
    def test_amounts(self):
        self.assertEqual(bizcalc.amount("2500"), 2500)
        self.assertEqual(bizcalc.amount("2,500"), 2500)
        self.assertEqual(bizcalc.amount("2.5k"), 2500)
        self.assertEqual(bizcalc.amount("$1.2m"), 1.2e6)
        self.assertEqual(bizcalc.amount("£3B"), 3e9)
        self.assertEqual(bizcalc.amount("-300"), -300)
        with self.assertRaises(argparse.ArgumentTypeError):
            bizcalc.amount("lots")

    def test_percent(self):
        self.assertAlmostEqual(bizcalc.percent("3"), 0.03)
        self.assertAlmostEqual(bizcalc.percent("3%"), 0.03)
        self.assertAlmostEqual(bizcalc.percent("0.5"), 0.005)
        with self.assertRaises(argparse.ArgumentTypeError):
            bizcalc.percent("three")

    def test_lists_and_steps(self):
        self.assertEqual(bizcalc.amount_list("120k,480k,1.9m"), [120000, 480000, 1900000])
        self.assertEqual(bizcalc.parse_step("Own a dog=38%"), ("Own a dog", 0.38, "38%"))
        self.assertEqual(bizcalc.parse_step("visits=12"), ("visits", 12.0, None))
        self.assertEqual(bizcalc.parse_step("a=b=50%")[0], "a=b")
        with self.assertRaises(argparse.ArgumentTypeError):
            bizcalc.parse_step("no equals sign")


class UnitEconomics(unittest.TestCase):
    def test_subscription(self):
        m = bizcalc.unit_model(49, 6, 0.03, 400, 0.03, None, 60, 15000)
        self.assertAlmostEqual(m["contrib"], 41.53, places=2)
        expected_life = (1 - 0.97 ** 60) / 0.03
        self.assertAlmostEqual(m["life"], expected_life)
        self.assertAlmostEqual(m["ltv"], 41.53 * expected_life, places=2)
        self.assertAlmostEqual(m["ltv_uncapped"], 41.53 / 0.03, places=2)
        self.assertAlmostEqual(m["payback"], 400 / 41.53)
        self.assertAlmostEqual(m["breakeven"], 15000 / 41.53)
        self.assertAlmostEqual(m["retained_12"], 0.97 ** 12)

    def test_zero_and_full_churn(self):
        m = bizcalc.unit_model(10, 0, 0, 10, 0.0, None, 60, None)
        self.assertEqual(m["life"], 60)
        self.assertEqual(m["ltv"], 600)
        m = bizcalc.unit_model(10, 0, 0, 10, 1.0, None, 60, None)
        self.assertEqual(m["life"], 1)

    def test_repeat_purchase(self):
        m = bizcalc.unit_model(65, 22, 0.03, 45, None, 1 / 0.65, 60, None)
        self.assertAlmostEqual(m["contrib"], 41.05, places=2)
        self.assertAlmostEqual(m["ltv"], 41.05 / 0.65, places=2)
        self.assertAlmostEqual(m["first_order"], 41.05 - 45, places=2)

    def test_negative_contribution_is_flagged(self):
        m = bizcalc.unit_model(10, 12, 0, 5, None, 3, 60, 1000)
        self.assertLess(m["contrib"], 0)
        self.assertIsNone(m["breakeven"])
        flags = bizcalc.unit_flags(m, "repeat", "Base case")
        self.assertEqual(len(flags), 1)
        self.assertIn("deal-breaker", flags[0])

    def test_cli_subscription_with_stress(self):
        out, code = run("unit", "--price", "49", "--unit-cost", "6", "--variable-pct", "3",
                        "--cac", "400", "--monthly-churn", "3", "--fixed-costs", "15k", "--stress")
        self.assertEqual(code, 0)
        self.assertIn("| LTV : CAC | 2.9x | 1.3x |", out)
        self.assertIn("| CAC payback | 9.6 months | 16.6 months |", out)
        self.assertIn("Downside case", out)
        self.assertIn("362", out)  # paying customers to cover fixed costs

    def test_customers_needed_including_churn_replacement(self):
        m = bizcalc.unit_model(9.99, 1, 0.15, 40, 0.08, None, 60, 8000)
        self.assertAlmostEqual(m["hold_net"], 7.4915 - 0.08 * 40, places=4)
        self.assertAlmostEqual(m["hold_customers"], 8000 / (7.4915 - 3.2), places=2)
        self.assertAlmostEqual(m["hold_new"], m["hold_customers"] * 0.08)
        out, _ = run("unit", "--price", "9.99", "--unit-cost", "1", "--variable-pct", "15", "--cac", "40",
                     "--monthly-churn", "8", "--fixed-costs", "8k", "--stress")
        self.assertIn("| Paying customers needed to cover fixed costs and replace churn | 1,865 | never |", out)
        self.assertIn("| New customers needed every month just to hold that level | 150 | n/a |", out)
        self.assertIn("no customer base size covers the fixed costs", out)

    def test_cli_repeat_rate_and_single_sale(self):
        out, code = run("unit", "--price", "65", "--unit-cost", "22", "--cac", "45", "--repeat-rate", "35")
        self.assertEqual(code, 0)
        self.assertIn("1.54", out)
        out, code = run("unit", "--price", "100", "--unit-cost", "40", "--cac", "30")
        self.assertEqual(code, 0)
        self.assertIn("single sale", out)

    def test_cli_rejects_bad_combinations(self):
        self.assertNotEqual(run("unit", "--price", "10", "--monthly-churn", "3", "--orders", "2")[1], 0)
        self.assertNotEqual(run("unit", "--price", "10", "--orders", "2", "--repeat-rate", "20")[1], 0)
        self.assertNotEqual(run("unit", "--price", "0")[1], 0)
        self.assertNotEqual(run("unit", "--price", "10", "--repeat-rate", "100")[1], 0)
        self.assertNotEqual(run("unit", "--price", "10", "--orders", "0.5")[1], 0)

    def test_small_percentage_warning(self):
        out, _ = run("unit", "--price", "20", "--cac", "10", "--monthly-churn", "0.03")
        self.assertIn("read as 0.03%", out)
        self.assertIn("rerun with 3", out)


class BreakEven(unittest.TestCase):
    def test_values_and_capacity(self):
        out, code = run("breakeven", "--fixed-costs", "28k", "--price", "14", "--unit-cost", "4.5",
                        "--variable-pct", "3", "--capacity", "4500", "--expected", "3000")
        self.assertEqual(code, 0)
        self.assertIn("3,084 units", out)
        self.assertIn("68.5%", out)
        self.assertIn("loses $760", out)

    def test_over_capacity_and_negative_margin(self):
        out, _ = run("breakeven", "--fixed-costs", "10k", "--price", "10", "--unit-cost", "5",
                     "--capacity", "1000")
        self.assertIn("cannot break even", out)
        out, _ = run("breakeven", "--fixed-costs", "10k", "--price", "10", "--unit-cost", "11")
        self.assertIn("no volume ever breaks even", out)


class FunnelAndGrowth(unittest.TestCase):
    def test_funnel(self):
        out, code = run("funnel", "--start", "120k", "--step", "Own a dog=38%", "--step", "Pay=15%",
                        "--step", "Share=10%", "--value-per", "1500", "--result-label", "customers")
        self.assertEqual(code, 0)
        self.assertIn("684 customers", out)
        self.assertIn("$1,026,000", out)

    def test_growth_annual(self):
        out, code = run("growth", "--values", "120k,480k,1.9m,6m", "--period", "year")
        self.assertEqual(code, 0)
        self.assertIn("+300% (4.0x)", out)
        self.assertIn("top-tier venture-backed", out)
        self.assertIn("Year 3 (+296%)", out)

    def test_growth_monthly_and_declines(self):
        out, _ = run("growth", "--values", "10k,12k,15k,18k,22k,27k,33k", "--period", "month")
        self.assertIn("Equivalent annual growth", out)
        self.assertIn("exceptional", out)
        out, _ = run("growth", "--values", "100,90,95", "--count")
        self.assertIn("declines", out)
        self.assertNotIn("$", out.split("Growth check")[1].split("Compound")[0])

    def test_growth_input_errors(self):
        self.assertNotEqual(run("growth", "--values", "100")[1], 0)
        self.assertNotEqual(run("growth", "--values", "1,2,3", "--labels", "a,b")[1], 0)


class Ramp(unittest.TestCase):
    def test_simulation(self):
        rows, be, trough, payback, need = bizcalc.simulate(20000, 5000, 0.12, 0.65, None, 80000, 36)
        self.assertEqual(be, 18)
        self.assertEqual(trough["month"], 17)
        self.assertEqual(payback, 29)
        self.assertAlmostEqual(need, -trough["cum"])
        self.assertAlmostEqual(rows[17]["revenue"], 5000 * 1.12 ** 17)

    def test_profitable_from_month_one(self):
        rows, be, trough, payback, need = bizcalc.simulate(1000, 5000, 0.0, 0.5, None, 10000, 12)
        self.assertEqual(be, 1)
        self.assertEqual(need, 10000)  # only the startup costs
        self.assertEqual(payback, 7)

    def test_never_breaks_even_and_cap(self):
        out, code = run("ramp", "--fixed-costs", "10k", "--start-revenue", "2k", "--growth", "0",
                        "--margin", "50", "--months", "12")
        self.assertEqual(code, 0)
        self.assertIn("not reached within 12 months", out)
        rows, be, *_ = bizcalc.simulate(10000, 2000, 0.5, 0.5, 15000, 0, 24)
        self.assertEqual(max(r["revenue"] for r in rows), 15000)
        self.assertIsNone(be)  # capped at 15k revenue x 50% margin = 7.5k, below 10k fixed costs

    def test_runway_messages(self):
        out, _ = run("ramp", "--fixed-costs", "20k", "--start-revenue", "5k", "--growth", "12",
                     "--margin", "65", "--upfront", "80k", "--cash", "150k")
        self.assertIn("cash runs out in month 5", out)
        out, _ = run("ramp", "--fixed-costs", "20k", "--start-revenue", "5k", "--growth", "12",
                     "--margin", "65", "--upfront", "200k", "--cash", "150k")
        self.assertIn("does not even cover", out)
        out, _ = run("ramp", "--fixed-costs", "20k", "--start-revenue", "5k", "--growth", "12",
                     "--margin", "65", "--upfront", "80k", "--cash", "400k", "--stress")
        self.assertIn("to spare", out)
        self.assertIn("Downside case", out)


class LoanAndInvest(unittest.TestCase):
    def test_classic_mortgage_payment(self):
        self.assertAlmostEqual(bizcalc.monthly_payment(100000, 0.06, 30), 599.55, places=2)
        self.assertAlmostEqual(bizcalc.monthly_payment(1200, 0.0, 1), 100)

    def test_max_principal_inverts_payment(self):
        pmt = bizcalc.monthly_payment(365000, 0.11, 10)
        self.assertAlmostEqual(bizcalc.max_principal(pmt, 0.11, 10), 365000, places=4)

    def test_loan_cli(self):
        out, code = run("loan", "--principal", "365k", "--rate", "11", "--years", "10", "--cash-flow", "70k")
        self.assertEqual(code, 0)
        self.assertIn("$5,028", out)
        self.assertIn("1.16x", out)
        self.assertIn("below the ~1.25x", out)

    def test_irr_and_npv(self):
        self.assertAlmostEqual(bizcalc.irr([-100, 110]), 0.10, places=6)
        r = bizcalc.irr([-1000, 300, 400, 500])
        self.assertAlmostEqual(bizcalc.npv(r, [-1000, 300, 400, 500]), 0, places=4)
        self.assertIsNone(bizcalc.irr([100, 100]))
        self.assertLess(bizcalc.irr([-1000, 100, 100]), 0)

    def test_invest_cli(self):
        out, code = run("invest", "--investment", "425k", "--cash-flows", "60k,60k,60k,60k,60k",
                        "--discount-rate", "12", "--exit-value", "300k")
        self.assertEqual(code, 0)
        self.assertIn("recovered only with the $300,000 exit value", out)
        self.assertIn("IRR: 9.2%", out)
        self.assertIn("Negative NPV", out)
        out, _ = run("invest", "--investment", "100k", "--cash-flows", "40k,40k,40k")
        self.assertIn("2.5 years", out)


class EarlyStageData(unittest.TestCase):
    def test_wilson_interval_matches_reference_values(self):
        lo, hi = bizcalc.wilson(11, 24)
        self.assertAlmostEqual(lo, 0.2789, places=3)
        self.assertAlmostEqual(hi, 0.6492, places=3)
        lo, hi = bizcalc.wilson(0, 10)
        self.assertEqual(lo, 0.0)
        self.assertGreater(hi, 0.25)

    def test_rate_readings(self):
        out, code = run("rate", "--successes", "11", "--trials", "24", "--target", "40")
        self.assertEqual(code, 0)
        self.assertIn("27.9% to 64.9%", out)
        self.assertIn("Inconclusive", out)
        self.assertIn("Very small sample", out)
        out, _ = run("rate", "--successes", "120", "--trials", "200", "--target", "40")
        self.assertIn("Clearly above target", out)
        out, _ = run("rate", "--successes", "40", "--trials", "200", "--target", "40")
        self.assertIn("Clearly below target", out)
        self.assertNotEqual(run("rate", "--successes", "30", "--trials", "20")[1], 0)

    def test_conversion_funnel(self):
        out, code = run("conversion", "--step", "Visitors=4000", "--step", "Sign-ups=320",
                        "--step", "Activated=140", "--step", "Paying=18")
        self.assertEqual(code, 0)
        self.assertIn("| Paying | 18 | 12.9% (8% to 19%) | 0.45% |", out)
        self.assertIn("Biggest drop-off: 'Visitors' -> 'Sign-ups'", out)
        out, _ = run("conversion", "--step", "A=10", "--step", "B=20")
        self.assertIn("larger than", out)
        self.assertNotEqual(run("conversion", "--step", "A=10")[1], 0)

    def test_cohort_weighting_and_readings(self):
        out, code = run("cohort", "--cohort", "Mar=900,410,260,190", "--cohort", "Apr=600,250,150",
                        "--cohort", "May=500,210")
        self.assertEqual(code, 0)
        self.assertIn("| **Average** (weighted) | 2,000 | 44% | 27% | 21% |", out)
        self.assertIn("56% -> 37% -> 23%", out)
        self.assertIn("has not flattened", out)
        self.assertIn("single cohort", out)
        out, _ = run("cohort", "--cohort", "A=100,60,52,49,48", "--percent", "--period", "week")
        self.assertIn("Flattening: the weekly loss has fallen to 2%", out)
        out, _ = run("cohort", "--cohort", "A=100,60,52,49,48", "--percent", "--period", "day")
        # 2% a day is ~47% a month: the same curve that is flattening weekly is still decaying daily
        self.assertIn("has not flattened", out)
        self.assertIn("about 46.6% a month", out)
        out, _ = run("cohort", "--cohort", "Q4=38,35,34,33,33", "--cohort", "Q1=46,43,42,42", "--period", "quarter")
        self.assertIn("Quarter 4", out)
        self.assertIn("Already flat", out)
        self.assertIn("about 0.9% a month", out)
        out, _ = run("cohort", "--cohort", "Jan=20,9")
        self.assertIn("Too early to judge", out)
        self.assertIn("Small cohorts", out)
        self.assertNotEqual(run("cohort", "--cohort", "Bad=0,5")[1], 0)


class Formatting(unittest.TestCase):
    def test_money(self):
        self.assertEqual(bizcalc.money(49), "$49.00")
        self.assertEqual(bizcalc.money(753.18), "$753")
        self.assertEqual(bizcalc.money(-1234.5), "-$1,234")
        self.assertEqual(bizcalc.money(float("nan")), "n/a")
        self.assertEqual(bizcalc.money(math.inf), "unlimited")

    def test_currency_option(self):
        out, _ = run("breakeven", "--fixed-costs", "1000", "--price", "10", "--unit-cost", "5",
                     "--currency", "€")
        self.assertIn("€10.00", out)
        self.assertNotIn("$", out)

    def test_every_command_has_working_example(self):
        import shlex
        for name, example in bizcalc.EXAMPLES.items():
            for line in example.splitlines():
                argv = shlex.split(line)[2:]  # drop "python bizcalc.py"
                out, code = run(*argv)
                self.assertEqual(code, 0, f"example for {name} failed: {line}")
                self.assertTrue(out.startswith("## "), name)


if __name__ == "__main__":
    unittest.main()
