"""NFL efficiency model (classic logit and Bayesian Kalman ratings), command line.

  python -m nflmodel predict   [--season 2026] [--week N]      game probabilities vs no-vig moneylines, projected scores
  python -m nflmodel ratings   [--season 2026]                 team ratings
  python -m nflmodel backtest  [--test 2016-2025] [--tune]     walk-forward, week by week, vs the market
  python -m nflmodel coefs     [--train 2016-2025]             fitted coefficients next to the published 2007 ones

Engines: --engine kalman (default) is the Bayesian team-rating filter in kalman.py; --engine logit is
the classic season-stats regression with EPA; --classic is the original (yardage stats,
league-average prior). The QB and injury adjustment runs on top of whichever engine is used.
Run from the repository root. Data: nflverse, cached in .cache/nflmodel.
"""
from __future__ import annotations

import argparse
import datetime as dt
import itertools
import json
import math
import os
import sys
from dataclasses import dataclass

from . import adjust, data, kalman, model
from .model import (CLASSIC_2007, DEFAULT_K, NAMES, Coefs, fit, game_prob, gwp_ratings,
                    opponents_faced, sigmoid, team_stats, training_rows)

CURRENT = dt.date.today().year if dt.date.today().month >= 8 else dt.date.today().year - 1
STAGE2_FROM = 2016   # first season with snap counts for both it and the season before
FIRST = 2002         # first season of team stats used by the Kalman filter


def _range(s: str) -> list[int]:
    a, _, b = s.partition("-")
    return list(range(int(a), int(b or a) + 1))


class Store:
    def __init__(self):
        self.sched = data.schedule(CURRENT)
        self._tg: dict[int, list] = {}
        self._coefs: dict[tuple, Coefs] = {}
        self.players = adjust.Players(CURRENT)
        self._kal: dict = {}

    def tg(self, season: int):
        if season not in self._tg:
            self._tg[season] = data.team_games(season, CURRENT)
        return self._tg[season]

    def games(self, season: int):
        return [g for g in self.sched if g.season == season]


def fit_seasons(st: Store, seasons: list[int]) -> Coefs:
    """Classic training: each season's full-year stats, every regular-season game in it."""
    key = (tuple(seasons), tuple(NAMES), tuple(model.FEATURES.values()))
    if key not in st._coefs:
        rows = []
        for s in seasons:
            stats, _ = team_stats(st.tg(s))
            rows += training_rows(st.games(s), stats)
        st._coefs[key] = fit(rows)
    return st._coefs[key]


def week_ratings(st: Store, co: Coefs, season: int, week: int, k: dict, adjust_opp: bool):
    prior = [g for g in st.tg(season) if g.week < week]
    stats, avg = team_stats(prior, k, st.tg(season - 1) if model.CARRY else None, model.CARRY)
    return gwp_ratings(co, stats, avg, opponents_faced(prior) if adjust_opp else None), stats, avg, prior


def walk_forward(st: Store, seasons: list[int], k: dict, adjust_opp: bool, train_years: int,
                 coefs_override: Coefs | None = None, played_only: bool = True):
    """Yield (game, model_p, market_p) for each game, using only data before its week."""
    for s in seasons:
        co = coefs_override or fit_seasons(st, list(range(s - train_years, s)))
        for w in sorted({g.week for g in st.games(s)}):
            r, *_ = week_ratings(st, co, s, w, k, adjust_opp)
            for g in st.games(s):
                if g.week == w and (not played_only or (g.played and g.home_score != g.away_score)):
                    yield g, game_prob(co, r, g.home, g.away, g.neutral), g.market_home_prob()


# ----------------------------------------------------------------------------- engines

def kalman_run(st: Store, last: int, prior_to: int, upto=None):
    """Kalman predictions for every game FIRST..last, with priors measured on FIRST..prior_to."""
    key = (last, prior_to, upto)
    if key not in st._kal:
        seasons = list(range(FIRST, last + 1))
        tg = {s: st.tg(s) for s in seasons}
        gs = {s: st.games(s) for s in seasons}
        kalman.attach_points(tg, gs)
        kalman.use_points(True)
        gmap = {g.game_id: g for s in seasons for g in gs[s]}
        pri = kalman.estimate_priors({s: tg[s] for s in range(FIRST, prior_to + 1)}, gmap)
        preds, filt = kalman.run(seasons, tg, gs, pri, kalman.Hyper(), upto)
        st._kal[key] = (preds, filt, pri)
    return st._kal[key]


