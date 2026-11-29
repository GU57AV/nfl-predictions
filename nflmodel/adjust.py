"""Second stage: adjust the efficiency model for who is actually playing.

The efficiency model rates a team from its stats to date, which reflect the players who produced
them. This stage corrects for two things the stats can't see:

* QB change. Each QB gets a quality rating (EPA per dropback over this and the two prior seasons,
  regressed toward replacement level). The team's pass stats reflect the mix of QBs who took its
  dropbacks; the adjustment is starter's rating minus that mix.
* Injuries elsewhere. Players listed Out / Doubtful / Questionable on the final injury report, each
  weighted by their usual snap share, summed by position group. QBs are left out (handled above;
  for unplayed games a projected starter listed Out or Doubtful is replaced by the backup).

These become home-minus-away features in a logistic regression that uses the efficiency model's
logit as a fixed offset, so the weights are learned from game results rather than guessed.
"""
from __future__ import annotations

import math
from collections import defaultdict
from dataclasses import dataclass

from . import data
from . import model
from .model import DEFAULT_K, _solve, sigmoid

QB_K = 250                       # dropbacks of replacement-level play added to every QB's rating
SEASON_WEIGHT = {0: 1.0, 1: 0.6, 2: 0.3}
STATUS_WEIGHT = {"Out": 1.0, "Doubtful": 0.75, "Questionable": 0.15}
GROUPS = {
    "ol": {"T", "G", "C", "OT", "OG", "OL"},
    "skill": {"WR", "TE", "RB", "FB", "HB"},
    "dl": {"DE", "DT", "NT", "DL", "EDGE"},
    "lb": {"LB", "ILB", "MLB", "OLB"},
    "db": {"CB", "S", "FS", "SS", "DB"},
}
FEATS = ["qb"] + list(GROUPS)


class Players:
    """Lazy per-season access to QB stats, snap counts and injury reports."""

    def __init__(self, current: int):
        self.current = current
        self._qb, self._sn, self._inj = {}, {}, {}

    def qb(self, s):
        if s not in self._qb:
            self._qb[s] = data.qb_games(s, self.current) if s >= 1999 else []
        return self._qb[s]

    def snaps(self, s):
        if s not in self._sn:
            self._sn[s] = data.snaps(s, self.current) if s >= 2012 else []
        return self._sn[s]

    def injuries(self, s):
        if s not in self._inj:
            self._inj[s] = data.injuries(s, self.current) if s >= 2009 else []
        return self._inj[s]

    def draft(self):
        if not hasattr(self, "_draft"):
            self._draft = data.qb_draft(self.current)
        return self._draft

    def draft_fit(self, season: int) -> "DraftPrior":
        if not hasattr(self, "_dfit"):
            self._dfit = {}
        if season not in self._dfit:
            self._dfit[season] = fit_draft_prior(self, season)
        return self._dfit[season]


# ----------------------------------------------------------------------------- draft-position prior

# Rate young QBs from where they were drafted instead of as generic backups. Off by default: it
# backtested slightly worse (2016-25 log loss 0.6288 vs 0.6277, also worse on games with a young
# starter), as did rookie-only and half-strength versions. Turn on with --draft-prior.
DRAFT_PRIOR = False
DRAFT_YEARS = 3           # the prior applies to QBs in their first DRAFT_YEARS seasons (0, 1, 2)
UNDRAFTED_PICK = 260
FIT_SEASONS = 12          # QB-seasons used to fit the prior


@dataclass
class DraftPrior:
    a: float              # EPA/dropback relative to league average, at pick 1
    b: float              # change per unit of ln(pick)
    n: int

    def at(self, pick: int) -> float:
        return self.a + self.b * math.log(pick)


