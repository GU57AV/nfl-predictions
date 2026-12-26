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

_Updated 2026-12-26 16:47 UTC._

## Week 16

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 24 Dec 8:15 PM ET | HOU @ **PHI** | 36% | 28% | 26% | 28% | HOU 24 – PHI 19 | HOU by 4.8 / HOU by 6.5 | 42.8 / 35.5 | C.J. Stroud / Jalen Hurts (Joe Milton III out) | **HOU 17 – PHI 13** |
| Fri 25 Dec 1:00 PM ET | GB @ **CHI** | 64% | 62% | 62% | 62% | GB 23 – CHI 28 | CHI by 4.7 / CHI by 3.5 | 50.7 / 47.5 | Jordan Love / Caleb Williams | **GB 19 – CHI 21** |
| Fri 25 Dec 4:30 PM ET | BUF @ **DEN** | 38% | 40% | 38% | 38% | BUF 26 – DEN 22 | BUF by 4.0 / BUF by 3.0 | 48.1 / 53.5 | Josh Allen / Bo Nix | **BUF 24 – DEN 20** |
| Fri 25 Dec 8:15 PM ET | LA @ **SEA** | 64% | 64% | 64% | 64% | LA 18 – SEA 23 | SEA by 4.8 / SEA by 3.5 | 41.9 / 38.5 | Matthew Stafford / Sam Darnold | **LA 13 – SEA 20** |
| Sat 26 Dec 4:30 PM ET | CIN @ **IND** | 38% | 21% | 20% | 20% | CIN 26 – IND 22 | CIN by 4.1 / CIN by 9.5 | 47.6 / 54.5 | Joe Burrow / Anthony Richardson |  |
| Sat 26 Dec 8:00 PM ET | WAS @ **MIN** | 72% | 75% | 76% | 76% | WAS 17 – MIN 25 | MIN by 7.9 / MIN by 7.0 | 41.7 / 42.5 | Jayden Daniels / Kirk Cousins |  |
| Sun 27 Dec 1:00 PM ET | ARI @ **NO** | 63% | 70% | 72% | 72% | ARI 22 – NO 26 | NO by 4.5 / NO by 6.5 | 48.2 / 45.5 | Jacoby Brissett (Kedon Slovis out) / Spencer Rattler |  |
| Sun 27 Dec 1:00 PM ET | CAR @ **PIT** | 42% | 42% | 40% | 40% | CAR 24 – PIT 21 | CAR by 2.5 / CAR by 3.0 | 45.0 / 42.5 | Bryce Young / Will Howard |  |
| Sun 27 Dec 1:00 PM ET | CLE @ **BAL** | 57% | 59% | 60% | 62% | CLE 21 – BAL 23 | BAL by 2.2 / BAL by 3.0 | 43.4 / 41.5 | Shedeur Sanders / Jacoby Brissett |  |
| Sun 27 Dec 1:00 PM ET | LAC @ **MIA** | 42% | 35% | 32% | 34% | LAC 21 – MIA 18 | LAC by 2.8 / LAC by 4.5 | 39.9 / 42.5 | Justin Herbert / Kyle McCord |  |
| Sun 27 Dec 1:00 PM ET | NE @ **NYJ** | 54% | 56% | 57% | 57% | NE 22 – NYJ 24 | NYJ by 1.5 / NYJ by 2.5 | 45.9 / 40.5 | Tommy DeVito / Geno Smith |  |
| Sun 27 Dec 1:00 PM ET | TB @ **ATL** | 44% | 39% | 39% | 40% | TB 23 – ATL 21 | TB by 2.2 / TB by 3.0 | 43.4 / 41.5 | Baker Mayfield / Daniel Jones |  |
| Sun 27 Dec 4:05 PM ET | TEN @ **LV** | 47% | 59% | 60% | 60% | TEN 27 – LV 26 | TEN by 0.9 / LV by 3.0 | 53.0 / 51.5 | Cam Ward / Fernando Mendoza |  |
| Sun 27 Dec 4:25 PM ET | SF @ **KC** | 49% | 41% | 41% | 40% | SF 25 – KC 24 | SF by 0.5 / SF by 2.5 | 49.4 / 46.5 | Brock Purdy / Patrick Mahomes |  |
| Sun 27 Dec 8:20 PM ET | JAX @ **DAL** | 34% | 35% | 34% | 34% | JAX 28 – DAL 23 | JAX by 5.4 / JAX by 3.5 | 51.4 / 55.5 | Trevor Lawrence / Dak Prescott |  |
| Mon 28 Dec 8:15 PM ET | NYG @ **DET** | 73% | 70% | 72% | 72% | NYG 21 – DET 30 | DET by 8.4 / DET by 6.0 | 51.1 / 50.5 | J.J. McCarthy / Jared Goff |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 17

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 31 Dec 8:15 PM ET | BAL @ **CIN** | 67% | 74% | 74% | 74% | BAL 22 – CIN 27 | CIN by 5.9 / CIN by 7.0 | 48.9 / 50.5 | Jacoby Brissett / Joe Burrow |  |
| Sat 02 Jan 4:30 PM ET | WAS @ **JAX** | 80% | 78% | 78% | 78% | WAS 16 – JAX 27 | JAX by 11.2 / JAX by 7.5 | 42.9 / 46.5 | Jayden Daniels / Trevor Lawrence |  |
| Sat 02 Jan 8:00 PM ET | KC @ **LAC** | 29% | 22% | 21% | 20% | KC 25 – LAC 18 | KC by 7.5 / KC by 7.5 | 43.2 / 45.5 | Patrick Mahomes / Justin Herbert |  |
| Sun 03 Jan 1:00 PM ET | BUF @ **MIA** | 12% | 10% | 8% | 10% | BUF 31 – MIA 15 | BUF by 15.9 / BUF by 15.5 | 45.5 / 46.5 | Josh Allen / Kyle McCord |  |
| Sun 03 Jan 1:00 PM ET | IND @ **CLE** | 63% | 69% | 70% | 70% | IND 17 – CLE 22 | CLE by 4.6 / CLE by 6.0 | 39.1 / 40.5 | Anthony Richardson / Shedeur Sanders |  |
| Sun 03 Jan 1:00 PM ET | LA @ **TB** | 40% | 37% | 38% | 38% | LA 22 – TB 19 | LA by 3.5 / LA by 3.5 | 41.5 / 41.5 | Matthew Stafford / Baker Mayfield |  |
| Sun 03 Jan 1:00 PM ET | MIN @ **NYJ** | 39% | 35% | 36% | 36% | MIN 21 – NYJ 18 | MIN by 3.6 / MIN by 3.5 | 39.3 / 42.5 | Kirk Cousins / Geno Smith |  |
| Sun 03 Jan 1:00 PM ET | NO @ **ATL** | 57% | 52% | 52% | 54% | NO 20 – ATL 23 | ATL by 2.4 / ATL by 1.5 | 43.0 / 45.5 | Spencer Rattler / Daniel Jones |  |
| Sun 03 Jan 1:00 PM ET | NYG @ **DAL** | 60% | 57% | 55% | 55% | NYG 25 – DAL 28 | DAL by 3.3 / DAL by 2.5 | 52.7 / 52.5 | J.J. McCarthy / Dak Prescott |  |
| Sun 03 Jan 1:00 PM ET | PIT @ **TEN** | 51% | 44% | 45% | 45% | PIT 21 – TEN 21 | TEN by 0.4 / PIT by 2.5 | 41.8 / 41.5 | Will Howard / Cam Ward |  |
| Sun 03 Jan 1:00 PM ET | SEA @ **CAR** | 44% | 37% | 34% | 35% | SEA 25 – CAR 23 | SEA by 2.1 / SEA by 3.5 | 47.4 / 46.5 | Sam Darnold / Bryce Young |  |
| Sun 03 Jan 4:05 PM ET | LV @ **ARI** | 56% | 40% | 38% | 38% | LV 23 – ARI 25 | ARI by 2.1 / LV by 3.0 | 47.8 / 45.5 | Fernando Mendoza / Jacoby Brissett (Kedon Slovis out) |  |
| Sun 03 Jan 4:25 PM ET | DET @ **CHI** | 57% | 62% | 62% | 62% | DET 24 – CHI 26 | CHI by 2.5 / CHI by 3.5 | 49.7 / 52.5 | Jared Goff / Caleb Williams |  |
| Sun 03 Jan 4:25 PM ET | PHI @ **SF** | 93% | 90% | 90% | 92% | PHI 14 – SF 33 | SF by 19.4 / SF by 16.5 | 46.5 / 46.5 | Tanner McKee (Joe Milton III out) / Brock Purdy |  |
| Sun 03 Jan 8:20 PM ET | DEN @ **NE** | 47% | 40% | 38% | 40% | DEN 23 – NE 22 | DEN by 1.0 / DEN by 3.0 | 44.1 / 39.5 | Bo Nix / Tommy DeVito |  |
| Mon 04 Jan 8:15 PM ET | HOU @ **GB** | 62% | 66% | 66% | 66% | HOU 20 – GB 24 | GB by 4.2 / GB by 4.5 | 43.9 / 46.5 | C.J. Stroud / Jordan Love |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