def base_rows(st: Store, seasons: list[int], a, played_only: bool = True, upto=None, prior_to=None):
    """(game, home win prob, market prob) from the engine in use, never using the game's own week."""
    if a.engine == "logit":
        rows = list(walk_forward(st, seasons, DEFAULT_K, False, a.train_years, played_only=played_only))
        return [r for r in rows if upto is None or r[0].week == upto[1]]
    preds, _, _ = kalman_run(st, max(seasons), prior_to or min(seasons) - 1, upto)
    out = []
    for s in seasons:
        mm = kalman.fit_margin([p for p in preds if FIRST + 2 <= p.game.season < s])
        for p in preds:
            g = p.game
            if g.season != s or (upto and g.week != upto[1]):
                continue
            if played_only and not (g.played and g.home_score != g.away_score):
                continue
            out.append((g, mm.prob(p), g.market_home_prob()))
    return out


@dataclass
class ScorePred:
    margin: float      # expected home minus away points
    msd: float         # sd of the actual margin around it
    total: float       # expected total points
    tsd: float

    def scores(self, margin: float | None = None, total: float | None = None) -> tuple[float, float]:
        """(away, home) expected points."""
        m = self.margin if margin is None else margin
        t = self.total if total is None else total
        return (t - m) / 2, (t + m) / 2


def score_preds(st: Store, seasons: list[int], upto=None, prior_to=None) -> dict[str, ScorePred]:
    """Kalman margin and total for every game in `seasons`, models fit only on earlier seasons."""
    preds, _, _ = kalman_run(st, max(seasons), prior_to or min(seasons) - 1, upto)
    out = {}
    for s in seasons:
        past = [p for p in preds if FIRST + 2 <= p.game.season < s]
        mm, tm = kalman.fit_margin(past), kalman.fit_total(past)
        for p in preds:
            if p.game.season != s or (upto and p.game.week != upto[1]):
                continue
            mv = mm.sd ** 2 + sum(mm.beta[c] ** 2 * p.dvar[c] for c in kalman.COMPS)
            out[p.game.game_id] = ScorePred(mm.mean(p), math.sqrt(mv), tm.mean(p), math.sqrt(tm.var(p)))
    return out


def probit(q: float) -> float:
    lo, hi = -10.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if kalman.phi(mid) < q else (lo, mid)
    return (lo + hi) / 2


def adjusted_margin(sp: ScorePred, p: float, q: float) -> float:
    """Shift the margin by as many sds as the QB/injury adjustment moved the win probability."""
    q = min(max(q, 1e-6), 1 - 1e-6)
    p = min(max(p, 1e-6), 1 - 1e-6)
    return sp.margin + (probit(q) - probit(p)) * sp.msd


def total_x(f) -> list[float]:
    """Total-points adjustment features: both teams' QB downgrade and injury load, summed."""
    return [a + b for a, b in zip(f.detail["home"], f.detail["away"])]


def fit_total_adj(rows: list[tuple[float, list[float]]], ridge: float = 50.0) -> list[float]:
    """Ridge least squares of (actual total - predicted total) on total_x. Heavy ridge: small signal."""
    return kalman._lstsq([x for _, x in rows], [r for r, _ in rows], ridge)


def adjusted_total(sp: ScorePred, w: list[float], f) -> float:
    return sp.total + sum(a * b for a, b in zip(w, total_x(f)))


# ----------------------------------------------------------------------------- stage 2 (QB + injuries)

def with_features(st: Store, rows):
    """Attach QB / injury features to walk-forward rows: (game, p, market, GameFeatures)."""
    cache = {}
    out = []
    for g, p, m in rows:
        key = (g.season, g.week)
        if key not in cache:
            cache[key] = (adjust.qb_view(st.players, *key), adjust.usual_share(st.players, *key))
        view, shares = cache[key]
        out.append((g, p, m, adjust.game_features(st.players, g, view, shares)))
    return out


