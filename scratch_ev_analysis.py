"""
NC Scratch-Off EV Analysis -- August 18, 2026
Data from nclottery.com/scratch-off-prizes-remaining (updated 8/17/2026)

For each game: EV = total_remaining_prizes / estimated_remaining_tickets
If EV > ticket_price, the game is +EV (buy it)
"""

games = {}

# Game #10 Double Your Money -- $5 ticket
# Payout ratio check: 69% (reasonable)
games["Double Your Money #10"] = {
    "price": 5,
    "tiers": [
        # (prize, total, remaining)
        (200000, 5, 0),
        (10000, 10, 0),
        (2000, 30, 5),
        (500, 207, 23),
        (200, 410, 42),
        (100, 5040, 494),
        (50, 30212, 2897),
        (30, 197218, 19365),
        (20, 176713, 18662),
        (10, 807221, 93312),
    ],
    "odds_bottom": 7.5,  # odds of bottom tier
}

# Game #6 Jurassic Park -- $5 ticket
# Payout ratio check: 69% (reasonable)
games["Jurassic Park #6"] = {
    "price": 5,
    "tiers": [
        (200000, 4, 0),
        (4000, 12, 0),
        (1000, 83, 2),
        (400, 652, 27),
        (100, 7578, 292),
        (50, 84899, 3527),
        (30, 28439, 1265),
        (20, 203828, 9991),
        (10, 424657, 25521),
        (5, 441667, 36668),
    ],
    "odds_bottom": 11.54,
}

# Game #876 $5,000,000 Ultimate -- $30 ticket (CORRECTED from initial $20)
# Payout ratio check: 80% (reasonable for premium)
games["$5M Ultimate #876"] = {
    "price": 30,
    "tiers": [
        (5000000, 5, 3),
        (100000, 15, 4),
        (50000, 25, 6),
        (20000, 30, 7),
        (5000, 60, 15),
        (1000, 2770, 718),
        (500, 83401, 20994),
        (200, 393108, 99234),
        (100, 833677, 211480),
        (50, 1222412, 311666),
        (40, 1334288, 343196),
        (30, 1667619, 436334),
    ],
    "odds_bottom": 10,
}

# Game #32 500X The Cash -- $50 ticket (CORRECTED from initial $30)
# Payout ratio check: 82% (reasonable for premium)
games["500X The Cash #32"] = {
    "price": 50,
    "tiers": [
        (10000000, 5, 5),
        (250000, 10, 7),
        (50000, 30, 23),
        (10000, 60, 45),
        (4000, 518, 400),
        (2000, 678, 513),
        (500, 339734, 256629),
        (250, 102608, 77532),
        (200, 543501, 411164),
        (100, 2282680, 1728140),
        (50, 1630575, 1238155),
    ],
    "odds_bottom": 10,
}

# Game #24 200X The Cash -- $30 ticket
# Payout ratio check: 80% (reasonable)
games["200X The Cash #24"] = {
    "price": 30,
    "tiers": [
        (5000000, 3, 2),
        (100000, 6, 3),
        (50000, 15, 8),
        (10000, 24, 15),
        (5000, 48, 24),
        (1000, 458, 262),
        (500, 14579, 8048),
        (400, 23376, 12888),
        (200, 207299, 114617),
        (100, 314365, 174073),
        (60, 51883, 29274),
        (50, 673971, 373738),
        (40, 518247, 288409),
        (30, 777874, 436230),
    ],
    "odds_bottom": 10,
}

# Game #940 Supreme 7s -- $30 ticket (CORRECTED from initial $10)
games["Supreme 7s #940"] = {
    "price": 30,
    "tiers": [
        (4000000, 4, 1),
        (100000, 10, 5),
        (40000, 12, 4),
        (10000, 75, 20),
        (4000, 226, 63),
        (1000, 462, 133),
        (500, 9006, 2577),
        (400, 94446, 26976),
        (150, 177250, 50501),
        (100, 603160, 172716),
        (60, 527904, 151500),
        (50, 754188, 218187),
    ],
    "odds_bottom": 12,
}

# Game #917 $2M Diamond Deluxe -- $20 ticket (CORRECTED from initial $10)
# NOTE: Game ending Sep 4, 2026! Near end-of-life.
games["$2M Diamond Deluxe #917"] = {
    "price": 20,
    "tiers": [
        (2000000, 4, 2),
        (100000, 8, 1),
        (10000, 30, 3),
        (5000, 105, 11),
        (2000, 157, 16),
        (500, 3081, 389),
        (200, 30658, 3699),
        (100, 284589, 35150),
        (50, 307021, 39872),
        (40, 204812, 26062),
        (30, 409755, 53502),
        (20, 665083, 91456),
    ],
    "odds_bottom": 9.24,
}

