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

_Updated 2026-12-20 15:58 UTC._

## Week 15

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 17 Dec 8:15 PM ET | SF @ **LAC** | 17% | 17% | 16% | 16% | SF 32 – LAC 19 | SF by 12.8 / SF by 10.5 | 50.8 / 50.5 | Brock Purdy / Justin Herbert | **SF 31 – LAC 21** |
| Sat 19 Dec 5:00 PM ET | SEA @ **PHI** | 15% | 15% | 16% | 16% | SEA 27 – PHI 13 | SEA by 14.0 / SEA by 11.5 | 40.8 / 39.5 | Sam Darnold / Joe Milton III | **SEA 25 – PHI 17** |
| Sat 19 Dec 8:20 PM ET | CHI @ **BUF** | 66% | 61% | 62% | 62% | CHI 22 – BUF 28 | BUF by 5.5 / BUF by 3.0 | 49.5 / 56.5 | Caleb Williams / Josh Allen | **CHI 28 – BUF 34** |
| Sun 20 Dec 1:00 PM ET | ATL @ **WAS** | 68% | 71% | 70% | 70% | ATL 18 – WAS 25 | WAS by 6.2 / WAS by 5.5 | 43.1 / 43.5 | Andy Dalton / Jayden Daniels |  |
| Sun 20 Dec 1:00 PM ET | BAL @ **PIT** | 64% | 57% | 57% | 57% | BAL 20 – PIT 24 | PIT by 4.9 / PIT by 2.5 | 44.1 / 39.5 | Jacoby Brissett / Mason Rudolph |  |
| Sun 20 Dec 1:00 PM ET | CIN @ **CAR** | 41% | 40% | 38% | 38% | CIN 28 – CAR 25 | CIN by 2.9 / CIN by 3.0 | 52.3 / 56.5 | Joe Burrow / Bryce Young |  |
| Sun 20 Dec 1:00 PM ET | CLE @ **NYG** | 55% | 57% | 57% | 58% | CLE 20 – NYG 21 | NYG by 1.5 / NYG by 2.5 | 41.3 / 41.5 | Shedeur Sanders / J.J. McCarthy |  |
| Sun 20 Dec 1:00 PM ET | IND @ **TEN** | 58% | 53% | 55% | 55% | IND 22 – TEN 24 | TEN by 2.6 / TEN by 1.5 | 46.1 / 46.5 | Anthony Richardson / Cam Ward |  |
| Sun 20 Dec 1:00 PM ET | JAX @ **HOU** | 51% | 65% | 64% | 64% | JAX 22 – HOU 22 | HOU by 0.3 / HOU by 3.5 | 43.3 / 40.5 | Quinn Ewers (Trevor Lawrence out) / C.J. Stroud |  |
| Sun 20 Dec 1:00 PM ET | MIA @ **GB** | 83% | 87% | 88% | 88% | MIA 17 – GB 30 | GB by 13.0 / GB by 13.5 | 46.6 / 44.5 | Kyle McCord / Jordan Love |  |
| Sun 20 Dec 1:00 PM ET | NO @ **TB** | 72% | 74% | 72% | 72% | NO 19 – TB 26 | TB by 7.7 / TB by 6.5 | 44.9 / 43.5 | Spencer Rattler / Baker Mayfield |  |
| Sun 20 Dec 4:05 PM ET | NYJ @ **ARI** | 42% | 33% | 34% | 34% | NYJ 24 – ARI 22 | NYJ by 2.8 / NYJ by 4.5 | 45.9 / 42.5 | Geno Smith / Kedon Slovis |  |
| Sun 20 Dec 4:25 PM ET | DAL @ **LA** | 67% | 66% | 66% | 66% | DAL 24 – LA 30 | LA by 6.1 / LA by 3.5 | 54.0 / 51.5 | Dak Prescott / Matthew Stafford |  |
| Sun 20 Dec 4:25 PM ET | DEN @ **LV** | 26% | 28% | 26% | 26% | DEN 28 – LV 20 | DEN by 8.7 / DEN by 6.5 | 47.7 / 44.5 | Bo Nix / Fernando Mendoza |  |
| Sun 20 Dec 8:20 PM ET | DET @ **MIN** | 59% | 63% | 64% | 64% | DET 20 – MIN 24 | MIN by 3.2 / MIN by 3.5 | 44.3 / 45.5 | Jared Goff / Kirk Cousins |  |
| Mon 21 Dec 8:15 PM ET | NE @ **KC** | 79% | 82% | 84% | 84% | NE 16 – KC 27 | KC by 10.8 / KC by 10.5 | 43.1 / 36.5 | Tommy DeVito / Patrick Mahomes |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 16

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 24 Dec 8:15 PM ET | HOU @ **PHI** | 31% | 23% | 23% | 23% | HOU 24 – PHI 18 | HOU by 6.8 / HOU by 8.5 | 42.0 / 39.5 | C.J. Stroud / Joe Milton III |  |
| Fri 25 Dec 1:00 PM ET | GB @ **CHI** | 65% | 67% | 68% | 68% | GB 22 – CHI 27 | CHI by 5.4 / CHI by 4.5 | 48.8 / 49.5 | Jordan Love / Caleb Williams |  |
| Fri 25 Dec 4:30 PM ET | BUF @ **DEN** | 41% | 42% | 40% | 40% | BUF 25 – DEN 22 | BUF by 3.0 / BUF by 3.0 | 47.3 / 48.5 | Josh Allen / Bo Nix |  |
| Fri 25 Dec 8:15 PM ET | LA @ **SEA** | 63% | 67% | 68% | 68% | LA 18 – SEA 23 | SEA by 4.5 / SEA by 4.5 | 40.9 / 41.5 | Matthew Stafford / Sam Darnold |  |
| Sat 26 Dec 4:30 PM ET | CIN @ **IND** | 34% | 20% | 20% | 20% | CIN 26 – IND 21 | CIN by 5.5 / CIN by 7.5 | 46.9 / 51.5 | Joe Burrow / Anthony Richardson |  |
| Sat 26 Dec 8:00 PM ET | WAS @ **MIN** | 70% | 72% | 74% | 73% | WAS 16 – MIN 24 | MIN by 7.1 / MIN by 6.5 | 40.2 / 43.5 | Jayden Daniels / Kirk Cousins |  |
| Sun 27 Dec 1:00 PM ET | ARI @ **NO** | 64% | 62% | 60% | 60% | ARI 21 – NO 26 | NO by 4.8 / NO by 3.5 | 47.3 / 43.5 | Kedon Slovis / Spencer Rattler |  |
| Sun 27 Dec 1:00 PM ET | CAR @ **PIT** | 52% | 54% | 55% | 55% | CAR 23 – PIT 23 | PIT by 0.5 / PIT by 1.5 | 46.1 / 43.5 | Bryce Young / Mason Rudolph |  |
| Sun 27 Dec 1:00 PM ET | CLE @ **BAL** | 56% | 54% | 50% | 50% | CLE 20 – BAL 22 | BAL by 2.0 / BAL by 2.5 | 43.0 / 42.5 | Shedeur Sanders / Jacoby Brissett |  |
| Sun 27 Dec 1:00 PM ET | LAC @ **MIA** | 40% | 37% | 34% | 34% | LAC 22 – MIA 18 | LAC by 3.5 / LAC by 3.5 | 40.2 / 42.5 | Justin Herbert / Kyle McCord |  |
| Sun 27 Dec 1:00 PM ET | NE @ **NYJ** | 53% | 56% | 55% | 55% | NE 22 – NYJ 23 | NYJ by 0.8 / NYJ by 2.5 | 45.0 / 41.5 | Tommy DeVito / Geno Smith |  |
| Sun 27 Dec 1:00 PM ET | TB @ **ATL** | 38% | 37% | 35% | 36% | TB 23 – ATL 19 | TB by 4.1 / TB by 3.5 | 41.6 / 43.5 | Baker Mayfield / Andy Dalton |  |
| Sun 27 Dec 4:05 PM ET | TEN @ **LV** | 46% | 57% | 56% | 58% | TEN 26 – LV 25 | TEN by 1.5 / LV by 2.5 | 51.1 / 49.5 | Cam Ward / Fernando Mendoza |  |
| Sun 27 Dec 4:25 PM ET | SF @ **KC** | 45% | 43% | 39% | 40% | SF 25 – KC 23 | SF by 1.8 / SF by 2.5 | 48.5 / 48.5 | Brock Purdy / Patrick Mahomes |  |
| Sun 27 Dec 8:20 PM ET | JAX @ **DAL** | 47% | 38% | 36% | 36% | JAX 26 – DAL 25 | JAX by 1.0 / JAX by 3.5 | 51.8 / 54.5 | Quinn Ewers (Trevor Lawrence out) / Dak Prescott |  |
| Mon 28 Dec 8:15 PM ET | NYG @ **DET** | 75% | 71% | 73% | 73% | NYG 21 – DET 30 | DET by 9.0 / DET by 6.5 | 50.8 / 49.5 | J.J. McCarthy / Jared Goff |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.
- 1 price(s) clear that bar before tax but not after, e.g. CLE@BAL: BAL on kalshi at 0.50 is +2.3c before tax, -1.1c after.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