def _s2rows(rows):
    return [(math.log(p / (1 - p)), f.x, int(g.home_score > g.away_score)) for g, p, m, f in rows]


def stage2_weights(st: Store, last_season: int, a) -> list[float]:
    """Weights fit on every season from STAGE2_FROM to last_season (cached on disk)."""
    eng = "classic" if a.classic else a.engine
    tag = f"{eng}-{STAGE2_FROM}-{last_season}-{a.train_years}{'-draft' if adjust.DRAFT_PRIOR else ''}"
    path = os.path.join(data.CACHE, "stage2.json")
    saved = json.load(open(path)) if os.path.exists(path) else {}
    if tag not in saved:
        rows = with_features(st, base_rows(st, list(range(STAGE2_FROM, last_season + 1)), a,
                                           prior_to=STAGE2_FROM - 1))
        saved[tag] = adjust.fit_offset(_s2rows(rows))
        json.dump(saved, open(path, "w"), indent=1)
    return saved[tag]


def total_weights(st: Store, last_season: int, a) -> list[float]:
    """QB/injury weights for the total, fit on STAGE2_FROM..last_season (Kalman engine; cached)."""
    tag = f"total-{STAGE2_FROM}-{last_season}{'-draft' if adjust.DRAFT_PRIOR else ''}"
    path = os.path.join(data.CACHE, "stage2.json")
    saved = json.load(open(path)) if os.path.exists(path) else {}
    if tag not in saved:
        seasons = list(range(STAGE2_FROM, last_season + 1))
        sp = score_preds(st, seasons, prior_to=STAGE2_FROM - 1)
        rows = with_features(st, base_rows(st, seasons, a, prior_to=STAGE2_FROM - 1))
        saved[tag] = fit_total_adj([(g.home_score + g.away_score - sp[g.game_id].total, total_x(f))
                                    for g, p, m, f in rows])
        json.dump(saved, open(path, "w"), indent=1)
    return saved[tag]


# ----------------------------------------------------------------------------- scoring

def score_points(label: str, rows) -> None:
    """rows: (game, model margin, model total). Errors vs the result and vs the closing lines,
    and how often the model's side of the line won (pushes excluded; 52.4% beats -110 vig)."""
    m = [(g, x) for g, x, _ in rows if g.spread is not None]
    t = [(g, x) for g, _, x in rows if g.total_line is not None]
    res = lambda g: g.home_score - g.away_score
    tot = lambda g: g.home_score + g.away_score
    rmse = lambda e: math.sqrt(sum(x * x for x in e) / len(e))
    mae = lambda e: sum(abs(x) for x in e) / len(e)

    def side(pairs, actual, line, gap):
        w = n = 0
        for g, x in pairs:
            act, ln = actual(g), line(g)
            if abs(x - ln) < gap or act == ln:
                continue
            n += 1
            w += (x > ln) == (act > ln)
        return f"{w / n:5.1%} of {n:4}" if n else "    -"

    sl, tl = (lambda g: g.spread), (lambda g: g.total_line)
    print(f"  {label}")
    print(f"    margin  model RMSE {rmse([res(g) - x for g, x in m]):5.2f} MAE {mae([res(g) - x for g, x in m]):5.2f} | "
          f"line RMSE {rmse([res(g) - g.spread for g, _ in m]):5.2f} MAE {mae([res(g) - g.spread for g, _ in m]):5.2f} | "
          f"model side wins: all {side(m, res, sl, 0)}, 3+ pts off line {side(m, res, sl, 3)}")
    print(f"    total   model RMSE {rmse([tot(g) - x for g, x in t]):5.2f} MAE {mae([tot(g) - x for g, x in t]):5.2f} | "
          f"line RMSE {rmse([tot(g) - g.total_line for g, _ in t]):5.2f} MAE {mae([tot(g) - g.total_line for g, _ in t]):5.2f} | "
          f"model side wins: all {side(t, tot, tl, 0)}, 3+ pts off line {side(t, tot, tl, 3)}")