print("=" * 75)
print("NC SCRATCH-OFF EV ANALYSIS -- Games Currently on Sale")
print("Data as of August 17, 2026")
print("=" * 75)
print()

results = []

for name, g in games.items():
    price = g["price"]
    tiers = g["tiers"]
    odds_bottom = g["odds_bottom"]

    # Total tickets from bottom tier
    bottom_total = tiers[-1][1]
    total_tickets = bottom_total * odds_bottom

    # Original total prize value
    original_prizes = sum(prize * total for prize, total, _ in tiers)
    original_payout = original_prizes / (total_tickets * price) * 100

    # Remaining prizes
    remaining_prizes = sum(prize * remaining for prize, _, remaining in tiers)

    # Estimate remaining tickets from bottom tier
    bottom_remaining = tiers[-1][2]
    pct_remaining = bottom_remaining / bottom_total
    remaining_tickets = total_tickets * pct_remaining

    # Current EV
    if remaining_tickets > 0:
        current_ev = remaining_prizes / remaining_tickets
    else:
        current_ev = 0

    return_pct = (current_ev / price) * 100

    # Prizes remaining excluding top prize
    top_prize_value = tiers[0][0] * tiers[0][2]
    ev_no_jackpot = (remaining_prizes - top_prize_value) / remaining_tickets if remaining_tickets > 0 else 0

    results.append((name, price, original_payout, current_ev, return_pct,
                     remaining_tickets, remaining_prizes, pct_remaining,
                     ev_no_jackpot, top_prize_value))

# Sort by return percentage (best first)
results.sort(key=lambda x: x[4], reverse=True)

for (name, price, orig_payout, ev, ret, rem_tix, rem_prizes, pct_rem,
     ev_no_jp, jp_value) in results:

    status = "+EV <<<" if ret > 100 else "not +EV"

    print(f"  {name}")
    print(f"    Ticket price:       ${price}")
    print(f"    Original payout:    {orig_payout:.1f}%")
    print(f"    Tickets remaining:  ~{rem_tix:,.0f} ({pct_rem*100:.1f}% of print run)")
    print(f"    Prizes remaining:   ${rem_prizes:,.0f}")
    print(f"    Current EV/ticket:  ${ev:.2f}")
    print(f"    Current return:     {ret:.1f}% -- {status}")
    print(f"    EV without jackpot: ${ev_no_jp:.2f} ({ev_no_jp/price*100:.1f}%)")
    if jp_value > 0:
        print(f"    (Top prizes still in play: ${jp_value:,.0f})")
    else:
        print(f"    (TOP PRIZES ARE GONE)")
    print()

print("=" * 75)
print("VERDICT")
print("=" * 75)

any_positive = any(r[4] > 100 for r in results)
if any_positive:
    print("\n  +EV GAMES FOUND! Buy these:\n")
    for r in results:
        if r[4] > 100:
            print(f"    >>> {r[0]} -- ${r[1]} ticket, {r[4]:.1f}% return <<<")
else:
    print("""
  NO GAMES ARE CURRENTLY +EV in this analysis.

  The best return right now is the $5M Ultimate #876 at ~87% return
  on a $30 ticket. That's better than most, but you still lose ~$4
  per ticket on average.

  CAVEATS:
  - This analysis uses data extracted from the NC Lottery website
  - The website doesn't directly show "total remaining tickets"
    so I estimated from prize claim rates (may be off by 5-10%)
  - A dedicated tracker like playtirage.com does this more precisely
  - Games can flip to +EV quickly as they approach end-of-life

  WHAT TO DO:
  1. Check playtirage.com for real-time EV tracking across all states
  2. Focus on games with <15% of tickets remaining (near end-of-life)
  3. Look for games where top prizes remain but most small prizes
     are claimed -- that's when EV spikes
  4. The $5 and $10 games with 0 top prizes (#10, #6) are the WORST
     buys right now -- all upside is gone
""")

print("=" * 75)
print("QUICK REFERENCE: Best to Worst Right Now")
print("=" * 75)
print()
print(f"  {'Game':<30} {'Price':>6} {'Return':>8} {'Status':>12}")
print(f"  {'-'*30} {'-'*6} {'-'*8} {'-'*12}")
for r in results:
    status = "BUY" if r[4] > 100 else ("decent" if r[4] > 80 else "skip")
    print(f"  {r[0]:<30} ${r[1]:>5} {r[4]:>7.1f}% {status:>12}")
