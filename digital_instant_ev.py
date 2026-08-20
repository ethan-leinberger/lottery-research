"""
NC Digital Instants -- Progressive Jackpot EV Model (Bison Bonanza)

The progressive jackpot is the ONLY mechanism on the NC app where waiting
genuinely changes expected value: the pot grows with every ticket sold and
resets when hit. That is rolldown-shaped -- the structure Tier 1 of
LOTTERY_RESEARCH_COMPLETE.py identifies as the only proven +EV family.

CONFIRMED from nclottery.com:
  - Wager range: $0.50 to $30 per play
  - Three progressive levels, reset at BIG $300 / MAJOR $5,000 / EPIC $50,000
  - Wins start at 5+ matching symbols
  - 3 Bison Coin symbols -> Bonus Wheel (guaranteed win): free plays,
    or a Big / Major / Epic progressive prize
  - Free plays reveal Wild symbols with 2X and 3X multipliers
  - JACKPOT ODDS SCALE PROPORTIONALLY WITH WAGER. NC's own example:
    "the odds to win a progressive jackpot on a $2.00 wager are two times
     more likely than a $1.00 wager."

RESOLVED 2026-08-19 (from the in-app game rules):
  - Progressive jackpot odds at a $30 wager: 1 in 12,000,000.
    Scaling proportionally, that is 1 in 360,000,000 PER DOLLAR wagered.
  - This kills the progressive edge. See breakeven table below.

STRUCTURAL FINDING -- these are NOT slots:
  NC digital instants use a predetermined finite pool ("a fixed number of
  digital tickets, and a fixed number of those are winners"), not a random
  number generator. They are electronic scratch-offs, and the same
  end-of-life EV logic would apply IF the data existed. It does not:
  NC publishes live prizes-remaining for physical scratch-offs but NOT
  for digital instants. That gap is what closes the tracking angle.

  Per-game RTP IS published, via "View Official Game Rules" inside each
  game in the app. Statewide digital payout was budgeted at ~87%; overall
  lottery payout rose from 66% (FY2023) to 76% (FY2025) on the digital shift.

Observed EPIC levels reached: $343,099 (7/2024), $677K, $865,960,
$1,000,000 (10/2024, first time), $1,400,000 (1/2026).
"""
import random

random.seed(11)

RESETS = {"BIG": 300, "MAJOR": 5_000, "EPIC": 50_000}
OBSERVED_EPIC = [
    (50_000, "reset level"),
    (343_099, "Robeson County win, 7/2024"),
    (677_000, "reported win"),
    (865_960, "Sanford win"),
    (1_000_000, "first $1M, 10/2024"),
    (1_400_000, "Richmond County, 1/2026"),
]

print("=" * 74)
print("BISON BONANZA -- PROGRESSIVE JACKPOT EV MODEL")
print("=" * 74)

# --- 1. Breakeven jackpot ------------------------------------------------
# EV per $1 wagered = base_RTP + jackpot / odds_per_dollar
# Because jackpot odds scale proportionally with wager, the jackpot's
# contribution per DOLLAR is constant -- bet size does not change EV rate.

print("""
JACKPOT LEVEL REQUIRED FOR +EV
  EV/$1 = base_RTP + jackpot / odds_per_dollar ; need >= 1.00
""")
# per-DOLLAR jackpot odds. Confirmed value first; earlier press figures kept
# for contrast to show how far off the reporting was.
ODDS = [360_000_000, 30_000_000, 3_100_000]
print(f"  {'base RTP':>9}" + "".join(f"{'@1-in-'+f'{n/1e6:.1f}M':>16}" for n in ODDS))
for rtp in (0.85, 0.88, 0.90, 0.92):
    row = "".join(f"{'$'+format((1-rtp)*n, ',.0f'):>16}" for n in ODDS)
    print(f"  {rtp:>8.0%}{row}")

print("\n  Observed EPIC jackpot levels actually reached:")
for level, label in OBSERVED_EPIC:
    print(f"    ${level:>9,}   {label}")

print("""
  CONFIRMED COLUMN IS 1-in-360M. At ~87% base RTP the progressive would need
  to reach ~$46,800,000 to break even. It resets at $50,000, and the largest
  digital instant jackpot in NC history is $6,700,000 -- a $40.1M shortfall.

  VERDICT: the progressive is not an edge and cannot become one. Waiting for
  a high jackpot is real but worth ~0.4% of RTP at the $1.4M level.

  The skeptical prior held: press reporting of 1-in-3.1M / 1-in-62M was
  wrong or referred to a different price point. A game that flipped +EV at
  routinely-reached levels would be a rolldown-grade exploit, and those get
  closed fast (Cash WinFall lasted 8 years and was killed).
""")

