"""NFL game prices on Kalshi and Polymarket vs the sportsbook line and the model.

    python -m markets.nfl                     # next week and the one after
    python -m markets.nfl --weeks 12 --min-edge 0.03 --ntfy https://ntfy.example/topic

For every upcoming game it lines up:
  book    no-vig home win probability from the sportsbook moneyline (nflverse schedule data)
  model   nflmodel, Kalman ratings + QB and injury adjustment
  kalshi  / poly: bid-ask for the HOME team to win, from each venue's live order book

and flags:
  value   buying a side at a venue's ask, with its taker fee, has after-tax EV of --min-edge or more,
          using the book's fair price as the true probability (the model says whether it agrees)
  arb     home on one venue plus away on the other pays off after fees AND after tax in both outcomes

Taxes (markets/tax.py) default to gambling treatment at 35% federal with 90% of losses deductible,
and 6.99% Connecticut with no loss deduction. Settings: --tax, --fed-rate, --state-rate, --no-itemize.

Read-only: fetches public prices, never places orders. Caveat: the book line in nflverse's schedule
is refreshed a few times a day, so a "value" flag can just mean the line has moved since: check a
live sportsbook before acting. Games that have kicked off are skipped (prices move in-play).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from datetime import date, datetime, timedelta, timezone

from .http import get_json, post_text
from .tax import DEFAULT_FED, DEFAULT_STATE, DEFAULT_TREATMENT, Tax

KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"

# venue abbreviations -> nflverse
ALIAS = {"LAR": "LA", "JAC": "JAX", "WSH": "WAS", "GNB": "GB", "KAN": "KC", "NWE": "NE", "NOR": "NO",
         "SFO": "SF", "TAM": "TB", "LVR": "LV", "OAK": "LV", "SD": "LAC", "STL": "LA", "ARZ": "ARI"}


def team(code: str) -> str:
    c = code.upper()
    return ALIAS.get(c, c)


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


# ----------------------------------------------------------------------------- venue quotes

@dataclass
class Quote:
    """Prices for HOME to win (away is 1 - these). Dollars, 0..1."""
    venue: str
    teams: frozenset
    day: date                     # date in the venue's listing (UTC, can be a day after the ET date)
    home_bid: float | None = None
    home_ask: float | None = None
    away_bid: float | None = None
    away_ask: float | None = None
    home_ask_size: float | None = None
    away_ask_size: float | None = None
    fee: tuple = ("none",)
    url: str = ""
    raw_home: str = ""            # which team the venue listed as "home" side, filled when matched

    def fee_at(self, p: float) -> float:
        if self.fee[0] == "kalshi":
            return 0.07 * p * (1 - p)
        if self.fee[0] == "polymarket":
            _, rate, exp = self.fee
            return rate * (p * (1 - p)) ** exp
        return 0.0


def kalshi_quotes() -> list[dict]:
    """Per game: {teams, day, per-team (bid, ask, ask_size)}."""
    out, cursor = [], ""
    for _ in range(10):
        d = get_json(f"{KALSHI}/events?series_ticker=KXNFLGAME&status=open&with_nested_markets=true&limit=100"
                     + (f"&cursor={cursor}" if cursor else ""))
        for e in d.get("events", []):
            m = re.search(r"-(\d\d)([A-Z]{3})(\d\d)", e.get("event_ticker", ""))
            if not m:
                continue
            day = datetime.strptime(f"{m.group(3)} {m.group(2)} 20{m.group(1)}", "%d %b %Y").date()
            sides = {}
            for mk in e.get("markets") or []:
                if mk.get("status") != "active":
                    continue
                t = team(mk["ticker"].rsplit("-", 1)[-1])
                sides[t] = (_f(mk.get("yes_bid_dollars")) or None, _f(mk.get("yes_ask_dollars")) or None,
                            _f(mk.get("yes_ask_size_fp")))
            if len(sides) == 2:
                out.append({"venue": "kalshi", "teams": frozenset(sides), "day": day, "sides": sides,
                            "fee": ("kalshi",), "url": "https://kalshi.com/markets/kxnflgame"})
        cursor = d.get("cursor")
        if not cursor:
            break
    log(f"kalshi: {len(out)} NFL games")
    return out


def polymarket_quotes() -> list[dict]:
    events = []
    for off in range(0, 1500, 100):
        page = get_json(f"{GAMMA}/events?tag_slug=nfl&closed=false&active=true&limit=100&offset={off}")
        events += page
        if len(page) < 100:
            break
    out, tokens = [], {}
    for e in events:
        m = re.match(r"^nfl-([a-z]+)-([a-z]+)-(\d{4}-\d\d-\d\d)$", e.get("slug", ""))
        if not m:
            continue
        away, home = team(m.group(1)), team(m.group(2))
        ml = next((x for x in e.get("markets") or [] if x.get("sportsMarketType") == "moneyline"
                   and not x.get("closed") and x.get("acceptingOrders") is not False), None)
        if not ml:
            continue
        try:
            toks = json.loads(ml.get("clobTokenIds") or "[]")
        except ValueError:
            continue
        if len(toks) != 2:
            continue
        fee = ("none",)
        fs = ml.get("feeSchedule")
        if ml.get("feesEnabled") and isinstance(fs, dict) and fs.get("rate"):
            fee = ("polymarket", float(fs["rate"]), float(fs.get("exponent") or 1))
        q = {"venue": "polymarket", "teams": frozenset((away, home)), "day": date.fromisoformat(m.group(3)),
             "sides": {}, "fee": fee, "url": f"https://polymarket.com/event/{e['slug']}",
             "_tokens": {away: toks[0], home: toks[1]}}
        out.append(q)
        tokens.update({toks[0]: (q, away), toks[1]: (q, home)})
    # live order books (Gamma's cached best bid/ask can lag)
    ids = list(tokens)
    for i in range(0, len(ids), 100):
        try:
            books = get_json(f"{CLOB}/books", body=[{"token_id": t} for t in ids[i:i + 100]])
        except Exception as ex:  # noqa: BLE001
            log(f"polymarket: book fetch failed: {ex}")
            continue
        for b in books or []:
            q, t = tokens.get(b.get("asset_id"), (None, None))
            if not q:
                continue
            bids = [(float(x["price"]), float(x["size"])) for x in b.get("bids", [])]
            asks = [(float(x["price"]), float(x["size"])) for x in b.get("asks", [])]
            bb = max(bids, default=(None, None))[0]
            ba, bs = min(asks, default=(None, None))
            q["sides"][t] = (bb, ba, bs)
    out = [q for q in out if len(q["sides"]) == 2]
    log(f"polymarket: {len(out)} NFL games")
    return out


# ----------------------------------------------------------------------------- matching and flags

def _kickoff_utc(gameday: str, gametime: str) -> datetime:
    """US Eastern -> UTC without tz database: DST from the 2nd Sunday of March to the 1st Sunday of Nov."""
    d = date.fromisoformat(gameday)
    def nth_sunday(month, n):
        first = date(d.year, month, 1)
        return first + timedelta(days=(6 - first.weekday()) % 7 + 7 * (n - 1))
    dst = nth_sunday(3, 2) <= d < nth_sunday(11, 1)
    h, m = (int(x) for x in gametime.split(":")[:2])
    return datetime(d.year, d.month, d.day, h, m, tzinfo=timezone.utc) + timedelta(hours=4 if dst else 5)


@dataclass
class Row:
    game_id: str
    week: int
    kickoff: str
    away: str
    home: str
    book: float | None
    model: float
    model_base: float
    qbs: str
    kickoff_iso: str = ""
    venues: dict = field(default_factory=dict)     # venue -> {home_bid, home_ask, away_bid, away_ask, ...}
    flags: list = field(default_factory=list)
    near: list = field(default_factory=list)       # profitable before tax, not after


def build(preds, quotes, min_edge: float, now: datetime, tax: Tax) -> list[Row]:
    from nflmodel import data as bdata   # for kickoff times
    sched = {g.game_id: g for g in bdata.schedule(preds[0].season)} if preds else {}
    rows = []
    for p in preds:
        g = sched.get(p.game_id)
        ko = _kickoff_utc(p.gameday, g.gametime if g else "13:00")
        if ko <= now:
            continue
        r = Row(p.game_id, p.week, ko.strftime("%a %d %b %H:%MZ"), p.away, p.home, p.book, p.adjusted, p.base,
                f"{p.away_qb} / {p.home_qb}", ko.isoformat())
        gd = date.fromisoformat(p.gameday)
        for q in quotes:
            if q["teams"] != frozenset((p.home, p.away)) or abs((q["day"] - gd).days) > 1:
                continue
            hb, ha, hs = q["sides"][p.home]
            ab, aa, as_ = q["sides"][p.away]
            qq = Quote(q["venue"], q["teams"], q["day"], hb, ha, ab, aa, hs, as_, q["fee"], q["url"])
            r.venues[q["venue"]] = qq
            if p.book is None:
                continue
            for side, ask, size, fair, mod in (("home", ha, hs, p.book, p.adjusted),
                                               ("away", aa, as_, 1 - p.book, 1 - p.adjusted)):
                if ask is None:
                    continue
                cost = ask + qq.fee_at(ask)
                pre = fair - cost
                edge = tax.ev(fair, cost)          # after-tax EV per contract
                if edge >= min_edge:
                    who = p.home if side == "home" else p.away
                    agree = "model agrees" if tax.ev(mod, cost) > 0 else "model disagrees"
                    r.flags.append({
                        "kind": "value", "venue": q["venue"], "team": who, "ask": ask, "cost": round(cost, 4),
                        "fair": round(fair, 4), "edge": round(edge, 4), "pretax": round(pre, 4),
                        "breakeven": round(tax.breakeven(cost), 4), "model": round(mod, 4), "size": size,
                        "text": f"value  buy {who} on {q['venue']} at {ask:.2f} (cost {cost:.3f} with fee), "
                                f"book fair {fair:.3f}, break-even {tax.breakeven(cost):.3f}: "
                                f"EV {edge * 100:+.1f}c after tax ({pre * 100:+.1f}c before), model {mod:.3f} ({agree})"
                                + (f", {size:,.0f} available" if size else ""),
                        "url": q["url"]})
                elif pre >= min_edge:
                    r.near.append(f"{p.away}@{p.home}: {p.home if side == 'home' else p.away} on {q['venue']} at "
                                  f"{ask:.2f} is {pre * 100:+.1f}c before tax, {edge * 100:+.1f}c after")
        # cross-venue arbitrage
        vs = list(r.venues.values())
        for a in vs:
            for b in vs:
                if a is b or a.home_ask is None or b.away_ask is None:
                    continue
                ca = a.home_ask + a.fee_at(a.home_ask)
                cb = b.away_ask + b.fee_at(b.away_ask)
                cost = ca + cb
                if cost < 1 - 1e-9:
                    worst = min(tax.arb(ca, cb))     # after tax, in whichever outcome is worse
                    if worst > 0:
                        r.flags.append({
                            "kind": "arb", "edge": round(worst, 4), "pretax": round(1 - cost, 4),
                            "text": f"arb    {p.home} on {a.venue} at {a.home_ask:.2f} + {p.away} on {b.venue} at "
                                    f"{b.away_ask:.2f} = {cost:.3f} with fees: {(1 - cost) * 100:+.1f}c per $1 before "
                                    f"tax, at least {worst * 100:+.1f}c after",
                            "url": f"{a.url} {b.url}"})
                    else:
                        r.near.append(f"{p.away}@{p.home}: arb {p.home} on {a.venue} + {p.away} on {b.venue} pays "
                                      f"{(1 - cost) * 100:+.1f}c before tax but {worst * 100:+.1f}c after "
                                      f"(the losing leg's loss isn't fully deductible)")
        rows.append(r)
    return rows


def _pct(x):
    return f"{x * 100:5.1f}" if x is not None else "    -"


def print_rows(rows: list[Row], tax: Tax):
    print(tax.describe())
    if tax.treatment != "none":
        print(tax.table())
    print("\nHome team's win probability (%). Venue columns: bid-ask to buy HOME on that venue.\n")
    print(f"{'kickoff (UTC)':17} {'game':11} {'book':>5} {'model':>5}   {'kalshi':>11}   {'poly':>11}  QBs (away / home)")
    for r in sorted(rows, key=lambda r: (r.kickoff_iso, r.game_id)):
        def v(name):
            q = r.venues.get(name)
            if not q:
                return "          -"
            return f"{_pct(q.home_bid).strip():>5}-{_pct(q.home_ask).strip():<5}"
        print(f"{r.kickoff:17} {r.away + '@' + r.home:11} {_pct(r.book)} {_pct(r.model)}   {v('kalshi')}   {v('polymarket')}  {r.qbs}")
    flags = [(r, f) for r in rows for f in r.flags]
    print(f"\n== flags ({len(flags)})")
    for r, f in sorted(flags, key=lambda x: -x[1]["edge"]):
        print(f"  {r.away}@{r.home} wk{r.week}  {f['text']}")
        print(f"      {f['url']}")
    if not flags:
        print("  none: no venue price has after-tax EV above the threshold, and no cross-venue arb survives tax.")
    near = [n for r in rows for n in r.near]
    if near:
        print(f"\n== clear the threshold before tax, not after ({len(near)})")
        for n in near[:15]:
            print(f"  {n}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="markets.nfl", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--weeks", help="comma list of weeks (default: next unplayed week and the one after)")
    ap.add_argument("--min-edge", type=float, default=0.02,
                    help="flag when after-tax EV per contract is at least this (dollars; default 0.02 = 2c)")
    ap.add_argument("--tax", choices=["gambling", "capital", "1256", "none"], default=DEFAULT_TREATMENT,
                    help="how winnings are taxed (default gambling; see markets/tax.py)")
    ap.add_argument("--fed-rate", type=float, default=DEFAULT_FED, help="federal marginal rate (default 0.35)")
    ap.add_argument("--state-rate", type=float, default=DEFAULT_STATE, help="state rate (default 0.0699, CT)")
    ap.add_argument("--no-itemize", action="store_true",
                    help="you take the standard deduction: gambling losses save no federal tax")
    ap.add_argument("--state-loss-share", type=float, default=0.0,
                    help="share of gambling losses your state lets you deduct (default 0, Connecticut)")
    ap.add_argument("--engine", choices=["kalman", "logit"], default="kalman")
    ap.add_argument("--json", metavar="FILE", help="write rows and flags to a JSON file")
    ap.add_argument("--ntfy", metavar="URL", help="POST flags to this ntfy topic URL (only when there are flags)")
    a = ap.parse_args(argv)

    from nflmodel.api import predict_weeks
    weeks = [int(w) for w in a.weeks.split(",")] if a.weeks else None
    log("model: computing probabilities...")
    preds = predict_weeks(weeks, engine=a.engine)
    quotes = []
    for fn in (kalshi_quotes, polymarket_quotes):
        try:
            quotes += fn()
        except Exception as ex:  # noqa: BLE001 - one venue down shouldn't stop the other
            log(f"{fn.__name__}: failed: {ex}")
    tax = Tax(a.tax, a.fed_rate, a.state_rate, not a.no_itemize, state_loss_share=a.state_loss_share)
    rows = build(preds, quotes, a.min_edge, datetime.now(timezone.utc), tax)
    print_rows(rows, tax)

    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump({"generated": datetime.now(timezone.utc).isoformat(), "min_edge": a.min_edge,
                       "tax": tax.describe(),
                       "rows": [{**{k: v for k, v in asdict(r).items() if k != "venues"},
                                 "venues": {n: {k: v for k, v in asdict(q).items() if k != "teams"}
                                            for n, q in r.venues.items()}} for r in rows]},
                      fh, indent=2, default=str)
        log(f"wrote {a.json}")
    flags = [(r, f) for r in rows for f in r.flags]
    if a.ntfy and flags:
        text = "\n".join(f"{r.away}@{r.home}: {f['text']}" for r, f in sorted(flags, key=lambda x: -x[1]["edge"])[:6])
        try:
            post_text(a.ntfy, text, title=f"nfl markets: {len(flags)} flag(s)")
        except Exception as ex:  # noqa: BLE001
            log(f"ntfy failed: {ex}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
