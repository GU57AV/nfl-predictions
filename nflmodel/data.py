"""nflverse data: team-game box stats and the schedule, cached locally. Standard library only."""
from __future__ import annotations

import csv
import io
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass

BASE = "https://github.com/nflverse/nflverse-data/releases/download"
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".cache", "nflmodel")

# nflverse uses current abbreviations in older seasons too, but keep a map in case of stragglers.
TEAM_FIX = {"OAK": "LV", "SD": "LAC", "STL": "LA", "LAR": "LA"}


def _get(url: str, name: str, max_age_h: float) -> str:
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if os.path.exists(path) and (time.time() - os.path.getmtime(path)) < max_age_h * 3600:
        with open(path, encoding="utf-8") as f:
            return f.read()
    req = urllib.request.Request(url, headers={"User-Agent": "nflmodel/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        text = r.read().decode("utf-8")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return text


def _fresh_hours(season: int, current: int) -> float:
    return 6 if season >= current else 24 * 365


def _num(x: str) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


@dataclass
class TeamGame:
    """One team's offensive box line in one game, plus what its opponent did against it."""
    season: int
    week: int
    game_id: str
    team: str
    opp: str
    # offense
    pass_att: float     # dropbacks: attempts + sacks
    net_pass: float     # passing yards minus sack yards
    ints: float
    rush_att: float
    rush_yds: float
    fumbles: float      # offensive fumbles (rush, reception, sack), recovered or not
    pen_yds: float
    pass_epa: float = 0.0   # EPA on dropbacks (nflverse passing_epa)
    rush_epa: float = 0.0
    # defense (filled from the opponent's line)
    d_pass_att: float = 0.0
    d_net_pass: float = 0.0
    d_ints: float = 0.0
    d_rush_att: float = 0.0
    d_rush_yds: float = 0.0
    d_pass_epa: float = 0.0
    d_rush_epa: float = 0.0

    @property
    def plays(self) -> float:
        return self.pass_att + self.rush_att


def team_games(season: int, current: int) -> list[TeamGame]:
    text = _get(f"{BASE}/stats_team/stats_team_week_{season}.csv",
                f"stats_team_week_{season}.csv", _fresh_hours(season, current))
    rows = [r for r in csv.DictReader(io.StringIO(text)) if r["season_type"] == "REG"]
    out: dict[tuple[str, str], TeamGame] = {}
    for r in rows:
        team = TEAM_FIX.get(r["team"], r["team"])
        opp = TEAM_FIX.get(r["opponent_team"], r["opponent_team"])
        sacks = _num(r["sacks_suffered"])
        out[(r["game_id"], team)] = TeamGame(
            season=int(r["season"]), week=int(r["week"]), game_id=r["game_id"], team=team, opp=opp,
            pass_att=_num(r["attempts"]) + sacks,
            net_pass=_num(r["passing_yards"]) - abs(_num(r["sack_yards_lost"])),
            ints=_num(r["passing_interceptions"]),
            rush_att=_num(r["carries"]), rush_yds=_num(r["rushing_yards"]),
            fumbles=_num(r["rushing_fumbles"]) + _num(r["receiving_fumbles"]) + _num(r["sack_fumbles"]),
            pen_yds=_num(r["penalty_yards"]),
            pass_epa=_num(r["passing_epa"]), rush_epa=_num(r["rushing_epa"]),
        )
    for (gid, team), g in out.items():
        o = out.get((gid, g.opp))
        if o is None:
            continue
        g.d_pass_att, g.d_net_pass, g.d_ints = o.pass_att, o.net_pass, o.ints
        g.d_rush_att, g.d_rush_yds = o.rush_att, o.rush_yds
        g.d_pass_epa, g.d_rush_epa = o.pass_epa, o.rush_epa
    return [g for g in out.values() if (g.game_id, g.opp) in out]


@dataclass
class Game:
    game_id: str
    season: int
    week: int
    gameday: str
    gametime: str          # kickoff, US Eastern, "HH:MM"
    home: str
    away: str
    neutral: bool
    home_score: float | None
    away_score: float | None
    home_ml: float | None
    away_ml: float | None
    spread: float | None   # nflverse spread_line: points the home team is favoured by
    home_qb: str = ""      # gsis id of the starter (projected starter for unplayed games)
    away_qb: str = ""
    home_qb_name: str = ""
    away_qb_name: str = ""
    total_line: float | None = None   # closing over/under
    roof: str = ""                    # dome, closed, open, outdoors

    @property
    def indoors(self) -> bool:
        return self.roof in ("dome", "closed")

    @property
    def played(self) -> bool:
        return self.home_score is not None

    def market_home_prob(self) -> float | None:
        """No-vig home win probability from the closing moneylines."""
        if self.home_ml is None or self.away_ml is None:
            return None
        def imp(ml):
            return 100 / (ml + 100) if ml > 0 else -ml / (-ml + 100)
        h, a = imp(self.home_ml), imp(self.away_ml)
        return h / (h + a)


def schedule(current: int) -> list[Game]:
    text = _get(f"{BASE}/schedules/games.csv", "games.csv", 6)
    out = []
    for r in csv.DictReader(io.StringIO(text)):
        if r["game_type"] != "REG":
            continue
        opt = lambda k: float(r[k]) if r[k] not in ("", "NA") else None
        out.append(Game(
            game_id=r["game_id"], season=int(r["season"]), week=int(r["week"]), gameday=r["gameday"],
            gametime=r["gametime"] if r["gametime"] not in ("", "NA") else "13:00",
            home=TEAM_FIX.get(r["home_team"], r["home_team"]), away=TEAM_FIX.get(r["away_team"], r["away_team"]),
            neutral=r["location"] == "Neutral",
            home_score=opt("home_score"), away_score=opt("away_score"),
            home_ml=opt("home_moneyline"), away_ml=opt("away_moneyline"), spread=opt("spread_line"),
            home_qb=r["home_qb_id"] if r["home_qb_id"] != "NA" else "",
            away_qb=r["away_qb_id"] if r["away_qb_id"] != "NA" else "",
            home_qb_name=r["home_qb_name"] if r["home_qb_name"] != "NA" else "",
            away_qb_name=r["away_qb_name"] if r["away_qb_name"] != "NA" else "",
            total_line=opt("total_line"), roof=r["roof"] if r["roof"] != "NA" else "",
        ))
    return out


# ----------------------------------------------------------------------------- players: QBs, snaps, injuries

def _reduced(url: str, name: str, max_age_h: float, keep_cols: list[str], keep_row) -> list[dict]:
    """Download a big CSV once and cache only the rows and columns we use."""
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not (os.path.exists(path) and (time.time() - os.path.getmtime(path)) < max_age_h * 3600):
        req = urllib.request.Request(url, headers={"User-Agent": "nflmodel/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                text = r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            text = ",".join(keep_cols) + "\n"
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=keep_cols, extrasaction="ignore")
            w.writeheader()
            for row in csv.DictReader(io.StringIO(text)):
                if keep_row(row):
                    w.writerow({c: row.get(c, "") for c in keep_cols})
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


@dataclass
class QBGame:
    season: int
    week: int
    team: str
    player_id: str
    name: str
    dropbacks: float
    epa: float


def qb_games(season: int, current: int) -> list[QBGame]:
    cols = ["season", "week", "season_type", "team", "player_id", "player_display_name", "position",
            "attempts", "sacks_suffered", "passing_epa"]
    rows = _reduced(f"{BASE}/stats_player/stats_player_week_{season}.csv",
                    f"qb_week_{season}.csv", _fresh_hours(season, current), cols,
                    lambda r: r["season_type"] == "REG" and _num(r["attempts"]) + _num(r["sacks_suffered"]) > 0)
    return [QBGame(int(r["season"]), int(r["week"]), TEAM_FIX.get(r["team"], r["team"]), r["player_id"],
                   r["player_display_name"], _num(r["attempts"]) + _num(r["sacks_suffered"]), _num(r["passing_epa"]))
            for r in rows]


def norm_name(n: str) -> str:
    n = n.lower().replace(".", "").replace("'", "").replace("-", " ")
    for suf in (" jr", " sr", " iii", " ii", " iv", " v"):
        if n.endswith(suf):
            n = n[: -len(suf)]
    return " ".join(n.split())


@dataclass
class Snap:
    season: int
    week: int
    team: str
    name: str        # normalised
    position: str
    share: float     # max of offensive and defensive snap share, 0..1


def snaps(season: int, current: int) -> list[Snap]:
    cols = ["season", "game_type", "week", "player", "position", "team", "offense_pct", "defense_pct"]
    rows = _reduced(f"{BASE}/snap_counts/snap_counts_{season}.csv", f"snaps_{season}.csv",
                    _fresh_hours(season, current), cols, lambda r: r["game_type"] == "REG")
    return [Snap(int(r["season"]), int(r["week"]), TEAM_FIX.get(r["team"], r["team"]), norm_name(r["player"]),
                 r["position"], max(_num(r["offense_pct"]), _num(r["defense_pct"]))) for r in rows]


@dataclass
class Injury:
    season: int
    week: int
    team: str
    name: str        # normalised
    position: str
    status: str      # Out | Doubtful | Questionable (game status on the final report)


def injuries(season: int, current: int) -> list[Injury]:
    cols = ["season", "game_type", "week", "team", "position", "full_name", "report_status"]
    rows = _reduced(f"{BASE}/injuries/injuries_{season}.csv", f"injuries_{season}.csv",
                    _fresh_hours(season, current), cols,
                    lambda r: r.get("game_type") == "REG" and r.get("report_status") in ("Out", "Doubtful", "Questionable"))
    return [Injury(int(r["season"]), int(r["week"]), TEAM_FIX.get(r["team"], r["team"]), norm_name(r["full_name"]),
                   r["position"], r["report_status"]) for r in rows]


def qb_draft(current: int) -> dict[str, tuple[int, int]]:
    """gsis id -> (draft season, overall pick) for every drafted QB."""
    cols = ["season", "pick", "gsis_id", "pfr_player_name", "position"]
    rows = _reduced(f"{BASE}/draft_picks/draft_picks.csv", "qb_draft.csv", 24 * 7, cols,
                    lambda r: r["position"] == "QB" and r["gsis_id"] not in ("", "NA"))
    return {r["gsis_id"]: (int(r["season"]), int(r["pick"])) for r in rows}
