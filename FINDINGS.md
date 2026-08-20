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

**RESOLVED — the progressive is dead as an edge.** In-app game rules give
**1 in 12,000,000 at a $30 wager**. Scaling proportionally, that is
**1 in 360,000,000 per dollar** — an order of magnitude longer than the
worst press figure.

| Base RTP | Jackpot needed to break even |
|---|---|
| 76% | $86,400,000 |
| 87% | **$46,800,000** |
| 90% | $36,000,000 |

The pot resets at $50,000. The largest digital instant jackpot in NC history
is **$6.7M** — a $40M shortfall. Playing at a $1.4M jackpot is worth about
**+0.39% RTP** over playing at reset. Real, and a rounding error.

The skeptical prior held. Press reporting (1-in-3.1M, 1-in-62M) was wrong or
referred to a different price point.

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


---

## 2026-08-19 (later) — NC digital instants are not slots

### They use a predetermined finite pool, not an RNG

> "the NC Online Lottery issues a fixed number of digital tickets, and a
> fixed number of those are winners" — BettingUSA
>
> "online slots use random number generators to determine outcomes, but
> North Carolina's digital instants do not"

**These are electronic scratch-offs.** Plays are sampled *without*
replacement from a fixed pool, so unlike a true slot the pool genuinely has
state. This is almost certainly a legal structure — it keeps digital
instants inside lottery statutory authority instead of being classified as
slot machines.

**Correction to the earlier entry.** The prior debunking argued "slot RNGs
are memoryless, and that independence is a certification requirement." Right
conclusion, wrong mechanism. The break theory still fails, but because the
pool is statewide and enormous, your own absence does not alter it, and the
pool state is unobservable — not because outcomes are independent draws.

### Why the finite pool does NOT open a tracking angle

The scratch-off playbook (`scratch_ev_analysis.py`) works because NC
publishes live prizes-remaining per game. **NC does not publish that data
for digital instants.** Confirmed gap:

> "the North Carolina Lottery breaks from convention by not publishing live
> data on how many winning tickets remain unclaimed at each prize level"

So the structure that *would* make end-of-life EV tracking possible exists,
and the data that would make it actionable does not. That is what closes it.

### What IS published

- **Per-game RTP**, via **"View Official Game Rules"** inside each game in
  the app. This is the single most useful number available and should be
  pulled for every game played.
- Digital payout was budgeted around **87%**. Overall lottery payout rose
  from 66% (FY2023) to **76% (FY2025)**, driven by the shift to digital.
- **Prizes scale in proportion to wager** (NC FAQ) — confirms EV per dollar
  is flat across all bet sizes, so bet size is purely a variance choice.
- The progressive is **funded from the payout budget**: "a portion of every
  bet placed in the game adds to the progressive jackpot," updating roughly
  every 15 seconds. A high pot is money earlier players contributed and did
  not collect.

### Standing conclusion on digital instants

At ~87% RTP they are among the *better*-returning products NC offers —
better than Cash 5 (43.9%) and comparable to the best scratch-offs (89.6%).
None of them are positive, none can be tracked, and the progressive cannot
close a $40M gap. The remaining open item is narrow: **pull the exact
published RTP per game from the in-app rules** and rank them.

---

## 2026-08-19 (later still) — Live data acquired; which game to play

### The public endpoints

The nclottery.com front end calls three undocumented but public JSON
endpoints, now wired into `digital_instant_tracker.py`:

| Data | Endpoint |
|---|---|
| 80-game catalog w/ odds | `nclottery.com/Data/digital-instants-active-display-web.json.aspx` |
| NeoGames progressive pools | `northcarolinawebapi.npi.nclottery.com/api/pjp/getprogressivejackpots` |
| IWG progressive pools | `services.nclottery.com/api/v1/vendors/iwg/getjackpots` |

The catalog gives per-game overall odds (`odds`), top-prize odds
(`odds_top_prize`), and the progressive pool each game feeds (`ncelPjpId`).
**It does not carry RTP.** Confirmed that the public game page does not
either — RTP is served only inside an authenticated game session.

### Live progressive ranking (2026-08-19)

| Game | Pool | Top-prize odds | $/play | Hit freq |
|---|---|---|---|---|
| **Quick 6 Extra** | $1,060,536 | 1 in 51,778,170 | **0.0205** | 1 in 5.25 |
| PowerMax Cash | $1,681,467 | 1 in 150,000,000 | 0.0112 | 1 in 3.73 |
| Wheel of Fortune / Monopoly / Outlaw's Loot | $225,963 | 1 in 50,000,000 | 0.0045 | ~1 in 3.85 |
| Multiplier Jackpots | $801 | 1 in 200,000 | 0.0040 | 1 in 3.80 |
| Wheel of Bonuses / **Bison Bonanza** | $95,961 | 1 in 31,034,483 | 0.0031 | 1 in 3.59 |
| Multiplier Mania / Jungle Tumble / Jackpot Spectacular / Banker's Vault | $81,560 | 1 in 40,000,000 | 0.0020 | ~1 in 4.0 |
| Lamp: Dark Arts / Pantheon: Tides / Magic Winnings Vegas | $119,306 | 1 in 64,579,256 | 0.0018 | ~1 in 3.85 |
| Bigfoot Bucks | $768 | 1 in 500,000 | 0.0015 | 1 in 3.86 |

**Quick 6 Extra is ~6.6x richer than Bison Bonanza right now.** Note the
biggest pool (PowerMax, $1.68M) is NOT the best value — its 1-in-150M odds
are three times longer.

**Bison Bonanza is near the bottom of its own cycle.** The Epic tier resets
at $50,000 and currently sits at $95,961, so it was won recently. It is a
comparatively poor moment to play the game this project started on.

### Unit caveat

The catalog does not state which wager its odds refer to. Bison Bonanza's
catalog value (1 in 31,034,483) does not reconcile with the in-app
disclosure of 1 in 12,000,000 at $30 — the catalog figure may be the Epic
tier alone while the in-app number covers all three tiers, or they may use
different reference wagers. **The relative ranking is unaffected** (one
convention across all games); the absolute percentage of wager is not
determinable from public data.

### Multiplier Jackpots: short odds, empty pool

1 in 200,000 for the top prize — 150x shorter than anything else on the
board — but the pool is only $801, so it lands mid-table. Worth re-checking:
if that pool ever accumulates meaningfully against 1-in-200,000 odds, it
would move faster than any other game here. It is the one worth watching.

### Bottom line on game selection

Progressive richness is the only publicly observable, time-varying EV
component, and its full spread (0.0015 to 0.0205 per play) is far smaller
than plausible RTP differences between games. **So the honest answer is that
game selection cannot be resolved from outside the app.** The decisive field
is per-game RTP under "View Official Game Rules."
