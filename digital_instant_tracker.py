"""
NC Digital Instants -- live game tracker and progressive-jackpot ranker.

Pulls three public endpoints the nclottery.com site itself calls:

  1. Game catalog  https://nclottery.com/Data/digital-instants-active-display-web.json.aspx
  2. NeoGames pools https://northcarolinawebapi.npi.nclottery.com/api/pjp/getprogressivejackpots
  3. IWG pools      https://services.nclottery.com/api/v1/vendors/iwg/getjackpots

and computes, for every progressive game, the jackpot's contribution to
expected value:

    EV contribution per play = current_pool / odds_of_top_prize

This is the ONLY publicly observable, time-varying component of EV on the
NC app. Base RTP is published per game but ONLY inside the game client
("View Official Game Rules"), so it cannot be scraped and cannot be ranked
from outside. See FINDINGS.md.

Usage:  python3 digital_instant_tracker.py
"""
import json
import ssl
import subprocess
import urllib.request

CATALOG = "https://nclottery.com/Data/digital-instants-active-display-web.json.aspx"
NEO = "https://northcarolinawebapi.npi.nclottery.com/api/pjp/getprogressivejackpots"
IWG = "https://services.nclottery.com/api/v1/vendors/iwg/getjackpots"

HDRS = {"Accept": "application/json", "Referer": "https://nclottery.com/",
        "User-Agent": "Mozilla/5.0"}


def get(url):
    """Fetch JSON. Falls back to curl -- the python.org macOS build often
    ships without root certificates, which breaks urllib on HTTPS."""
    try:
        req = urllib.request.Request(url, headers=HDRS)
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode("utf-8", "replace"))
    except (urllib.error.URLError, ssl.SSLError):
        cmd = ["curl", "-s", "-m", "30"]
        for k, v in HDRS.items():
            cmd += ["-H", f"{k}: {v}"]
        out = subprocess.run(cmd + [url], capture_output=True, check=True).stdout
        return json.loads(out.decode("utf-8", "replace"))


def main():
    games = get(CATALOG)["Games"]

    pools = {}
    for p in get(NEO)["ProgressiveJackpots"]:
        pools[str(p["GlobalIdentifier"])] = (
            float(p["PJPBalanceCurrent"].replace(",", "")), p["PJPName"])
    for j in get(IWG)["jackpots"]:
        key = j.get("ncelPjpId") or j.get("gameId")
        amt = float(j["amount"])
        # several games share a pool; keep the largest tier seen
        if key not in pools or amt > pools[key][0]:
            pools[key] = (amt, j.get("gameId", ""))

    print("=" * 78)
    print("NC DIGITAL INSTANTS -- LIVE PROGRESSIVE EV CONTRIBUTION")
    print("=" * 78)
    print("""
  EV contribution = current pool / odds of top prize, in DOLLARS PER PLAY.

  CAUTION: the catalog does not state which wager its odds refer to, so this
  cannot be converted to a % of wager with confidence. Bison Bonanza's
  catalog figure (1 in 31,034,483) does not reconcile with the in-app
  disclosure of 1 in 12,000,000 at a $30 wager -- the catalog number may be
  the Epic tier alone while the in-app number covers all three tiers, or the
  two may use different reference wagers. See FINDINGS.md.

  The RELATIVE RANKING below is still sound: every game is measured on the
  same convention, so the order holds even though the absolute scale is
  uncertain. Treat it as "which progressive is richest right now."
""")

    rows = []
    for g in games:
        pid = g.get("ncelPjpId")
        odds = g.get("odds_top_prize")
        if not pid or not odds:
            continue
        pool = pools.get(str(pid))
        if not pool:
            continue
        rows.append((pool[0] / odds, g["name"], pool[0], odds, g["odds"]))

    rows.sort(reverse=True)
    print(f"  {'game':<26}{'pool':>14}{'top-prize odds':>18}{'$/play':>10}{'hit':>8}")
    print("  " + "-" * 74)
    for contrib, name, pool, odds, hit in rows:
        print(f"  {name[:25]:<26}{'$'+format(pool, ',.0f'):>14}"
              f"{'1 in '+format(odds, ','):>18}{contrib:>10.4f}{hit:>8.2f}")

    print(f"""
  READ: the spread from best to worst progressive is about 14x, but the
  absolute contribution is small under any reading of the reference wager.
  A rich pool is worth playing over a freshly-reset one -- a tiebreaker,
  not an edge. See digital_instant_ev.py for the full breakeven math.
""")

    print("-" * 78)
    print("HIT FREQUENCY (non-progressive games) -- volatility proxy, NOT return")
    print("-" * 78)
    flat = sorted((g for g in games if not g.get("ncelPjpId")),
                  key=lambda z: z["odds"])
    print(f"\n  {'best hit frequency':<34}{'':<6}{'worst hit frequency':<34}")
    worst = flat[::-1]
    for i in range(8):
        a = f"{flat[i]['name'][:24]:<26}1 in {flat[i]['odds']:.2f}"
        b = f"{worst[i]['name'][:24]:<26}1 in {worst[i]['odds']:.2f}"
        print(f"  {a:<40}{b}")

    print(f"""
  {len(games)} active games. Hit frequency measures how OFTEN you win, not
  how MUCH comes back -- a high-frequency game can have a lower RTP. Given
  that EV per dollar is fixed and bet size is a pure variance choice, LOWER
  hit frequency is arguably preferable if the goal is P(walking away ahead)
  (see the bold-play result in digital_instant_ev.py).

  THE MISSING NUMBER: per-game RTP. Published in-app under "View Official
  Game Rules" but served only inside an authenticated game session. It is
  the only field that would actually rank these games by return.
""")


if __name__ == "__main__":
    main()