def score(rows) -> dict:
    out = {"n": len(rows)}
    for key, idx in (("model", 1), ("market", 2)):
        rr = [(r[0], r[idx]) for r in rows if r[idx] is not None]
        if not rr:
            continue
        y = [int(g.home_score > g.away_score) for g, _ in rr]
        p = [min(max(q, 1e-6), 1 - 1e-6) for _, q in rr]
        out[key] = {
            "n": len(rr),
            "logloss": -sum(t * math.log(q) + (1 - t) * math.log(1 - q) for t, q in zip(y, p)) / len(rr),
            "brier": sum((q - t) ** 2 for t, q in zip(y, p)) / len(rr),
            "acc": sum((q > 0.5) == t for t, q in zip(y, p)) / len(rr),
        }
    return out


def _line(label: str, sc: dict, key: str = "model") -> None:
    m = sc[key]
    print(f"  {label:40} n={m['n']:5}  log loss {m['logloss']:.4f}  Brier {m['brier']:.4f}  acc {m['acc']:.1%}")


# ----------------------------------------------------------------------------- commands

def cmd_coefs(st: Store, a) -> None:
    model.use_features(True)
    seasons = _range(a.train)
    c = fit_seasons(st, seasons)
    era = fit_seasons(st, list(range(2002, 2007)))
    print("Classic yardage model, logit coefficients (home team stat minus away team stat)\n")
    print(f"{'term':8} {'pub. 2007':>11} {'refit 02-06':>12} {f'refit {seasons[0]}-{seasons[-1]%100:02d}':>12}")
    for n in ["home"] + NAMES:
        print(f"{n:8} {CLASSIC_2007[n]:11.3f} {era.as_dict()[n]:12.3f} {c.as_dict()[n]:12.3f}")
    for label, co, ss in [("published 2007 coefs on 2002-06", Coefs.from_dict(CLASSIC_2007), range(2002, 2007)),
                          ("refit 2002-06", era, range(2002, 2007)),
                          (f"refit {seasons[0]}-{seasons[-1]}", c, seasons)]:
        ok = n = 0
        for s in ss:
            stats, avg = team_stats(st.tg(s))
            r = {t: co.rating(v, avg) for t, v in stats.items()}
            for g in st.games(s):
                if g.played and g.home_score != g.away_score:
                    ok += (game_prob(co, r, g.home, g.away, g.neutral) > 0.5) == (g.home_score > g.away_score)
                    n += 1
        print(f"  retrodictive accuracy, {label}: {ok / n:.1%} ({n} games)")
    model.use_features(False)
    c = fit_seasons(st, seasons)
    print(f"\nEPA model (default), refit {seasons[0]}-{seasons[-1]}:")
    for n, v in c.as_dict().items():
        print(f"  {n:8} {v:9.3f}")


