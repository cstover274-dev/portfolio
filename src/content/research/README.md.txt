Write-ups on companies I don't own go here, one Markdown file each, named after the ticker (stx.md).
Each appears in the Research library and gets its own page at /research/<ticker>/.

Settings at the top of the file:

---
ticker: STX
name: "Seagate Technology"
exchange: Nasdaq
sector: "Data storage"        # shown on the page
group: other                  # library filter: energy, aero, software or other
status: passed                # passed or watching
rating: "Sell"                # your call on the stock
reason: "One line on why I passed, shown in the library list."
published: "2026-12-02"
researchAsOf: "Nov 28, 2026"
priceAtResearch: { date: "2026-11-28", price: 0 }
valueRange: { bear: 0, base: 0, bull: 0 }   # optional
points:                        # optional summary bullets
  - "..."
market: "..."                  # the four variant-view lines are optional
think: "..."
rightWhen: "..."
wrongIf: "..."
log:
  - date: "2026-12-02"
    note: "Published."
---

The report text follows, in Markdown. A line like [[chart:stx-cycle]] places a chart from src/charts.
