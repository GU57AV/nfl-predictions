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

_Updated 2026-12-12 03:59 UTC._

## Week 14

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 10 Dec 8:15 PM ET | MIN @ **NE** | 39% | 33% | 32% | 32% | MIN 22 – NE 18 | MIN by 3.8 / MIN by 4.5 | 40.3 / 39.5 | Kirk Cousins / Tommy DeVito | **MIN 10 – NE 9** |
| Sun 13 Dec 1:00 PM ET | ATL @ **CLE** | 67% | 61% | 62% | 62% | ATL 16 – CLE 22 | CLE by 5.8 / CLE by 3.0 | 37.3 / 35.5 | Andy Dalton / Shedeur Sanders |  |
| Sun 13 Dec 1:00 PM ET | CHI @ **MIA** | 14% | 10% | 8% | 8% | CHI 29 – MIA 14 | CHI by 14.7 / CHI by 15.5 | 42.5 / 40.5 | Caleb Williams / Kyle McCord |  |
| Sun 13 Dec 1:00 PM ET | DEN @ **NYJ** | 37% | 41% | 40% | 40% | DEN 24 – NYJ 20 | DEN by 4.5 / DEN by 3.0 | 44.2 / 42.5 | Bo Nix / Geno Smith |  |
| Sun 13 Dec 1:00 PM ET | HOU @ **WAS** | 43% | 41% | 40% | 40% | HOU 23 – WAS 21 | HOU by 2.2 / HOU by 3.0 | 44.1 / 45.5 | C.J. Stroud / Jayden Daniels |  |
| Sun 13 Dec 1:00 PM ET | IND @ **PHI** | 63% | 58% | 60% | 58% | IND 18 – PHI 23 | PHI by 4.6 / PHI by 3.0 | 40.8 / 42.5 | Anthony Richardson / Joe Milton III |  |
| Sun 13 Dec 1:00 PM ET | KC @ **CIN** | 45% | 43% | 42% | 42% | KC 24 – CIN 23 | KC by 1.7 / KC by 2.5 | 46.9 / 48.5 | Patrick Mahomes / Joe Burrow |  |
| Sun 13 Dec 1:00 PM ET | NO @ **CAR** | 72% | 68% | 70% | 70% | NO 19 – CAR 27 | CAR by 7.9 / CAR by 5.5 | 45.6 / 45.5 | Spencer Rattler / Bryce Young |  |
| Sun 13 Dec 1:00 PM ET | TB @ **BAL** | 52% | 56% | 56% | 56% | TB 21 – BAL 22 | BAL by 0.5 / BAL by 2.5 | 42.9 / 43.5 | Baker Mayfield / Jacoby Brissett |  |
| Sun 13 Dec 1:00 PM ET | TEN @ **DET** | 84% | 83% | 80% | 82% | TEN 20 – DET 33 | DET by 13.1 / DET by 10.0 | 52.0 / 53.5 | Cam Ward / Jared Goff |  |
| Sun 13 Dec 4:05 PM ET | LAC @ **LV** | 54% | 60% | 60% | 60% | LAC 22 – LV 24 | LV by 1.5 / LV by 3.0 | 45.6 / 43.5 | Justin Herbert / Fernando Mendoza |  |
| Sun 13 Dec 4:25 PM ET | LA @ **SF** | 68% | 70% | 70% | 70% | LA 22 – SF 28 | SF by 6.1 / SF by 5.5 | 49.2 / 46.5 | Matthew Stafford / Brock Purdy |  |
| Sun 13 Dec 4:25 PM ET | NYG @ **SEA** | 73% | 79% | 80% | 80% | NYG 16 – SEA 25 | SEA by 8.4 / SEA by 9.5 | 40.8 / 39.5 | J.J. McCarthy / Sam Darnold |  |
| Sun 13 Dec 8:20 PM ET | BUF @ **GB** | 41% | 43% | 44% | 44% | BUF 25 – GB 22 | BUF by 3.0 / BUF by 2.5 | 46.4 / 50.5 | Josh Allen / Jordan Love |  |
| Mon 14 Dec 8:15 PM ET | PIT @ **JAX** | 73% | 72% | 72% | 72% | PIT 17 – JAX 25 | JAX by 8.3 / JAX by 6.5 | 42.2 / 38.5 | Mason Rudolph / Trevor Lawrence |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.
- 1 price(s) clear that bar before tax but not after, e.g. CHI@MIA: MIA on polymarket at 0.08 is +2.1c before tax, +0.4c after.