def fit_draft_prior(pl: Players, season: int) -> DraftPrior:
    """Weighted least squares over young QBs' seasons before `season`:
    season EPA/dropback minus league average = a + b ln(pick), weighted by dropbacks.
    Undrafted QBs count as pick 260 from the first season they appear."""
    draft = pl.draft()
    first_seen: dict[str, int] = {}
    xs, ys, ws = [], [], []
    for s in range(season - FIT_SEASONS - DRAFT_YEARS, season):
        rows = pl.qb(s)
        if not rows:
            continue
        league = sum(r.epa for r in rows) / sum(r.dropbacks for r in rows)
        per = defaultdict(lambda: [0.0, 0.0])
        for r in rows:
            per[r.player_id][0] += r.epa
            per[r.player_id][1] += r.dropbacks
            first_seen.setdefault(r.player_id, s)
        if s < season - FIT_SEASONS:
            continue      # earlier seasons only establish first_seen for undrafted QBs
        for pid, (e, d) in per.items():
            ds, pick = draft.get(pid, (first_seen[pid], UNDRAFTED_PICK))
            if 0 <= s - ds < DRAFT_YEARS and d >= 20:
                xs.append(math.log(pick)); ys.append(e / d - league); ws.append(d)
    if len(xs) < 20:
        return DraftPrior(-0.1, 0.0, len(xs))
    sw = sum(ws)
    mx = sum(w * x for w, x in zip(ws, xs)) / sw
    my = sum(w * y for w, y in zip(ws, ys)) / sw
    sxx = sum(w * (x - mx) ** 2 for w, x in zip(ws, xs))
    sxy = sum(w * (x - mx) * (y - my) for w, x, y in zip(ws, xs, ys))
    b = sxy / sxx
    return DraftPrior(my - b * mx, b, len(xs))


@dataclass
class QBView:
    """QB ratings and team QB mixes as of the start of (season, week)."""
    rating: dict[str, float]
    names: dict[str, str]
    rep: float
    league: float
    mix: dict[str, float]
    prior: dict[str, float] = None    # player -> prior mean (draft-based for young QBs)
    prior_of: object = None           # function for QBs not seen yet

    def q(self, pid: str) -> float:
        if pid in self.rating:
            return self.rating[pid]
        return self.prior_of(pid) if self.prior_of else self.rep


def qb_view(pl: Players, season: int, week: int) -> QBView:
    hist = [(0, r) for r in pl.qb(season) if r.week < week]
    hist += [(1, r) for r in pl.qb(season - 1)] + [(2, r) for r in pl.qb(season - 2)]
    epa, db, names = defaultdict(float), defaultdict(float), {}
    for back, r in hist:
        w = SEASON_WEIGHT[back]
        epa[r.player_id] += w * r.epa
        db[r.player_id] += w * r.dropbacks
        names[r.player_id] = r.name
    # replacement level: QBs who got little playing time over the window (backups, spot starters)
    small = [p for p in db if db[p] < 150]
    rep = (sum(epa[p] for p in small) / sum(db[p] for p in small)) if small else -0.15
    league = sum(epa.values()) / sum(db.values()) if db else 0.0
    draft = pl.draft() if DRAFT_PRIOR else {}
    dfit = pl.draft_fit(season) if DRAFT_PRIOR else None

    def prior_of(pid: str) -> float:
        ds, pick = draft.get(pid, (None, None))
        if ds is not None and 0 <= season - ds < DRAFT_YEARS:
            return league + dfit.at(pick)
        return rep

    rating = {p: (epa[p] + QB_K * prior_of(p)) / (db[p] + QB_K) for p in db}

    # team mix, built the same way as the team's pass stat: this season's dropbacks, plus dummy games
    # that are CARRY last season's own QBs and (1 - CARRY) a league-average passer
    k_db = DEFAULT_K["opass"] * 37.0
    cur, last = defaultdict(lambda: defaultdict(float)), defaultdict(lambda: defaultdict(float))
    for r in pl.qb(season):
        if r.week < week:
            cur[r.team][r.player_id] += r.dropbacks
    for r in pl.qb(season - 1):
        last[r.team][r.player_id] += r.dropbacks
    mix = {}
    for team in set(cur) | set(last):
        c = cur.get(team, {})
        num = sum(d * rating.get(p, prior_of(p)) for p, d in c.items())
        den = sum(c.values())
        l = last.get(team, {})
        lsum = sum(l.values())
        last_q = sum(d * rating.get(p, prior_of(p)) for p, d in l.items()) / lsum if lsum else league
        num += k_db * (model.CARRY * last_q + (1 - model.CARRY) * league)
        den += k_db
        mix[team] = num / den
    return QBView(rating, names, rep, league, mix, prior_of=prior_of)


def usual_share(pl: Players, season: int, week: int) -> tuple[dict, dict]:
    """Average snap share: by (team, player) in this season's earlier games, and by player last season."""
    acc = defaultdict(list)
    for s in pl.snaps(season):
        if s.week < week and s.share > 0:
            acc[(s.team, s.name)].append(s.share)
    out = {k: sum(v) / len(v) for k, v in acc.items()}
    prev = defaultdict(list)
    for s in pl.snaps(season - 1):
        if s.share > 0:
            prev[s.name].append(s.share)
    prev_avg = {n: sum(v) / len(v) for n, v in prev.items()}
    return out, prev_avg


