"""Bayesian team ratings: a Kalman filter on offensive and defensive efficiency.

Each team has four hidden strengths: pass offense, run offense, pass defense and run defense, in EPA
per play above league average. They drift a little every week, and between seasons they are pulled
back toward average (partial carry-over). Every game is a noisy measurement:

    home pass EPA/dropback = league mean + home pass offense + away pass defense + home edge + noise

with noise variance shrinking with the number of plays. The filter keeps a mean and a variance for
every strength and updates both after each game, so early-season ratings are uncertain and move
fast, and late-season ratings are confident and move slowly. The prior strengths (how much teams
differ, how noisy a game is, how much carries over a season) are measured from the data, not tuned.

Each team's strengths are tracked independently (a diagonal filter, like Glicko): the cross-team
covariance that a full Kalman filter would keep is dropped, which keeps it fast and simple.

Expected point margin = home edge + Σ β_c · (home net strength_c − away net strength_c), with β fit by
least squares on earlier seasons. Win probability = Φ(margin / sd), where sd combines the game's
irreducible randomness with the uncertainty in both teams' ratings.

Expected total points = a + indoor bonus + Σ γ_c · (sum of both offenses and both defences allowed)_c
+ Σ λ_c · (league level of c so far this season), also least squares. Margin and total give each
team's score: home = (total + margin) / 2, away = (total − margin) / 2.
"""
from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass, field

from .data import Game, TeamGame
from .model import _solve

COMPS = {"pass": ("pass_epa", "pass_att"), "run": ("rush_epa", "rush_att")}
# optional third measurement: points scored per game (catches special teams, return TDs, red-zone luck)
POINTS = ("points", "one")


def attach_points(tg_by_season: dict, games_by_season: dict) -> None:
    """Give every TeamGame its points scored (from the schedule) so 'pts' can be a component."""
    for s, tgs in tg_by_season.items():
        gm = {g.game_id: g for g in games_by_season.get(s, [])}
        for t in tgs:
            g = gm.get(t.game_id)
            if g and g.played:
                t.points = g.home_score if t.team == g.home else g.away_score
                t.one = 1.0
            else:
                t.points, t.one = 0.0, 0.0


def use_points(on: bool) -> None:
    if on:
        COMPS["pts"] = POINTS
    else:
        COMPS.pop("pts", None)
SIDES = ("o", "d")      # o: what this team's offense does; d: what its defense allows (higher = worse)


def phi(z: float) -> float:
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


@dataclass
class Priors:
    """Empirical-Bayes quantities, per component."""
    noise: dict[str, float]          # per-play variance of a game's rate (game variance = noise / plays)
    between: dict[str, dict[str, float]]   # true spread of team strength, by component and side
    carry: dict[str, dict[str, float]]     # season-to-season carry-over (correlation of true strength)
    home: dict[str, float]           # home offense edge in EPA/play (each side gets half the gap)

    def describe(self) -> str:
        out = []
        for c in COMPS:
            plays = 1 if c == "pts" else 35
            out.append(f"  {c:4}  game noise sd{' (per game)' if plays == 1 else ' at 35 plays'} {math.sqrt(self.noise[c] / plays):.3f}   "
                       f"team spread sd o {math.sqrt(self.between[c]['o']):.3f} d {math.sqrt(self.between[c]['d']):.3f}   "
                       f"carry o {self.carry[c]['o']:.2f} d {self.carry[c]['d']:.2f}   home edge {self.home[c]:+.3f}")
        return "\n".join(out)


def _rate(g: TeamGame, c: str) -> tuple[float, float]:
    a, b = COMPS[c]
    return getattr(g, a), getattr(g, b)


