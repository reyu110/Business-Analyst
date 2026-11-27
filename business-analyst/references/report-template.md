# Analyst Report Template

The standard output of this skill is a complete analyst report in the structure below — the kind of document an independent analyst, investor, or lender would write. Read this file before writing the report.

**Ground rules**
- **Every section appears in every report.** When information is missing, keep the section: say what's missing, state the assumption you used, and add the gap to section 16. A thin section with honest assumptions is more useful than a missing one.
- **Detailed is not padded.** Make each point once, in the section where it belongs, and refer back rather than repeating. Depth comes from specifics — names, numbers, mechanisms, sources — not from length.
- **Stage-aware.** Sections 6, 7, 11, and 14 change with the stage (planning, MVP, or growth); the variants are noted below. See `stage-evaluation.md`.
- **Numbers in tables.** Label every input as *provided*, *researched* (with a source), or *estimated*.
- **Length follows the material.** Typically 3,000–6,000 words. A one-line idea produces a shorter, assumption-heavy report; a full plan or an MVP with data produces a longer one.

## Contents
- Header
- 1. Executive summary
- 2. Business overview and stage
- 3. Problem and customer analysis
- 4. Market analysis
- 5. Competitive analysis
- 6. Product and MVP assessment
- 7. Traction and validation evidence
- 8. Business model and unit economics
- 9. Go-to-market assessment
- 10. Operations, team, and execution
- 11. Financial analysis
- 12. Risk assessment
- 13. SWOT and scorecard
- 14. Recommendations and stage-gate decision
- 15. Validation plan and milestones
- 16. Open questions and data requests
- Appendix: assumptions register, calculations, sources, methodology

---

## Header

```markdown
# [Business name or one-line description]: Business Analysis Report

**Stage:** [Planning / MVP / Growth / Established — acquisition] · **Lens:** [venture-scale / profitable small business / side hustle / acquisition / ...] · **Date:** [today]
**Based on:** [what the person provided — e.g. "a one-paragraph description", "a 12-page business plan", "MVP metrics through June"] and [research performed — e.g. "web research on competitors and pricing, November 2026"]
```

## 1. Executive summary

Many readers stop here, so it must stand on its own.

