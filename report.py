"""Daily report: NFL model predictions next to the sportsbook, Kalshi and Polymarket.

    python report.py            # writes README.md, reports/<season>/week-NN.md, data/<season>/...

Run by .github/workflows/update.yml every morning. Each run:
  1. predicts the next unplayed week and the one after (nflmodel: Kalman ratings + QB/injury adjustment)
  2. reads live Kalshi and Polymarket order books (public, read-only)
  3. saves every game that hasn't kicked off into data/<season>/ledger.json, overwriting its earlier
     snapshot, so a game's entry is the last prediction and prices taken before kickoff
  4. fills in results for finished games and scores everyone (model, sportsbook, Kalshi, Polymarket)
     on the same games: the season record
  5. writes the Markdown pages

Settings (environment variables): MIN_EDGE (after-tax dollars per $1 contract, default 0.02),
TAX_TREATMENT (gambling | capital | 1256 | none), TAX_FED, TAX_STATE, TAX_ITEMIZE (1/0).
"""
from __future__ import annotations

import json
import math
import os
import sys
from datetime import datetime, timedelta, timezone

from nflmodel import data as bdata
from nflmodel.api import predict_weeks
from markets.nfl import _kickoff_utc, build, kalshi_quotes, polymarket_quotes
from markets.tax import DEFAULT_FED, DEFAULT_STATE, DEFAULT_TREATMENT, Tax

ROOT = os.path.dirname(os.path.abspath(__file__))
MIN_EDGE = float(os.environ.get("MIN_EDGE", "0.02"))


def tax_from_env() -> Tax:
    return Tax(os.environ.get("TAX_TREATMENT", DEFAULT_TREATMENT),
               float(os.environ.get("TAX_FED", DEFAULT_FED)),
               float(os.environ.get("TAX_STATE", DEFAULT_STATE)),
               os.environ.get("TAX_ITEMIZE", "1") != "0")


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


# ----------------------------------------------------------------------------- formatting

def et(ko_utc: datetime) -> str:
    """Kickoff in US Eastern, e.g. 'Thu 26 Nov 4:30 PM ET' (same DST rule as markets.nfl)."""
    d = ko_utc.date()
    first_mar, first_nov = d.replace(month=3, day=1), d.replace(month=11, day=1)
    dst_start = first_mar + timedelta(days=(6 - first_mar.weekday()) % 7 + 7)
    dst_end = first_nov + timedelta(days=(6 - first_nov.weekday()) % 7)
    local = ko_utc - timedelta(hours=4 if dst_start <= d < dst_end else 5)
    h = local.hour % 12 or 12
    return f"{local:%a %d %b} {h}:{local:%M} {'AM' if local.hour < 12 else 'PM'} ET"


def pct(x: float | None) -> str:
    return "–" if x is None else f"{x * 100:.0f}%"


def mid(v: dict | None) -> float | None:
    """Home win probability implied by a venue: middle of the home bid and ask."""
    if not v or v.get("home_bid") is None or v.get("home_ask") is None:
        return None
    return (v["home_bid"] + v["home_ask"]) / 2


def fav(e: dict, margin: float | None) -> str:
    """'BUF by 3.0' from a home-minus-away margin."""
    if margin is None:
        return "–"
    if abs(margin) < 0.05:
        return "even"
    return f"{e['home'] if margin > 0 else e['away']} by {abs(margin):.1f}"


# ----------------------------------------------------------------------------- ledger

def ledger_path(season: int) -> str:
    return os.path.join(ROOT, "data", str(season), "ledger.json")


def load_ledger(season: int) -> dict:
    p = ledger_path(season)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def save_json(path: str, obj) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=1, sort_keys=True, default=str)
        f.write("\n")


