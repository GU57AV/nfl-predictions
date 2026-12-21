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

_Updated 2026-12-21 20:06 UTC._

## Week 15

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 17 Dec 8:15 PM ET | SF @ **LAC** | 17% | 17% | 16% | 16% | SF 32 – LAC 19 | SF by 12.8 / SF by 10.5 | 50.8 / 50.5 | Brock Purdy / Justin Herbert | **SF 31 – LAC 21** |
| Sat 19 Dec 5:00 PM ET | SEA @ **PHI** | 15% | 15% | 16% | 16% | SEA 27 – PHI 13 | SEA by 14.0 / SEA by 11.5 | 40.8 / 39.5 | Sam Darnold / Joe Milton III | **SEA 25 – PHI 17** |
| Sat 19 Dec 8:20 PM ET | CHI @ **BUF** | 66% | 61% | 62% | 62% | CHI 22 – BUF 28 | BUF by 5.5 / BUF by 3.0 | 49.5 / 56.5 | Caleb Williams / Josh Allen | **CHI 28 – BUF 34** |
| Sun 20 Dec 1:00 PM ET | ATL @ **WAS** | 68% | 71% | 70% | 70% | ATL 18 – WAS 25 | WAS by 6.2 / WAS by 5.5 | 43.1 / 43.5 | Andy Dalton / Jayden Daniels | **ATL 22 – WAS 21** |
| Sun 20 Dec 1:00 PM ET | BAL @ **PIT** | 64% | 57% | 57% | 57% | BAL 20 – PIT 24 | PIT by 4.9 / PIT by 2.5 | 44.1 / 39.5 | Jacoby Brissett / Mason Rudolph | **BAL 13 – PIT 13** |
| Sun 20 Dec 1:00 PM ET | CIN @ **CAR** | 41% | 40% | 38% | 38% | CIN 28 – CAR 25 | CIN by 2.9 / CIN by 3.0 | 52.3 / 56.5 | Joe Burrow / Bryce Young | **CIN 20 – CAR 45** |
| Sun 20 Dec 1:00 PM ET | CLE @ **NYG** | 55% | 57% | 57% | 58% | CLE 20 – NYG 21 | NYG by 1.5 / NYG by 2.5 | 41.3 / 41.5 | Shedeur Sanders / J.J. McCarthy | **CLE 13 – NYG 21** |
| Sun 20 Dec 1:00 PM ET | IND @ **TEN** | 58% | 53% | 55% | 55% | IND 22 – TEN 24 | TEN by 2.6 / TEN by 1.5 | 46.1 / 46.5 | Anthony Richardson / Cam Ward | **IND 14 – TEN 20** |
| Sun 20 Dec 1:00 PM ET | JAX @ **HOU** | 51% | 65% | 64% | 64% | JAX 22 – HOU 22 | HOU by 0.3 / HOU by 3.5 | 43.3 / 40.5 | Quinn Ewers (Trevor Lawrence out) / C.J. Stroud | **JAX 16 – HOU 10** |
| Sun 20 Dec 1:00 PM ET | MIA @ **GB** | 83% | 87% | 88% | 88% | MIA 17 – GB 30 | GB by 13.0 / GB by 13.5 | 46.6 / 44.5 | Kyle McCord / Jordan Love | **MIA 7 – GB 28** |
| Sun 20 Dec 1:00 PM ET | NO @ **TB** | 72% | 74% | 72% | 72% | NO 19 – TB 26 | TB by 7.7 / TB by 6.5 | 44.9 / 43.5 | Spencer Rattler / Baker Mayfield | **NO 32 – TB 20** |
| Sun 20 Dec 4:05 PM ET | NYJ @ **ARI** | 42% | 33% | 34% | 34% | NYJ 24 – ARI 22 | NYJ by 2.8 / NYJ by 4.5 | 45.9 / 42.5 | Geno Smith / Kedon Slovis | **NYJ 35 – ARI 14** |
| Sun 20 Dec 4:25 PM ET | DAL @ **LA** | 67% | 66% | 66% | 66% | DAL 24 – LA 30 | LA by 6.1 / LA by 3.5 | 54.0 / 51.5 | Dak Prescott / Matthew Stafford | **DAL 23 – LA 30** |
| Sun 20 Dec 4:25 PM ET | DEN @ **LV** | 26% | 28% | 26% | 26% | DEN 28 – LV 20 | DEN by 8.7 / DEN by 6.5 | 47.7 / 44.5 | Bo Nix / Fernando Mendoza | **DEN 31 – LV 30** |
| Sun 20 Dec 8:20 PM ET | DET @ **MIN** | 59% | 63% | 64% | 64% | DET 20 – MIN 24 | MIN by 3.2 / MIN by 3.5 | 44.3 / 45.5 | Jared Goff / Kirk Cousins | **DET 27 – MIN 24** |
| Mon 21 Dec 8:15 PM ET | NE @ **KC** | 79% | 83% | 84% | 84% | NE 16 – KC 27 | KC by 10.8 / KC by 10.5 | 43.1 / 36.5 | Tommy DeVito / Patrick Mahomes |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 16

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 24 Dec 8:15 PM ET | HOU @ **PHI** | 32% | 27% | 24% | 26% | HOU 23 – PHI 17 | HOU by 6.2 / HOU by 7.0 | 40.6 / 36.5 | C.J. Stroud / Joe Milton III |  |
| Fri 25 Dec 1:00 PM ET | GB @ **CHI** | 64% | 64% | 66% | 66% | GB 22 – CHI 27 | CHI by 4.8 / CHI by 3.5 | 48.5 / 49.5 | Jordan Love / Caleb Williams |  |
| Fri 25 Dec 4:30 PM ET | BUF @ **DEN** | 40% | 39% | 38% | 38% | BUF 26 – DEN 22 | BUF by 3.3 / BUF by 3.0 | 47.7 / 52.5 | Josh Allen / Bo Nix |  |
| Fri 25 Dec 8:15 PM ET | LA @ **SEA** | 64% | 63% | 64% | 65% | LA 18 – SEA 23 | SEA by 4.7 / SEA by 3.5 | 40.9 / 40.5 | Matthew Stafford / Sam Darnold |  |
| Sat 26 Dec 4:30 PM ET | CIN @ **IND** | 37% | 24% | 24% | 26% | CIN 26 – IND 21 | CIN by 4.6 / CIN by 7.0 | 46.4 / 53.5 | Joe Burrow / Anthony Richardson |  |
| Sat 26 Dec 8:00 PM ET | WAS @ **MIN** | 70% | 73% | 74% | 74% | WAS 17 – MIN 24 | MIN by 7.1 / MIN by 7.0 | 40.5 / 41.5 | Jayden Daniels / Kirk Cousins |  |
| Sun 27 Dec 1:00 PM ET | ARI @ **NO** | 72% | 70% | 70% | 70% | ARI 20 – NO 27 | NO by 7.8 / NO by 6.0 | 47.0 / 44.5 | Kedon Slovis / Spencer Rattler |  |
| Sun 27 Dec 1:00 PM ET | CAR @ **PIT** | 43% | 45% | 40% | 42% | CAR 24 – PIT 22 | CAR by 2.2 / CAR by 2.5 | 45.8 / 43.5 | Bryce Young / Mason Rudolph |  |
| Sun 27 Dec 1:00 PM ET | CLE @ **BAL** | 58% | 56% | 57% | 57% | CLE 20 – BAL 22 | BAL by 2.7 / BAL by 2.5 | 41.8 / 40.5 | Shedeur Sanders / Jacoby Brissett |  |
| Sun 27 Dec 1:00 PM ET | LAC @ **MIA** | 38% | 34% | 34% | 34% | LAC 22 – MIA 18 | LAC by 4.3 / LAC by 4.5 | 39.9 / 41.5 | Justin Herbert / Kyle McCord |  |
| Sun 27 Dec 1:00 PM ET | NE @ **NYJ** | 57% | 59% | 58% | 58% | NE 21 – NYJ 24 | NYJ by 2.4 / NYJ by 3.0 | 45.3 / 40.5 | Tommy DeVito / Geno Smith |  |
| Sun 27 Dec 1:00 PM ET | TB @ **ATL** | 46% | 41% | 40% | 40% | TB 22 – ATL 20 | TB by 1.4 / TB by 3.0 | 41.7 / 42.5 | Baker Mayfield / Andy Dalton |  |
| Sun 27 Dec 4:05 PM ET | TEN @ **LV** | 48% | 59% | 58% | 58% | TEN 26 – LV 25 | TEN by 0.8 / LV by 3.0 | 51.2 / 51.5 | Cam Ward / Fernando Mendoza |  |
| Sun 27 Dec 4:25 PM ET | SF @ **KC** | 45% | 42% | 42% | 41% | SF 25 – KC 23 | SF by 1.8 / SF by 3.0 | 48.4 / 47.5 | Brock Purdy / Patrick Mahomes |  |
| Sun 27 Dec 8:20 PM ET | JAX @ **DAL** | 49% | 35% | 34% | 34% | JAX 25 – DAL 25 | JAX by 0.3 / JAX by 4.5 | 50.4 / 53.5 | Quinn Ewers (Trevor Lawrence out) / Dak Prescott |  |
| Mon 28 Dec 8:15 PM ET | NYG @ **DET** | 73% | 71% | 72% | 72% | NYG 21 – DET 30 | DET by 8.4 / DET by 6.0 | 51.1 / 49.5 | J.J. McCarthy / Jared Goff |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.
- 1 price(s) clear that bar before tax but not after, e.g. CAR@PIT: PIT on kalshi at 0.41 is +2.4c before tax, -1.0c after.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

