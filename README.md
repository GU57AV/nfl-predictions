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

_Updated 2026-12-08 22:15 UTC._

## Week 14

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 10 Dec 8:15 PM ET | MIN @ **NE** | 39% | 33% | 32% | 30% | MIN 22 – NE 18 | MIN by 3.8 / MIN by 4.5 | 40.3 / 39.5 | Kirk Cousins / Tommy DeVito |  |
| Sun 13 Dec 1:00 PM ET | ATL @ **CLE** | 60% | 66% | 68% | 68% | ATL 17 – CLE 21 | CLE by 3.6 / CLE by 4.5 | 37.7 / 35.5 | Michael Penix Jr. / Shedeur Sanders |  |
| Sun 13 Dec 1:00 PM ET | CHI @ **MIA** | 14% | 8% | 8% | 8% | CHI 29 – MIA 14 | CHI by 14.7 / CHI by 16.5 | 42.5 / 43.5 | Caleb Williams / Kyle McCord |  |
| Sun 13 Dec 1:00 PM ET | DEN @ **NYJ** | 37% | 42% | 42% | 42% | DEN 24 – NYJ 20 | DEN by 4.5 / DEN by 3.0 | 44.2 / 42.5 | Bo Nix / Geno Smith |  |
| Sun 13 Dec 1:00 PM ET | HOU @ **WAS** | 43% | 43% | 42% | 42% | HOU 23 – WAS 21 | HOU by 2.2 / HOU by 2.5 | 44.1 / 44.5 | C.J. Stroud / Jayden Daniels |  |
| Sun 13 Dec 1:00 PM ET | IND @ **PHI** | 63% | 59% | 60% | 60% | IND 18 – PHI 23 | PHI by 4.6 / PHI by 3.0 | 40.8 / 41.5 | Anthony Richardson / Joe Milton III |  |
| Sun 13 Dec 1:00 PM ET | KC @ **CIN** | 45% | 43% | 42% | 42% | KC 24 – CIN 23 | KC by 1.7 / KC by 2.5 | 46.9 / 47.5 | Patrick Mahomes / Joe Burrow |  |
| Sun 13 Dec 1:00 PM ET | NO @ **CAR** | 72% | 69% | 70% | 70% | NO 19 – CAR 27 | CAR by 7.9 / CAR by 5.5 | 45.6 / 45.5 | Spencer Rattler / Bryce Young |  |
| Sun 13 Dec 1:00 PM ET | TB @ **BAL** | 52% | 56% | 56% | 56% | TB 21 – BAL 22 | BAL by 0.5 / BAL by 2.5 | 42.9 / 43.5 | Baker Mayfield / Jacoby Brissett |  |
| Sun 13 Dec 1:00 PM ET | TEN @ **DET** | 84% | 78% | 80% | 80% | TEN 20 – DET 33 | DET by 13.1 / DET by 7.5 | 52.0 / 54.5 | Cam Ward / Jared Goff |  |
| Sun 13 Dec 4:05 PM ET | LAC @ **LV** | 54% | 58% | 60% | 60% | LAC 22 – LV 24 | LV by 1.5 / LV by 3.0 | 45.6 / 43.5 | Justin Herbert / Fernando Mendoza |  |
| Sun 13 Dec 4:25 PM ET | LA @ **SF** | 68% | 69% | 70% | 70% | LA 22 – SF 28 | SF by 6.1 / SF by 5.5 | 49.2 / 46.5 | Matthew Stafford / Brock Purdy |  |
| Sun 13 Dec 4:25 PM ET | NYG @ **SEA** | 73% | 74% | 74% | 74% | NYG 16 – SEA 25 | SEA by 8.4 / SEA by 7.0 | 40.8 / 40.5 | J.J. McCarthy / Sam Darnold |  |
| Sun 13 Dec 8:20 PM ET | BUF @ **GB** | 41% | 43% | 44% | 42% | BUF 25 – GB 22 | BUF by 3.0 / BUF by 2.5 | 46.4 / 49.5 | Josh Allen / Jordan Love |  |
| Mon 14 Dec 8:15 PM ET | PIT @ **JAX** | 73% | 71% | 74% | 72% | PIT 17 – JAX 25 | JAX by 8.3 / JAX by 6.5 | 42.2 / 39.5 | Mason Rudolph / Trevor Lawrence |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 15

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 17 Dec 8:15 PM ET | SF @ **LAC** | 18% | 12% | 12% | 10% | SF 31 – LAC 18 | SF by 12.5 / SF by 13.5 | 49.2 / 46.5 | ? / ? |  |
| Sat 19 Dec 5:00 PM ET | SEA @ **PHI** | 32% | 24% | 21% | 23% | SEA 22 – PHI 16 | SEA by 6.2 / SEA by 7.5 | 38.8 / 39.5 | ? / ? |  |
| Sat 19 Dec 8:20 PM ET | CHI @ **BUF** | 60% | 53% | 55% | 53% | CHI 22 – BUF 25 | BUF by 3.3 / BUF by 1.5 | 46.7 / 51.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | ATL @ **WAS** | 63% | 67% | 68% | 68% | ATL 19 – WAS 23 | WAS by 4.4 / WAS by 5.5 | 41.6 / 42.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | BAL @ **PIT** | 65% | 57% | 57% | 57% | BAL 19 – PIT 24 | PIT by 5.2 / PIT by 2.5 | 42.8 / 40.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | CIN @ **CAR** | 49% | 38% | 38% | 37% | CIN 26 – CAR 25 | CIN by 0.3 / CIN by 3.5 | 50.8 / 50.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | CLE @ **NYG** | 60% | 57% | 59% | 58% | CLE 19 – NYG 22 | NYG by 3.4 / NYG by 2.5 | 40.7 / 40.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | IND @ **TEN** | 57% | 56% | 54% | 55% | IND 22 – TEN 24 | TEN by 2.3 / TEN by 2.5 | 45.5 / 46.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | JAX @ **HOU** | 44% | 48% | 47% | 48% | JAX 24 – HOU 21 | JAX by 2.1 / JAX by 1.5 | 44.8 / 47.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | MIA @ **GB** | 80% | 89% | 91% | 90% | MIA 16 – GB 27 | GB by 11.4 / GB by 14.5 | 42.6 / 43.5 | ? / ? |  |
| Sun 20 Dec 1:00 PM ET | NO @ **TB** | 65% | 69% | 70% | 68% | NO 18 – TB 23 | TB by 5.2 / TB by 6.0 | 41.1 / 42.5 | ? / ? |  |
| Sun 20 Dec 4:05 PM ET | NYJ @ **ARI** | 50% | 39% | 42% | 40% | NYJ 23 – ARI 23 | NYJ by 0.1 / NYJ by 3.0 | 45.8 / 45.5 | ? / ? |  |
| Sun 20 Dec 4:25 PM ET | DAL @ **LA** | 72% | 70% | 72% | 71% | DAL 23 – LA 31 | LA by 7.9 / LA by 6.5 | 53.7 / 51.5 | ? / ? |  |
| Sun 20 Dec 4:25 PM ET | DEN @ **LV** | 36% | 36% | 32% | 33% | DEN 26 – LV 22 | DEN by 4.7 / DEN by 3.5 | 48.0 / 43.5 | ? / ? |  |
| Sun 20 Dec 8:20 PM ET | DET @ **MIN** | 49% | 57% | 56% | 56% | DET 23 – MIN 22 | DET by 0.5 / MIN by 2.5 | 44.6 / 45.5 | ? / ? |  |
| Mon 21 Dec 8:15 PM ET | NE @ **KC** | 67% | 80% | 82% | 82% | NE 20 – KC 26 | KC by 6.0 / KC by 9.5 | 45.1 / 42.5 | ? / ? |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

