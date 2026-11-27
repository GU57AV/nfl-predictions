"""The classic efficiency model (published 2007-2009), rebuilt.

Logit regression of game outcome on the difference between the two teams' season efficiency stats,
plus home field. Teams are rated by GWP (generic win probability: chance of beating a league-average
team at a neutral site), adjusted for opponent strength by iteration. In-season stats are regressed
to the mean by adding dummy league-average games.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from .data import Game, TeamGame

# name: (numerator attribute, denominator attribute)
# The original: yardage efficiency.
FEATURES_CLASSIC: dict[str, tuple[str, str]] = {
    "opass": ("net_pass", "pass_att"),    # offensive net yards per dropback (sacks count)
    "orun": ("rush_yds", "rush_att"),     # offensive yards per carry
    "oint": ("ints", "pass_att"),         # interceptions thrown per dropback
    "ofum": ("fumbles", "plays"),         # offensive fumbles per play
    "dpass": ("d_net_pass", "d_pass_att"),
    "drun": ("d_rush_yds", "d_rush_att"),
    "dint": ("d_ints", "d_pass_att"),     # interceptions taken per opponent dropback
    "pen": ("pen_yds", "plays"),          # penalty yards per offensive play
}
# Improved default: the pass and run terms use EPA per play instead of yards (backtests better).
FEATURES_EPA: dict[str, tuple[str, str]] = {
    **FEATURES_CLASSIC,
    "opass": ("pass_epa", "pass_att"), "orun": ("rush_epa", "rush_att"),
    "dpass": ("d_pass_epa", "d_pass_att"), "drun": ("d_rush_epa", "d_rush_att"),
}
FEATURES: dict[str, tuple[str, str]] = dict(FEATURES_EPA)
NAMES = list(FEATURES)

# Share of last season's stats in the early-season prior (the rest is league average).
CARRY = 0.5


def use_features(classic: bool) -> None:
    """Switch between the original yardage stats (classic) and EPA. Mutates the module globals in place."""
    FEATURES.clear()
    FEATURES.update(FEATURES_CLASSIC if classic else FEATURES_EPA)

# The published 2007 coefficients (2002-2006 games), turned into the symmetric difference form
# used here: the A- and B-side values averaged, and his 0.74 home dummy split evenly (+0.37 home,
# -0.37 away, which is what "A is home" minus "B is home" means when each game appears twice).
CLASSIC_2007 = {
    "home": 0.37,
    "opass": 0.45, "orun": 0.27, "oint": -15.80, "ofum": -20.75,
    "dpass": -0.535, "drun": -0.205, "dint": 18.32, "pen": -1.48,
}

# Dummy league-average games added to each stat before use (regression to the mean). Turnover and
# penalty rates are mostly noise week to week, so they get pulled harder. Tuned by `backtest --tune`.
DEFAULT_K = {"opass": 8, "orun": 8, "oint": 20, "ofum": 20,
             "dpass": 8, "drun": 8, "dint": 20, "pen": 20}


def sigmoid(z: float) -> float:
    if z >= 0:
        return 1 / (1 + math.exp(-z))
    e = math.exp(z)
    return e / (1 + e)


def logit(p: float) -> float:
    p = min(max(p, 1e-9), 1 - 1e-9)
    return math.log(p / (1 - p))


# ----------------------------------------------------------------------------- team stats

def _val(g: TeamGame, attr: str) -> float:
    return getattr(g, attr)


@dataclass
class Totals:
    num: dict[str, float] = field(default_factory=lambda: {n: 0.0 for n in NAMES})
    den: dict[str, float] = field(default_factory=lambda: {n: 0.0 for n in NAMES})
    games: int = 0

    def add(self, g: TeamGame) -> None:
        for n, (a, b) in FEATURES.items():
            self.num[n] += _val(g, a)
            self.den[n] += _val(g, b)
        self.games += 1


def team_stats(games: list[TeamGame], k: dict[str, float] | None = None,
               prev: list[TeamGame] | None = None, carry: float = 0.0
               ) -> tuple[dict[str, list[float]], list[float]]:
    """Feature vector per team, and the league-average vector.

    k: dummy games per stat added to each team (None = raw stats, as originally trained).
    The dummy games are league-average (original) or, with prev and carry, at a prior rate of
    carry * the team's own rate in `prev` (last season) + (1 - carry) * league average."""
    per: dict[str, Totals] = {}
    league = Totals()
    for g in games:
        per.setdefault(g.team, Totals()).add(g)
        league.add(g)
    last: dict[str, Totals] = {}
    last_league = Totals()
    for g in prev or []:
        last.setdefault(g.team, Totals()).add(g)
        last_league.add(g)
    ref = league if league.games else last_league
    if not ref.games:
        return {}, [0.0] * len(NAMES)
    avg_num = {n: ref.num[n] / ref.games for n in NAMES}   # per team-game
    avg_den = {n: ref.den[n] / ref.games for n in NAMES}
    avg = [avg_num[n] / avg_den[n] if avg_den[n] else 0.0 for n in NAMES]
    out = {}
    for team in set(per) | (set(last) if k else set()):
        t = per.get(team, Totals())
        p = last.get(team)
        vec = []
        for i, n in enumerate(NAMES):
            own = p.num[n] / p.den[n] if p and p.den[n] and carry else avg[i]
            prior = carry * own + (1 - carry) * avg[i]
            kk = (k or {}).get(n, 0)
            den = t.den[n] + kk * avg_den[n]
            num = t.num[n] + kk * avg_den[n] * prior
            vec.append(num / den if den else prior)
        out[team] = vec
    return out, avg


