---
slug: gold-short-dec-2026
title: "Short micro gold futures"
market: "Gold"
instrument: "Micro Gold futures, Feb 2027 (MGCG7)"
contractSpec: "10 oz, $10 per point"
direction: "Short"
account: simulated                       # real or simulated
accountNote: "CME Institute Trading Challenge, virtual account"
written: "2026-12-15"
writtenNote: "at entry"
status: closed                           # open or closed
entry: { date: "2026-12-15", price: 3724.8, fill: 3725.4, note: "limit order, filled 12:20 PM ET" }
stop: 3770.0
stopMoved: { date: "2026-12-16", price: 3755.0 }
target: 3557.0
perPoint: 10                             # dollars per point, per contract
riskPctAccount: 1.8
summary: "Gold’s bounce has run out of buyers: four stalls at the 50% retracement, a failed breakout on CPI day, and old support at 3,720 now capping price."
wrongIf: "Gold trades to 3,770, above the Dec 11 high of 3,763. Then the “capped under 3,720” read is wrong."
exitPlan: "The bracket closes the trade at 3,770 or 3,557. The challenge ends Dec 18 at 4 PM CT and the account is scored on its value then, so the target may not be reached in time."
exit: { date: "2026-12-16", price: 3674.4, note: "buy limit at the ask, 4:12 PM ET" }   # the result per contract is worked out from this and the entry fill
held: "About 28 hours"
resultNote: "Closed by hand on Dec 16, before the 3,557 target. I took the profit on instinct after gold bounced off its morning low; the plan had no rule for taking profits early."
log:
  - date: "2026-12-17"
    note: "Posted here with the result and my 1-hour charts from Dec 17. Position size removed, and the CPI consensus corrected: core was expected at +0.2%, not +0.3%."
  - date: "2026-12-16"
    note: "Closed at 3,674.4 (4:12 PM ET): +51.0 points per contract, +1.14R."
  - date: "2026-12-16"
    note: "Moved the stop from 3,770 to 3,755."
  - date: "2026-12-15"
    note: "Entered short at 3,725.4 (12:20 PM ET) and wrote this note."
---

## Result

*Added after the close. Everything below this section is as written at entry on Dec 15.*

I closed the short on Dec 16 for +51.0 points per contract ($510), about +1.14R, before it reached the 3,557 target.

| Item | Detail |
|---|---|
| Entry fill | Sold at 3,725.4, Dec 15, 12:20 PM ET |
| Exit fill | Bought at 3,674.4, Dec 16, 4:12 PM ET, with a buy limit at the ask |
| Result | 51.0 points × $10 = +$510 per contract |
| Risk and R | 44.6 points ($446 per contract) to the original 3,770 stop at the actual fill, so +1.14R |
| Stop | Moved from 3,770 to 3,755 on Dec 16 |
| Time held | About 28 hours |
| Exit orders | The 3,755 stop and 3,557 target were cancelled; no orders left working |

**Why I closed early.** I closed on instinct to lock in the profit, because gold has been very volatile this month, with the Fed, the inflation data and the US-China talks all moving it. At the morning low near 3,633 I was up about 92 points a contract, but by the afternoon gold had bounced about 41 points and I’d given back close to half of it.

**What I’d do differently.** My first instinct was to take profit sooner and watch the trade more closely. The math argues against that: winning at +1.14R needs about a 47% win rate to break even, versus about 21% at the planned 3.7 to 1. Next time I’ll set the profit-taking rule before I enter: close half at +1R, move the stop to break-even on the rest, and add a time exit when a deadline is close.

[![RSI and ADX with DI on a 1-hour chart of micro gold futures](/files/gold-short-1h-indicators.png)](/files/gold-short-1h-indicators.png)

*RSI and ADX/DI on the same 1-hour chart, taken Dec 17. On the morning of Dec 16, DI- jumped to about 35 with DI+ near 7, ADX climbed to about 50 and RSI dipped under 30: a strong but stretched down move. ADX peaked around midday and was turning down when I closed. By Dec 17, ADX was back near 13 and DI+ had crossed above DI-. Click the chart for full size.*

## The pitch

I’m short micro gold futures (MGCG7) at about 3,725, betting gold’s bounce has run out of buyers.

Gold stalled four times at its 50% retracement (3,806), then failed a breakout on CPI day and fell back below 3,720. That old support is now capping price. On the macro side, CPI and PPI both showed sticky core inflation, which keeps interest rates high, and high rates hurt a metal that pays no interest.

My stop is 3,770, above Friday’s high, where this read is wrong. I’m risking 1.8% of the account to make about 6.7% at 3,557, about 3.7 to 1.

## Technical case

Gold is in a downtrend that has failed at every rally since Dec 7, and the level it just broke (3,720) is now acting as resistance.

On the daily chart, the Fibonacci is drawn on the last down swing, 4,158.7 to 3,453.6: 50% at 3,806.1 and 38.2% at 3,722.9. My resistance zone R1 runs 3,720 to 3,836, and support runs 3,441 to 3,557. Price sits below both the 50-day and 200-day moving averages (about 3,977 and 4,377 on Dec 7), and DI- is above DI+.

[![1-hour chart of micro gold futures with Fibonacci levels and ATR zone edges](/files/gold-short-1h-chart.png)](/files/gold-short-1h-chart.png)

*My 1-hour chart, taken Dec 17. The labeled lines are my Fibonacci levels; the boxed prices on the right are my ATR zone edges. Everything after Dec 15 happened after I entered. The swing high at 4,158.7 (Nov 9) is off the left edge. Click the chart for full size.*