45 finished games with a saved pre-kickoff prediction; 45 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 45 | 0.547 | 0.183 | 71% |
| Sportsbook (no-vig) | 45 | 0.553 | 0.187 | 69% |
| Kalshi (mid) | 45 | 0.552 | 0.187 | 69% |
| Polymarket (mid) | 45 | 0.551 | 0.186 | 69% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 45 | 0.547 | 0.183 | 71% |
| Sportsbook (no-vig) | 45 | 0.553 | 0.187 | 69% |
| Kalshi (mid) | 45 | 0.552 | 0.187 | 69% |
| Polymarket (mid) | 45 | 0.551 | 0.186 | 69% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 210 | 0.601 | 0.207 | 68% |
| Sportsbook (no-vig) | 210 | 0.601 | 0.207 | 69% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 211 | 9.6 | 9.3 | 12.3 | 11.9 | 98-105-7 (48%) |
| Total (over/under) | 211 | 11.0 | 10.6 | 13.9 | 13.5 | 101-110-0 (48%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 53% vs 55% (72) | 74% vs 65% (74) | 68% vs 74% (44) | 95% vs 84% (20) |
| Sportsbook (no-vig) | 57% vs 56% (68) | 67% vs 65% (69) | 76% vs 75% (50) | 87% vs 85% (23) |
| Kalshi (mid) | 38% vs 56% (8) | 53% vs 65% (15) | 87% vs 73% (15) | 100% vs 86% (7) |
| Polymarket (mid) | 38% vs 56% (8) | 56% vs 65% (16) | 86% vs 74% (14) | 100% vs 86% (7) |

Earlier weeks: [1](reports/2026/week-01.md), [2](reports/2026/week-02.md), [3](reports/2026/week-03.md), [4](reports/2026/week-04.md), [5](reports/2026/week-05.md), [6](reports/2026/week-06.md), [7](reports/2026/week-07.md), [8](reports/2026/week-08.md), [9](reports/2026/week-09.md), [10](reports/2026/week-10.md), [11](reports/2026/week-11.md), [12](reports/2026/week-12.md), [13](reports/2026/week-13.md), [14](reports/2026/week-14.md)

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
