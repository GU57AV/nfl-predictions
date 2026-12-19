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

_Updated 2026-12-19 15:44 UTC._

## Week 15

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 17 Dec 8:15 PM ET | SF @ **LAC** | 17% | 17% | 16% | 16% | SF 32 – LAC 19 | SF by 12.8 / SF by 10.5 | 50.8 / 50.5 | Brock Purdy / Justin Herbert | **SF 31 – LAC 21** |
| Sat 19 Dec 5:00 PM ET | SEA @ **PHI** | 15% | 15% | 16% | 16% | SEA 27 – PHI 13 | SEA by 14.0 / SEA by 11.5 | 40.8 / 39.5 | Sam Darnold / Joe Milton III |  |
| Sat 19 Dec 8:20 PM ET | CHI @ **BUF** | 66% | 61% | 62% | 62% | CHI 22 – BUF 28 | BUF by 5.5 / BUF by 3.0 | 49.5 / 56.5 | Caleb Williams / Josh Allen |  |
| Sun 20 Dec 1:00 PM ET | ATL @ **WAS** | 68% | 69% | 70% | 70% | ATL 18 – WAS 25 | WAS by 6.2 / WAS by 5.5 | 43.1 / 41.5 | Andy Dalton / Jayden Daniels |  |
| Sun 20 Dec 1:00 PM ET | BAL @ **PIT** | 64% | 56% | 57% | 56% | BAL 20 – PIT 24 | PIT by 4.9 / PIT by 2.5 | 44.1 / 39.5 | Jacoby Brissett / Mason Rudolph |  |
| Sun 20 Dec 1:00 PM ET | CIN @ **CAR** | 41% | 38% | 38% | 36% | CIN 28 – CAR 25 | CIN by 2.9 / CIN by 3.5 | 52.3 / 55.5 | Joe Burrow / Bryce Young |  |
| Sun 20 Dec 1:00 PM ET | CLE @ **NYG** | 55% | 58% | 58% | 58% | CLE 20 – NYG 21 | NYG by 1.5 / NYG by 3.0 | 41.3 / 41.5 | Shedeur Sanders / J.J. McCarthy |  |
| Sun 20 Dec 1:00 PM ET | IND @ **TEN** | 58% | 48% | 48% | 48% | IND 22 – TEN 24 | TEN by 2.7 / IND by 1.5 | 46.3 / 48.5 | Anthony Richardson / Cam Ward |  |
| Sun 20 Dec 1:00 PM ET | JAX @ **HOU** | 51% | 64% | 64% | 66% | JAX 22 – HOU 22 | HOU by 0.3 / HOU by 3.5 | 43.3 / 40.5 | Quinn Ewers (Trevor Lawrence out) / C.J. Stroud |  |
| Sun 20 Dec 1:00 PM ET | MIA @ **GB** | 83% | 87% | 90% | 90% | MIA 17 – GB 30 | GB by 13.0 / GB by 14.0 | 46.6 / 42.5 | Kyle McCord / Jordan Love |  |
| Sun 20 Dec 1:00 PM ET | NO @ **TB** | 72% | 72% | 72% | 72% | NO 19 – TB 26 | TB by 7.7 / TB by 6.5 | 44.9 / 42.5 | Spencer Rattler / Baker Mayfield |  |
| Sun 20 Dec 4:05 PM ET | NYJ @ **ARI** | 42% | 32% | 32% | 32% | NYJ 24 – ARI 22 | NYJ by 2.8 / NYJ by 5.5 | 45.9 / 43.5 | Geno Smith / Kedon Slovis |  |
| Sun 20 Dec 4:25 PM ET | DAL @ **LA** | 67% | 65% | 66% | 66% | DAL 24 – LA 30 | LA by 6.1 / LA by 3.5 | 54.0 / 51.5 | Dak Prescott / Matthew Stafford |  |
| Sun 20 Dec 4:25 PM ET | DEN @ **LV** | 26% | 28% | 26% | 26% | DEN 28 – LV 20 | DEN by 8.7 / DEN by 7.0 | 47.7 / 45.5 | Bo Nix / Fernando Mendoza |  |
| Sun 20 Dec 8:20 PM ET | DET @ **MIN** | 59% | 65% | 66% | 66% | DET 20 – MIN 24 | MIN by 3.2 / MIN by 4.5 | 44.3 / 44.5 | Jared Goff / Kirk Cousins |  |
| Mon 21 Dec 8:15 PM ET | NE @ **KC** | 79% | 82% | 84% | 84% | NE 16 – KC 27 | KC by 10.7 / KC by 10.5 | 43.2 / 37.5 | Tommy DeVito / Patrick Mahomes |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 16

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 24 Dec 8:15 PM ET | HOU @ **PHI** | 28% | 27% | 27% | 28% | HOU 24 – PHI 17 | HOU by 7.8 / HOU by 6.5 | 41.2 / 41.5 | C.J. Stroud / Joe Milton III |  |
| Fri 25 Dec 1:00 PM ET | GB @ **CHI** | 65% | 67% | 68% | 67% | GB 21 – CHI 27 | CHI by 5.2 / CHI by 4.5 | 48.0 / 49.5 | Jordan Love / Caleb Williams |  |
| Fri 25 Dec 4:30 PM ET | BUF @ **DEN** | 42% | 42% | 40% | 40% | BUF 25 – DEN 22 | BUF by 2.7 / BUF by 2.5 | 46.5 / 48.5 | Josh Allen / Bo Nix |  |
| Fri 25 Dec 8:15 PM ET | LA @ **SEA** | 63% | 67% | 70% | 69% | LA 18 – SEA 22 | SEA by 4.6 / SEA by 4.5 | 40.3 / 40.5 | Matthew Stafford / Sam Darnold |  |
| Sat 26 Dec 4:30 PM ET | CIN @ **IND** | 34% | 20% | 18% | 18% | CIN 26 – IND 21 | CIN by 5.5 / CIN by 7.5 | 46.8 / 51.5 | Joe Burrow / Anthony Richardson |  |
| Sat 26 Dec 8:00 PM ET | WAS @ **MIN** | 70% | 72% | 74% | 74% | WAS 16 – MIN 24 | MIN by 7.1 / MIN by 6.5 | 40.1 / 43.5 | Jayden Daniels / Kirk Cousins |  |
| Sun 27 Dec 1:00 PM ET | ARI @ **NO** | 64% | 61% | 61% | 60% | ARI 21 – NO 26 | NO by 4.8 / NO by 3.5 | 47.2 / 43.5 | Kedon Slovis / Spencer Rattler |  |
| Sun 27 Dec 1:00 PM ET | CAR @ **PIT** | 52% | 54% | 54% | 54% | CAR 23 – PIT 23 | PIT by 0.5 / PIT by 1.5 | 46.1 / 43.5 | Bryce Young / Mason Rudolph |  |
| Sun 27 Dec 1:00 PM ET | CLE @ **BAL** | 56% | 54% | 52% | 52% | CLE 20 – BAL 22 | BAL by 2.0 / BAL by 2.5 | 43.0 / 42.5 | Shedeur Sanders / Jacoby Brissett |  |
| Sun 27 Dec 1:00 PM ET | LAC @ **MIA** | 40% | 37% | 36% | 35% | LAC 22 – MIA 18 | LAC by 3.5 / LAC by 3.5 | 40.2 / 41.5 | Justin Herbert / Kyle McCord |  |
| Sun 27 Dec 1:00 PM ET | NE @ **NYJ** | 53% | 56% | 56% | 54% | NE 22 – NYJ 23 | NYJ by 0.8 / NYJ by 2.5 | 45.0 / 41.5 | Tommy DeVito / Geno Smith |  |
| Sun 27 Dec 1:00 PM ET | TB @ **ATL** | 38% | 37% | 36% | 35% | TB 23 – ATL 19 | TB by 4.1 / TB by 3.5 | 41.6 / 43.5 | Baker Mayfield / Andy Dalton |  |
| Sun 27 Dec 4:05 PM ET | TEN @ **LV** | 46% | 57% | 55% | 57% | TEN 26 – LV 25 | TEN by 1.5 / LV by 2.5 | 51.0 / 49.5 | Cam Ward / Fernando Mendoza |  |
| Sun 27 Dec 4:25 PM ET | SF @ **KC** | 45% | 44% | 42% | 42% | SF 25 – KC 23 | SF by 1.8 / SF by 2.5 | 48.5 / 48.5 | Brock Purdy / Patrick Mahomes |  |
| Sun 27 Dec 8:20 PM ET | JAX @ **DAL** | 47% | 37% | 36% | 36% | JAX 26 – DAL 25 | JAX by 1.0 / JAX by 3.5 | 51.8 / 54.5 | Quinn Ewers (Trevor Lawrence out) / Dak Prescott |  |
| Mon 28 Dec 8:15 PM ET | NYG @ **DET** | 75% | 71% | 72% | 73% | NYG 21 – DET 30 | DET by 9.0 / DET by 6.5 | 50.8 / 49.5 | J.J. McCarthy / Jared Goff |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

