"""
Scratch-Off Volume Analysis -- does buying more tickets ever help?

Answers the question: "how many scratch tickets would be worth buying?"

Result: none. In a sub-100% game, P(profit) PEAKS at 1-2 tickets and
collapses toward zero as volume rises. Variance is the only thing that
can beat a negative edge, and volume is what destroys variance.

Volume only becomes an ally above 100% return -- that is the Mandel /
Cash WinFall case (see LOTTERY_RESEARCH_COMPLETE.py, Tier 1).
"""
import random

random.seed(7)

# $2M Diamond Deluxe #917 -- remaining prize pool as of 8/17/2026
PRICE = 20
TOTAL = 845_053
REMAINING = [
    (2_000_000, 2), (100_000, 1), (10_000, 3), (5_000, 11), (2_000, 16),
    (500, 389), (200, 3_699), (100, 35_150), (50, 39_872),
    (40, 26_062), (30, 53_502), (20, 91_456),
]

prize_tickets = sum(c for _, c in REMAINING)
losers = TOTAL - prize_tickets

# cumulative sampler over the remaining pool
_pool, _cum, _run = [], [], 0
for _p, _c in REMAINING:
    _run += _c
    _pool.append(_p)
    _cum.append(_run)
_pool.append(0)
_cum.append(TOTAL)


def draw_ticket():
    r = random.randrange(TOTAL)
    for p, c in zip(_pool, _cum):
        if r < c:
            return p


ev = sum(p * c for p, c in REMAINING) / TOTAL

print("=" * 72)
print("SCRATCH-OFF VOLUME ANALYSIS -- $2M Diamond Deluxe #917")
print("=" * 72)
print(f"\n  Pool: {TOTAL:,} tickets ({prize_tickets:,} winners, {losers:,} losers)")
print(f"  EV/ticket: ${ev:.2f} on ${PRICE}  ({ev/PRICE*100:.1f}% return)")

print("\n" + "-" * 72)
print("DOES BUYING MORE HELP?")
print("-" * 72)
print(f"\n  {'tickets':>8} {'spend':>10} {'P(profit)':>11} {'P(profit, no top)':>18} {'median':>10}")

for N in [1, 2, 5, 10, 25, 100, 500, 2000]:
    trials = 40_000 if N <= 100 else 6_000
    wins = wins_nojp = 0
    nets = []
    for _ in range(trials):
        total = sum(draw_ticket() for _ in range(N))
        net = total - N * PRICE
        nets.append(net)
        if net > 0:
            wins += 1
            if total < 2_000_000:
                wins_nojp += 1
    nets.sort()
    med = nets[len(nets) // 2]
    print(f"  {N:>8} {N*PRICE:>9,} {wins/trials*100:>10.2f}% "
          f"{wins_nojp/trials*100:>17.2f}% {med:>9,}")

print("""
  P(profit) peaks at TWO tickets and falls off a cliff. At 100 tickets
  it is under 2%. At 2,000 it is 0.6%, nearly all of which is the
  1-in-422,000 top-prize case.

  The optimal number of tickets is zero. If you are playing anyway,
  the SMALLEST number is the best number.""")

print("-" * 72)
print("THE MANDEL PLAY: BUY THE ENTIRE REMAINING RUN")
print("-" * 72)
cost = TOTAL * PRICE
ret = sum(p * c for p, c in REMAINING)
print(f"\n  Cost to buy all {TOTAL:,} remaining tickets: ${cost:,}")
print(f"  Value of every remaining prize:            ${ret:,}")
print(f"  Net:                                       ${ret - cost:,}")
print("\n  No amount of capital fixes a game paying under 100%.")

print("\n" + "-" * 72)
print("WHAT WOULD MAKE #917 ACTUALLY +EV")
print("-" * 72)
jackpot = 2_000_000 * 2
ex_jp = (ret - jackpot) / TOTAL
t_star = jackpot / (PRICE - ex_jp)
print(f"""
  Ex-jackpot EV per ticket: ${ex_jp:.2f}

  EV(t) = {ex_jp:.2f} + ${jackpot:,}/t   ->   crosses ${PRICE} at t = {t_star:,.0f}

  Flips +EV when remaining tickets drop below ~{t_star:,.0f}
  (currently {TOTAL:,} -- needs {(TOTAL-t_star)/TOTAL*100:.0f}% more of the run sold,
   with BOTH $2M top prizes still unclaimed).

  Game ends Sep 4, 2026. This is the trigger worth tracking.
""")
