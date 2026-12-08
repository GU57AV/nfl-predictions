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

_Updated 2026-12-08 00:23 UTC._

## Week 13

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 03 Dec 8:15 PM ET | KC @ **LA** | 59% | 48% | 48% | 46% | KC 21 – LA 24 | LA by 3.2 / KC by 1.5 | 45.0 / 42.5 | Patrick Mahomes / Matthew Stafford | **KC 17 – LA 10** |
| Sun 06 Dec 1:00 PM ET | CIN @ **CLE** | 26% | 26% | 24% | 24% | CIN 27 – CLE 18 | CIN by 8.9 / CIN by 7.0 | 45.1 / 40.5 | Joe Burrow / Shedeur Sanders | **CIN 10 – CLE 27** |
| Sun 06 Dec 1:00 PM ET | DET @ **ATL** | 26% | 27% | 26% | 26% | DET 28 – ATL 20 | DET by 8.7 / DET by 6.5 | 47.9 / 53.5 | Jared Goff / Michael Penix Jr. | **DET 20 – ATL 12** |
| Sun 06 Dec 1:00 PM ET | GB @ **NO** | 38% | 30% | 28% | 28% | GB 25 – NO 20 | GB by 4.2 / GB by 5.5 | 45.2 / 43.5 | Jordan Love / Spencer Rattler | **GB 33 – NO 20** |
| Sun 06 Dec 1:00 PM ET | JAX @ **CHI** | 54% | 59% | 60% | 60% | JAX 24 – CHI 25 | CHI by 1.4 / CHI by 3.0 | 48.5 / 43.5 | Trevor Lawrence / Caleb Williams | **JAX 9 – CHI 27** |
| Sun 06 Dec 1:00 PM ET | LAC @ **TB** | 76% | 72% | 72% | 72% | LAC 15 – TB 25 | TB by 9.6 / TB by 6.0 | 39.8 / 41.5 | Justin Herbert / Baker Mayfield | **LAC 12 – TB 20** |
| Sun 06 Dec 1:00 PM ET | SF @ **NYG** | 27% | 28% | 28% | 28% | SF 29 – NYG 21 | SF by 8.4 / SF by 6.5 | 49.6 / 46.5 | Brock Purdy / J.J. McCarthy | **SF 33 – NYG 23** |
| Sun 06 Dec 1:00 PM ET | WAS @ **TEN** | 41% | 36% | 34% | 34% | WAS 24 – TEN 21 | WAS by 2.9 / WAS by 3.5 | 45.7 / 42.5 | Jayden Daniels / Cam Ward | **WAS 20 – TEN 27** |
| Sun 06 Dec 4:05 PM ET | MIA @ **DEN** | 84% | 92% | 92% | 92% | MIA 12 – DEN 26 | DEN by 13.5 / DEN by 16.5 | 38.6 / 36.5 | Kyle McCord / Bo Nix | **MIA 10 – DEN 41** |
| Sun 06 Dec 4:05 PM ET | PHI @ **ARI** | 47% | 35% | 34% | 34% | PHI 21 – ARI 20 | PHI by 1.1 / PHI by 3.5 | 41.0 / 38.5 | Joe Milton III / Kedon Slovis | **PHI 38 – ARI 39** |
| Sun 06 Dec 4:25 PM ET | BUF @ **NE** | 25% | 21% | 20% | 22% | BUF 29 – NE 20 | BUF by 9.2 / BUF by 8.5 | 48.2 / 44.5 | Josh Allen / Tommy DeVito | **BUF 24 – NE 26** |
| Sun 06 Dec 4:25 PM ET | CAR @ **MIN** | 61% | 72% | 72% | 72% | CAR 20 – MIN 24 | MIN by 3.6 / MIN by 6.5 | 43.5 / 44.5 | Bryce Young / Kirk Cousins | **CAR 17 – MIN 30** |
| Sun 06 Dec 8:20 PM ET | HOU @ **PIT** | 52% | 46% | 46% | 46% | HOU 21 – PIT 22 | PIT by 0.6 / HOU by 2.5 | 43.4 / 36.5 | C.J. Stroud / Mason Rudolph | **HOU 10 – PIT 13** |
| Mon 07 Dec 8:15 PM ET | DAL @ **SEA** | 65% | 70% | 70% | 70% | DAL 22 – SEA 27 | SEA by 5.2 / SEA by 6.0 | 48.6 / 51.5 | Dak Prescott / Sam Darnold |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 14

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 10 Dec 8:15 PM ET | MIN @ **NE** | 39% | 32% | 32% | 30% | MIN 22 – NE 18 | MIN by 3.8 / MIN by 5.5 | 40.3 / 39.5 | Kirk Cousins / Tommy DeVito |  |
| Sun 13 Dec 1:00 PM ET | ATL @ **CLE** | 60% | 66% | 68% | 66% | ATL 17 – CLE 21 | CLE by 3.6 / CLE by 4.5 | 37.7 / 36.5 | Michael Penix Jr. / Shedeur Sanders |  |
| Sun 13 Dec 1:00 PM ET | CHI @ **MIA** | 14% | 9% | 8% | 8% | CHI 29 – MIA 14 | CHI by 14.7 / CHI by 16.5 | 42.5 / 43.5 | Caleb Williams / Kyle McCord |  |
| Sun 13 Dec 1:00 PM ET | DEN @ **NYJ** | 37% | 39% | 40% | 40% | DEN 24 – NYJ 20 | DEN by 4.5 / DEN by 3.0 | 44.2 / 42.5 | Bo Nix / Geno Smith |  |
| Sun 13 Dec 1:00 PM ET | HOU @ **WAS** | 43% | 44% | 42% | 42% | HOU 23 – WAS 21 | HOU by 2.2 / HOU by 2.5 | 44.1 / 44.5 | C.J. Stroud / Jayden Daniels |  |
| Sun 13 Dec 1:00 PM ET | IND @ **PHI** | 63% | 59% | 60% | 60% | IND 18 – PHI 23 | PHI by 4.6 / PHI by 3.0 | 40.8 / 41.5 | Anthony Richardson / Joe Milton III |  |
| Sun 13 Dec 1:00 PM ET | KC @ **CIN** | 45% | 44% | 44% | 42% | KC 24 – CIN 23 | KC by 1.7 / KC by 2.5 | 46.9 / 47.5 | Patrick Mahomes / Joe Burrow |  |
| Sun 13 Dec 1:00 PM ET | NO @ **CAR** | 72% | 69% | 70% | 70% | NO 19 – CAR 27 | CAR by 7.9 / CAR by 5.5 | 45.6 / 45.5 | Spencer Rattler / Bryce Young |  |
| Sun 13 Dec 1:00 PM ET | TB @ **BAL** | 52% | 55% | 55% | 56% | TB 21 – BAL 22 | BAL by 0.5 / BAL by 2.5 | 42.9 / 43.5 | Baker Mayfield / Jacoby Brissett |  |
| Sun 13 Dec 1:00 PM ET | TEN @ **DET** | 84% | 80% | 80% | 82% | TEN 20 – DET 33 | DET by 13.1 / DET by 8.5 | 52.0 / 54.5 | Cam Ward / Jared Goff |  |
| Sun 13 Dec 4:05 PM ET | LAC @ **LV** | 54% | 62% | 64% | 62% | LAC 22 – LV 24 | LV by 1.5 / LV by 3.5 | 45.6 / 43.5 | Justin Herbert / Fernando Mendoza |  |
| Sun 13 Dec 4:25 PM ET | LA @ **SF** | 68% | 69% | 70% | 70% | LA 22 – SF 28 | SF by 6.1 / SF by 5.5 | 49.2 / 46.5 | Matthew Stafford / Brock Purdy |  |
| Sun 13 Dec 4:25 PM ET | NYG @ **SEA** | 69% | 72% | 72% | 71% | NYG 17 – SEA 24 | SEA by 6.8 / SEA by 6.5 | 40.9 / 40.5 | J.J. McCarthy / Sam Darnold |  |
| Sun 13 Dec 8:20 PM ET | BUF @ **GB** | 41% | 43% | 43% | 42% | BUF 25 – GB 22 | BUF by 3.0 / BUF by 2.5 | 46.4 / 49.5 | Josh Allen / Jordan Love |  |
| Mon 14 Dec 8:15 PM ET | PIT @ **JAX** | 73% | 70% | 72% | 72% | PIT 17 – JAX 25 | JAX by 8.3 / JAX by 6.5 | 42.2 / 40.5 | Mason Rudolph / Trevor Lawrence |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