def snapshot(p, row, now: datetime) -> dict:
    """One game's prediction and prices, as stored in the ledger."""
    venues = {}
    for name, q in (row.venues if row else {}).items():
        venues[name] = {k: getattr(q, k) for k in ("home_bid", "home_ask", "away_bid", "away_ask",
                                                    "home_ask_size", "away_ask_size", "url")}
    r = lambda x, n=4: None if x is None else round(x, n)
    score = p.score
    return {
        "game_id": p.game_id, "week": p.week, "gameday": p.gameday, "away": p.away, "home": p.home,
        "kickoff": row.kickoff_iso if row else None,
        "model": r(p.adjusted), "model_base": r(p.base), "book": r(p.book),
        "margin": r(p.margin, 2), "total": r(p.total, 2), "score": [r(s, 1) for s in score] if score else None,
        "spread": p.spread, "total_line": p.total_line,
        "away_qb": p.away_qb, "home_qb": p.home_qb, "qb_delta": [r(x, 3) for x in p.qb_delta],
        "injuries": [r(x, 2) for x in p.injuries],
        "venues": venues, "flags": [{k: v for k, v in f.items() if k != "text"} | {"text": f["text"]}
                                    for f in (row.flags if row else [])],
        "near": list(row.near) if row else [],
        "snapshot": now.isoformat(timespec="minutes"),
    }


# ----------------------------------------------------------------------------- scoring

def record(ledger: dict, tax: Tax) -> dict:
    """Log loss / Brier / accuracy for each source on the games where it had a number, and on the
    games where all four did; plus the paper result of every value flag."""
    done = [e for e in ledger.values() if e.get("result") and e["result"][0] != e["result"][1]]
    src = {
        "Model": lambda e: e["model"],
        "Sportsbook (no-vig)": lambda e: e["book"],
        "Kalshi (mid)": lambda e: mid(e["venues"].get("kalshi")),
        "Polymarket (mid)": lambda e: mid(e["venues"].get("polymarket")),
    }

    def stats(pairs):
        if not pairs:
            return None
        pairs = [(min(max(p, 1e-4), 1 - 1e-4), y) for p, y in pairs]
        n = len(pairs)
        return {"n": n,
                "logloss": -sum(y * math.log(p) + (1 - y) * math.log(1 - p) for p, y in pairs) / n,
                "brier": sum((p - y) ** 2 for p, y in pairs) / n,
                "acc": sum((p > 0.5) == y for p, y in pairs) / n}

    homewin = lambda e: int(e["result"][1] > e["result"][0])
    common = [e for e in done if all(f(e) is not None for f in src.values())]
    out = {"games": len(done), "common": len(common), "own": {}, "same": {}}
    for name, f in src.items():
        out["own"][name] = stats([(f(e), homewin(e)) for e in done if f(e) is not None])
        out["same"][name] = stats([(f(e), homewin(e)) for e in common])
    # paper result of value flags: $1 contracts at the flagged cost
    bets = []
    for e in done:
        for fl in e.get("flags", []):
            if fl.get("kind") != "value":
                continue
            won = (fl["team"] == e["home"]) == bool(homewin(e))
            c = fl["cost"]
            pre = (1 - c) if won else -c
            post = (1 - c) * (1 - tax.win_rate) if won else -c * (1 - tax.loss_rate)
            bets.append((pre, post))
    out["flags"] = {"n": len(bets), "pretax": sum(b[0] for b in bets), "aftertax": sum(b[1] for b in bets)}
    return out


# ----------------------------------------------------------------------------- pages