def estimate_priors(by_season: dict[int, list[TeamGame]], games: dict[str, Game]) -> Priors:
    """Measure noise, true spread, carry-over and home edge from past seasons."""
    noise, between, carry, home = {}, {c: {} for c in COMPS}, {c: {} for c in COMPS}, {}
    for c in COMPS:
        # per team-season, offense (own plays) and defense (opponent plays against it)
        num_w, den_w, hsum, hn = 0.0, 0.0, 0.0, 0
        season_means = {"o": {}, "d": {}}
        season_n = {"o": {}, "d": {}}
        for s, tg in by_season.items():
            lg_num = sum(_rate(g, c)[0] for g in tg)
            lg_den = sum(_rate(g, c)[1] for g in tg)
            lg = lg_num / lg_den
            rows = defaultdict(list)       # (side, team) -> [(rate - league, plays)]
            for g in tg:
                num, den = _rate(g, c)
                if den <= 0:
                    continue
                y = num / den - lg
                rows[("o", g.team)].append((y, den))
                rows[("d", g.opp)].append((y, den))
                gm = games.get(g.game_id)
                if gm and not gm.neutral:
                    hsum += y if g.team == gm.home else -y
                    hn += 1
            for (side, team), r in rows.items():
                n = sum(d for _, d in r)
                mean = sum(y * d for y, d in r) / n
                season_means[side][(s, team)] = mean
                season_n[side][(s, team)] = n
                if side == "o" and len(r) > 1:
                    num_w += sum(d * (y - mean) ** 2 for y, d in r) * len(r) / (len(r) - 1)
                    den_w += len(r)
        noise[c] = num_w / den_w
        home[c] = hsum / hn if hn else 0.0      # each game adds (home - away): per-side edge is half the gap
        for side in SIDES:
            m = season_means[side]
            vals = list(m.values())
            mu = sum(vals) / len(vals)
            var = sum((v - mu) ** 2 for v in vals) / len(vals)
            err = sum(noise[c] / season_n[side][k] for k in m) / len(m)
            v_true = max(var - err, 1e-6)
            between[c][side] = v_true
            pairs = [(m[(s, t)], m[(s + 1, t)]) for (s, t) in m if (s + 1, t) in m]
            ma = sum(a for a, _ in pairs) / len(pairs)
            mb = sum(b for _, b in pairs) / len(pairs)
            cov = sum((a - ma) * (b - mb) for a, b in pairs) / len(pairs)
            carry[c][side] = min(max(cov / v_true, 0.0), 0.95)
    return Priors(noise, between, carry, home)


@dataclass
class Hyper:
    # defaults tuned on 2006-2015 only (so 2016-2025 stays an honest test)
    drift: float = 0.05        # weekly drift variance as a share of the true team spread
    carry_scale: float = 1.0   # multiplier on the measured season-to-season carry-over
    noise_scale: float = 0.75  # multiplier on measured game noise (<1 = trust single games more)


@dataclass
class State:
    mean: dict = field(default_factory=dict)   # (team, comp, side) -> value
    var: dict = field(default_factory=dict)


@dataclass
class Pred:
    game: Game
    delta: dict[str, float]     # comp -> home net strength minus away net strength
    dvar: dict[str, float]      # comp -> variance of that difference (also of the sum below)
    tsum: dict[str, float] = field(default_factory=dict)   # comp -> both offenses + both defences allowed
    lg: dict[str, float] = field(default_factory=dict)     # comp -> league level at prediction time