def cmd_backtest(st: Store, a) -> None:
    seasons = _range(a.test)
    k = dict(DEFAULT_K)
    if a.tune:
        best = None
        print("tuning dummy-game counts (efficiency stats x turnover/penalty stats), log loss:")
        for ke, kt in itertools.product([0, 4, 8, 12, 16], [0, 12, 20, 30]):
            kk = {n: (ke if n in ("opass", "orun", "dpass", "drun") else kt) for n in NAMES}
            ll = score(list(walk_forward(st, seasons, kk, False, a.train_years)))["model"]["logloss"]
            print(f"  k_eff={ke:2} k_to={kt:2}  {ll:.4f}")
            if best is None or ll < best[0]:
                best = (ll, kk)
        k = best[1]
        print(f"best: {k}\n")

    print(f"Walk-forward {seasons[0]}-{seasons[-1]}: coefficients from the {a.train_years} prior seasons, "
          f"stats to date only\n")
    late = lambda rows: [r for r in rows if r[0].week >= 6]
    logit_rows = list(walk_forward(st, seasons, k, False, a.train_years))
    sc = score(logit_rows)
    _line("market (no-vig moneyline)", sc, "market")
    _line("market, weeks 6+", score(late(logit_rows)), "market")
    _line(f"{'classic yardage' if a.classic else 'EPA'} season-stats logit", sc)
    _line("  weeks 6+", score(late(logit_rows)))
    base = logit_rows
    if a.engine == "kalman":
        base = base_rows(st, seasons, a)
        _line(f"Kalman ratings (priors from {FIRST}-{seasons[0] - 1})", score(base))
        _line("  weeks 6+", score(late(base)))

    s2 = [s for s in seasons if s >= STAGE2_FROM]
    if len(s2) >= 3:
        feat = with_features(st, [r for r in base if r[0].season in s2])
        adj, loso = [], {}
        for s in s2:   # leave one season out: weights never see the season they predict
            w = loso[s] = adjust.fit_offset(_s2rows([r for r in feat if r[0].season != s]))
            adj += [(g, adjust.adjusted_prob(p, w, f.x), m) for g, p, m, f in feat if g.season == s]
        qb_only = []
        for s in s2:
            rows = [(o, x[:1], y) for o, x, y in _s2rows([r for r in feat if r[0].season != s])]
            w = adjust.fit_offset(rows)
            qb_only += [(g, adjust.adjusted_prob(p, w, f.x[:1]), m) for g, p, m, f in feat if g.season == s]
        _line(f"+ QB adjustment ({s2[0]}-{s2[-1]}, leave-one-season-out)", score(qb_only))
        _line("+ QB and injury adjustment", score(adj))
        _line("  weeks 6+", score(late(adj)))
        w = adjust.fit_offset(_s2rows(feat))
        print("\nstage-2 weights (all seasons): " + ", ".join(f"{n} {v:+.2f}" for n, v in zip(adjust.FEATS, w)))
        print("  qb is per EPA/dropback of starter vs the team's usual mix; the others per full-time starter missing")
        if a.engine == "kalman":
            backtest_scores(st, seasons, s2, feat, loso)


def backtest_scores(st: Store, seasons, s2, feat, loso) -> None:
    """Margin and total against the result and the closing lines; QB/injury shift leave-one-season-out."""
    sp = score_preds(st, seasons)
    print("\nScores, walk-forward, in points (lines = closing spread and over/under)")
    allg = [g for s in seasons for g in st.games(s) if g.played and g.game_id in sp]
    score_points(f"Kalman, all games {seasons[0]}-{seasons[-1]}", [(g, sp[g.game_id].margin, sp[g.game_id].total) for g in allg])
    resid = lambda rows: [(g.home_score + g.away_score - sp[g.game_id].total, total_x(f)) for g, p, m, f in rows]
    tw = {s: fit_total_adj(resid([r for r in feat if r[0].season != s])) for s in s2}
    base = [(g, sp[g.game_id].margin, sp[g.game_id].total) for g, p, m, f in feat]
    adj = [(g, adjusted_margin(sp[g.game_id], p, adjust.adjusted_prob(p, loso[g.season], f.x)),
            adjusted_total(sp[g.game_id], tw[g.season], f)) for g, p, m, f in feat]
    score_points(f"Kalman, decided games {s2[0]}-{s2[-1]}", base)
    score_points("  + QB and injury adjustment (leave-one-season-out)", adj)
    w = fit_total_adj(resid(feat))
    print("  total adjustment, points per unit (all seasons): " + ", ".join(f"{n} {v:+.1f}" for n, v in zip(adjust.FEATS, w)))