- **Verdict:** emoji + label · **Confidence:** High / Medium / Low · **Decision:** the stage-gate answer in plain words (Planning: "Build the MVP? Not yet — validate X first"; MVP: "Iterate — focus on restaurants before raising"; Acquisition: "Buy only at ≤$X with a 10-year lease").
- **Bottom line:** 4–6 sentences — is it a good opportunity, for whom, under what conditions, the biggest strength, and the biggest risk or deal-breaker.
- **Key numbers:** a table of the 5–8 most decisive figures, each marked provided, researched, or estimated.
  - Planning: serviceable market, price, contribution margin, assumed LTV:CAC, break-even volume, capital needed vs. available.
  - MVP: paying customers (arm's-length vs. friendly), revenue or MRR, retention at the latest mature point, PMF score with its range, CAC (actual or unknown), burn and runway.
  - Acquisition: price multiple, verified vs. claimed earnings, debt coverage, cash left for the owner.
- **What has to be true:** the 3–5 assumptions the business depends on, each marked ✅ Supported, ❓ Unproven, or ⚠️ Doubtful, with one line of reasoning.
- **Top strengths and top risks:** three each, one line each.

## 2. Business overview and stage

- **The idea at its best:** the steelmanned version — who it's for, the job it does, why they'd choose it, how it makes money.
- **How it makes money:** who pays, for what, how much, how often.
- **Stage assessment:** which stage and why; the highest rung reached on the evidence ladder; what has been built and what has been tested.
- **The founder's position:** goals, experience, capital, time, and constraints; the lens this implies.
- **Assumptions made for this report**, listed.

## 3. Problem and customer analysis

- **Target customer and beachhead:** a specific first segment, with a short profile (who, where, situation, budget, decision-maker).
- **Problem severity:** frequency, urgency, cost of the problem today; current alternatives and what customers spend on them.
- **Buyer vs. user:** who decides, who pays, who uses; what the purchase process looks like.
- **Demand evidence:** what exists, rated on the evidence ladder; what's missing.

## 4. Market analysis

- **Market size:** a bottom-up TAM / SAM / SOM table, with every factor sourced, plus a top-down cross-check. Explain what the obtainable share is constrained by (acquisition capacity, physical capacity, competition).
- **Trends and timing:** growth, drivers, and the "why now" (or why not now).
- **Market structure:** a brief read on the forces that shape profits here — buyer power, supplier power, substitutes, new entrants, rivalry — covering only the forces that matter for this business.
- **Venture lens only:** the "five ways to $100M" check from `business-models.md`.

## 5. Competitive analysis

- **Competitor table:** name · type (direct, indirect, substitute, status quo) · what they offer · pricing · strengths · weaknesses. Research-backed and cited where possible; never invent competitors.
- **Positioning:** where this business can win and where it can't; what customers complain about in competitors' reviews.
- **Defensibility:** what protects the business once it works, and how that changes over time.
- **Likely competitive response:** what the strongest incumbent does when this starts working.

## 6. Product and MVP assessment

- **Value proposition:** how much better than the alternatives, on which attributes, and for whom.
- **Planning stage:** critique the planned product and MVP — does it test the riskiest assumption? Is it minimal? Could a concierge, no-code, or pre-sale version test it for less? Are success metrics and thresholds defined?
- **MVP stage:** what was built; whether it tests the right assumption; what users actually do with it (core vs. side features); whether product quality confounds the signal; how fast the team iterates.
- **Growth stage:** product gaps versus customer needs, roadmap focus, scalability and technical debt.

## 7. Traction and validation evidence

- **Planning stage:** validation work done so far (interviews, waitlists, letters of intent, pre-sales), each rated on the evidence ladder. Summarize the assumption register here (the full register goes in the appendix) — highlight the assumptions rated *Implausible* or *High impact / no evidence*.
- **MVP stage:** a metrics dashboard covering acquisition, activation, retention, revenue, and referral, comparing actuals with the plan and with benchmarks. Include the cohort retention table and what it shows, the funnel with its biggest drop-off, PMF evidence with sample sizes and ranges, a segment breakdown, data-quality caveats (vanity metrics, friendly or discounted customers, young cohorts, small samples), and qualitative signals.
- **Growth / established:** revenue history, cohort and customer retention, channel performance, concentration.

## 8. Business model and unit economics

- **Revenue model and pricing:** how pricing compares with alternatives and with evidence of willingness to pay; pricing risks and opportunities.
- **Unit economics table:** contribution margin, CAC, LTV, LTV:CAC, payback — base and downside — marking which inputs are observed and which assumed.
- **Sensitivity:** which one or two inputs move the economics most.
- Where relevant: customers needed to cover fixed costs *including* replacing churn.

## 9. Go-to-market assessment

- **Channels:** each planned or tested channel with expected or actual CAC, and how well the sales motion fits the price.
- **Path to the first 10, 100, and 1,000 customers:** concrete and realistic.
- **Sales cycle and buying process** (B2B), or the conversion path (consumer).
- **Distribution advantages or gaps:** the founder's audience, network, partners, or the lack of them.

## 10. Operations, team, and execution

- **Operational requirements:** suppliers, staffing, technology, facilities, licenses and permits, and the operational risks they create.
- **Team and founder fit:** relevant strengths, gaps, and how to fill them (hire, partner, advisor, learn).
- **Timeline realism:** are the milestones achievable with these resources?

## 11. Financial analysis

- **Startup costs or use of funds:** what's planned and what's missing.
- **Review of the person's projections** (if provided): findings from the sanity-check list in `financial-analysis.md`, with corrected figures.
- **Analyst's base case:** a simple 12–36-month projection or cash ramp built from drivers, clearly labeled as an estimate.
- **Break-even:** volume and timing, as a share of realistic capacity or demand.
- **Capital and runway:** capital needed to reach break-even or the next milestone (with a buffer) versus capital available.
- **Scenario analysis:** a downside / base / upside table — key assumptions in each and the resulting revenue, break-even timing, capital needed, and owner or investor outcome.
- **Returns:** owner economics (small business, side hustle), investor returns (venture), or deal returns (acquisition).
- **Funding fit:** which funding routes suit this business at this stage (bootstrapping, customer revenue, small-business loans, grants, angels, venture capital) and which don't.
- **MVP stage:** current burn and runway to the next proof point; whether to raise now, raise less, or extend runway.

## 12. Risk assessment

- **Risk matrix:**

| Risk | Likelihood (L/M/H) | Impact (L/M/H) | Fatal or fixable | Mitigation |
|---|---|---|---|---|

- **Pre-mortem:** the three most likely stories of how it fails within 18 months.
- **Regulatory and legal checklist:** licenses, permits, compliance, contracts, IP, and employment issues specific to this business and location.

## 13. SWOT and scorecard

- **SWOT:** a 2×2 table (strengths and weaknesses internal; opportunities and threats external), each item specific.
- **Scorecard:** the nine core dimensions plus the stage dimension (`stage-evaluation.md` section 6), each with a 1–5 score and a one-line reason. Then one or two lines on which weakest links drive the verdict. Never average the scores into an overall number.

## 14. Recommendations and stage-gate decision

- **The decision:** restate the verdict and the stage-gate decision with its conditions (e.g., "Build the MVP once 15 of 20 interviewees confirm the problem and 10 pre-order").
- **Prioritized recommendations:** what to change, why, and the expected effect — most important first.
- **Pivot options**, if relevant, naming the pivot type.
- **What would change the verdict:** the specific evidence that would move it up or down.

## 15. Validation plan and milestones

- **Experiments table:**

| # | Assumption tested | Test | Success threshold (set in advance) | Cost | Time |
|---|---|---|---|---|---|

- **30 / 60 / 90-day plan:** concrete actions by period.
- **Milestones to reach the next stage:** the evidence that unlocks the next investment (e.g., planning → MVP: problem confirmed and pre-orders; MVP → scale: flattening retention, PMF ≥ 40% on an adequate sample, a repeatable channel).
- **Kill criteria:** results that mean stop or pivot, with a decision date.

## 16. Open questions and data requests

- **Questions that would change the assessment**, each with a line on why it matters.
- **Data requested:** the specific documents or numbers that would raise confidence (MVP: cohort data, funnel counts, revenue by customer, CAC by channel; acquisition: tax returns, bank statements, lease, equipment list).

## Appendix

- **A. Assumptions register:** every input — value, source (provided / researched / estimated), confidence. At the planning stage, this is the full assumption register from `stage-evaluation.md`.
- **B. Calculations:** the `bizcalc.py` tables or formulas used, so anyone can check or rerun them.
- **C. Sources:** links for every researched fact.
- **D. Methodology:** a short paragraph on how the evaluation works — stage-appropriate evidence, 1–5 scoring anchors, deal-breakers before averages, and confidence based on evidence quality.

---

## Variants

**Comparison of several ideas.** Use the same header, then: (1) an executive summary with a ranking and a recommendation *for this person's goals and constraints*; (2) a comparison matrix — ideas as columns; stage, market, unit economics, capital needed, founder fit, key risk, verdict as rows; (3) a condensed analysis of each idea covering sections 3–12 in a few paragraphs and tables each; (4) the full sections 14–16 for the recommended idea. Offer a full report on any other option.

**Explicit request for brevity** ("quick take", "TL;DR", "in a few lines"). Give the executive summary (section 1) plus the riskiest assumption and how to test it, then offer the full report.

**A narrow question** ("how should I price this?"). Answer it directly with the relevant analysis, flag any serious red flag you noticed, and offer the full report.
