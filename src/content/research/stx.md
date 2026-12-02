---
ticker: STX
name: "Seagate Technology"
exchange: Nasdaq
sector: "Data storage"
group: other
status: passed
rating: "Underweight, target $370"
reason: "Margins nearly doubled and the price treats them as permanent, but the contracts lock volume, not price, and 2028 pricing is set as supply catches up."
published: "2026-12-02"
asOfNote: "Research and model as of Nov 18, 2026; prices as of the Dec 2, 2026 close unless noted."
priceAtResearch: { date: "2026-11-18", price: 503.50, label: "model price, intraday" }
pricePublished: { date: "2026-12-02", price: 577.38 }
valueRange: { bear: 196, base: 370, bull: 647 }
position: "One Dec 17, 2027 $400 put, bought Nov 17, 2026 (personal, outside the portfolio)"
points:
  - "Seagate’s gross margin has gone from 18.7% (Mar-23) to 57.8% (Sep-26) as AI and cloud demand left hard drives sold out through 2027."
  - "The stock ran to $1,145 and has fallen 50%, but still trades at 12.3x forward earnings that sit at a record."
  - "About 70% of this year’s gross profit growth comes from price, and the contracts set price only through calendar 2027."
  - "TrendForce sees the shortage nearly closing in 2028 (supply +27.6% vs demand +16.2%), and the CY2028 pricing round is being set over the next few quarters."
  - "$370 target, from a DCF exiting at 10x normalized EBITDA on a 28% operating margin; the caveat is that 88% of analysts rate it Buy and estimates are still rising."
facts:
  - label: "Horizon"
    value: "24 to 36 months"
  - label: "Floor (AI bust case)"
    value: "$144"
  - label: "Peer multiples (EV/EBITDA, P/E)"
    value: "$132 to $418; $153 to $462"
  - label: "Market value / enterprise value"
    value: "About $134B / $136B"
  - label: "Street view (TIKR, Nov 18)"
    value: "26 analysts, 88% Buy, no Sells; mean target $1,044.83"
market: "Seagate’s record margins are safe because drives are sold out through 2027 and hyperscalers have signed multi-year agreements. 88% of analysts rate it a Buy."
think: "The contracts lock volume, not price, and the CY2028 pricing round is being set just as supply catches up with demand. Even keeping peak margins through FY2031, I value Seagate at $370, 36% below the Dec 2 price."
rightWhen: "CY2028 contract pricing comes in flat to down per terabyte, customer prepayments stay near $200M, and TrendForce still sees the 2028 shortfall near zero."
wrongIf: "CY2028 pricing rises per terabyte with prepayments above $1B, gross margin stays above 50% through CY2028, or TrendForce pushes the shortfall into 2029."
log:
  - date: "2026-12-02"
    note: "Published at $577.38. Prices updated; model unchanged."
  - date: "2026-11-18"
    note: "Research and model date, $503.50."
  - date: "2026-11-17"
    note: "Bought one Dec 17, 2027 $400 put at $91.80."
---

Seagate's margins have nearly doubled in two years, and the market is
pricing them as permanent. It's right that drives are sold out through
2027, but wrong that the contracts protect the price. They lock in
volume, not pricing, and the CY2028 pricing round is being negotiated
now, just as industry supply is forecast to catch up with demand. Even
if Seagate keeps peak margins through FY2031, the stock is worth about
\$370 once margins settle at a normal cycle level, 36% below today's
price. I expect the stock to stay range-bound through 2027 and drift
lower as 2028 pricing shows up in results. I'll be wrong if gross
margins hold above 50% through 2028 and hyperscalers keep growing
storage faster than the industry adds supply.

## This is a Pricing Cycle, not a Volume Story

Seagate's gross profit is set to double this year and most of that comes
from charging more per exabyte (EB, one million terabytes), not shipping
more of them. Gross profit goes from \$5,559 million in FY2026 to
\$11,600 million expected in FY2027. The increase comes from price,
because hyperscalers and the AI build-out want more drives than the
industry can make. Higher price per EB adds \$4,275 million of the
increase, about 70%, while volume adds \$1,148 million.

[[chart:stx-gp-bridge]]

*Source: FY2026 10-K; my model. Note: \$ millions, FY2026A to FY2027E
(my base case). Data center gross profit split into price per exabyte,
exabyte volume and cost per exabyte; Edge IoT shown separately.*

Seagate has never earned margins like this, and it has never held a peak
margin for long. GAAP gross margin peaked at 29.7% in FY2022, fell to
18.3% in FY2023 and reached 45.6% in FY2026. Management's 2021 long-term
target was 30-33%. Last quarter's non-GAAP margin of 57.8% (September
2026) was about 25 points above the top of that range, and I expect
59.1% for FY2027.

[[chart:stx-margins]]