def kalman_ratings(st: Store, a) -> None:
    week = max((g.week for g in st.tg(a.season)), default=0) + 1
    preds, filt, pri = kalman_run(st, a.season, a.season - 1, (a.season, week))
    mm = kalman.fit_margin([p for p in preds if FIRST + 2 <= p.game.season < a.season])
    r = filt.ratings({g.home for g in st.games(a.season)})
    rows = []
    for t, x in r.items():
        pts = sum(mm.beta[c] * (x[c + "_o"][0] - x[c + "_d"][0]) for c in kalman.COMPS)
        psd = math.sqrt(sum(mm.beta[c] ** 2 * (x[c + "_o"][1] ** 2 + x[c + "_d"][1] ** 2) for c in kalman.COMPS))
        gwp = kalman.phi(pts / math.sqrt(mm.sd ** 2 + psd ** 2))
        rows.append((pts, psd, gwp, t))
    print(f"{a.season} Kalman ratings through week {week - 1}: points better than an average team on a "
          f"neutral field, with 1 sd of rating uncertainty\n")
    print(f"{'#':>2} {'team':4} {'pts':>6} {'sd':>4}  {'GWP':>5}   {'passO':>6} {'passD':>6} {'runO':>6} {'runD':>6} "
          f"{'ptsO':>5} {'ptsD':>5}")
    for i, (pts, psd, gwp, t) in enumerate(sorted(rows, reverse=True), 1):
        x = r[t]
        print(f"{i:2} {t:4} {pts:+6.1f} {psd:4.1f}  {gwp:5.2f}   {x['pass_o'][0]:+6.3f} {x['pass_d'][0]:+6.3f} "
              f"{x['run_o'][0]:+6.3f} {x['run_d'][0]:+6.3f} {x['pts_o'][0]:+5.1f} {x['pts_d'][0]:+5.1f}")
    print("\npassO/runO: EPA per play above average. passD/runD: EPA allowed (negative = good defence).")
    print("ptsO/ptsD: points scored / allowed per game vs average (negative ptsD = good defence).")
    print(f"margin model: home field {mm.home:.1f} pts, game sd {mm.sd:.1f} pts, "
          + ", ".join(f"beta {c} {v:.2f}" for c, v in mm.beta.items()))


def cmd_ratings(st: Store, a) -> None:
    if a.engine == "kalman":
        return kalman_ratings(st, a)
    co = fit_seasons(st, list(range(a.season - a.train_years, a.season)))
    week = max((g.week for g in st.tg(a.season)), default=0) + 1
    r, stats, avg, _ = week_ratings(st, co, a.season, week, DEFAULT_K, True)
    raw = {t: co.rating(v, avg) for t, v in stats.items()}
    unit = "yds" if a.classic else "EPA"
    print(f"{a.season} GWP through week {week - 1} (chance of beating an average team, neutral site; "
          f"pass/run in {unit} per play, regressed)\n")
    print(f"{'#':>2} {'team':4} {'GWP':>5} {'raw':>5}  {'oPass':>6} {'oRun':>6} {'oInt%':>5} {'oFum%':>5} "
          f"{'dPass':>6} {'dRun':>6} {'dInt%':>5} {'PenY':>5}")
    for i, (t, l) in enumerate(sorted(r.items(), key=lambda x: -x[1]), 1):
        v = stats[t]
        print(f"{i:2} {t:4} {sigmoid(l):5.2f} {sigmoid(raw[t]):5.2f}  {v[0]:6.2f} {v[1]:6.2f} {v[2]*100:5.2f} "
              f"{v[3]*100:5.2f} {v[4]:6.2f} {v[5]:6.2f} {v[6]*100:5.2f} {v[7]:5.2f}")


def cmd_predict(st: Store, a) -> None:
    games = st.games(a.season)
    week = a.week or min((g.week for g in games if not g.played), default=max(g.week for g in games))
    w2 = stage2_weights(st, a.season - 1, a)
    rows = base_rows(st, [a.season], a, played_only=False, upto=(a.season, week), prior_to=a.season - 1)
    feat = with_features(st, rows)
    eng = "classic" if a.classic else {"kalman": "Kalman ratings", "logit": "EPA season-stats logit"}[a.engine]
    print(f"{a.season} week {week}: home team's win probability. 'base' = {eng}, "
          f"'adj' = after QB and injury adjustment\n")
    print(f"{'date':10} {'matchup':11} {'base':>6} {'adj':>6} {'market':>6} {'adj-mkt':>7}  "
          f"{'QBs (away / home, vs usual)':38} {'inj a/h':>7}  result")
    for g, p, m, f in sorted(feat, key=lambda r: (r[0].gameday, r[0].game_id)):
        q = adjust.adjusted_prob(p, w2, f.x)
        d = f.detail
        res = "" if not g.played else f"{int(g.away_score)}-{int(g.home_score)}"
        mtxt = f"{m:6.1%}" if m is not None else "     -"
        dtxt = f"{q - m:+7.1%}" if m is not None else "      -"
        qbs = f"{d['away_qb'][:15]} {d['away'][0]:+.2f} / {d['home_qb'][:15]} {d['home'][0]:+.2f}"
        inj = f"{sum(d['away'][1:]):.1f}/{sum(d['home'][1:]):.1f}"
        print(f"{g.gameday:10} {g.away + '@' + g.home:11} {p:6.1%} {q:6.1%} {mtxt} {dtxt}  {qbs:38} {inj:>7}  {res}")
    print("\nQB numbers: starter's EPA/dropback rating minus the team's usual QB mix (negative = downgrade).")
    print("inj: snap-weighted starters listed Out/Doubtful/Questionable (QBs excluded).")
    print("Stage-2 weights: " + ", ".join(f"{n} {v:+.2f}" for n, v in zip(adjust.FEATS, w2)))
    if a.engine == "kalman":
        print_scores(st, a, week, feat, w2)


