#!/usr/bin/env python3
"""
report_check.py - audit a business-analysis report before it is delivered.

Standard library only. Reads a Markdown report written with the business-analyst
skill and flags the slips that are easy to miss while writing:

  FAIL  missing template sections, a missing verdict or confidence level, a
        missing or malformed scorecard, a verdict that contradicts the scores,
        and leftover placeholders (TBD, TODO, [insert ...]).
  WARN  executive-summary figures that appear nowhere else in the report, a
        key-numbers table without a basis column, no sources, no assumptions
        register, and verdicts that strain the decision rules.

Usage:
  python report_check.py report.md            # human-readable table
  python report_check.py report.md --json     # machine-readable
  python report_check.py report.md --variant comparison   # full | comparison | brief | auto

Exit code 1 when any FAIL is found, otherwise 0.
"""

import argparse
import json
import math
import re
import sys

# ------------------------------------------------------------------ template

FULL_SECTIONS = [
    ("Executive summary", r"executive summary"),
    ("Business overview and stage", r"overview"),
    ("Problem and customer analysis", r"problem|customer analysis"),
    ("Market analysis", r"market analysis|market size|market sizing"),
    ("Competitive analysis", r"competit"),
    ("Product and MVP assessment", r"product|mvp assessment|solution"),
    ("Traction and validation evidence", r"traction|validation evidence"),
    ("Business model and unit economics", r"unit economics|business model"),
    ("Go-to-market assessment", r"go-to-market|go to market|distribution"),
    ("Operations, team, and execution", r"operations|team"),
    ("Financial analysis", r"financial"),
    ("Risk assessment", r"\brisk"),
    ("SWOT and scorecard", r"swot|scorecard"),
    ("Recommendations and stage-gate decision", r"recommendation"),
    ("Validation plan and milestones", r"validation plan|milestones|due.diligence plan"),
    ("Open questions and data requests", r"open questions|data request"),
    ("Appendix", r"appendix"),
]
COMPARISON_SECTIONS = [
    ("Executive summary", r"executive summary"),
    ("Comparison matrix", r"comparison|matrix"),
    ("Recommendations", r"recommendation"),
    ("Validation plan and milestones", r"validation plan|milestones"),
]
VERDICTS = [  # longest first, so "Pursue with changes" wins over "Pursue"
    ("Pursue with changes", r"pursue with changes"),
    ("Validate before investing", r"validate before investing"),
    ("Rethink / pivot", r"rethink\s*/\s*pivot"),
    ("Don't pursue", r"don['’]t pursue"),
    ("Pursue", r"\bpursue\b"),
]
KILLERS = [r"problem", r"unit economics|business model", r"go-to-market|distribution"]
STAGE_DIMENSION = r"traction|plan quality|track record"
PLACEHOLDERS = r"\bTBD\b|\bTODO\b|\[insert|lorem ipsum|<placeholder|\{\{|\?\?\?|\bXX+%?"

# ------------------------------------------------------------------- parsing

HEADING = re.compile(r"^(#{1,4})\s+(.*\S)\s*$")


def headings(lines):
    """[(line_index, level, text)] for Markdown headings outside code fences."""
    out, fence = [], False
    for i, line in enumerate(lines):
        if line.strip().startswith("```"):
            fence = not fence
            continue
        m = HEADING.match(line)
        if m and not fence:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def section_span(lines, heads, pattern):
    """(start, end) line range of the first level-1/2 heading matching pattern."""
    for idx, (i, level, text) in enumerate(heads):
        if level <= 2 and re.search(pattern, text, re.I):
            end = len(lines)
            for j, lvl, _ in heads[idx + 1:]:
                if lvl <= level:
                    end = j
                    break
            return i, end
    return None


def tables(lines):
    """[(start_line, header_cells, rows)] for pipe tables."""
    out, i = [], 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append((j, [c.strip() for c in lines[j].strip().strip("|").split("|")]))
                j += 1
            out.append((i, header, rows))
            i = j
        else:
            i += 1
    return out


NUM = re.compile(
    r"(?P<cur>[$£€])?\s?(?P<num>\d{1,3}(?:,\d{3})+|\d+)(?P<dec>\.\d+)?\s?(?P<suf>[kKmMbB]\b)?(?P<pct>%)?(?P<mult>\s?[×x](?![a-zA-Z]))?")