class Filter:
    def __init__(self, pri: Priors, hyp: Hyper):
        self.p, self.h = pri, hyp
        self.st = State()
        self.league: dict[str, tuple[float, float]] = {}   # comp -> (num, den) running league totals
        self.last_league: dict[str, float] = {}

    def _key_init(self, k):
        if k not in self.st.mean:
            _, c, side = k
            self.st.mean[k] = 0.0
            self.st.var[k] = self.p.between[c][side]

    def new_season(self, teams):
        for k in list(self.st.mean):
            _, c, side = k
            rho = min(self.p.carry[c][side] * self.h.carry_scale, 0.98)
            v = self.p.between[c][side]
            self.st.mean[k] *= rho
            self.st.var[k] = rho ** 2 * self.st.var[k] + (1 - rho ** 2) * v
        for t in teams:
            for c in COMPS:
                for side in SIDES:
                    self._key_init((t, c, side))
        if self.league:
            self.last_league = {c: n / d for c, (n, d) in self.league.items() if d}
        self.league = {c: (0.0, 0.0) for c in COMPS}

    def league_mean(self, c: str) -> float:
        n, d = self.league.get(c, (0.0, 0.0))
        prior = self.last_league.get(c, 0.0)
        k = 32 * (30.0 if c == "pass" else 25.0 if c == "run" else 1.0)   # about one week of league data
        return (n + k * prior) / (d + k)

    def end_week(self):
        for k in self.st.var:
            _, c, side = k
            self.st.var[k] += self.h.drift * self.p.between[c][side]

    def predict(self, g: Game) -> Pred:
        delta, dvar, tsum = {}, {}, {}
        m, v = self.st.mean, self.st.var
        for c in COMPS:
            for k in [(g.home, c, s) for s in SIDES] + [(g.away, c, s) for s in SIDES]:
                self._key_init(k)
            # net strength = offense minus defence-allowed
            delta[c] = (m[(g.home, c, "o")] - m[(g.home, c, "d")]) - (m[(g.away, c, "o")] - m[(g.away, c, "d")])
            dvar[c] = sum(v[(t, c, s)] for t in (g.home, g.away) for s in SIDES)
            tsum[c] = sum(m[(t, c, s)] for t in (g.home, g.away) for s in SIDES)
        return Pred(g, delta, dvar, tsum, {c: self.league_mean(c) for c in COMPS})

    def update(self, tgs: list[TeamGame], games: dict[str, Game]):
        """Apply one week's games. Each team-game is one measurement of (offense, opposing defence)."""
        obs = []
        for tg in tgs:
            gm = games.get(tg.game_id)
            for c in COMPS:
                num, den = _rate(tg, c)
                if den <= 0:
                    continue
                edge = 0.0
                if gm and not gm.neutral:
                    edge = self.p.home[c] if tg.team == gm.home else -self.p.home[c]
                obs.append((tg.team, tg.opp, c, num / den - self.league_mean(c) - edge, den))
        m, v = self.st.mean, self.st.var
        for team, opp, c, y, den in obs:
            ko, kd = (team, c, "o"), (opp, c, "d")
            self._key_init(ko); self._key_init(kd)
            r = self.p.noise[c] * self.h.noise_scale / den
            s = v[ko] + v[kd] + r
            innov = y - (m[ko] + m[kd])
            go, gd = v[ko] / s, v[kd] / s
            m[ko] += go * innov
            m[kd] += gd * innov
            v[ko] -= go * v[ko]
            v[kd] -= gd * v[kd]
        for tg in tgs:
            for c in COMPS:
                num, den = _rate(tg, c)
                n0, d0 = self.league[c]
                self.league[c] = (n0 + num, d0 + den)

    def ratings(self, teams) -> dict[str, dict]:
        out = {}
        for t in teams:
            out[t] = {f"{c}_{s}": (self.st.mean.get((t, c, s), 0.0), math.sqrt(self.st.var.get((t, c, s), 0.0)))
                      for c in COMPS for s in SIDES}
        return out


def run(seasons: list[int], tg_by_season: dict[int, list[TeamGame]], games_by_season: dict[int, list[Game]],
        pri: Priors, hyp: Hyper, upto: tuple[int, int] | None = None):
    """Run the filter through `seasons` in order. Returns (predictions for every game, final filter).

    Predictions are made before each week's results are applied. `upto` = (season, week): stop
    applying results from that week on (for predicting an upcoming week)."""
    f = Filter(pri, hyp)
    preds: list[Pred] = []
    for s in seasons:
        sched = games_by_season.get(s, [])
        gmap = {g.game_id: g for g in sched}
        tg = tg_by_season.get(s, [])
        f.new_season({g.home for g in sched} | {g.away for g in sched})
        weeks = sorted({g.week for g in sched})
        for w in weeks:
            for g in sched:
                if g.week == w:
                    preds.append(f.predict(g))
            if upto and (s, w) >= upto:
                break
            f.update([x for x in tg if x.week == w], gmap)
            f.end_week()
        if upto and s >= upto[0]:
            break
    return preds, f