def week_table(entries: list[dict], now: datetime) -> list[str]:
    out = ["| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) "
           "| Total (model / line) | Starting QBs | Result |",
           "|---|---|---:|---:|---:|---:|---|---|---|---|---|"]
    for e in sorted(entries, key=lambda e: (e.get("kickoff") or "", e["game_id"])):
        ko = datetime.fromisoformat(e["kickoff"]) if e.get("kickoff") else None
        sc = e.get("score")
        score = f"{e['away']} {sc[0]:.0f} – {e['home']} {sc[1]:.0f}" if sc else "–"
        sp = f"{fav(e, e.get('margin'))} / {fav(e, e.get('spread'))}"
        tt = (f"{e['total']:.1f} / {e['total_line'] if e.get('total_line') is not None else '–'}"
              if e.get("total") is not None else "–")
        qbs = " / ".join(q for q in (e.get("away_qb"), e.get("home_qb")) if q)
        if e.get("result"):
            res = f"**{e['away']} {e['result'][0]:.0f} – {e['home']} {e['result'][1]:.0f}**"
        elif ko and ko <= now:
            res = "in progress"
        else:
            res = ""
        out.append(f"| {et(ko) if ko else e['gameday']} | {e['away']} @ **{e['home']}** | {pct(e['model'])} "
                   f"| {pct(e['book'])} | {pct(mid(e['venues'].get('kalshi')))} "
                   f"| {pct(mid(e['venues'].get('polymarket')))} | {score} | {sp} | {tt} | {qbs} | {res} |")
    return out


def flags_section(entries: list[dict], now: datetime, tax: Tax) -> list[str]:
    live = [e for e in entries if e.get("kickoff") and datetime.fromisoformat(e["kickoff"]) > now]
    flags = [(e, f) for e in live for f in e.get("flags", [])]
    near = [n for e in live for n in e.get("near", [])]
    out = [f"**Price checks** (after fees and tax; {tax.describe()}):", ""]
    if flags:
        for e, f in sorted(flags, key=lambda x: -x[1]["edge"]):
            out.append(f"- {e['away']} @ {e['home']}: {f['text']}")
    else:
        out.append(f"- No venue price beats the sportsbook's fair price by {MIN_EDGE * 100:.0f}¢ or more after "
                   "fees and tax, and no cross-venue arbitrage survives tax.")
    if near:
        out.append(f"- {len(near)} price(s) clear that bar before tax but not after, e.g. {near[0]}.")
    return out


def record_section(rec: dict, season: int, tax: Tax) -> list[str]:
    out = [f"## {season} season record", ""]
    if not rec["games"]:
        return out + ["No finished games recorded yet. Each game is scored on the last prediction and prices "
                      "saved before its kickoff.", ""]
    out += [f"{rec['games']} finished games with a saved pre-kickoff prediction; {rec['common']} had all four "
            "numbers. Lower log loss and Brier score are better.", "",
            "| Source | Games | Log loss | Brier | Picked winner |", "|---|---:|---:|---:|---:|"]
    for name, s in rec["same"].items():
        if s:
            out.append(f"| {name} | {s['n']} | {s['logloss']:.3f} | {s['brier']:.3f} | {s['acc']:.0%} |")
    out += ["", "On every game where each source had a number:", "",
            "| Source | Games | Log loss | Brier | Picked winner |", "|---|---:|---:|---:|---:|"]
    for name, s in rec["own"].items():
        if s:
            out.append(f"| {name} | {s['n']} | {s['logloss']:.3f} | {s['brier']:.3f} | {s['acc']:.0%} |")
    fl = rec["flags"]
    out += ["", f"Value flags: {fl['n']} settled, paper result {fl['pretax']:+.2f} before tax and "
            f"{fl['aftertax']:+.2f} after tax, in dollars per $1 contract.", ""]
    return out


INTRO = """# NFL predictions vs prediction markets

Updated every morning by a GitHub Actions workflow. Each game shows:

- **Model:** the home team's win probability from an efficiency model with Bayesian
  team ratings. It uses Kalman-filter ratings of EPA per play and points, plus a starting-QB and injury adjustment ([how it works](nflmodel/README.md)).
- **Sportsbook:** the closing or current moneyline with the bookmaker's margin removed (from
  [nflverse](https://github.com/nflverse/nflverse-data)).
- **Kalshi / Polymarket:** the middle of the live bid and ask for the home team.
- **Projected score, spread and total:** the model's centre estimate. Real results scatter about
  13 points either way.

The home team is in **bold**. Probabilities are the home team's chance of winning.
"""

