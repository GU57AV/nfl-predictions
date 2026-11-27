"""Programmatic access for other tools (markets.nfl): model probabilities for upcoming games."""
from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace

from . import adjust
from .__main__ import (CURRENT, Store, adjusted_margin, adjusted_total, base_rows, score_preds, stage2_weights,
                       total_weights, with_features)


@dataclass
class GamePrediction:
    game_id: str
    season: int
    week: int
    gameday: str
    home: str
    away: str
    base: float            # efficiency engine's home win probability
    adjusted: float        # after QB / injury adjustment
    book: float | None     # no-vig home probability from the nflverse moneylines
    home_qb: str
    away_qb: str
    qb_delta: tuple[float, float]     # (away, home): starter vs usual mix, EPA/dropback
    injuries: tuple[float, float]     # (away, home): snap-weighted starters listed
    margin: float | None = None       # expected home minus away points, after adjustment (Kalman only)
    total: float | None = None        # expected total points, after adjustment
    margin_sd: float | None = None    # sd of the real margin around it
    total_sd: float | None = None
    spread: float | None = None       # closing/current spread line, home favoured by
    total_line: float | None = None

    @property
    def score(self) -> tuple[float, float] | None:
        """(away, home) projected points."""
        if self.margin is None:
            return None
        return (self.total - self.margin) / 2, (self.total + self.margin) / 2


def predict_weeks(weeks: list[int] | None = None, season: int = CURRENT, engine: str = "kalman",
                  store: Store | None = None) -> list[GamePrediction]:
    """Predictions for the given weeks (default: the next unplayed week and the one after)."""
    st = store or Store()
    a = SimpleNamespace(engine=engine, train_years=10, classic=False)
    games = st.games(season)
    if not weeks:
        nxt = min((g.week for g in games if not g.played), default=None)
        if nxt is None:
            return []
        weeks = [nxt, nxt + 1]
    w2 = stage2_weights(st, season - 1, a)
    tw = total_weights(st, season - 1, a) if engine == "kalman" else None
    out = []
    for wk in weeks:
        if not any(g.week == wk for g in games):
            continue
        rows = base_rows(st, [season], a, played_only=False, upto=(season, wk), prior_to=season - 1)
        sp = score_preds(st, [season], upto=(season, wk), prior_to=season - 1) if tw else {}
        for g, p, m, f in with_features(st, rows):
            d = f.detail
            q = adjust.adjusted_prob(p, w2, f.x)
            x = sp.get(g.game_id)
            out.append(GamePrediction(
                g.game_id, g.season, g.week, g.gameday, g.home, g.away, p, q, m,
                d["home_qb"], d["away_qb"], (d["away"][0], d["home"][0]),
                (sum(d["away"][1:]), sum(d["home"][1:])),
                adjusted_margin(x, p, q) if x else None, adjusted_total(x, tw, f) if x else None,
                x.msd if x else None, x.tsd if x else None, g.spread, g.total_line,
            ))
    return out