43 finished games with a saved pre-kickoff prediction; 43 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 43 | 0.559 | 0.189 | 70% |
| Sportsbook (no-vig) | 43 | 0.563 | 0.192 | 67% |
| Kalshi (mid) | 43 | 0.563 | 0.192 | 67% |
| Polymarket (mid) | 43 | 0.561 | 0.191 | 67% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 43 | 0.559 | 0.189 | 70% |
| Sportsbook (no-vig) | 43 | 0.563 | 0.192 | 67% |
| Kalshi (mid) | 43 | 0.563 | 0.192 | 67% |
| Polymarket (mid) | 43 | 0.561 | 0.191 | 67% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 208 | 0.604 | 0.209 | 67% |
| Sportsbook (no-vig) | 208 | 0.604 | 0.208 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 209 | 9.6 | 9.4 | 12.4 | 11.9 | 97-104-7 (48%) |
| Total (over/under) | 209 | 11.1 | 10.6 | 14.0 | 13.5 | 100-109-0 (48%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 53% vs 55% (72) | 74% vs 65% (73) | 68% vs 74% (44) | 95% vs 84% (19) |
| Sportsbook (no-vig) | 57% vs 56% (68) | 66% vs 65% (68) | 76% vs 75% (50) | 86% vs 84% (22) |
| Kalshi (mid) | 38% vs 56% (8) | 50% vs 65% (14) | 87% vs 73% (15) | 100% vs 87% (6) |
| Polymarket (mid) | 38% vs 56% (8) | 53% vs 65% (15) | 86% vs 74% (14) | 100% vs 87% (6) |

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
