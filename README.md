# NFL predictions vs prediction markets

Updated every morning by a GitHub Actions workflow. Each game shows:

- **Model:** the home team's win probability from an efficiency model with Bayesian
  team ratings. It uses Kalman-filter ratings of EPA per play and points, plus a starting-QB and injury adjustment ([how it works](nflmodel/README.md)).
- **Sportsbook:** the closing or current moneyline with the bookmaker's margin removed (from
  [nflverse](https://github.com/nflverse/nflverse-data)).
- **Kalshi / Polymarket:** the middle of the live bid and ask for the home team.
- **Projected score, spread and total:** the model's centre estimate. Real results scatter about
  13 points either way.

The home team is in **bold**. Probabilities are the home team's chance of winning.

_Updated 2026-12-14 02:23 UTC._

## Week 14

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 10 Dec 8:15 PM ET | MIN @ **NE** | 39% | 33% | 32% | 32% | MIN 22 – NE 18 | MIN by 3.8 / MIN by 4.5 | 40.3 / 39.5 | Kirk Cousins / Tommy DeVito | **MIN 10 – NE 9** |
| Sun 13 Dec 1:00 PM ET | ATL @ **CLE** | 68% | 61% | 62% | 62% | ATL 16 – CLE 22 | CLE by 6.3 / CLE by 3.0 | 38.5 / 36.5 | Andy Dalton / Shedeur Sanders | **ATL 13 – CLE 27** |
| Sun 13 Dec 1:00 PM ET | CHI @ **MIA** | 14% | 9% | 8% | 8% | CHI 28 – MIA 14 | CHI by 14.4 / CHI by 16.5 | 42.5 / 39.5 | Caleb Williams / Kyle McCord | **CHI 29 – MIA 23** |
| Sun 13 Dec 1:00 PM ET | DEN @ **NYJ** | 37% | 41% | 40% | 40% | DEN 24 – NYJ 20 | DEN by 4.6 / DEN by 3.0 | 44.3 / 42.5 | Bo Nix / Geno Smith | **DEN 24 – NYJ 22** |
| Sun 13 Dec 1:00 PM ET | HOU @ **WAS** | 43% | 42% | 40% | 40% | HOU 23 – WAS 21 | HOU by 2.3 / HOU by 3.0 | 43.8 / 45.5 | C.J. Stroud / Jayden Daniels | **HOU 19 – WAS 22** |
| Sun 13 Dec 1:00 PM ET | IND @ **PHI** | 60% | 58% | 60% | 58% | IND 20 – PHI 23 | PHI by 3.2 / PHI by 3.0 | 42.7 / 42.5 | Anthony Richardson / Joe Milton III | **IND 27 – PHI 0** |
| Sun 13 Dec 1:00 PM ET | KC @ **CIN** | 47% | 43% | 44% | 44% | KC 24 – CIN 23 | KC by 1.0 / KC by 2.5 | 47.8 / 48.5 | Patrick Mahomes / Joe Burrow | **KC 20 – CIN 30** |
| Sun 13 Dec 1:00 PM ET | NO @ **CAR** | 73% | 69% | 70% | 70% | NO 19 – CAR 27 | CAR by 8.2 / CAR by 5.5 | 46.0 / 45.5 | Spencer Rattler / Bryce Young | **NO 35 – CAR 52** |
| Sun 13 Dec 1:00 PM ET | TB @ **BAL** | 49% | 55% | 56% | 56% | TB 22 – BAL 22 | TB by 0.2 / BAL by 2.5 | 43.5 / 43.5 | Baker Mayfield / Jacoby Brissett | **TB 33 – BAL 32** |
| Sun 13 Dec 1:00 PM ET | TEN @ **DET** | 83% | 82% | 82% | 82% | TEN 20 – DET 32 | DET by 12.6 / DET by 9.5 | 51.7 / 53.5 | Cam Ward / Jared Goff | **TEN 24 – DET 31** |
| Sun 13 Dec 4:05 PM ET | LAC @ **LV** | 57% | 61% | 60% | 60% | LAC 22 – LV 24 | LV by 2.4 / LV by 3.0 | 46.1 / 43.5 | Justin Herbert / Fernando Mendoza | **LAC 41 – LV 18** |
| Sun 13 Dec 4:25 PM ET | LA @ **SF** | 69% | 69% | 70% | 70% | LA 22 – SF 28 | SF by 6.6 / SF by 5.5 | 49.7 / 46.5 | Matthew Stafford / Brock Purdy | **LA 12 – SF 27** |
| Sun 13 Dec 4:25 PM ET | NYG @ **SEA** | 72% | 79% | 80% | 80% | NYG 17 – SEA 24 | SEA by 7.7 / SEA by 9.5 | 41.1 / 39.5 | J.J. McCarthy / Sam Darnold | **NYG 10 – SEA 38** |
| Sun 13 Dec 8:20 PM ET | BUF @ **GB** | 38% | 43% | 44% | 44% | BUF 25 – GB 21 | BUF by 4.0 / BUF by 2.5 | 46.2 / 50.5 | Josh Allen / Jordan Love | in progress |
| Mon 14 Dec 8:15 PM ET | PIT @ **JAX** | 71% | 71% | 72% | 72% | PIT 18 – JAX 25 | JAX by 7.3 / JAX by 6.5 | 42.3 / 37.5 | Mason Rudolph / Trevor Lawrence |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 15

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 17 Dec 8:15 PM ET | SF @ **LAC** | 18% | 13% | 14% | 13% | SF 31 – LAC 19 | SF by 12.3 / SF by 12.5 | 50.0 / 47.5 | Brock Purdy / Justin Herbert |  |
| Sat 19 Dec 5:00 PM ET | SEA @ **PHI** | 17% | 21% | 18% | 19% | SEA 26 – PHI 13 | SEA by 12.8 / SEA by 9.5 | 38.4 / 39.5 | Sam Darnold / Joe Milton III |  |
| Sat 19 Dec 8:20 PM ET | CHI @ **BUF** | 60% | – | 56% | 57% | CHI 22 – BUF 25 | BUF by 3.5 / – | 47.1 / – | Caleb Williams / Josh Allen |  |
| Sun 20 Dec 1:00 PM ET | ATL @ **WAS** | 70% | 69% | 71% | 70% | ATL 17 – WAS 24 | WAS by 7.2 / WAS by 6.0 | 41.8 / 40.5 | Andy Dalton / Jayden Daniels |  |
| Sun 20 Dec 1:00 PM ET | BAL @ **PIT** | 63% | 58% | 60% | 60% | BAL 20 – PIT 24 | PIT by 4.4 / PIT by 3.0 | 43.7 / 40.5 | Jacoby Brissett / Mason Rudolph |  |
| Sun 20 Dec 1:00 PM ET | CIN @ **CAR** | 48% | 38% | 38% | 38% | CIN 27 – CAR 26 | CIN by 0.7 / CIN by 3.0 | 52.6 / 52.5 | Joe Burrow / Bryce Young |  |
| Sun 20 Dec 1:00 PM ET | CLE @ **NYG** | 55% | 57% | 57% | 56% | CLE 20 – NYG 22 | NYG by 1.6 / NYG by 2.5 | 41.6 / 38.5 | Shedeur Sanders / J.J. McCarthy |  |
| Sun 20 Dec 1:00 PM ET | IND @ **TEN** | 53% | 53% | 52% | 52% | IND 22 – TEN 23 | TEN by 1.1 / TEN by 1.5 | 45.5 / 46.5 | Anthony Richardson / Cam Ward |  |
| Sun 20 Dec 1:00 PM ET | JAX @ **HOU** | 42% | 47% | 45% | 45% | JAX 24 – HOU 21 | JAX by 2.6 / JAX by 1.5 | 44.7 / 47.5 | Trevor Lawrence / C.J. Stroud |  |
| Sun 20 Dec 1:00 PM ET | MIA @ **GB** | 84% | – | 88% | 86% | MIA 14 – GB 28 | GB by 13.6 / – | 42.7 / – | Kyle McCord / Jordan Love |  |
| Sun 20 Dec 1:00 PM ET | NO @ **TB** | 73% | 73% | 72% | 72% | NO 18 – TB 26 | TB by 8.2 / TB by 6.5 | 43.6 / 44.5 | Spencer Rattler / Baker Mayfield |  |
| Sun 20 Dec 4:05 PM ET | NYJ @ **ARI** | 42% | 39% | 40% | 38% | NYJ 24 – ARI 21 | NYJ by 2.8 / NYJ by 3.0 | 45.4 / 45.5 | Geno Smith / Kedon Slovis |  |
| Sun 20 Dec 4:25 PM ET | DAL @ **LA** | 70% | 67% | 70% | 69% | DAL 23 – LA 30 | LA by 6.9 / LA by 5.5 | 53.3 / 51.5 | Dak Prescott / Matthew Stafford |  |
| Sun 20 Dec 4:25 PM ET | DEN @ **LV** | 25% | 32% | 30% | 30% | DEN 28 – LV 19 | DEN by 9.0 / DEN by 5.5 | 47.7 / 44.5 | Bo Nix / Fernando Mendoza |  |
| Sun 20 Dec 8:20 PM ET | DET @ **MIN** | 53% | 60% | 62% | 61% | DET 22 – MIN 23 | MIN by 1.1 / MIN by 3.0 | 44.3 / 46.5 | Jared Goff / Kirk Cousins |  |
| Mon 21 Dec 8:15 PM ET | NE @ **KC** | 79% | 84% | 82% | 82% | NE 16 – KC 27 | KC by 10.7 / KC by 10.0 | 43.1 / 39.5 | Tommy DeVito / Patrick Mahomes |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

40 finished games with a saved pre-kickoff prediction; 40 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 40 | 0.575 | 0.196 | 68% |
| Sportsbook (no-vig) | 40 | 0.578 | 0.199 | 65% |
| Kalshi (mid) | 40 | 0.579 | 0.199 | 65% |
| Polymarket (mid) | 40 | 0.577 | 0.198 | 65% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 40 | 0.575 | 0.196 | 68% |
| Sportsbook (no-vig) | 40 | 0.578 | 0.199 | 65% |
| Kalshi (mid) | 40 | 0.579 | 0.199 | 65% |
| Polymarket (mid) | 40 | 0.577 | 0.198 | 65% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 205 | 0.608 | 0.210 | 67% |
| Sportsbook (no-vig) | 205 | 0.607 | 0.210 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 206 | 9.7 | 9.4 | 12.4 | 12.0 | 95-103-7 (48%) |
| Total (over/under) | 206 | 11.0 | 10.6 | 13.9 | 13.5 | 99-107-0 (48%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 53% vs 55% (72) | 74% vs 65% (72) | 67% vs 74% (43) | 94% vs 84% (18) |
| Sportsbook (no-vig) | 57% vs 56% (67) | 66% vs 65% (68) | 76% vs 75% (49) | 86% vs 85% (21) |
| Kalshi (mid) | 29% vs 56% (7) | 50% vs 65% (14) | 86% vs 74% (14) | 100% vs 88% (5) |
| Polymarket (mid) | 29% vs 56% (7) | 53% vs 65% (15) | 85% vs 74% (13) | 100% vs 87% (5) |

Earlier weeks: [1](reports/2026/week-01.md), [2](reports/2026/week-02.md), [3](reports/2026/week-03.md), [4](reports/2026/week-04.md), [5](reports/2026/week-05.md), [6](reports/2026/week-06.md), [7](reports/2026/week-07.md), [8](reports/2026/week-08.md), [9](reports/2026/week-09.md), [10](reports/2026/week-10.md), [11](reports/2026/week-11.md), [12](reports/2026/week-12.md), [13](reports/2026/week-13.md)

## About

- **Honest track record:** each game is scored on the last prediction and prices saved before
  kickoff ([data/](data/)), and those saved numbers are never changed. The only exception is
  the weeks before this page started, which were reconstructed once. They are marked `backfill` in the
  data and kept out of the live record.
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