56 finished games with a saved pre-kickoff prediction; 56 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 56 | 0.573 | 0.195 | 68% |
| Sportsbook (no-vig) | 56 | 0.587 | 0.203 | 66% |
| Kalshi (mid) | 56 | 0.587 | 0.203 | 66% |
| Polymarket (mid) | 56 | 0.585 | 0.202 | 66% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 56 | 0.573 | 0.195 | 68% |
| Sportsbook (no-vig) | 56 | 0.587 | 0.203 | 66% |
| Kalshi (mid) | 56 | 0.587 | 0.203 | 66% |
| Polymarket (mid) | 56 | 0.585 | 0.202 | 66% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 221 | 0.605 | 0.209 | 67% |
| Sportsbook (no-vig) | 221 | 0.607 | 0.210 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 223 | 9.6 | 9.3 | 12.3 | 11.9 | 103-112-7 (48%) |
| Total (over/under) | 223 | 10.9 | 10.5 | 13.8 | 13.3 | 108-115-0 (48%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 53% vs 56% (78) | 74% vs 65% (76) | 67% vs 74% (46) | 95% vs 84% (21) |
| Sportsbook (no-vig) | 59% vs 56% (70) | 65% vs 65% (74) | 74% vs 74% (53) | 88% vs 85% (24) |
| Kalshi (mid) | 50% vs 56% (10) | 50% vs 65% (20) | 78% vs 73% (18) | 100% vs 87% (8) |
| Polymarket (mid) | 50% vs 56% (10) | 52% vs 65% (21) | 76% vs 73% (17) | 100% vs 86% (8) |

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