*Source: Seagate 10-Ks (FY2021–FY2026); my model for FY27–FY31. Note:
GAAP gross margin by fiscal year; dashed gray lines are management's
2021 long-term target of 30–33%. The Base case normalizes after FY31, in
the terminal year (see Valuation).*

The same fixed costs that lifted margins this fast will push them down
just as fast. Because Seagate makes its own heads and media, most of its
costs are fixed (10-K). Operating margin went from negative in March
2023 to 50.7% in September 2026, and underutilization charges cost
Seagate about \$75 million in that March 2023 quarter alone. So, what is
keeping prices this high, and for how long?

## The Contracts Lock Volume, not Price

Seagate’s long term agreements reserve the supply; they don’t lock in
the prices. All of Seagate’s non-cancellable purchase orders are under
one year (10-K). Contract liabilities are only \$188 million against
\$12.2 billion of revenue, so customers have prepaid almost nothing.

**The contracts lock supply, not price**

<table>
<colgroup>
<col style="width: 33%" />
<col style="width: 45%" />
<col style="width: 21%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Term</strong></th>
<th><strong>What Seagate says</strong></th>
<th><strong>Source</strong></th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Supply allocation</td>
<td>Vast majority of nearline exabytes through CY2028; some cloud
agreements through CY2030</td>
<td>FQ1’27 call</td>
</tr>
<tr class="even">
<td>Pricing and configuration</td>
<td>Set through CY2027; CY2028 being finalized “as we move through the
next few quarters”</td>
<td>FQ1’27 call</td>
</tr>
<tr class="odd">
<td>What price locks</td>
<td>“When you get within, say 12 months” of delivery</td>
<td>FQ1’27 call, Q&amp;A</td>
</tr>
<tr class="even">
<td>Non-cancellable purchase order</td>
<td>All under one year</td>
<td>FY2026 10-K</td>
</tr>
<tr class="odd">
<td><p>Customer prepayments</p>
<p>(contract liabilities)</p></td>
<td>$188M (FY26), $182M (Sep-26), vs $12.2B FY26 revenue</td>
<td>FY2026 10-K, FQ1’27 10-Q</td>
</tr>
</tbody>
</table>

*Source: Seagate FQ1 FY2027 earnings call (October 2026), including Q&A;
FY2026 10-K; 10-Q for the quarter ended October 2, 2026. Note: quoted
text is management's wording. Contract liabilities are customer
prepayments on the balance sheet.*

Prices are set through calendar year 2027, and the 2028 round is being
negotiated now. In the FQ1 2027 call, CEO Dave Mosley said Seagate
expects to “begin finalizing configuration and pricing terms” for
calendar 2028 “as we move through the next few quarters.” In Q&A he
added that pricing locks “when you get within, say, 12 months,” and that
“if somebody wasn’t pulling according to the plan, we could pull back.”
Hyperscaler pricing runs about four quarters rolling, and its closest
competitor, WDC, describes the same structure, so it is sector wide.

Seagate’s customers are getting bigger, and they’re the same
hyperscalers that abruptly paused orders in 2019 and 2023. Customer
concentration is rising: Seagate's largest customer grew from 10% of
revenue in 2025 to 14% in 2026, while data centers now make up 81% of
revenue and OEMs take 81% of revenue by channel. Bulls point to
multi-year supply agreements as protection, yet these contracts lock in
volume commitments rather than fixed pricing, meaning when hyperscaler
demand stalls, drive makers are forced to cut prices to clear excess
inventory. During the 2023 downturn, management described “a world where
manufacturers are just trying to convert inventory back to cash as
quickly as they can,” and pricing came under pressure; Seagate announced
a restructuring aimed at about \$200 million of annual savings,
suspended share buybacks, and saw gross debt leverage reach 4.5x before
the recovery began. Pricing power only holds while supply remains tight,
and industry forecasts show that deficit closing in 2028.

[[chart:stx-mix]]

*Source: Seagate FY2026 10-K and 10-Q for the quarter ended October 2,
2026. Note: share of revenue by market; FY25 and FY26 are full fiscal
years, Q1 FY27 is one quarter.*

## Supply Catches Demand in 2028

Industry forecasts show the hard drive shortage nearly closing in 2028.
TrendForce projects a 9.1% shortfall in 2027 shrinking to just 0.3% in
2028, as supply growth (+27.6%) outpaces demand (+16.2%). If supply does
catch up, Seagate could lose the pricing leverage it currently holds
over hyperscalers, which is the risk my bear case models.

