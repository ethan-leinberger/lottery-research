# NC Lottery Research

Comprehensive mathematical analysis of NC Cash 5 and scratch-off lottery games. Built with combinatorial covering design theory, anti-split number selection, and EV tracking.

## Files

### Ticket Generators
- **`cash5_50tickets.py`** -- 50 Cash 5 tickets ($50 total) using Mandel hybrid strategy. Three cyclic orbits on numbers 32-43 (unpopular range) + 14 hybrid insurance tickets.
- **`cash5_generator.py`** -- 25 Cash 5 tickets with Double Play option ($50 total).

### Research & Analysis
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
4. **Anti-split number selection** (numbers 32-43) increases expected payout by ~50% if you win
5. **The only proven +EV strategy** (rolldown exploitation) was killed in 2012

## How to Use

```bash
# Generate your Cash 5 tickets
python cash5_50tickets.py

# Check scratch-off EV (update data from nclottery.com first)
python scratch_ev_analysis.py

# Read the full research
python LOTTERY_RESEARCH_COMPLETE.py
```

## Strategy Summary

| Strategy | Edge | Effort | Status |
|----------|------|--------|--------|
| Lucke-Rewards second-chance | Near-infinite EV per free entry | Low | DO THIS |
| Scratch-off EV tracking | Can find +EV games | Medium | Check weekly |
| Anti-split numbers (32-43) | +50% expected payout | None | Built into tickets |
| Covering design concentration | Cascade potential | Done | Built into tickets |
| International rolldowns | Confirmed +EV at times | High | Monitor |

## Sources

Research compiled from 12 parallel agents analyzing 15+ academic papers, 100+ sources, every known lottery exploit since 1960, tax code (IRC 165(d), OBBBA 2025, TCJA 2017), legal analysis (SEC, state lottery acts), international lottery comparison, player behavior studies, covering design theory, and game theory.