# --- 2. EV contribution of the jackpot ----------------------------------
print("-" * 74)
print("EV CONTRIBUTION OF THE JACKPOT ALONE (per $1 wagered)")
print("-" * 74 + "\n")
print(f"  {'jackpot':>12}" + "".join(f"{'@1-in-'+f'{n/1e6:.1f}M':>16}" for n in ODDS))
for level in (50_000, 372_000, 1_000_000, 1_400_000):
    row = "".join(f"{f'+{level/n*100:.2f}% RTP':>16}" for n in ODDS)
    print(f"  ${level:>11,}{row}")

print("""
  Playing at a high progressive is genuinely better than at a fresh reset,
  but at the confirmed 1-in-360M/dollar it is worth roughly a third of one
  percent of RTP even at a $1.4M jackpot. A rounding error, not an edge.

  Note: the progressive is funded FROM the payout budget ("a portion of
  every bet placed in the game adds to the progressive jackpot" -- NC FAQ),
  so a high pot is money earlier players contributed and did not collect.
  Capturing it is real; the odds of doing so are not.""")

# --- 3. Bet sizing: bold play -------------------------------------------
print("\n" + "-" * 74)
print("BET SIZING -- THE BOLD PLAY RESULT")
print("-" * 74)
print("""
  Because jackpot odds scale proportionally with wager, EV per dollar is
  IDENTICAL at every bet size. Bet size is therefore a pure variance choice.

  In a sub-100% game, variance is the only thing that can produce a profit.
  So if the goal is to walk away ahead, fewer/bigger bets beats grinding
  (Dubins & Savage, "How to Gamble If You Must" -- bold play is optimal).
""")

BANK = 113.80
TARGET = BANK * 2
print(f"  P(doubling ${BANK:.2f} before going broke), 90% RTP model:\n")
print(f"  {'bet':>6} {'P(double)':>12} {'median bets':>14}")
for bet in (1, 3, 5, 10, 30):
    hits, lens = 0, []
    for _ in range(20_000):
        bal, n = BANK, 0
        while 0.01 < bal < TARGET and n < 100_000:
            bal -= bet
            n += 1
            if random.random() < 0.45:
                bal += 2 * bet
            if bal < bet:
                break
        lens.append(n)
        if bal >= TARGET:
            hits += 1
    lens.sort()
    print(f"  ${bet:>4} {hits/20_000*100:>11.2f}% {lens[len(lens)//2]:>13,}")

print("""
  Grinding $1 spins gives a ~0% chance of doubling: 1,000+ bets is more
  than enough for the law of large numbers to finish you. Big bets keep
  variance alive.

  CAVEAT: this maximizes P(profit), NOT expected value. EV stays negative
  at every bet size. A 27% chance of doubling comes with a 73% chance of
  losing everything in about nine spins.
""")

# --- 4. Debunked ---------------------------------------------------------
print("-" * 74)
print("DEBUNKED: 'TAKING A BREAK MAKES FREE SPINS HIT EARLY'")
print("-" * 74)
print("""
  CORRECTION: the original reasoning here was "slot RNGs are memoryless."
  That is the right conclusion via the wrong mechanism. NC digital instants
  are NOT RNG slots -- they draw from a predetermined finite pool, so plays
  are sampled WITHOUT replacement and the pool does have state.

  It still does not help you. The pool is statewide and enormous, your own
  absence does not change it, and NC does not publish remaining-prize counts
  for digital instants -- so the pool state is unobservable even in principle.

  Why it feels true:
    - Survivorship in memory: hot returns are memorable, dead returns are not
    - After a break you play MORE spins, so bonuses are likelier that session
    - "One of my first spins" is elastic; 20 spins reads as "right away"

  The REAL version: the progressive grows with every ticket sold by anyone.
  "Time since last won" is genuinely EV-relevant -- but it is impersonal and
  the level is displayed, so there is nothing to infer.

  Possible legitimate exception: a disclosed "welcome back" promotion. That
  would be marketing with published terms, not RNG behavior. Check the
  promotions tab.
""")