That said, Wall Street is sharply divided on how long this tightness
lasts, creating a clear split between my Base and Bull cases. In the
Bull case, Morgan Stanley’s Asia supply-chain checks point to annual
demand growing 40–50% against supply growth of only 30–35%, leaving a
~400 EB deficit through 2028. Furthermore, Morgan Stanley estimates spot
nearline prices at 4–7 cents/GB versus roughly 1.5 cents/GB on legacy
contracts, meaning if that deficit persists, 2028 contract renewals
could reset higher, not lower. However, my Base case leans on TrendForce
and TrendFocus because hyperscaler capex is cyclical and compounded
supply additions eventually overwhelm linear storage digestion: if
nearline supply grows 25% annually over two years (~56% cumulative), it
comfortably overtakes TrendFocus’s projected ~44% shipment expansion
from ~1.8 ZB in 2026 to ~2.6 ZB in 2028. While spot prices prove extreme
near-term tightness, spot premiums usually fade once supply catches up.

**Forecasters disagree on 2028**

| Forecast                               | 2026    | 2027    | 2028              |
|----------------------------------------|---------|---------|-------------------|
| TrendForce HDD shortfall (% of demand) |         | 9.1%    | 0.3%              |
| TrendForce: supply vs demand growth    |         |         | +27.6% vs + 16.2% |
| Morgan Stanley: shortfall (exabytes)   | ~300 EB | ~400 EB | ~400 EB           |
| TrendFocus: nearline shipments         | ~1.8 ZB |         | ~2.6 ZB           |

*Source: TrendForce HDD outlook (Oct 2026, report summary); Morgan
Stanley Asia supply-chain checks; TrendFocus, via a 2026 TDK investor
presentation.*

Every maker says it’s disciplined on factories, and every maker is still
adding exabytes. Seagate targets mid-20% exabyte supply growth, WDC
above 25%, and Toshiba is nearly doubling capacity by FY2027 compared
with FY2025 while aiming for about 30% of industry capacity, up from
about 11%. When Nikkei reported Toshiba’s plan on Oct 2, 2026, Seagate
fell about 10% that day.

Cloud customers have paused twice in five years, and the hints of the
next pause are already showing up in their own calls. In June 2019,
nearline exabytes fell roughly 20% year-over-year, and by March 2023,
Seagate's revenue had dropped to \$1.86 billion at an 18.7% gross
margin. Meanwhile, hyperscalers are actively squeezing more utilization
out of existing hardware: Amazon is extending server useful lives and
Microsoft is monetizing underused capacity. What I’m watching closely on Seagate’s balance sheet is inventory: finished-goods inventory
currently sits at roughly 11 days compared to 25 days ahead of the FY23
downturn, with 68% of total inventory concentrated in work-in-process
(per the Q1 FY27 10-Q). While those levels are healthy today, any sudden
climb in finished-goods days will be the earliest leading indicator that
cloud buyers are slowing orders. None of these hits before 2028, which
is why the stock isn't falling apart yet.

[[chart:stx-fg-days]]

*Source: Seagate 10-Ks (FY2021–FY2026) and 10-Q for the quarter ended
October 2, 2026; my calculations. Note: finished-goods days = finished goods ÷ cost of revenue × days in the period. Q1 FY27 is
hatched because it's a single quarter, not a fiscal year-end.*

## Why it Stays Range Bound Until Then

The downside isn't immediate because 2027 is already spoken for. Pricing
is locked in through CY2027, TrendForce still forecasts a shortfall next
year, and Amazon and Alphabet both guide 2027 capex higher—with UBS
projecting AI capex up 33% to \$1.2 trillion and IDC noting that
capacity, not demand, sets the pace through 2027. The options market is
pricing this exact "range-bound with fat tails" setup: near-term implied
volatility sits around 115%, while January 2028 implied volatility runs
near 73%, implying a wide one-standard-deviation range of roughly \$175
to \$850 (based on Nov 20 option quotes and my \$503.50 research price).

The market already treats this as the peak: estimates keep rising while
the multiple keeps falling. That is what a peak looks like in a
cyclical. At today’s price, the next-12-months P/E is 12.3x on \$47.09 of consensus EPS (Koyfin, Nov 18), while FY2028 consensus EPS rose from \$57.44 to
\$64.33 over the past 30 days. Seagate’s trailing P/E sat around 8-10x
in 2019-20, when margins were normal. Today it sits at 30.0x trailing
earnings but only 12.3x on next year’s, so the market pays a low
multiple for next year’s earnings because it doesn’t expect them to
last.

**At 11.4x forward earnings on Nov 18, the market already pays a pre-AI multiple for peak earnings**

![Seagate price to next-12-months earnings, 2017 to 2026](/files/stx-forward-pe.png)

*Chart: Koyfin. Source: Koyfin, as of Nov 18, 2026. Note: price to next-12-months consensus EPS.
The 2023-24 spike reflects trough earnings, not a high price.*

