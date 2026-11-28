"""Structure checks for the business-analyst skill: references resolve, the playbook
index matches the files, and each report reads at most 75% of the pre-split instructions.
Run: python -m unittest discover tests
"""

import pathlib
import re
import statistics
import unittest

SKILL = pathlib.Path(__file__).resolve().parents[1] / "business-analyst"
REFS = SKILL / "references"
PLAYBOOKS = REFS / "business-models"

# Bytes a full report read before Phase 1: SKILL.md plus every reference file (commit 99d5d02).
BASELINE_BYTES = 126_176
TARGET = 0.75

COMMON = ["SKILL.md", "references/evaluation-framework.md", "references/report-template.md",
          "references/financial-analysis.md", "references/red-flags.md", "references/validation-playbook.md",
          "references/stage-evaluation.md", "references/business-models.md"]


def size(rel):
    return (SKILL / rel).stat().st_size


def budget(stage_file, playbooks):
    return sum(size(f) for f in COMMON) + size(stage_file) + sum(size(p) for p in playbooks)


def mentioned_files(path):
    """Backticked *.md / *.py paths mentioned in a file."""
    return set(re.findall(r"`((?:\.\./|references/|scripts/|business-models/)?[\w./-]+\.(?:md|py))`", path.read_text()))


class ReferencesResolve(unittest.TestCase):
    def test_every_mentioned_file_exists(self):
        sources = [SKILL / "SKILL.md"] + sorted(REFS.rglob("*.md"))
        for src in sources:
            for rel in mentioned_files(src):
                if rel.startswith("scripts/") and src.name != "SKILL.md":
                    candidates = [SKILL / rel]
                else:
                    candidates = [src.parent / rel, REFS / rel, SKILL / rel, SKILL / "scripts" / rel]
                self.assertTrue(any(c.exists() for c in candidates), f"{src.relative_to(SKILL)} mentions missing {rel}")

    def test_no_stale_pointers(self):
        stale = [r"stage-evaluation\.md`? sections? \d", r"business-models\.md`? sections? \d",
                 r"sections 5.6", r"command reference at the end", r"section 14 of"]
        for src in [SKILL / "SKILL.md"] + sorted(REFS.rglob("*.md")):
            text = src.read_text()
            for pat in stale:
                self.assertNotRegex(text, pat, f"stale pointer in {src.relative_to(SKILL)}")

    def test_index_matches_playbooks(self):
        index = (REFS / "business-models.md").read_text()
        listed = set(re.findall(r"`business-models/([\w-]+\.md)`", index))
        on_disk = {p.name for p in PLAYBOOKS.glob("*.md")}
        self.assertEqual(listed, on_disk)
        self.assertEqual(len(on_disk), 18)

    def test_each_stage_file_is_complete(self):
        for name in ("stage-planning.md", "stage-mvp.md", "stage-established.md"):
            text = (REFS / name).read_text()
            for heading in ("## How each dimension is scored at this stage", "## The stage dimension:", "## Stage gate:"):
                self.assertIn(heading, text, name)
            self.assertEqual(text.count("| 🟢 Pursue |"), 1, name)

    def test_one_skill_md_and_valid_frontmatter(self):
        self.assertEqual(len(list(SKILL.rglob("SKILL.md"))), 1)
        front = re.match(r"^---\n(.*?)\n---", (SKILL / "SKILL.md").read_text(), re.S).group(1)
        description = re.search(r'^description: "(.*)"$', front, re.M).group(1)
        self.assertLessEqual(len(description), 1024)
        self.assertNotRegex(description, r"[<>]")


class ReadingBudget(unittest.TestCase):
    def test_each_stage_reads_at_most_75_percent(self):
        playbooks = sorted(PLAYBOOKS.glob("*.md"))
        median = statistics.median(p.stat().st_size for p in playbooks)
        largest = max(playbooks, key=lambda p: p.stat().st_size)
        cases = {
            "planning, typical playbook": budget("references/stage-planning.md", []) + median,
            "MVP, typical playbook": budget("references/stage-mvp.md", []) + median,
            "planning, largest playbook + venture check": budget(
                "references/stage-planning.md", [largest.relative_to(SKILL), "references/business-models/venture-scale-check.md"]),
            "acquisition": budget("references/stage-established.md", ["references/business-models/buying-a-business.md"]),
        }
        for name, total in cases.items():
            with self.subTest(name):
                self.assertLessEqual(total / BASELINE_BYTES, TARGET, f"{name}: {total} bytes = {total / BASELINE_BYTES:.0%}")


if __name__ == "__main__":
    unittest.main()