# ----------------------------------------------------------------------------- the regression

@dataclass
class Coefs:
    home: float
    beta: list[float]
    n: int = 0

    @classmethod
    def from_dict(cls, d: dict[str, float]) -> "Coefs":
        return cls(home=d["home"], beta=[d[n] for n in NAMES])

    def as_dict(self) -> dict[str, float]:
        return {"home": self.home, **dict(zip(NAMES, self.beta))}

    def rating(self, vec: list[float], avg: list[float]) -> float:
        """Logit of GWP: strength relative to a league-average team at a neutral site."""
        return sum(b * (x - a) for b, x, a in zip(self.beta, vec, avg))


def fit(rows: list[tuple[float, list[float], int]], ridge: float = 1e-4, iters: int = 50) -> Coefs:
    """Logistic regression, no intercept (symmetric), by Newton-Raphson.

    rows: (home_flag 0/1, home_vec - away_vec, home_won 0/1)."""
    p = 1 + len(NAMES)
    X = [[h] + d for h, d, _ in rows]
    y = [w for _, _, w in rows]
    # scale columns so the ridge and Newton steps behave regardless of units (rates vs yards)
    sd = []
    for j in range(p):
        col = [x[j] for x in X]
        m = sum(col) / len(col)
        s = math.sqrt(sum((c - m) ** 2 for c in col) / len(col)) or 1.0
        sd.append(s)
    Z = [[x[j] / sd[j] for j in range(p)] for x in X]
    w = [0.0] * p
    for _ in range(iters):
        g = [0.0] * p
        H = [[0.0] * p for _ in range(p)]
        for z, t in zip(Z, y):
            mu = sigmoid(sum(a * b for a, b in zip(w, z)))
            r = mu - t
            v = mu * (1 - mu)
            for i in range(p):
                g[i] += r * z[i]
                zi = v * z[i]
                Hi = H[i]
                for j in range(i, p):
                    Hi[j] += zi * z[j]
        for i in range(p):
            g[i] += ridge * w[i]
            H[i][i] += ridge
            for j in range(i):
                H[i][j] = H[j][i]
        step = _solve(H, g)
        w = [a - b for a, b in zip(w, step)]
        if max(abs(s) for s in step) < 1e-8:
            break
    w = [w[j] / sd[j] for j in range(p)]
    return Coefs(home=w[0], beta=w[1:], n=len(rows))


def _solve(A: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c and M[c][c]:
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]


def training_rows(games: list[Game], stats: dict[str, list[float]]) -> list[tuple[float, list[float], int]]:
    rows = []
    for g in games:
        if not g.played or g.home_score == g.away_score:
            continue
        if g.home not in stats or g.away not in stats:
            continue
        d = [a - b for a, b in zip(stats[g.home], stats[g.away])]
        rows.append((0.0 if g.neutral else 1.0, d, int(g.home_score > g.away_score)))
    return rows


# ----------------------------------------------------------------------------- GWP and opponent adjustment

def gwp_ratings(coefs: Coefs, stats: dict[str, list[float]], avg: list[float],
                opponents: dict[str, list[str]] | None = None, iterations: int = 5) -> dict[str, float]:
    """Logit(GWP) per team; opponent-adjusted when opponents faced are given.

    The original procedure: adjusted logit = raw logit + logit(average GWP of opponents faced), repeated a
    few times. Each pass starts again from the raw logit and only refreshes the opponents' GWPs (he
    noted that compounding from the adjusted value does not converge). The result is re-centred so
    the league average stays where the raw ratings put it."""
    raw = {t: coefs.rating(v, avg) for t, v in stats.items()}
    if not opponents:
        return raw
    adj = dict(raw)
    for _ in range(iterations):
        gwp = {t: sigmoid(l) for t, l in adj.items()}
        new = {}
        for t, l in raw.items():
            opp = [gwp[o] for o in opponents.get(t, []) if o in gwp]
            new[t] = l + (logit(sum(opp) / len(opp)) if opp else 0.0)
        shift = sum(new.values()) / len(new) - sum(raw.values()) / len(raw)
        adj = {t: l - shift for t, l in new.items()}
    return adj


def game_prob(coefs: Coefs, ratings: dict[str, float], home: str, away: str, neutral: bool) -> float:
    """Home team's win probability."""
    return sigmoid((0.0 if neutral else coefs.home) + ratings.get(home, 0.0) - ratings.get(away, 0.0))


def opponents_faced(games: list[TeamGame]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for g in games:
        out.setdefault(g.team, []).append(g.opp)
    return out
