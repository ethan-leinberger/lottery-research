"""
Exact payout checker + full portfolio distribution for the 50-ticket Cash 5 set.

Usage:
    python3 check_draw.py                 # distribution only
    python3 check_draw.py 12 34 37 41 43  # exact result for a specific draw
"""
import sys
from collections import Counter
from itertools import combinations
from math import comb

# --- rebuild the exact 50 tickets from cash5_50tickets.py ---

def develop_orbit(base, mod=12, offset=32):
    return [tuple(sorted([(x + s) % mod + offset for x in base])) for s in range(mod)]

core = develop_orbit([0, 1, 3, 5, 9]) + develop_orbit([0, 1, 6, 7, 11]) + develop_orbit([0, 2, 3, 9, 10])
hybrid = [
    (22, 27, 34, 39, 43), (23, 29, 35, 40, 42), (24, 30, 36, 38, 41),
    (25, 26, 33, 37, 42), (28, 31, 32, 40, 43), (22, 30, 37, 41, 43),
    (24, 28, 35, 38, 42), (21, 29, 33, 39, 41), (23, 26, 36, 40, 42),
    (25, 27, 34, 38, 43), (22, 31, 35, 37, 40), (24, 29, 32, 41, 42),
    (23, 28, 33, 36, 43), (21, 30, 34, 39, 41),
]
TICKETS = core + hybrid
assert len(set(TICKETS)) == 50

# NC Cash 5 base-game prize table (jackpot is parimutuel; use advertised)
JACKPOT = 256_000
PRIZE = {5: JACKPOT, 4: 250, 3: 5, 2: 1}

MASKS = [sum(1 << n for n in t) for t in TICKETS]
POOL = set(range(32, 44))


def payout(draw_mask):
    total = 0
    for m in MASKS:
        total += PRIZE.get((m & draw_mask).bit_count(), 0)
    return total


def report(draw):
    dm = sum(1 << n for n in draw)
    k = len(set(draw) & POOL)
    print(f"\nDraw: {sorted(draw)}   ({k} of 5 in the 32-43 pool)")
    print("-" * 56)
    hits = Counter()
    for i, (t, m) in enumerate(zip(TICKETS, MASKS), 1):
        c = (m & dm).bit_count()
        hits[c] += 1
        if c >= 2:
            tag = "CORE" if i <= 36 else "HYBRID"
            print(f"  #{i:2d} {t}  match {c}  ${PRIZE[c]:,}  [{tag}]")
    print("-" * 56)
    for c in sorted(hits, reverse=True):
        print(f"  {hits[c]:2d} tickets matched {c}")
    print(f"  TOTAL: ${payout(dm):,} on $50")


# --- exhaustive distribution over all C(43,5) draws ---

print("=" * 56)
print("FULL PAYOUT DISTRIBUTION - all 962,598 possible draws")
print("=" * 56)

dist = Counter()          # payout -> count of draws
dist_k3 = Counter()       # payout -> count, restricted to draws with exactly 3 in pool
for draw in combinations(range(1, 44), 5):
    dm = 0
    for n in draw:
        dm |= 1 << n
    p = payout(dm)
    dist[p] += 1
    if len(set(draw) & POOL) == 3:
        dist_k3[p] += 1

TOTAL = sum(dist.values())


def summarize(d, label, spend=50):
    n = sum(d.values())
    ev = sum(p * c for p, c in d.items()) / n
    items = sorted(d.items())
    # median
    run, med = 0, None
    for p, c in items:
        run += c
        if med is None and run >= n / 2:
            med = p
    print(f"\n{label}  ({n:,} draws)")
    print(f"  Mean payout:   ${ev:,.2f}   (on ${spend} spent -> {ev/spend*100:.1f}% return)")
    print(f"  Median payout: ${med:,}")
    print(f"  P(break even, >= ${spend}): {sum(c for p, c in items if p >= spend)/n*100:.3f}%")
    print(f"  P(win nothing):            {d.get(0,0)/n*100:.2f}%")
    print("  Payout percentiles:")
    for q in (0.10, 0.25, 0.50, 0.75, 0.90, 0.99):
        run = 0
        for p, c in items:
            run += c
            if run >= n * q:
                print(f"    p{int(q*100):>2}: ${p:,}")
                break


summarize(dist, "ALL DRAWS")
summarize(dist_k3, "GIVEN 3 WINNING NUMBERS IN 32-43 (last night's branch)")

# where does $29 sit within the k=3 branch?
n3 = sum(dist_k3.values())
below = sum(c for p, c in dist_k3.items() if p < 29)
at = dist_k3.get(29, 0)
print(f"\n  A $29 result sits at the {(below + at/2)/n3*100:.1f}th percentile of that branch.")
print(f"  Best possible in that branch: ${max(dist_k3):,}   Worst: ${min(dist_k3):,}")

if len(sys.argv) == 6:
    report([int(x) for x in sys.argv[1:]])