Most of the shares changed hands above today’s price. Webull estimates
average holder cost at about \$704 as of Nov 18, versus today's
\$577.38, and the stock is down 50% from its \$1,145 high. Public
trading data points the same way: about 533 million shares, more than
twice Seagate’s share count, traded between June 30 and Dec 2 at a
volume-weighted average of about \$751, and 82% of that volume traded
above \$577.38. More funds are leaving than arriving: over the past
month, 933 institutions sold out of Seagate against 348 new holders, and
1,970 cut their positions against 1,490 that added, even though total
shares held rose slightly (Webull, as of November 18). Few are betting
against it, though. Short interest is only about 4% of shares, with
under two days to cover. So, what’s a business with these margins worth
through a full cycle?

## Valuation

I value Seagate with a DCF that exits at 10x normalized EBITDA, because
a multiple on peak earnings only values the company at the peak. To be
clear about where the cycle shows up in this model: my base case
actually maintains ~63% gross margin and ~56% operating margin through
FY31, with GAAP EPS rising to roughly \$71, and takes the cyclical
normalization in the terminal year, whereas the Bear case explicitly
models an earlier 2029 downturn. That terminal year assumes a 28% operating margin, 8 percentage points above the top of management’s own 2021 long-term operating margin target of 15–20% and higher than every year prior to the AI cycle, and a 33% EBITDA margin, meaning the model already gives full
credit for HAMR’s structural margin lift.

The WACC is 12.3%, built from a normalized beta of 1.4, a 5.0% risk-free
rate, and a 5.3% equity risk premium. The 10x exit multiple reflects
Seagate's own valuation in normal-margin years (roughly 8–13x trailing
EV/EBITDA in 2022, per Koyfin) and implies ~5.3% perpetual growth; as a
sanity check, a Gordon Growth terminal value at 2.5% yields \$305.
Summing the discounted explicit cash flows (\$157.0/share), terminal
value (\$221.1/share), and cash (\$7.3/share), then subtracting debt
(\$15.4/share) and leases (\$1.3/share), bridges to \$368.8/share
(\$368.78 exact). Accordingly, my price target is \$370, and I rate the
stock Underweight on a 24–36 month horizon, representing intrinsic fair
value rather than a 12-month trading call.

[[chart:stx-dcf-bridge]]

*Source: my model. Note: \$ per share. Exit-multiple DCF (10x normalized
EBITDA, 12.3% WACC); balance sheet items as of FY2026; price as of the
Dec 2, 2026 close.*

Today’s price needs a multiple the cycle has never paid. To justify the
\$577.38 that it is currently sitting at, the market has to pay about
19x normalized EBITDA, 94% more than the 10x. Every route in the street
reconciliation is far from anything Seagate has delivered: 19.4x
normalized EBITDA, a 76% terminal margin on the Gordon check, or a 0.9%
WACC on the exit method. The \$1,044.83 mean target can’t be reached on
the exit method even at a 0% discount rate; my model tops out at \$599,
only 4% above today's price. My value doesn’t ride on one input. Each
turn of exit multiple moves it about \$22 a share and each point of
terminal margin about \$7 a share, and each point of the WACC moves it
about \$13-14. Even at 12x and a 10.5% WACC, it only reaches \$442. No
case in my sensitivity tables reaches today’s price; the highest is
\$518, from a 45% terminal margin at a 10.5% WACC, a margin Seagate
never reached before the AI cycle.

Seagate’s peers point the same way; peer multiples don’t rescue the
price either. EV / EBITDA implies \$132 to \$418 price and P/E implies
\$153 to \$462, every comp value is below the price, and its closest
competitor, WDC, is the high end. The upside is about 12% while the
downside is 66%, exit Bull of \$647 and an exit Bear of \$196 and the AI
bust at \$144. The Bull case needs about a 69% operating margin by FY31
just to reach \$647. And the options market already prices my base case:
a Jan 2028 \$500 put breaks even near \$362 (Nov 20 quote).

[[chart:stx-valuation]]

*Source: my model; street targets from TIKR (Nov 18); comps from TIKR
and Finviz. Note: bars show low-to-high values per method; the vertical
line is the \$577.38 Dec 2 close.*

## Risk

The biggest risk to my call is that AI infrastructure and inference
demand keep growing. Hyperscale cloud providers need these massive data
lakes for training AI and inference workload. Data center sales now make
up 81% of Seagate’s top line, and some cloud supply agreements already
extend through calendar 2030.

Upward 2028 Contract Resets: If Morgan Stanley’s Asia checks prove right
and spot nearline prices hold at 4–7 cents/GB versus ~1.5 cents/GB on
legacy contracts, 2028 contract renewals could reset higher rather than
lower, extending peak margins well past my base-case timeline.

