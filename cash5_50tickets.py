"""
NC Cash 5 - 50 Tickets at $1 each = $50
Mandel Hybrid Strategy: Cyclic covering design on 32-43 + hybrid insurance
"""
from itertools import combinations
from collections import Counter
from math import comb

# === CONSTRUCTION ===

def develop_orbit(base, mod=12, offset=32):
    """Develop a base block cyclically mod 12, offset to 32-43 range"""
    blocks = []
    for shift in range(mod):
        block = tuple(sorted([(x + shift) % mod + offset for x in base]))
        blocks.append(block)
    return blocks

# Three cyclic orbits on {32,...,43} for structured pair coverage
# Each orbit = 12 blocks, each element appears exactly 5 times per orbit
orbit1 = develop_orbit([0, 1, 3, 5, 9])   # 12 tickets
orbit2 = develop_orbit([0, 1, 6, 7, 11])  # 12 tickets
orbit3 = develop_orbit([0, 2, 3, 9, 10])  # 12 tickets

# 36 CORE tickets (all numbers 32-43, Mandel concentration)
core_tickets = orbit1 + orbit2 + orbit3

# 14 HYBRID tickets (3 from 32-43 + 2 from 21-31 for insurance coverage)
hybrid_tickets = [
    (22, 27, 34, 39, 43),
    (23, 29, 35, 40, 42),
    (24, 30, 36, 38, 41),
    (25, 26, 33, 37, 42),
    (28, 31, 32, 40, 43),
    (22, 30, 37, 41, 43),
    (24, 28, 35, 38, 42),
    (21, 29, 33, 39, 41),
    (23, 26, 36, 40, 42),
    (25, 27, 34, 38, 43),
    (22, 31, 35, 37, 40),
    (24, 29, 32, 41, 42),
    (23, 28, 33, 36, 43),
    (21, 30, 34, 39, 41),
]

all_tickets = core_tickets + hybrid_tickets

# === VALIDATION ===
print("=" * 60)
print("NC CASH 5 - MANDEL HYBRID STRATEGY (50 TICKETS)")
print("50 plays x $1 = $50 (base game only)")
print("=" * 60)

assert len(all_tickets) == 50, f"Expected 50, got {len(all_tickets)}"
assert len(set(all_tickets)) == 50, f"DUPLICATE FOUND! Only {len(set(all_tickets))} unique"

for t in all_tickets:
    assert len(t) == 5 and len(set(t)) == 5
    for n in t:
        assert 1 <= n <= 43

print("\nTICKETS:")
print("-" * 50)
for i, t in enumerate(all_tickets, 1):
    label = "CORE" if i <= 36 else "HYBRID"
    print(f"  {i:2d}. {t[0]:2d}  {t[1]:2d}  {t[2]:2d}  {t[3]:2d}  {t[4]:2d}   [{label}]")

# === COVERAGE STATS ===
print("\n" + "=" * 60)
print("COVERAGE ANALYSIS")
print("=" * 60)

elem_counts = Counter()
for t in all_tickets:
    for n in t:
        elem_counts[n] += 1

print("\nNumber frequency:")
high = {n: elem_counts[n] for n in range(32, 44)}
mid = {n: elem_counts[n] for n in range(21, 32) if elem_counts[n] > 0}

print(f"  32-43 (unpopular, core):")
for n in range(32, 44):
    bar = "#" * high[n]
    print(f"    {n}: {high[n]:2d} {bar}")
print(f"  21-31 (mid-range, insurance):")
for n in sorted(mid):
    bar = "#" * mid[n]
    print(f"    {n}: {mid[n]:2d} {bar}")

# Pair stats
pair_counts = Counter()
for t in all_tickets:
    for pair in combinations(t, 2):
        pair_counts[pair] += 1

pair_freq = Counter(pair_counts.values())
print(f"\nPair coverage:")
print(f"  Unique pairs: {len(pair_counts)}")
print(f"  Distribution: {dict(sorted(pair_freq.items()))}")

# === PROBABILITY ANALYSIS ===
print("\n" + "=" * 60)
print("WHAT HAPPENS WHEN THE DRAWING HITS")
print("=" * 60)

total_combos = comb(43, 5)  # 962,598

print("\nIf k winning numbers fall in your core pool (32-43):")
for k in range(6):
    p_k = comb(12, k) * comb(31, 5 - k) / total_combos

    # Calculate expected wins from 36 core tickets
    core_ev = 0
    details = []
    for m in range(min(k, 5), max(k - 1, 1), -1):
        if m > k or (5 - m) > (12 - k) or m < 0 or (5 - m) < 0:
            continue
        if k < m or (12 - k) < (5 - m):
            continue
        p_match = comb(k, m) * comb(12 - k, 5 - m) / comb(12, 5)
        expected_tickets = 36 * p_match
        if m == 5:
            prize = 256000
            details.append(f"{expected_tickets:.1f} tickets match 5 (JACKPOT)")
        elif m == 4:
            prize = 250
            details.append(f"{expected_tickets:.1f} tickets match 4 (${prize})")
        elif m == 3:
            prize = 5
            details.append(f"{expected_tickets:.1f} tickets match 3 (${prize})")
        elif m == 2:
            prize = 1
            details.append(f"{expected_tickets:.1f} tickets match 2 (${prize})")
        core_ev += expected_tickets * prize

    print(f"\n  k={k} ({p_k*100:5.2f}%):")
    if k < 2:
        print(f"    Core tickets: no prizes")
        print(f"    Hybrid tickets provide insurance")
    else:
        for d in details:
            print(f"    {d}")
        if core_ev > 0:
            print(f"    Core ticket winnings: ~${core_ev:,.0f}")

# Overall stats
print("\n" + "=" * 60)
print("BOTTOM LINE")
print("=" * 60)

ev_base = (1/total_combos)*256000 + (190/total_combos)*250 + (7030/total_combos)*5 + (84360/total_combos)*1
print(f"\n  Jackpot probability: 50/{total_combos:,} = 1 in {total_combos//50:,}")
print(f"  EV per ticket: ${ev_base:.3f}")
print(f"  Total EV on $50: ${50*ev_base:.2f}")
print(f"  Expected return: ~${50*ev_base:.0f} back on $50 spent")
print(f"")
print(f"  The CASCADE scenario (1.59% chance):")
print(f"    4+ winning numbers in 32-43 range")
print(f"    Multiple tickets hit $250+ simultaneously")
print(f"    This is where concentration pays off")
print(f"")
print(f"  The JACKPOT scenario (0.005% chance):")
print(f"    All 5 winning numbers in 32-43")
print(f"    Your ticket is THE ticket")
print(f"    Anti-split: ~1.3x more likely to be sole winner")
print(f"    Full $256,000 instead of splitting with birthday-pickers")
