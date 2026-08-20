# NC Lottery Research

Comprehensive mathematical analysis of NC Cash 5 and scratch-off lottery games. Built with combinatorial covering design theory, anti-split number selection, and EV tracking.

## Files

### Ticket Generators
- **`cash5_50tickets.py`** -- 50 Cash 5 tickets ($50 total) using Mandel hybrid strategy. Three cyclic orbits on numbers 32-43 (unpopular range) + 14 hybrid insurance tickets.
- **`cash5_generator.py`** -- 25 Cash 5 tickets with Double Play option ($50 total).

### Result Checking & Simulation
- **`check_draw.py`** -- Exact payout checker for the 50-ticket set. Enumerates all 962,598 possible draws to produce the full portfolio payout distribution, plus the conditional distribution given k winning numbers in the 32-43 pool. Pass 5 numbers as arguments for a ticket-by-ticket breakdown of a specific draw.
- **`scratch_volume_analysis.py`** -- Monte Carlo answer to "how many scratch tickets are worth buying?" Simulates P(profit) vs. volume against a real remaining-prize pool. Answer: P(profit) peaks at 2 tickets and collapses.
- **`digital_instant_ev.py`** -- Progressive jackpot EV model for Bison Bonanza. Breakeven jackpot tables, bet-sizing (bold play) simulation, and the confirmed game specs.

### Research & Analysis
- **`FINDINGS.md`** -- Running findings log, including results that overturned earlier claims.
- **`LOTTERY_RESEARCH_COMPLETE.py`** -- Full PhD-level research compilation covering:
  - Every known lottery exploit in history (Mandel, Cash WinFall, Tipton, Ginther, Srivastava)
  - Academic papers (15+ from arXiv, SSRN, JRSS, Management Science)
  - Tax optimization (2026 OBBBA 90% loss cap, professional gambler status, LLC structures)
  - International rolldown games still operating (UK, NZ, Ireland)
  - Covering design theory and the Schonheim bound
  - Anti-split number selection (Cox et al., Baker & McHale)
  - Kelly criterion analysis
  - Actionable strategy ranking

- **`scratch_ev_analysis.py`** -- Real-time EV calculator for NC scratch-off games using remaining prize data from nclottery.com. Estimates remaining tickets from prize claim rates and calculates current return percentage.

## Key Findings

1. **No currently operating US lottery game has a structural +EV exploit**
2. **Best edge available:** Enter all tickets into NC Lucke-Rewards second-chance drawings (only 3-10% of people do this)
3. **Scratch-off EV tracking** can occasionally find +EV games near end-of-life
4. **Number selection never changes EV** -- covering designs reshape variance and split odds only. Verified by exhaustive enumeration in `check_draw.py`: the 50-ticket set averages $0.4394/ticket, identical to any 50 distinct tickets.
5. **Volume never rescues a sub-100% game.** P(profit) peaks at 1-2 tickets and collapses toward zero. Buying out #917 entirely would cost $16.9M to return $15.1M.
6. **If playing a negative-EV game anyway: spend less, and bet bolder.** EV is fixed, so variance is the only route to profit -- fewer/larger wagers beat grinding (Dubins & Savage bold play).
7. **Progressive jackpots on digital instants are the one real "waiting" mechanism** -- rolldown-shaped, and the most promising open lead. See `FINDINGS.md`.
8. **The only proven +EV strategy** (rolldown exploitation) was killed in 2012

## Open Questions

- ~~What are Bison Bonanza's published per-wager jackpot odds?~~ **RESOLVED:** 1 in 12,000,000 at a $30 wager = 1 in 360,000,000 per dollar. Breakeven would need a ~$46.8M jackpot; the NC record is $6.7M. The progressive is not an edge and cannot become one.
- **What is the exact published RTP for each digital instant game?** Available in-app via "View Official Game Rules" but not aggregated anywhere. Digital payout is budgeted ~87%. Worth pulling and ranking.
- **Digital instants are predetermined finite pools, not RNG slots** -- structurally identical to scratch-offs. End-of-life EV tracking would work, except NC does not publish prizes-remaining for them. That data gap is the only thing closing the angle.
- **Does #917 cross into +EV before it ends Sep 4, 2026?** Trigger: remaining tickets below ~586,400 with both $2M prizes unclaimed.

## How to Use

```bash
# Generate your Cash 5 tickets
python cash5_50tickets.py

# Check scratch-off EV (update data from nclottery.com first)
python scratch_ev_analysis.py

# Read the full research
python LOTTERY_RESEARCH_COMPLETE.py

# Check a specific draw against the 50-ticket set
python check_draw.py 12 34 37 41 43

# Does buying more scratch tickets ever help? (no)
python scratch_volume_analysis.py

# Progressive jackpot EV model for digital instants
python digital_instant_ev.py
```

## Strategy Summary

| Strategy | Edge | Effort | Status |
|----------|------|--------|--------|
| Lucke-Rewards second-chance | Near-infinite EV per free entry | Low | DO THIS |
| Scratch-off EV tracking | Can find +EV games | Medium | Check weekly |
| Anti-split numbers (32-43) | +50% expected payout | None | Built into tickets |
| Covering design concentration | None (variance only) | Done | Built into tickets |
| Progressive jackpot level | +0.4% RTP at $1.4M | Low | DEAD END |
| Digital instant EV tracking | Would work, no data | -- | BLOCKED |
| Bold play bet sizing | None (variance only) | None | If playing anyway |
| International rolldowns | Confirmed +EV at times | High | Monitor |

## Sources

Research compiled from 12 parallel agents analyzing 15+ academic papers, 100+ sources, every known lottery exploit since 1960, tax code (IRC 165(d), OBBBA 2025, TCJA 2017), legal analysis (SEC, state lottery acts), international lottery comparison, player behavior studies, covering design theory, and game theory.