NAND Shortage Spillover: TrendForce notes that a broader memory crunch
is actively pushing cold-storage workloads away from constrained NAND
flash and onto nearline HDDs, creating incremental demand that could
keep industry supply tight even if hyperscaler capex moderates.

Aggressive Capital Return Support: Under my own base case, Seagate
generates roughly \$7.2 billion in free cash flow in FY27 and \$9.2
billion in FY28, a 5–7% FCF yield on a \$134 billion market cap, with
management targeting ~75% returned to shareholders via buybacks and
dividends, providing a substantial floor for the stock.

HAMR and Mozaic 4 and margin expansion. Seagate leads the transition
into heat assisted magnetic recording with its Mozaic platform. It is
shipping drives of up to 44 terabytes and moving from 3TB to 4TB per
disk cuts cost per terabyte (CFO Gianluca Romano calls it a “major
impact”), which helped push non-GAAP operating margin to a record 50.7%.

Lastly Seagate is just ahead of the curve. Microsoft recently qualified
a joint Seagate and Broadcom solution that pairs HAMR-based Mozaic
drives with Broadcom’s connectivity infrastructure, and it already
deploys HAMR drives. Seagate also plans to begin customer qualification
for the 50TB+ Mozaic 5 drives in late 2027.

Smart money also sits on the other side. Stanley Druckenmiller’s
Duquesne Family Office raised its Seagate stake in the third quarter and
opened a new Western Digital position, according to its 13F for the
quarter ended Sep 30, 2026. As of Sep 30, 2026, Duquesne held 341,790
Seagate shares worth \$315.2 million at quarter-end prices, about \$922
a share versus \$577.38 today. 13F filings run 45 days behind, so the
position may have changed since. Estimates are also still rising. FY2028
consensus EPS rose from \$57.44 to \$64.33 over the past 30 days, with
17 revisions up and one down, and buybacks step up from the March 2027
quarter. Both support the stock for as long as the cycle holds.

Seagate is a supplier of critical data infrastructure within the U.S.,
and because of that it is subject to U.S. export controls from the
Commerce Department’s Bureau of Industry and Security. Some other risks
include:

HAMR yield and ramp execution: Seagate has guided for HAMR to reach roughly 50% of nearline exabyte shipments by the end of 2026.
But any stall would slow Seagate’s growth. Another is external
components cost inflation. Higher prices for externally sourced
components are partly offsetting Seagate’s internal cost declines,
though CFO Gianluca Romano says Seagate builds those costs into pricing
when it has the visibility to. Another is a data center bottleneck: grid
power shortages, transformer delays and local permitting holdups can
push customer drive deliveries out into later quarters. Competitors are
picking up speed: Toshiba is doubling nearline capacity by fiscal 2027
and targeting about 30% of industry capacity over the medium term, which
could hurt Seagate’s pricing power. The biggest long term existential
threat is the high-capacity quad-level-cell (QLC) flash: as 3D NAND
layer counts scale past 300 layers post 2028, SSD cost per terabyte
continues to fall while offering far better power efficiency, plus
physical density and read speeds for AI inference workloads. And lastly,
Seagate’s build-to-order contracts only set pricing through calendar
2027, with most supply allocated through calendar 2028. Once
hyperscalers finish building out initial AI data lakes, storage demand
could shift from rapid expansion to replacement cycles.

## Bottom Line

Seagate is running the best cycle in its history, and today's price
assumes it never ends. My base case is generous: it keeps peak margins
through FY2031 and only brings operating margin down to 28% in the
terminal year, still higher than any year before the AI cycle. Even then
it gets to \$370, 36% below today's price. The stock only clears
\$577.38 if Seagate holds near-record margins permanently, which it has
never done.

The bigger risk is timing. Prices are only set through CY2027, and
TrendForce sees supply catching demand in 2028. If hyperscalers pause
the way they did in 2019 and 2023, my bear case puts the stock at \$196.
That's about 12% upside to my bull case against 66% downside to my bear
case over 24-36 months, so I rate Seagate Underweight.

I expect the stock to stay range-bound until the 2028 pricing round
begins showing up in results. What would change my mind: pricing per
terabyte holding flat or rising backed by real cash prepayments from
hyperscalers, TrendForce pushing the supply deficit back further, or
gross margins staying above 50% through 2028.

**Price update, December 2, 2026:** I locked the research and model on
November 18 at \$503.50. Since then STX closed as low as \$457.01 on Nov
20 and rebounded to \$577.38, 15% above my research price. Nothing in
the thesis or the model has changed: my \$370 value is now 36% below the
price, so the rally only widens the gap. Webull’s estimated average
holder cost was \$690.50 on Nov 23, still above the price.

## Company background

