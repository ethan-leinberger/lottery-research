# Findings Log

Running record of conclusions, including the ones that overturned earlier claims.

---

## 2026-08-19 — Cash 5 result, scratch-off volume math, digital instants

### The 50-ticket Cash 5 set was played. Result: $29 on $50.

Three of the five drawn numbers fell in the 32–43 core pool (the k=3 branch,
15.2% likely). `check_draw.py` enumerates all 962,598 possible draws against
the exact 50-ticket portfolio:

| | All draws | Given k=3 in pool |
|---|---|---|
| Mean payout | $21.97 | $61.37 |
| Median payout | $2 | $23 |
| P(break even ≥ $50) | 1.34% | 1.17% |
| P(win $0) | 29.5% | 0% |

$29 landed at the **87th percentile of the k=3 branch** — a good outcome for
that branch, and still a $21 loss. The k=3 mean of $61 is skewed by the rare
hybrid-ticket jackpot case; the median of $23 is the honest center.

**The covering design does not change EV.** Mean payout is $21.97 on 50
tickets = $0.4394 per ticket, which is the per-ticket EV of *any* 50 distinct
Cash 5 tickets. The orbit construction reshapes the distribution — it is why
P(win $0) is 0% once k≥2 — but moves variance, not expectation. Confirms
finding #1 of the original research.

### `odds_bottom` in `scratch_ev_analysis.py` is being used correctly

Earlier concern: the field might be a game's *overall* odds rather than the
bottom tier's own odds, which would undercount print runs and overstate EV.

Resolved — it is bottom-tier odds. For #917, that reading implies a 77.5%
original payout and 1-in-3.2 overall odds, both normal for a $20 NC game.
Reading it as overall odds implies a 27% payout, which no lottery does.

### Scratch ranking flips depending on whether you count top prizes

| Game | Price | With jackpot | Ex-jackpot | % run left |
|---|---|---|---|---|
| $2M Diamond Deluxe #917 | $20 | **89.6%** | 65.9% | 13.8% |
| $5M Ultimate #876 | $30 | 84.4% | **73.0%** | 26.2% |
| 500X The Cash #32 | $50 | 84.1% | 76.0% | 75.9% |
| 200X The Cash #24 | $30 | 80.9% | — | — |
| Supreme 7s #940 | $30 | 79.1% | — | — |
| Double Your Money #10 | $5 | 60.3% | — | — |
| Jurassic Park #6 | $5 | 42.3% | — | — |

#917's 89.6% rests entirely on 2 remaining $2M prizes in ~845,000 tickets.
Strip them out and it is the *worst* of the top three. Hard skips: **#10 and
#6** — all top prizes gone, so 42–60% with zero upside.

**#917 flips +EV when remaining tickets drop below ~586,400** (from 845,053),
provided both $2M prizes stay unclaimed. Needs 31% more of the run sold before
the game ends **Sep 4, 2026**. Unlikely, but it is a checkable trigger.

### Volume never helps in a sub-100% game

`scratch_volume_analysis.py`, 40,000-trial simulation on #917's real pool:

| Tickets | Spend | P(profit) | Median |
|---|---|---|---|
| 1 | $20 | 18.8% | −$20 |
| 2 | $40 | **20.6%** | −$20 |
| 10 | $200 | 16.9% | −$90 |
| 100 | $2,000 | 1.9% | −$720 |
| 2,000 | $40,000 | 0.6% | −$14,070 |

P(profit) **peaks at two tickets** and collapses. Volume destroys variance,
and variance is the only thing that can beat a negative edge. Buying the
entire remaining run costs $16,901,060 and returns $15,136,560 — a $1.76M
loss. **Volume only becomes an ally above 100%**; that is the Cash WinFall
case, where $600K bought >85% odds of a 15% profit. You need the edge first;
capital only amplifies the sign you already have.

---

## Digital instants (Bison Bonanza) — the most promising lead

### Confirmed specs (nclottery.com)

- Wager range **$0.50–$30**
- Three progressives, reset at **BIG $300 / MAJOR $5,000 / EPIC $50,000**
- Wins start at 5+ matching symbols; **3 Bison Coins → Bonus Wheel**
  (guaranteed win): free plays, or a Big/Major/Epic progressive
- Free plays reveal Wilds with 2X and 3X multipliers
- **Jackpot odds scale proportionally with wager.** NC's own wording: "the
  odds to win a progressive jackpot on a $2.00 wager are two times more
  likely than a $1.00 wager."

Observed EPIC levels: $343,099 (7/2024), $677K, $865,960, $1M (10/2024,
first time), $1.4M (1/2026).

### The progressive is the one real "waiting" mechanism

The pot grows with every ticket sold and resets when hit, so *time since last
won* genuinely moves EV. This is rolldown-shaped — the only proven +EV family
in the Tier 1 research. It is impersonal (nothing to do with your own break)
and the level is displayed, so there is nothing to infer.

### Breakeven table

| Base RTP | @1-in-3.1M | @1-in-30M | @1-in-62M |
|---|---|---|---|
| 88% | **$372,000** | $3,600,000 | $7,440,000 |
| 90% | $310,000 | $3,000,000 | $6,200,000 |

**The blocking unknown is the actual per-wager jackpot odds.** Reporting
conflicts: 1-in-62M, 1-in-3.1M, and a 1-in-30M figure that was an
illustrative example. At 1-in-3.1M the game is strongly +EV above ~$372K, a
level reached every few months. At 1-in-30M or worse it never gets there.

Skeptical prior: it is the long odds. A game that flipped +EV at routinely
reached levels would be a rolldown-grade exploit, and those get closed fast.
Bison Bonanza has run untouched since April 2024.

**Next step: pull the published per-wager jackpot odds from the game info
screen in the app.**

### Bet sizing — bold play

Because jackpot odds scale proportionally with wager, **EV per dollar is
identical at every bet size**. Bet size is a pure variance choice. In a
sub-100% game variance is the only route to profit, so bigger/fewer bets
maximizes P(walking away ahead) — Dubins & Savage, *How to Gamble If You Must*.

P(doubling $113.80) at 90% RTP: **$1 bets → 0.00%. $30 bets → 26.7%.**

This maximizes P(profit), *not* EV. EV is negative at every bet size, and 27%
odds of doubling come with 73% odds of losing it all in ~9 spins.

### Debunked: "a break makes free spins hit early"

Slot RNGs are memoryless; there is no time-since-last-session input, and that
independence is a certification requirement. What produces the illusion:
survivorship in memory (hot returns are memorable, dead ones are not), longer
sessions after a break, and "first few spins" being elastic in recall.

---

## Standing conclusions

1. Nothing on the NC board is currently +EV. Best available is 89.6%.
2. Number selection never changes lottery EV — only variance and split odds.
3. Volume never rescues a sub-100% game; it guarantees the loss faster.
4. If playing a negative-EV game anyway: **spend less, and bet bolder** —
   fewer, larger wagers, then stop.
5. The only genuinely trackable edges are structural: end-of-life scratch
   games and progressive jackpot levels.