| Date | What gold did | What it showed |
|---|---|---|
| Dec 15 | Chopped 3,693 to 3,735 around 3,720 | Old support now caps price |
| Dec 11 | Bounced to 3,763, never reached 3,806 | Weaker rally, a lower high |
| Dec 10 (CPI) | Spiked to 3,857, then fell to about 3,705 | Failed breakout; broke R1’s floor at 3,720 |
| Dec 9 (Fed) | Spiked to about 3,880, rejected near 3,870 | Sellers waiting above |
| Dec 7 to 10 | Failed to hold above 3,806 (the 50%) four times; the spikes above it reversed | Sellers defending the 50% |

The pattern is lower highs (3,880, 3,857, 3,763) and broken levels. Old support turning into resistance is the classic polarity setup: sellers who missed the break sell the retest.

### Fibonacci

The swing is the last completed down move, from the high of 4,158.7 on Nov 9 to the low of 3,453.6 on Nov 25, a 705.1-point drop. Because it’s a down move, I anchored the high first and then the low, so the levels show the bounce back up. I anchored on the wicks using the magnet tool. A quick self-check: nothing should have traded above the high or below the low since. If it had, the swing wouldn’t be complete and the anchors would be wrong.

The retracement levels are the low plus a percentage of the 705.1-point drop: 38.2% is 3,722.9, 50% is 3,806.1 and 61.8% is 3,889.4. The chart also shows the 23.6% level, but I don’t trade off it or the 78.6%, because the course I’m following doesn’t use them.

Gold bounced off the low and moved up through 38.2%. It stalled at the 50% level (3,806) on four separate occasions between Dec 7 and Dec 10. The Fed spike reached 3,880, just short of the 61.8%, and couldn’t carry through. Neither could the CPI spike to 3,857. Gold then dropped back below 38.2%. That level is now above price, and that’s where I shorted.

My testing of 449 swings in my Fibonacci notes found the only real edge in downtrend bounces to the 50-61.8% zone, and even that edge was borderline. Fibs are zones to watch, not signals. The confirmation came from four rejections, a failed breakout and my ATR zones sitting right on the Fibs: R1 (3,720 to 3,836) holds both the 38.2% and the 50%, and R2 (3,870 to 3,988) holds the 61.8%.

I’d redraw the Fib on a daily close below 3,453.6, a new low that would extend the swing. A close above 4,158.7 would mean the downtrend is over.

## Macro case

This month’s inflation data points to rates staying high, a headwind for gold because it pays no interest while bonds do.

- **Fed (Dec 9):** a 25 bp hike was close to fully priced in going into the meeting. Gold spiked after the decision and was sold back down.
- **CPI (Dec 10):** core rose 0.2%, in line with forecasts, but it was up 2.9% from a year earlier against 2.8% expected, and services (+0.3%) and shelter (+0.4%) stayed sticky. Markets reversed within 15 minutes and traded it as hawkish; gold failed its breakout and SPY closed down 2.9%.
- **PPI (Dec 15):** the headline fell 0.1%, about as expected, but core excluding food, energy and trade rose 0.4%, so price pressure is still in the pipeline.

**Counterpoints.** Treasury yields fell on Dec 15 and oil was down about 2% on Gulf supply recovering, which eases inflation fears and supports gold. The Trump-Xi dinner that night (the US-China trade truce expires Jan 10) could move gold sharply in either direction.

## Risk management

The stop sits where the chart says the idea is wrong, and the position size keeps that stop under 2% of the account.

[[chart:gold-levels]]

- **Stop at 3,770:** above Friday’s 3,763 high (Dec 11). If gold trades there, the “capped under 3,720” read is wrong.
- **2% rule:** 1.8% of the account at risk, under the 2% cap.
- **10% margin rule:** 9.8% of the account committed as margin, under the 10% cap. This is the only gold position.
- **Why micros:** full-size gold (GC) is $100 per point, so a 45-point stop costs $4,500 per contract, more than the 2% cap allows. Micro gold, at $10 per point, lets the stop sit at the chart level.
- **Why enter at 3,725 instead of waiting for 3,790 to 3,806:** the challenge ends in three trading days, and the better entry may never come. I entered earlier with a tighter stop and the same risk cap: a lower win rate, a bigger payoff.
- **Expectation:** the break-even win rate at 3.7 to 1 is about 21%. At a 35% win rate, (0.35 × 3.7) − (0.65 × 1) = +0.65R.
- **Orders:** stop and target attached as a GTC bracket at entry, confirmed in Working.

## What I’m watching

The trade is wrong if gold trades to 3,770. Until then, three things decide it.

- **The Trump-Xi dinner (Dec 15):** the biggest near-term risk to the position, in either direction.
- **Yields and the dollar:** falling yields help gold. If ZN keeps rising, the macro case weakens.
- **Time:** the challenge ends Dec 18 at 4 PM CT. The target may not be reached by then, and the account is scored on its value at the end.

## Process lessons from this week

- **Check every order after placing it.** An earlier 3,728 short was cancelled because it was set to regular hours only, so it missed the overnight move. Now every order gets checked in Working.
- **Wait for the daily close.** On Dec 15, copper poked above 5.40 for a few minutes and fell straight back. Entering the day after a close beyond a level, not on an intraday poke, avoided that.
- **Size to the rule, even on winners.** Two earlier futures trades broke the 2% rule: a silver short with no stop, which lost 1.8% of the account, and a gold long with a stop risking 2.1%, which won 2.6%. This trade is sized to the rule.

*Simulated trade in a CME Institute Trading Challenge virtual account; no real money was at risk. Not investment advice.*