Seagate makes hard drives, and four out of five revenue dollars now come
from cloud and enterprise data centers. In FY2026, revenue was \$12.2
billion, with data center making up 80% and Edge IoT the remaining 20%.
By channel, OEMs take 81%, distributors 13%, and retail 6%. HAMR
(heat-assisted magnetic recording, which uses a laser to briefly heat
the disk so data can be packed more densely) accounts for roughly half
of nearline exabytes exiting CY2026. On the balance sheet, Seagate
retired roughly \$1.2 billion of debt in FQ1’27, reducing gross debt to
\$2.4 billion (per the FQ1 press release).

Management is paid mostly in performance share units (PSUs) that vest
after a three-year performance period. 75% of the payout rides on return
on invested capital, measured each year and averaged over the three
years. The other 25% rides on total shareholder return against a peer
group, which becomes the S&P 500 starting with FY2027 grants. That ties
pay to the cycle. On Seagate’s own definition, ROIC went from 16% in
FY2023 to 146% in FY2026, and the FY2026 grants average FY2026 through
FY2028, the peak years in my model. The annual bonus shows the same
pattern: it paid nothing in FY2024 and the 200% maximum in FY2026. To be
fair, the goals are set high: the FY2023 PSUs averaged 63% ROIC and
still paid only 75% of target. Pay also comes in shares, so management
feels a downturn through the stock.

### Five forces

**Competitive Rivalry:** Moderate. A tight three-player oligopoly
(Seagate, Western Digital, Toshiba). Seagate's HAMR lead shifts rivalry
from price wars to areal-density roadmaps, though Toshiba's capacity
expansion adds medium-term supply risk.

**Threat of New Entrants:** Low. High capital requirements, thousands of
precision mechanics and magnetics patents, decades of firmware IP and
multi-quarter hyperscaler qualification cycles keep new players out.

**Bargaining Power of Buyers:** High. Seagate's largest customer is 14%
of revenue and data centers are 81%, so a handful of cloud hyperscalers
drive most of its sales. In tight supply cycles, pricing power swings
toward Seagate through build-to-order contracts, but during capex
pauses, buyers squeeze pricing hard.

**Bargaining Power of Suppliers:** Moderate. Seagate makes its own
recording heads and media, which limits component bottlenecks. However,
specialized wafer fabrication tools, rare-earth magnets and precision
substrates come from a few concentrated suppliers.

**Threat of Substitutes:** Moderate. Enterprise QLC NAND SSDs compete
for performance-sensitive workloads and become more attractive as NAND
prices fall. HDDs have historically cost 6-7x less per terabyte than
enterprise SSDs (Western Digital; Seagate, citing IDC and TrendFocus),
and the 2026 NAND price spike widened that gap: VDURA's August 2026
index put a 30TB enterprise SSD at 18.6x the price of a nearline hard
drive.

## Financial Summary

**Revenue nearly doubles in two years on my base case**

| Metric               | FY24A   | FY25A   | FY26A    | FY27E    | FY28E    |
|----------------------|---------|---------|----------|----------|----------|
| Revenue (\$M)        | \$6,551 | \$9,097 | \$12,195 | \$19,641 | \$24,983 |
| Gross margin (%)     | 23.4%   | 35.2%   | 45.6%    | 59.1%    | 64.3%    |
| Diluted EPS (\$)     | \$1.58  | \$6.77  | \$13.90  | \$37.30  | \$55.96  |
| Free cash flow (\$M) | \$664   | \$818   | \$3,105  | \$7,168  | \$9,243  |

*Source: FY2026 10-K; my model. Note: GAAP; FY2027E-FY2028E are my base
case.*

**Industry drivers**: AI models require vast repositories of
unstructured data and checkpoints to make calculations and produce the
answers we get from tools like Claude and ChatGPT. While high-speed NAND
flash handles the hot compute tier, nearline HDDs remain the only
economically viable medium to store mass data lakes. Major cloud
providers like AWS, Microsoft, Meta, and Google are the primary buyers
of high capacity nearline drives. This is driving Seagate's revenue and
increasing its margins. These enterprises are retaining old data rather
than deleting it to preserve AI training in the future, turning cold
storage into strategic infrastructure.

**Regulation and Macro**: Seagate’s top line is heavily tethered to the
capital expenditure budget of a handful of mega cap tech companies. Any
digestion phase or macro pull back in cloud Capex would directly impact
order pacing. Data center construction relies heavily on debt and
private credit financing. Tighter credit conditions or elevated interest
rates raise the cost of capital for neoclouds and data center
developers, and may potentially slow infrastructure build out. Grid
bottlenecks at data centers favor Seagate’s high density drives, as
replacing older 16TB-20TB drives with newer 36TB-44TB Mozaic drives
doubles storage capacity within the exact same rack space and power.