## Week 15

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 17 Dec 8:15 PM ET | SF @ **LAC** | 15% | 12% | 11% | 11% | SF 32 – LAC 18 | SF by 13.8 / SF by 13.5 | 49.3 / 46.5 | Brock Purdy / Justin Herbert |  |
| Sat 19 Dec 5:00 PM ET | SEA @ **PHI** | 27% | 21% | 24% | 23% | SEA 23 – PHI 15 | SEA by 8.2 / SEA by 7.5 | 38.4 / 40.5 | Sam Darnold / Joe Milton III |  |
| Sat 19 Dec 8:20 PM ET | CHI @ **BUF** | 59% | 53% | 52% | 53% | CHI 22 – BUF 25 | BUF by 3.0 / BUF by 1.5 | 46.8 / 52.5 | Caleb Williams / Josh Allen |  |
| Sun 20 Dec 1:00 PM ET | ATL @ **WAS** | 70% | 68% | 68% | 68% | ATL 17 – WAS 24 | WAS by 7.2 / WAS by 5.5 | 41.1 / 42.5 | Andy Dalton / Jayden Daniels |  |
| Sun 20 Dec 1:00 PM ET | BAL @ **PIT** | 64% | 57% | 60% | 60% | BAL 19 – PIT 24 | PIT by 4.7 / PIT by 2.5 | 42.3 / 40.5 | Jacoby Brissett / Mason Rudolph |  |
| Sun 20 Dec 1:00 PM ET | CIN @ **CAR** | 45% | 37% | 37% | 38% | CIN 26 – CAR 25 | CIN by 1.6 / CIN by 3.5 | 50.8 / 50.5 | Joe Burrow / Bryce Young |  |
| Sun 20 Dec 1:00 PM ET | CLE @ **NYG** | 63% | 57% | 57% | 58% | CLE 18 – NYG 22 | NYG by 4.3 / NYG by 3.0 | 40.3 / 40.5 | Shedeur Sanders / J.J. McCarthy |  |
| Sun 20 Dec 1:00 PM ET | IND @ **TEN** | 61% | 56% | 55% | 56% | IND 21 – TEN 24 | TEN by 3.8 / TEN by 2.5 | 45.0 / 46.5 | Anthony Richardson / Cam Ward |  |
| Sun 20 Dec 1:00 PM ET | JAX @ **HOU** | 44% | 48% | 48% | 49% | JAX 23 – HOU 22 | JAX by 1.9 / JAX by 1.5 | 44.8 / 47.5 | Trevor Lawrence / C.J. Stroud |  |
| Sun 20 Dec 1:00 PM ET | MIA @ **GB** | 86% | 89% | 90% | 90% | MIA 14 – GB 28 | GB by 14.8 / GB by 14.5 | 42.0 / 42.5 | Kyle McCord / Jordan Love |  |
| Sun 20 Dec 1:00 PM ET | NO @ **TB** | 72% | 69% | 70% | 70% | NO 16 – TB 24 | TB by 8.0 / TB by 6.0 | 40.6 / 42.5 | Spencer Rattler / Baker Mayfield |  |
| Sun 20 Dec 4:05 PM ET | NYJ @ **ARI** | 42% | 39% | 40% | 40% | NYJ 24 – ARI 21 | NYJ by 2.8 / NYJ by 3.0 | 45.5 / 45.5 | Geno Smith / Kedon Slovis |  |
| Sun 20 Dec 4:25 PM ET | DAL @ **LA** | 72% | 69% | 72% | 72% | DAL 23 – LA 31 | LA by 7.9 / LA by 6.5 | 53.8 / 51.5 | Dak Prescott / Matthew Stafford |  |
| Sun 20 Dec 4:25 PM ET | DEN @ **LV** | 28% | 35% | 35% | 36% | DEN 28 – LV 20 | DEN by 7.8 / DEN by 4.5 | 47.4 / 43.5 | Bo Nix / Fernando Mendoza |  |
| Sun 20 Dec 8:20 PM ET | DET @ **MIN** | 52% | 55% | 58% | 56% | DET 22 – MIN 22 | MIN by 0.6 / MIN by 2.5 | 44.0 / 45.5 | Jared Goff / Kirk Cousins |  |
| Mon 21 Dec 8:15 PM ET | NE @ **KC** | 80% | 79% | 80% | 80% | NE 16 – KC 27 | KC by 11.5 / KC by 8.5 | 43.2 / 41.5 | Tommy DeVito / Patrick Mahomes |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

28 finished games with a saved pre-kickoff prediction; 28 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 28 | 0.600 | 0.207 | 68% |
| Sportsbook (no-vig) | 28 | 0.589 | 0.202 | 68% |
| Kalshi (mid) | 28 | 0.590 | 0.203 | 68% |
| Polymarket (mid) | 28 | 0.588 | 0.202 | 68% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 28 | 0.600 | 0.207 | 68% |
| Sportsbook (no-vig) | 28 | 0.589 | 0.202 | 68% |
| Kalshi (mid) | 28 | 0.590 | 0.203 | 68% |
| Polymarket (mid) | 28 | 0.588 | 0.202 | 68% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 193 | 0.614 | 0.213 | 67% |
| Sportsbook (no-vig) | 193 | 0.610 | 0.211 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 194 | 9.6 | 9.3 | 12.3 | 11.8 | 87-99-7 (47%) |
| Total (over/under) | 194 | 11.1 | 10.6 | 13.8 | 13.3 | 91-103-0 (47%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 55% vs 55% (67) | 72% vs 65% (69) | 66% vs 74% (41) | 94% vs 84% (16) |
| Sportsbook (no-vig) | 60% vs 56% (62) | 66% vs 65% (64) | 75% vs 75% (48) | 84% vs 84% (19) |
| Kalshi (mid) | 33% vs 53% (3) | 50% vs 66% (10) | 83% vs 73% (12) | 100% vs 88% (3) |
| Polymarket (mid) | 33% vs 54% (3) | 55% vs 66% (11) | 82% vs 74% (11) | 100% vs 88% (3) |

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