@dataclass
class MarginModel:
    home: float
    beta: dict[str, float]
    sd: float               # irreducible game sd (points), rating uncertainty excluded
    use_uncertainty: bool = True

    def mean(self, p: Pred) -> float:
        return (0.0 if p.game.neutral else self.home) + sum(self.beta[c] * p.delta[c] for c in COMPS)

    def prob(self, p: Pred) -> float:
        var = self.sd ** 2
        if self.use_uncertainty:
            var += sum(self.beta[c] ** 2 * p.dvar[c] for c in COMPS)
        return phi(self.mean(p) / math.sqrt(var))


def fit_margin(preds: list[Pred], use_uncertainty: bool = True) -> MarginModel:
    """Least squares: margin = home + Σ β_c Δ_c. Then split residual variance into irreducible game
    noise and the part explained by rating uncertainty."""
    rows = [p for p in preds if p.game.played]
    cs = list(COMPS)
    X = [[0.0 if p.game.neutral else 1.0] + [p.delta[c] for c in cs] for p in rows]
    y = [p.game.home_score - p.game.away_score for p in rows]
    k = len(X[0])
    A = [[sum(x[i] * x[j] for x in X) + (1e-6 if i == j else 0) for j in range(k)] for i in range(k)]
    b = [sum(x[i] * t for x, t in zip(X, y)) for i in range(k)]
    w = _solve(A, b)
    beta = dict(zip(cs, w[1:]))
    res = [t - sum(a * c for a, c in zip(x, w)) for x, t in zip(X, y)]
    rv = sum(r * r for r in res) / len(res)
    unc = sum(sum(beta[c] ** 2 * p.dvar[c] for c in cs) for p in rows) / len(rows) if use_uncertainty else 0.0
    sd = math.sqrt(max(rv - unc, 1.0))
    return MarginModel(w[0], beta, sd, use_uncertainty)


def _lstsq(X: list[list[float]], y: list[float], ridge: float = 1e-6) -> list[float]:
    k = len(X[0])
    A = [[sum(x[i] * x[j] for x in X) + (ridge if i == j else 0) for j in range(k)] for i in range(k)]
    b = [sum(x[i] * t for x, t in zip(X, y)) for i in range(k)]
    return _solve(A, b)


@dataclass
class TotalModel:
    w: list[float]          # intercept, indoors, γ per comp, λ per comp
    sd: float               # irreducible sd of the total (points)
    gamma: dict[str, float]

    @staticmethod
    def x(p: Pred) -> list[float]:
        cs = list(COMPS)
        return [1.0, 1.0 if p.game.indoors else 0.0] + [p.tsum[c] for c in cs] + [p.lg[c] for c in cs]

    def mean(self, p: Pred) -> float:
        return sum(a * b for a, b in zip(self.w, self.x(p)))

    def var(self, p: Pred) -> float:
        return self.sd ** 2 + sum(self.gamma[c] ** 2 * p.dvar[c] for c in COMPS)


def fit_total(preds: list[Pred]) -> TotalModel:
    """Least squares: total points on both teams' summed strengths, the league's level and indoors."""
    rows = [p for p in preds if p.game.played]
    X = [TotalModel.x(p) for p in rows]
    y = [p.game.home_score + p.game.away_score for p in rows]
    w = _lstsq(X, y)
    cs = list(COMPS)
    gamma = dict(zip(cs, w[2:2 + len(cs)]))
    res = [t - sum(a * b for a, b in zip(w, x)) for x, t in zip(X, y)]
    rv = sum(r * r for r in res) / len(res)
    unc = sum(sum(gamma[c] ** 2 * p.dvar[c] for c in cs) for p in rows) / len(rows)
    return TotalModel(w, math.sqrt(max(rv - unc, 1.0)), gamma)