**Moat**: Seagate says it is the only hard drive maker with the areal
density to reach 3TB per platter, with 4TB+ and 5TB+ on its roadmap.
Seagate’s Mozaic platform uses HAMR to pack data far more densely on the
same footprint. Exiting 2026, HAMR accounts for about half of Seagate’s
nearline exabyte shipments, with the 44TB Mozaic 4 ramping now and
Mozaic 5 (50TB+) qualifying in late 2027. Higher areal density allows
for Seagate to ship dramatically more exabytes without proportionally
increasing unit production, lowering both Seagate’s manufacturing cost
per terabyte and data centers power and floor space. The Global HDD
market is effectively locked down by three players Seagate, Western
Digital and Toshiba. Decades of accumulated IP, precision manufacturing
and hyperscaler qualification requirements prevent new entrants from
competing.

**Three players, and the smallest wants to triple its share**

| **Competitor**        | **HDD Capacity Share** | **Strategic & Capital allocation Stance**                                                                                                   |
|-----------------------|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Seagate (STX)         | 44%                    | Leading HAMR/Mozaic transition; maintaining disciplined capex focused on areal density over unit growth                                     |
| Western Digital (WDC) | 44%                    | Guiding capex to 4–6% of revenue over five years ("modestly above" for the next two), allocated to head and media rather than unit capacity |
| Toshiba               | 11%                    | Targeting 30% capacity share over the medium term, creating a potential wildcard if it expands aggressively                                 |

*Source: Blocks & Files (Oct 2026), citing Nikkei; WDC FY2026 10-K and
Q1 FY2027 call.*

## Catalyst

| **Catalyst**                 | **Expected timing**      | **Effect on my value**                                                                                                                                                                                | **How I’ll know**                                                                                 |
|------------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| FQ2’27 earnings results      | Late January 2027        | Small on its own. If finished-goods inventory climbs toward 25 days, my value moves toward Bear (\$196)                                                                                               | Early commentary on CY2028 contract negotiations and finished-goods inventory days                |
| Hyperscaler Capex guidance   | Late Jan- Early Feb 2027 | A 2028 cut or more useful-life extensions moves me toward Bear (\$196) or AI bust (\$144). A raise mostly confirms 2027, which is already in my base case                                             | 2027/2028 cloud infrastructure spending updates from Amazon, Microsoft, and Alphabet              |
| CY2028 Contract Finalization | Next several quarters    | The biggest one. About \$19 a share for each 5 points of FY28 price per EB. A reset toward spot prices moves me toward Bull (\$647), and a reset toward historical norms moves me toward Bear (\$196) | Whether new nearline agreements reset lower toward historical norms or higher toward spot rates   |
| Mozaic 5+ Qualification      | Next several quarters    | Small. On-time qualification is already in my base case cost per EB, and a delay costs a few dollars a share                                                                                          | Customer qualification milestones for 50TB+ HAMR drives and next-leg cost-per-terabyte reductions |

## What would Change my Mind

My view is that Seagate is worth less than its price because the market
is paying for peak margins as if they're permanent. These are the
results that would confirm that, raise my value, or make me more
bearish.

| **Signal**               | **Threshold**                                          | **Where I'll read it**                  | **What I'd do**        |
|--------------------------|--------------------------------------------------------|-----------------------------------------|------------------------|
| **Confirms my view**     |                                                        |                                         |                        |
| CY2028 contract pricing  | Flat to down per terabyte                              | Earnings calls, FQ2-FQ4 2027            | Keep Underweight       |
| Customer prepayments     | Still near \$200M                                      | 10-Q contract liabilities note          | Keep Underweight       |
| TrendForce 2028 outlook  | Shortfall still near zero                              | TrendForce releases                     | Keep Underweight       |
| **I'd raise my value**   |                                                        |                                         |                        |
| CY2028 contract pricing  | Up per terabyte, with prepayments above \$1B           | Earnings call, 10-Q                     | Move to Hold           |
| Gross margin             | Above 50% through CY2028                               | Quarterly results                       | Move to Hold           |
| TrendForce 2028 outlook  | Shortfall widens or pushes into 2029                   | TrendForce releases                     | Raise Base toward Bull |
| **I'd lower my value**   |                                                        |                                         |                        |
| Finished-goods inventory | Rises toward 25 days (pre-FY23 level)                  | 10-Q inventory note                     | Lower Base toward Bear |
| Hyperscaler capex        | 2027 or 2028 guide cut, or more useful-life extensions | Amazon, Microsoft, Alphabet, Meta calls | Lower Base toward Bear |
| Competitor supply        | Toshiba or WDC raise exabyte targets again             | Company releases, Nikkei                | Lower Base toward Bear |

## Scenarios

**Upside 12%, downside 66%**