def injury_load(pl: Players, season: int, week: int, team: str, shares) -> dict[str, float]:
    cur, prev = shares
    out = {g: 0.0 for g in GROUPS}
    for i in pl.injuries(season):
        if i.week != week or i.team != team:
            continue
        grp = next((g for g, pos in GROUPS.items() if i.position in pos), None)
        if grp is None:
            continue
        share = cur.get((team, i.name), prev.get(i.name, 0.0))
        out[grp] += STATUS_WEIGHT[i.status] * share
    return out


@dataclass
class GameFeatures:
    x: list[float]                 # home minus away, in FEATS order
    detail: dict                   # for printing


QB_OUT = ("Out", "Doubtful")
BACKUP = "backup"                # placeholder id: rated at replacement level


def qb_listed_out(pl: Players, season: int, week: int, team: str, name: str) -> bool:
    """Is this QB Out or Doubtful on the team's latest injury report at or before `week`?
    Carrying the last report forward covers next week's game before its report is published."""
    if not name:
        return False
    rows = [i for i in pl.injuries(season) if i.team == team and i.week <= week]
    if not rows:
        return False
    last = max(i.week for i in rows)
    n = data.norm_name(name)
    return any(i.week == last and i.position == "QB" and i.name == n and i.status in QB_OUT for i in rows)


def backup_qb(pl: Players, season: int, week: int, team: str, out_id: str, view: QBView) -> str:
    """The team's QB with the most dropbacks this season, other than the injured starter and not
    listed out himself; BACKUP (replacement level) if there is none."""
    db = defaultdict(float)
    for r in pl.qb(season):
        if r.team == team and r.week < week and r.player_id != out_id:
            db[r.player_id] += r.dropbacks
    for pid in sorted(db, key=db.get, reverse=True):
        if not qb_listed_out(pl, season, week, team, view.names.get(pid, "")):
            return pid
    return BACKUP


def projected_qb(pl: Players, g: data.Game, team: str, qb_id: str, qb_name: str, view: QBView):
    """For unplayed games, swap a projected starter listed Out/Doubtful for the backup.
    (The schedule's projected starter often lags the injury report.)"""
    if g.home_score is not None or not qb_id:
        return qb_id, qb_name
    name = qb_name or view.names.get(qb_id, "")
    if not qb_listed_out(pl, g.season, g.week, team, name):
        return qb_id, qb_name
    b = backup_qb(pl, g.season, g.week, team, qb_id, view)
    bname = view.names.get(b, "backup") if b != BACKUP else "backup"
    return b, f"{bname} ({name} out)"


def game_features(pl: Players, g: data.Game, view: QBView, shares) -> GameFeatures:
    def side(team, qb_id, qb_name):
        qb_id, qb_name = projected_qb(pl, g, team, qb_id, qb_name, view)
        qd = view.q(qb_id) - view.mix.get(team, view.league) if qb_id else 0.0
        inj = injury_load(pl, g.season, g.week, team, shares)
        return [qd] + [inj[k] for k in GROUPS], qb_name or view.names.get(qb_id, "?"), view.q(qb_id) if qb_id else None
    h, hn, hq = side(g.home, g.home_qb, g.home_qb_name)
    a, an, aq = side(g.away, g.away_qb, g.away_qb_name)
    return GameFeatures([x - y for x, y in zip(h, a)],
                        {"home": h, "away": a, "home_qb": hn, "away_qb": an, "home_q": hq, "away_q": aq})


def fit_offset(rows: list[tuple[float, list[float], int]], ridge: float = 1.0, iters: int = 30) -> list[float]:
    """Logistic regression with a fixed offset (the efficiency model's logit). Small ridge toward 0."""
    p = len(rows[0][1])
    w = [0.0] * p
    for _ in range(iters):
        g = [ridge * wi for wi in w]
        H = [[ridge if i == j else 0.0 for j in range(p)] for i in range(p)]
        for off, x, y in rows:
            mu = sigmoid(off + sum(a * b for a, b in zip(w, x)))
            v = mu * (1 - mu)
            for i in range(p):
                g[i] += (mu - y) * x[i]
                for j in range(p):
                    H[i][j] += v * x[i] * x[j]
        step = _solve(H, g)
        w = [a - b for a, b in zip(w, step)]
        if max(abs(s) for s in step) < 1e-9:
            break
    return w


def adjusted_prob(base_p: float, w: list[float], x: list[float]) -> float:
    base = math.log(base_p / (1 - base_p))
    return sigmoid(base + sum(a * b for a, b in zip(w, x)))