26 finished games with a saved pre-kickoff prediction; 26 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 26 | 0.610 | 0.212 | 65% |
| Sportsbook (no-vig) | 26 | 0.605 | 0.210 | 65% |
| Kalshi (mid) | 26 | 0.607 | 0.211 | 65% |
| Polymarket (mid) | 26 | 0.604 | 0.210 | 65% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 26 | 0.610 | 0.212 | 65% |
| Sportsbook (no-vig) | 26 | 0.605 | 0.210 | 65% |
| Kalshi (mid) | 26 | 0.607 | 0.211 | 65% |
| Polymarket (mid) | 26 | 0.604 | 0.210 | 65% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 191 | 0.615 | 0.214 | 66% |
| Sportsbook (no-vig) | 191 | 0.613 | 0.212 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 192 | 9.6 | 9.3 | 12.3 | 11.8 | 86-98-7 (47%) |
| Total (over/under) | 192 | 11.0 | 10.6 | 13.8 | 13.3 | 90-102-0 (47%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 55% vs 55% (67) | 72% vs 65% (67) | 66% vs 74% (41) | 94% vs 84% (16) |
| Sportsbook (no-vig) | 60% vs 56% (62) | 65% vs 65% (62) | 75% vs 75% (48) | 84% vs 84% (19) |
| Kalshi (mid) | 33% vs 53% (3) | 44% vs 65% (9) | 82% vs 73% (11) | 100% vs 88% (3) |
| Polymarket (mid) | 33% vs 54% (3) | 44% vs 65% (9) | 82% vs 74% (11) | 100% vs 88% (3) |

Earlier weeks: [1](reports/2026/week-01.md), [2](reports/2026/week-02.md), [3](reports/2026/week-03.md), [4](reports/2026/week-04.md), [5](reports/2026/week-05.md), [6](reports/2026/week-06.md), [7](reports/2026/week-07.md), [8](reports/2026/week-08.md), [9](reports/2026/week-09.md), [10](reports/2026/week-10.md), [11](reports/2026/week-11.md), [12](reports/2026/week-12.md)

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