27 finished games with a saved pre-kickoff prediction; 27 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 27 | 0.604 | 0.209 | 67% |
| Sportsbook (no-vig) | 27 | 0.596 | 0.206 | 67% |
| Kalshi (mid) | 27 | 0.598 | 0.207 | 67% |
| Polymarket (mid) | 27 | 0.595 | 0.206 | 67% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 27 | 0.604 | 0.209 | 67% |
| Sportsbook (no-vig) | 27 | 0.596 | 0.206 | 67% |
| Kalshi (mid) | 27 | 0.598 | 0.207 | 67% |
| Polymarket (mid) | 27 | 0.595 | 0.206 | 67% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 192 | 0.614 | 0.213 | 67% |
| Sportsbook (no-vig) | 192 | 0.612 | 0.212 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 193 | 9.6 | 9.3 | 12.4 | 11.8 | 86-99-7 (46%) |
| Total (over/under) | 193 | 11.0 | 10.5 | 13.7 | 13.3 | 91-102-0 (47%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 55% vs 55% (67) | 72% vs 65% (68) | 66% vs 74% (41) | 94% vs 84% (16) |
| Sportsbook (no-vig) | 60% vs 56% (62) | 65% vs 65% (63) | 75% vs 75% (48) | 84% vs 84% (19) |
| Kalshi (mid) | 33% vs 53% (3) | 44% vs 65% (9) | 83% vs 73% (12) | 100% vs 88% (3) |
| Polymarket (mid) | 33% vs 54% (3) | 50% vs 66% (10) | 82% vs 74% (11) | 100% vs 88% (3) |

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
