# Restaurants, cafés, and food businesses

*Benchmarks here are rough rules of thumb; see the note in `../business-models.md`.*

**Economics:** high fixed costs (rent, labor, equipment), thin margins, capacity-constrained revenue.

**Metrics and rough benchmarks:**
- Food and beverage cost roughly 28–35% of sales; labor roughly 25–35%; together ("prime cost") ideally at or below ~60–65%.
- Occupancy (rent and related costs) ideally around 6–10% of sales.
- Net profit margins are thin — commonly low-to-mid single digits for full-service restaurants, somewhat higher for well-run quick-service.
- Capacity math: seats × turns per service × average check × services per week (or, for a café, transactions per hour × average ticket × open hours). Check break-even as a share of realistic capacity (`bizcalc.py breakeven --capacity`).
- Startup costs range from tens of thousands of dollars (a small café in a second-generation space with existing kitchen infrastructure) to $1M+ for a full build-out. Plus several months of operating reserves.
- Failure risk is above average, but the famous "90% fail in year one" is a myth; a well-known study of independent restaurants (Parsa et al., 2005) found about a quarter closed in their first year.

**What usually kills it:** undercapitalization; the wrong location or a lease with a long term and personal guarantee; rent too high for the sales the site can produce; labor shortages; owner burnout; margins too thin to absorb a bad quarter.

**Food trucks:** lower startup cost, but permits, commissary requirements, parking/location rights, weather, and event dependence. **Packaged food (CPG):** retailers commonly keep roughly 25–50% of the shelf price and distributors another 15–30% of theirs, before promotions and slotting fees — brands often net under half the shelf price. Co-packer minimums and shelf life add risk.

**Ask:** Has the concept been tested (pop-ups, farmers markets, catering, a market stall)? What does the lease require? What sales per day does break-even need, and what do comparable places nearby actually do?