def print_scores(st: Store, a, week: int, feat, w2) -> None:
    sp = score_preds(st, [a.season], upto=(a.season, week), prior_to=a.season - 1)
    tw = total_weights(st, a.season - 1, a)
    print(f"\nProjected scores (after QB and injury adjustment). Spread = home team's margin, + = home favoured.\n")
    print(f"{'date':10} {'matchup':11} {'score a-h':>11}  {'spread':>6} {'line':>5} {'diff':>5}   "
          f"{'total':>5} {'line':>5} {'diff':>5}   {'sd m/t':>9}  result")
    for g, p, m, f in sorted(feat, key=lambda r: (r[0].gameday, r[0].game_id)):
        x = sp.get(g.game_id)
        if not x:
            continue
        mg = adjusted_margin(x, p, adjust.adjusted_prob(p, w2, f.x))
        tt = adjusted_total(x, tw, f)
        aw, hm = x.scores(mg, tt)
        sl = f"{g.spread:+5.1f}" if g.spread is not None else "    -"
        sd = f"{mg - g.spread:+5.1f}" if g.spread is not None else "    -"
        tl = f"{g.total_line:5.1f}" if g.total_line is not None else "    -"
        td = f"{tt - g.total_line:+5.1f}" if g.total_line is not None else "    -"
        res = "" if not g.played else f"{int(g.away_score)}-{int(g.home_score)}"
        print(f"{g.gameday:10} {g.away + '@' + g.home:11} {aw:5.1f}-{hm:<5.1f}  {mg:+6.1f} {sl} {sd}   "
              f"{tt:5.1f} {tl} {td}   {x.msd:4.1f}/{x.tsd:<4.1f}  {res}")
    print("\nThe sd columns are how far real results scatter around the projection (about 13 points both ways):")
    print("a projected score is a centre, not a forecast of the exact score. Backtested 2016-2025 the closing")
    print("spread and over/under are slightly more accurate than these projections.")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="nflmodel", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train-years", type=int, default=10, help="seasons of history to fit coefficients on")
    ap.add_argument("--classic", action="store_true", help="the original yardage stats and prior")
    ap.add_argument("--engine", choices=["kalman", "logit"], default="kalman")
    ap.add_argument("--draft-prior", action="store_true",
                    help="rate QBs in their first 3 seasons from draft position (backtests slightly worse)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("coefs"); p.add_argument("--train", default=f"{CURRENT - 10}-{CURRENT - 1}")
    p = sub.add_parser("backtest"); p.add_argument("--test", default=f"{CURRENT - 10}-{CURRENT - 1}")
    p.add_argument("--tune", action="store_true")
    p = sub.add_parser("ratings"); p.add_argument("--season", type=int, default=CURRENT)
    p = sub.add_parser("predict"); p.add_argument("--season", type=int, default=CURRENT)
    p.add_argument("--week", type=int)
    a = ap.parse_args(argv)
    adjust.DRAFT_PRIOR = a.draft_prior
    if a.classic:
        a.engine = "logit"
        model.use_features(True)
        model.CARRY = 0.0
    st = Store()
    {"coefs": cmd_coefs, "backtest": cmd_backtest, "ratings": cmd_ratings, "predict": cmd_predict}[a.cmd](st, a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