ABOUT = """## About

- **Honest track record:** each game is scored on the last prediction and prices saved before
  kickoff ([data/](data/)). Nothing is recomputed after the fact.
- **Backtest:** over 2016–2025 the model is less accurate than the sportsbook. Log loss is 0.628
  for the model against 0.609 for the market, and the model picks 64.9% of winners against 66.8%
  for the market. Its spread and total picks win about half the time.
- **Not betting advice:** this is a research project. Prices move, the sportsbook line in the data
  can be hours old, and after tax a fair price loses money (see [markets/tax.py](markets/tax.py)).
- **Read-only:** the code only reads public data and never places orders.
- **License:** [GPL-3.0](LICENSE). Data keeps its own terms.
- **Data:** [nflverse](https://github.com/nflverse/nflverse-data) (CC-BY 4.0) and the public Kalshi
  and Polymarket market-data APIs.

Run it yourself: `python report.py` (Python 3.11+, standard library only), or `python -m nflmodel
predict` and `python -m markets.nfl` for the terminal versions.
"""


def write_pages(ledger: dict, weeks: list[int], season: int, now: datetime, tax: Tax) -> None:
    rec = record(ledger, tax)
    stamp = f"_Updated {now:%Y-%m-%d %H:%M} UTC._"
    readme = [INTRO, stamp, ""]
    for wk in weeks:
        es = [e for e in ledger.values() if e["week"] == wk]
        if not es:
            continue
        page = [f"# {season} week {wk}", "", stamp, "", *week_table(es, now), "", *flags_section(es, now, tax), ""]
        path = os.path.join(ROOT, "reports", str(season), f"week-{wk:02d}.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(page))
        readme += [f"## Week {wk}", "", *week_table(es, now), "", *flags_section(es, now, tax), ""]
    readme += record_section(rec, season, tax)
    past = sorted({e["week"] for e in ledger.values()} - set(weeks))
    if past:
        readme += ["Earlier weeks: " + ", ".join(f"[{w}](reports/{season}/week-{w:02d}.md)" for w in past), ""]
    readme.append(ABOUT)
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(readme))
    save_json(os.path.join(ROOT, "data", str(season), "record.json"), rec)


def main() -> int:
    now = datetime.now(timezone.utc)
    tax = tax_from_env()
    log("model: predicting...")
    preds = predict_weeks()
    if not preds:
        log("no upcoming games (off-season): nothing to do")
        return 0
    season = preds[0].season
    quotes = []
    for fn in (kalshi_quotes, polymarket_quotes):
        try:
            quotes += fn()
        except Exception as ex:  # noqa: BLE001 - one venue down shouldn't stop the report
            log(f"{fn.__name__}: failed: {ex}")
    rows = {r.game_id: r for r in build(preds, quotes, MIN_EDGE, now, tax)}   # only games not yet started
    sched = {g.game_id: g for g in bdata.schedule(season)}
    ledger = load_ledger(season)
    for p in preds:
        g = sched.get(p.game_id)
        ko = _kickoff_utc(p.gameday, g.gametime if g else "13:00")
        if ko > now:
            ledger[p.game_id] = snapshot(p, rows.get(p.game_id), now)
            ledger[p.game_id]["kickoff"] = ko.isoformat()
    for gid, e in ledger.items():
        g = sched.get(gid)
        if g and g.played:
            e["result"] = [g.away_score, g.home_score]
    save_json(ledger_path(season), ledger)
    write_pages(ledger, sorted({p.week for p in preds}), season, now, tax)
    log(f"wrote report: {len(ledger)} games in ledger, {sum(len(r.flags) for r in rows.values())} flags")
    return 0


if __name__ == "__main__":
    sys.exit(main())
