"""Tests for business-analyst/scripts/report_check.py.

The fixtures are three real reports produced by the skill. Each test seeds one
kind of error into a copy and checks that the checker flags it.
Run: python -m unittest discover tests
"""

import contextlib
import io
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "business-analyst" / "scripts"))
import report_check  # noqa: E402

FIXTURES = sorted((ROOT / "tests" / "fixtures" / "reports").glob("*.md"))


def run_check(text, variant="auto"):
    results, meta = report_check.check(text, variant)
    return results, meta


def flagged(results, level, check):
    return [r for r in results if r["result"] == level and r["check"] == check]


def drop_section(text, heading_words):
    """Remove a level-2 section (heading through the line before the next level-2 heading)."""
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("## ") and heading_words.lower() in l.lower())
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[:start] + lines[end:])


class RealReportsPass(unittest.TestCase):
    def test_fixtures_exist(self):
        self.assertEqual(len(FIXTURES), 3)

    def test_current_reports_have_no_failures(self):
        for path in FIXTURES:
            results, meta = run_check(path.read_text())
            fails = [r for r in results if r["result"] == "FAIL"]
            self.assertEqual(fails, [], f"{path.name}: {fails}")
            self.assertEqual(meta["variant"], "full")
            self.assertIn(meta["confidence"], ("Low", "Medium", "High"))
            self.assertEqual(len(meta["scores"]), 10)

    def test_known_true_positive_in_mvp_report(self):
        # The MVP report's summary quotes "$1,232 at list price" but no section computes it.
        text = (ROOT / "tests/fixtures/reports/mvp-early-traction-review.md").read_text()
        results, _ = run_check(text)
        warn = flagged(results, "WARN", "Summary figures")
        self.assertTrue(warn and "$1,232" in warn[0]["detail"])


class SeededErrorsAreCaught(unittest.TestCase):
    def for_each(self, mutate, level, check, contains=None):
        for path in FIXTURES:
            text = mutate(path.read_text())
            results, _ = run_check(text)
            hits = flagged(results, level, check)
            self.assertTrue(hits, f"{path.name}: expected {level} {check}")
            if contains:
                self.assertIn(contains, hits[0]["detail"], path.name)

    def test_missing_section(self):
        self.for_each(lambda t: drop_section(t, "Risk assessment"), "FAIL", "Sections", "Risk assessment")

    def test_missing_appendix(self):
        self.for_each(lambda t: drop_section(t, "Appendix"), "FAIL", "Sections", "Appendix")

    def test_missing_confidence(self):
        self.for_each(lambda t: re.sub(r"\*\*Confidence:\*\*\s*\w+", "", t, count=1), "FAIL", "Confidence")

    def test_missing_verdict(self):
        def strip_verdict(t):
            for label in ("🔴 Rethink / pivot", "🟠 Validate before investing"):
                t = t.replace(f"**Verdict:** {label}", "**Verdict:**", 1)
            return t
        self.for_each(strip_verdict, "FAIL", "Verdict")

    def test_pursue_contradicting_a_one(self):
        def mutate(t):
            for label in ("🔴 Rethink / pivot", "🟠 Validate before investing"):
                t = t.replace(f"**Verdict:** {label}", "**Verdict:** 🟢 Pursue", 1)
            # force a 1 into the first scorecard row
            return re.sub(r"(\| Problem & demand \| )\d( \|)", r"\g<1>1\2", t, count=1)
        self.for_each(mutate, "FAIL", "Verdict vs scores")

    def test_score_out_of_range(self):
        self.for_each(lambda t: re.sub(r"(\| Problem & demand \| )\d( \|)", r"\g<1>7\2", t, count=1),
                      "FAIL", "Scorecard", "Problem & demand")

    def test_missing_scorecard(self):
        def mutate(t):
            lines = t.splitlines()
            start = next(i for i, l in enumerate(lines) if l.startswith("| Dimension | Score"))
            end = start
            while end < len(lines) and lines[end].startswith("|"):
                end += 1
            return "\n".join(lines[:start] + lines[end:])
        self.for_each(mutate, "FAIL", "Scorecard")

    def test_placeholder(self):
        self.for_each(lambda t: t.replace("## 9. Go-to-market assessment",
                                          "## 9. Go-to-market assessment\n\nCAC by channel: TBD", 1),
                      "FAIL", "Placeholders", "TBD")

    def test_summary_figure_changed(self):
        cases = {"mvp-early-traction-review.md": ("~$880 (~$1,232", "~$980 (~$1,232", "$980"),
                 "ai-meal-planner-app-idea.md": ("~$93 / ~$40", "~$97 / ~$40", "$97"),
                 "saas-business-plan-with-flaws.md": ("~$283k (~$193k", "~$311k (~$193k", "$311k")}
        for path in FIXTURES:
            old, new, expect = cases[path.name]
            text = path.read_text()
            self.assertIn(old, text, path.name)
            results, _ = run_check(text.replace(old, new, 1))
            warn = flagged(results, "WARN", "Summary figures")
            self.assertTrue(warn and expect in warn[0]["detail"], f"{path.name}: {warn}")


class VariantsAndCli(unittest.TestCase):
    BRIEF = ("## Verdict: 🟠 Validate before investing · Confidence: Low\n\nThe idea is plausible but untested.\n\n"
             "**Riskiest assumption:** customers pay $40 a month.\n")

    def test_brief_variant_needs_no_sections(self):
        results, meta = run_check(self.BRIEF)
        self.assertEqual(meta["variant"], "brief")
        self.assertFalse(flagged(results, "FAIL", "Sections"))
        self.assertEqual(meta["verdict"], "Validate before investing")

    def test_pursue_with_changes_is_not_read_as_pursue(self):
        _, meta = run_check(self.BRIEF.replace("🟠 Validate before investing", "🟡 Pursue with changes"))
        self.assertEqual(meta["verdict"], "Pursue with changes")

    def test_comparison_variant(self):
        text = ("# Three ideas: Business Analysis Report\n**Stage:** Planning · **Lens:** Side hustle\n\n"
                "## 1. Executive summary\n**Verdict:** 🟡 Pursue with changes · **Confidence:** Medium · "
                "**Decision:** start tutoring\n\n## 2. Comparison matrix\n\n## 3. Tutoring\n\n## 4. Detailing\n\n"
                "## 5. Print-on-demand\n\n## 6. Recommendations\n\n## 7. Validation plan and milestones\n\n## Sources\n")
        results, meta = run_check(text)
        self.assertEqual(meta["variant"], "comparison")
        self.assertFalse(flagged(results, "FAIL", "Sections"))

    def test_exit_codes(self):
        clean = str(FIXTURES[0])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(report_check.main([clean]), 0)
        broken = ROOT / "tests" / "fixtures" / "_broken.md"
        broken.write_text(drop_section(FIXTURES[0].read_text(), "Financial analysis"))
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(report_check.main([str(broken), "--json"]), 1)
            self.assertIn('"fails": 1', out.getvalue())
        finally:
            broken.unlink()


if __name__ == "__main__":
    unittest.main()