| **Assumptions**                | **AI bust**                                             | **Bear**         | **Base**     | **Bull**      |
|--------------------------------|---------------------------------------------------------|------------------|--------------|---------------|
| FY27 (all cases)               | Exabytes +25%, price per EB +35% (Q1 actual + Q2 guide) |                  |              |               |
| Data center price per EB, FY28 | 0%                                                      | 0%               | +5%          | +5%           |
| Year pricing turns             | FY29                                                    | FY29             | FY29         | FY30 (mild)   |
| Worst year, price per EB       | -30% (FY30)                                             | -30% (FY29)      | -15% (FY29)  | -5% (FY30-31) |
| Worst year, exabyte growth     | -20% (FY30)                                             | -15% (FY29)      | +10% (FY29)  | +20% (FY31)   |
| Underutilization charges       | \$1.2B (FY29-31)                                        | \$700M (FY29-30) | None         | None          |
| Terminal operating margin      | 15%                                                     | 20%              | 28%          | 38%           |
| Exit multiple                  | 10x                                                     | 10x              | 10x          | 10x           |
| **Results**                    |                                                         |                  |              |               |
| FY28 revenue                   | \$24.0B                                                 | \$22.9B          | \$25.0B      | \$26.0B       |
| FY28 non-GAAP EPS              | \$53.47                                                 | \$50.97          | \$57.60      | \$60.91       |
| Value on cash flows, 10x exit  | \$144 (-75%)                                            | \$196 (-66%)     | \$369 (-36%) | \$647 (+12%)  |
| Gordon check, 2.5% growth      | \$127 (-78%)                                            | \$162 (-72%)     | \$305 (-47%) | \$535 (-7%)   |

*Source: my model. Note: values per share from the exit-multiple DCF
(10x); Gordon at 2.5% growth shown as a check. Returns measured from
\$577.38, the Dec 2, 2026 close.*

## Worst Case and Position Plan

**Worst case for my call:** The Bull case at \$647, 12% above \$577.38.
The street's mean target of \$1,044.83 is the extreme, but my model
can't reach it on the exit method even at a 0% discount rate.

**Position:** I own one \$400 put that expires Dec 17, 2027. I won't buy
the stock above my \$370 value.

**Where I'd buy:** Below \$370 the stock is cheap on my base case, but
I'd wait for CY2028 pricing to show up in results before buying, because
the pricing round is the whole question.

**Options expression:** I own one Dec 17, 2027 \$400 put, bought November 17, 2026 for \$91.80 a share. It breaks even at \$308.20, below my \$370 value, so the put is a bet on my bear case, not my base case. At \$370 it loses about \$61.80 a share, and at my \$196 bear value it makes about \$112.20 a share. Max loss is the premium. The risk
is timing: the put expires before 2028 pricing shows up in reported
results, so it needs the market to react to the pricing terms Seagate
gives on its 2027 calls. Other bears are positioned nearby: the Jan 2028
\$500 put has 1,024 contracts of open interest as of Nov 20, far more
than the strikes around it.

**Exit trigger:** I'd drop the Underweight if CY2028 pricing holds flat
or rises with real prepayments, or if gross margin stays above 50%
through CY2028. A rising price alone isn't a reason to change the call.

## Personal Story: The AI party is over

I think the AI stock run of the past few years is ending, even if the
spending isn't yet. The suppliers, NVIDIA, memory and Seagate, are
making record money, but the buyers haven't shown that the spending
earns it back. The market is now trading on headlines: NVIDIA fell
another 14% on Nov 20, then jumped about 33% in early trading on Nov 23
when the board reinstated its CEO. NVIDIA fell about a third, from
\$186.64 on Nov 6 to \$125.53 on Nov 20, then recovered most of it in
one morning on a single board decision. A company of that size doesn't
change that much in two weeks; the market's mood about it did. A market
that swings that hard on one company's leadership is fragile. I'll check
this view on Feb 23, 2027, after the January earnings season. I'm right
if semis lag the S&P 500 and the hyperscalers hold their 2027 capex flat
or cut it. I'm wrong if semis make new highs and capex guides rise
again. Either way, my Seagate call runs 24-36 months and rests on the
2028 pricing reset, not on three months of trading. The whole market is
priced for it, too. US stock market value is about 240% of GDP, the highest it has ever been, according to The Motley Fool in September 2026. That’s against an average of about 88% since 1970 and well above the roughly 200% it reached in the dot-com bubble, a level Buffett called “playing with fire.” That doesn't tell me when a selloff comes. The
indicator first passed 230% in late 2024 and the market kept rising for
two more years. But it tells me how little room there is if AI earnings
disappoint.

*This is my personal research, not investment advice. I own an STX put
option, bought November 17, 2026, and may buy or sell without notice.
Views are my own, not my employer's. Figures come from STX SEC filings
and earnings calls, TrendForce, Koyfin, Webull, Finviz, TIKR and my own
model, and estimates may prove wrong.*