def numbers(text):
    """Figures worth cross-checking: money, percentages, multiples, and counts of 100+ (not years)."""
    found = []
    for m in NUM.finditer(text):
        cur, raw, dec, suf, pct_, mult = (m.group("cur"), m.group("num"), m.group("dec") or "",
                                         m.group("suf"), m.group("pct"), m.group("mult"))
        value = float(raw.replace(",", "") + dec)
        decimals = len(dec) - 1 if dec else 0
        scale = {"k": 1e3, "m": 1e6, "b": 1e9}[suf.lower()] if suf else 1
        if cur:
            kind = "money" + cur
        elif pct_:
            kind = "pct"
        elif mult:
            kind = "mult"
        else:
            if dec or suf or value < 100 or (1900 <= value <= 2100 and "," not in raw):
                continue
            kind = "count"
        found.append({"text": m.group(0).strip(), "kind": kind, "value": value * scale,
                      "tol": 0.5 * 10 ** (-decimals) * scale})
    return found


def strip_md(text):
    return re.sub(r"[*_`]", "", text)


# -------------------------------------------------------------------- checks


def check(text, variant="auto"):
    lines = text.splitlines()
    heads = headings(lines)
    results, meta = [], {}

    def add(level, name, detail):
        results.append({"result": level, "check": name, "detail": detail})

    # variant
    if variant == "auto":
        if any(re.search(r"comparison", h, re.I) for _, lvl, h in heads if lvl <= 2) and not any(
                re.search(r"go-to-market", h, re.I) for _, _, h in heads):
            variant = "comparison"
        elif sum(1 for _, lvl, _ in heads if lvl == 2) < 6:
            variant = "brief"
        else:
            variant = "full"
    meta["variant"] = variant

    # header lines
    head_text = "\n".join(lines[:40])
    for label in ("Stage", "Lens"):
        if not re.search(rf"\b{label}:", strip_md(head_text)):
            add("WARN", "Header", f"No '{label}:' line near the top; state the stage and lens.")
    stage_m = re.search(r"Stage:\W*([A-Za-z][^·\n|]*)", strip_md(head_text))
    meta["stage"] = stage_m.group(1).strip() if stage_m else None

    # sections
    required = {"full": FULL_SECTIONS, "comparison": COMPARISON_SECTIONS, "brief": []}[variant]
    missing = [name for name, pat in required
               if not any(re.search(pat, h, re.I) for _, lvl, h in heads if lvl <= 3)]
    if missing:
        add("FAIL", "Sections", "Missing: " + "; ".join(missing))
    elif required:
        add("PASS", "Sections", f"All {len(required)} required sections present.")

    # executive summary: verdict, confidence, decision
    span = section_span(lines, heads, r"executive summary") or section_span(lines, heads, r"verdict")
    exec_text = "\n".join(lines[span[0]:span[1]]) if span else "\n".join(lines[:60])
    plain_exec = strip_md(exec_text)
    verdict_line = next((ln for ln in plain_exec.splitlines() if re.search(r"verdict", ln, re.I)
                         and any(re.search(pat, ln, re.I) for _, pat in VERDICTS)), plain_exec)
    verdict = next((name for name, pat in VERDICTS if re.search(pat, verdict_line, re.I)), None)
    meta["verdict"] = verdict
    if verdict:
        add("PASS", "Verdict", verdict)
    else:
        add("FAIL", "Verdict", "No verdict from the five-level scale in the executive summary.")
    conf = re.search(r"confidence\W{0,8}(high|medium|low)", plain_exec, re.I)
    meta["confidence"] = conf.group(1).capitalize() if conf else None
    if conf:
        add("PASS", "Confidence", meta["confidence"])
    else:
        add("FAIL", "Confidence", "No 'Confidence: High / Medium / Low' in the executive summary.")
    if variant != "brief" and not re.search(r"decision", plain_exec, re.I):
        add("WARN", "Stage-gate decision", "The executive summary doesn't state the decision (build, scale, iterate, buy...).")

    # scorecard
    all_tables = tables(lines)
    score_tables = [t for t in all_tables if any(re.search(r"\bscore", h, re.I) for h in t[1])]
    scores = {}
    if variant == "full" and not score_tables:
        add("FAIL", "Scorecard", "No scorecard table (a 'Score' column) found.")
    for start, header, rows in score_tables[:1]:
        col = next(i for i, h in enumerate(header) if re.search(r"\bscore", h, re.I))
        bad = []
        for line_no, cells in rows:
            if col >= len(cells):
                continue
            dim = strip_md(cells[0])
            m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:/\s*5)?\s*", strip_md(cells[col]))
            if not m or not float(m.group(1)).is_integer() or not 1 <= float(m.group(1)) <= 5:
                bad.append(f"'{dim}' = '{cells[col]}' (line {line_no + 1})")
            else:
                scores[dim] = int(float(m.group(1)))
        if bad:
            add("FAIL", "Scorecard", "Scores must be whole numbers from 1 to 5: " + "; ".join(bad))
        elif variant == "full" and len(rows) != 10:
            add("WARN", "Scorecard", f"{len(rows)} rows; expected the nine core dimensions plus the stage dimension.")
        else:
            add("PASS", "Scorecard", f"{len(scores)} dimensions scored 1-5.")
    meta["scores"] = scores

    # verdict vs scores (decision rules)
    if verdict and scores:
        ones = [d for d, s in scores.items() if s == 1]
        killers_low = [d for d, s in scores.items() if s <= 2 and any(re.search(p, d, re.I) for p in KILLERS)]
        stage_low = [d for d, s in scores.items() if s <= 2 and re.search(STAGE_DIMENSION, d, re.I)]
        if verdict == "Pursue" and ones:
            add("FAIL", "Verdict vs scores", f"'Pursue' with a potential deal-breaker scored 1: {', '.join(ones)}.")
        elif verdict in ("Pursue", "Pursue with changes") and killers_low:
            add("WARN", "Verdict vs scores", f"'{verdict}' while {', '.join(killers_low)} scores 2 or lower; "
                "decision rule 2 allows at best Validate before investing or Rethink / pivot. Explain or revise.")
        elif verdict == "Pursue" and stage_low:
            add("WARN", "Verdict vs scores", f"'Pursue' while the stage dimension ({', '.join(stage_low)}) scores 2 or lower.")
        elif verdict == "Don't pursue" and not any(s <= 2 for s in scores.values()):
            add("WARN", "Verdict vs scores", "'Don't pursue' but no dimension scores 2 or lower; name the deal-breaker.")
        else:
            add("PASS", "Verdict vs scores", "Verdict is consistent with the scorecard's weakest links.")

    # placeholders
    hits = [f"line {i + 1}: {line.strip()[:70]}" for i, line in enumerate(lines)
            if re.search(PLACEHOLDERS, line) and not line.strip().startswith("<!--")]
    if hits:
        add("FAIL", "Placeholders", "Unfinished text: " + " | ".join(hits[:5]))

    # summary figures that appear nowhere else
    if span:
        body = "\n".join(lines[:span[0]] + lines[span[1]:])
        body_nums = numbers(body)
        unsupported = []
        for n in numbers(exec_text):
            if not any(b["kind"] == n["kind"] and abs(b["value"] - n["value"]) <= n["tol"] + 1e-9 for b in body_nums):
                unsupported.append(n["text"])
        unsupported = list(dict.fromkeys(unsupported))
        if unsupported:
            add("WARN", "Summary figures", "Not found anywhere else in the report: " + ", ".join(unsupported)
                + ". Make sure each is computed in its section and matches.")
        else:
            add("PASS", "Summary figures", "Every executive-summary figure also appears in the body.")

        if variant != "brief" and not any(re.search(r"basis|source", h, re.I)
                                          for t in tables(exec_text.splitlines()) for h in t[1]):
            add("WARN", "Labels", "The key-numbers table has no Basis/Source column (provided / researched / estimated).")

    # sources and assumptions
    if variant != "brief":
        if not re.search(r"^#+.*sources|\*\*sources", text, re.I | re.M):
            add("WARN", "Sources", "No Sources section or label found.")
        if variant == "full" and not re.search(r"assumptions register", text, re.I):
            add("WARN", "Assumptions", "No assumptions register found in the appendix.")

    return results, meta


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("report", help="Markdown report file ('-' for stdin)")
    p.add_argument("--variant", choices=["auto", "full", "comparison", "brief"], default="auto")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    a = p.parse_args(argv)
    if a.report == "-":
        text = sys.stdin.read()
    else:
        with open(a.report, encoding="utf-8") as fh:
            text = fh.read()
    results, meta = check(text, a.variant)
    fails = sum(r["result"] == "FAIL" for r in results)
    warns = sum(r["result"] == "WARN" for r in results)
    if a.json:
        print(json.dumps({"meta": meta, "results": results, "fails": fails, "warns": warns}, indent=2,
                         ensure_ascii=False))
    else:
        print(f"## Report check: {a.report}\n")
        print(f"Variant: {meta['variant']} · Stage: {meta.get('stage') or '?'} · Verdict: {meta.get('verdict') or '?'}"
              f" · Confidence: {meta.get('confidence') or '?'}\n")
        print("| Result | Check | Detail |\n|---|---|---|")
        order = {"FAIL": 0, "WARN": 1, "PASS": 2}
        for r in sorted(results, key=lambda r: order[r["result"]]):
            print(f"| {r['result']} | {r['check']} | {r['detail'].replace('|', '/')} |")
        print(f"\n{fails} FAIL, {warns} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
