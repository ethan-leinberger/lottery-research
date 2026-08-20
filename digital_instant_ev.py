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

UNCONFIRMED (the number that decides everything):
  - The actual per-wager jackpot odds. Reporting conflicts: 1-in-62M,
    1-in-3.1M, and a 1-in-30M figure that was an illustrative example.
  - Base RTP. NC does not publish it for digital instants.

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
ODDS = [3_100_000, 30_000_000, 62_000_000]
print(f"  {'base RTP':>9}" + "".join(f"{'@1-in-'+f'{n/1e6:.1f}M':>16}" for n in ODDS))
for rtp in (0.85, 0.88, 0.90, 0.92):
    row = "".join(f"{'$'+format((1-rtp)*n, ',.0f'):>16}" for n in ODDS)
    print(f"  {rtp:>8.0%}{row}")

print("\n  Observed EPIC jackpot levels actually reached:")
for level, label in OBSERVED_EPIC:
    print(f"    ${level:>9,}   {label}")

print("""
  READ: at 1-in-3.1M the game would be strongly +EV above ~$372K, a level
  it reaches every few months. At 1-in-30M or 1-in-62M it never gets there.

  SKEPTICAL PRIOR: it is almost certainly the long odds. A game that flipped
  +EV at routinely-reached jackpot levels would be a rolldown-grade exploit,
  and those get closed fast (Cash WinFall lasted 8 years and was killed).
  Bison Bonanza has run untouched since April 2024. That is evidence against.

  ACTION: pull the published per-wager jackpot odds from the game's info
  screen in the NC Lottery app. That single number settles it.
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
  Playing at a high progressive is genuinely better than at a fresh reset.
  How MUCH better depends entirely on the unknown odds -- somewhere between
  a rounding error and a decisive edge.""")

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
  Slot RNGs are memoryless. There is no input for time since last session,
  and that independence is a certification requirement, not a design choice.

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