61 finished games with a saved pre-kickoff prediction; 61 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 61 | 0.581 | 0.198 | 69% |
| Sportsbook (no-vig) | 61 | 0.597 | 0.206 | 67% |
| Kalshi (mid) | 61 | 0.596 | 0.206 | 67% |
| Polymarket (mid) | 61 | 0.595 | 0.205 | 67% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 61 | 0.581 | 0.198 | 69% |
| Sportsbook (no-vig) | 61 | 0.597 | 0.206 | 67% |
| Kalshi (mid) | 61 | 0.596 | 0.206 | 67% |
| Polymarket (mid) | 61 | 0.595 | 0.205 | 67% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 226 | 0.607 | 0.210 | 67% |
| Sportsbook (no-vig) | 226 | 0.609 | 0.211 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 228 | 9.5 | 9.2 | 12.2 | 11.8 | 106-114-7 (48%) |
| Total (over/under) | 228 | 10.8 | 10.4 | 13.7 | 13.2 | 110-118-0 (48%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 53% vs 56% (78) | 75% vs 65% (80) | 66% vs 74% (47) | 95% vs 84% (21) |
| Sportsbook (no-vig) | 59% vs 56% (70) | 66% vs 65% (77) | 74% vs 74% (54) | 84% vs 85% (25) |
| Kalshi (mid) | 50% vs 56% (10) | 57% vs 64% (23) | 79% vs 73% (19) | 89% vs 86% (9) |
| Polymarket (mid) | 50% vs 56% (10) | 58% vs 65% (24) | 78% vs 73% (18) | 89% vs 86% (9) |

Earlier weeks: [1](reports/2026/week-01.md), [2](reports/2026/week-02.md), [3](reports/2026/week-03.md), [4](reports/2026/week-04.md), [5](reports/2026/week-05.md), [6](reports/2026/week-06.md), [7](reports/2026/week-07.md), [8](reports/2026/week-08.md), [9](reports/2026/week-09.md), [10](reports/2026/week-10.md), [11](reports/2026/week-11.md), [12](reports/2026/week-12.md), [13](reports/2026/week-13.md), [14](reports/2026/week-14.md), [15](reports/2026/week-15.md)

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
