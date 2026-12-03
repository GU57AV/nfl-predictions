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

_Updated 2026-12-03 13:10 UTC._

## Week 13

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 03 Dec 8:15 PM ET | KC @ **LA** | 59% | 48% | 48% | 46% | KC 21 – LA 24 | LA by 3.2 / KC by 1.5 | 45.0 / 42.5 | Patrick Mahomes / Matthew Stafford |  |
| Sun 06 Dec 1:00 PM ET | CIN @ **CLE** | 27% | 26% | 26% | 26% | CIN 26 – CLE 18 | CIN by 8.1 / CIN by 7.0 | 44.7 / 42.5 | Joe Burrow / Shedeur Sanders |  |
| Sun 06 Dec 1:00 PM ET | DET @ **ATL** | 29% | 32% | 30% | 32% | DET 27 – ATL 20 | DET by 7.5 / DET by 4.5 | 47.1 / 54.5 | Jared Goff / Michael Penix Jr. |  |
| Sun 06 Dec 1:00 PM ET | GB @ **NO** | 35% | 29% | 28% | 28% | GB 25 – NO 20 | GB by 5.2 / GB by 5.5 | 44.8 / 43.5 | Jordan Love / Spencer Rattler |  |
| Sun 06 Dec 1:00 PM ET | JAX @ **CHI** | 46% | 59% | 60% | 60% | JAX 25 – CHI 23 | JAX by 1.4 / CHI by 3.0 | 47.9 / 45.5 | Trevor Lawrence / Caleb Williams |  |
| Sun 06 Dec 1:00 PM ET | LAC @ **TB** | 79% | 73% | 74% | 74% | LAC 14 – TB 25 | TB by 10.8 / TB by 6.5 | 38.8 / 40.5 | DJ Uiagalelei / Baker Mayfield |  |
| Sun 06 Dec 1:00 PM ET | SF @ **NYG** | 38% | 28% | 28% | 29% | SF 26 – NYG 22 | SF by 4.0 / SF by 6.5 | 48.6 / 46.5 | Mac Jones (Brock Purdy out) / J.J. McCarthy |  |
| Sun 06 Dec 1:00 PM ET | WAS @ **TEN** | 40% | 35% | 34% | 34% | WAS 25 – TEN 21 | WAS by 3.6 / WAS by 3.5 | 45.8 / 44.5 | Jayden Daniels / Cam Ward |  |
| Sun 06 Dec 4:05 PM ET | MIA @ **DEN** | 84% | 89% | 92% | 92% | MIA 13 – DEN 26 | DEN by 13.1 / DEN by 16.5 | 39.0 / 36.5 | Kyle McCord / Bo Nix |  |
| Sun 06 Dec 4:05 PM ET | PHI @ **ARI** | 51% | 34% | 34% | 32% | PHI 20 – ARI 20 | ARI by 0.3 / PHI by 4.5 | 40.6 / 38.5 | Joe Milton III / Jacoby Brissett (Carson Beck out) |  |
| Sun 06 Dec 4:25 PM ET | BUF @ **NE** | 28% | 19% | 18% | 18% | BUF 27 – NE 19 | BUF by 7.9 / BUF by 9.5 | 46.8 / 42.5 | Josh Allen / Tommy DeVito |  |
| Sun 06 Dec 4:25 PM ET | CAR @ **MIN** | 65% | 73% | 74% | 74% | CAR 19 – MIN 24 | MIN by 5.2 / MIN by 7.0 | 43.2 / 44.5 | Bryce Young / Kirk Cousins |  |
| Sun 06 Dec 8:20 PM ET | HOU @ **PIT** | 46% | 45% | 44% | 46% | HOU 22 – PIT 21 | HOU by 1.2 / HOU by 2.5 | 42.6 / 38.5 | C.J. Stroud / Mason Rudolph |  |
| Mon 07 Dec 8:15 PM ET | DAL @ **SEA** | 63% | 71% | 72% | 72% | DAL 22 – SEA 27 | SEA by 4.4 / SEA by 6.5 | 49.1 / 51.5 | Dak Prescott / Sam Darnold |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 14

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 10 Dec 8:15 PM ET | MIN @ **NE** | 39% | 28% | 29% | 29% | MIN 22 – NE 18 | MIN by 3.7 / MIN by 6.5 | 39.5 / 39.5 | Kirk Cousins / Tommy DeVito |  |
| Sun 13 Dec 1:00 PM ET | ATL @ **CLE** | 54% | 52% | 52% | 53% | ATL 19 – CLE 20 | CLE by 1.2 / CLE by 1.5 | 38.8 / 40.5 | Michael Penix Jr. / Shedeur Sanders |  |
| Sun 13 Dec 1:00 PM ET | CHI @ **MIA** | 17% | 11% | 8% | 9% | CHI 28 – MIA 15 | CHI by 12.7 / CHI by 15.5 | 42.7 / 44.5 | Caleb Williams / Kyle McCord |  |
| Sun 13 Dec 1:00 PM ET | DEN @ **NYJ** | 42% | 39% | 39% | 37% | DEN 23 – NYJ 20 | DEN by 2.8 / DEN by 3.5 | 43.2 / 42.5 | Bo Nix / Geno Smith |  |
| Sun 13 Dec 1:00 PM ET | HOU @ **WAS** | 45% | 44% | 44% | 45% | HOU 23 – WAS 21 | HOU by 1.8 / HOU by 2.5 | 44.7 / 46.5 | C.J. Stroud / Jayden Daniels |  |
| Sun 13 Dec 1:00 PM ET | IND @ **PHI** | 62% | 62% | 63% | 64% | IND 18 – PHI 22 | PHI by 4.2 / PHI by 3.5 | 39.7 / 42.5 | Anthony Richardson / Joe Milton III |  |
| Sun 13 Dec 1:00 PM ET | KC @ **CIN** | 52% | 53% | 52% | 50% | KC 24 – CIN 24 | CIN by 0.8 / CIN by 1.5 | 48.1 / 49.5 | Patrick Mahomes / Joe Burrow |  |
| Sun 13 Dec 1:00 PM ET | NO @ **CAR** | 73% | 72% | 72% | 72% | NO 18 – CAR 26 | CAR by 8.2 / CAR by 6.5 | 44.8 / 44.5 | Spencer Rattler / Bryce Young |  |
| Sun 13 Dec 1:00 PM ET | TB @ **BAL** | 52% | 54% | 55% | 55% | TB 21 – BAL 22 | BAL by 0.7 / BAL by 1.5 | 42.8 / 43.5 | Baker Mayfield / Jacoby Brissett |  |
| Sun 13 Dec 1:00 PM ET | TEN @ **DET** | 85% | 86% | 86% | 84% | TEN 19 – DET 33 | DET by 14.1 / DET by 12.5 | 52.6 / 55.5 | Cam Ward / Jared Goff |  |
| Sun 13 Dec 4:05 PM ET | LAC @ **LV** | 64% | 60% | 64% | 64% | LAC 20 – LV 25 | LV by 4.7 / LV by 3.0 | 45.1 / 42.5 | DJ Uiagalelei / Fernando Mendoza |  |
| Sun 13 Dec 4:25 PM ET | LA @ **SF** | 52% | 62% | 64% | 64% | LA 24 – SF 25 | SF by 0.8 / SF by 3.5 | 48.8 / 46.5 | Matthew Stafford / Mac Jones (Brock Purdy out) |  |
| Sun 13 Dec 4:25 PM ET | NYG @ **SEA** | 69% | 74% | 75% | 75% | NYG 17 – SEA 24 | SEA by 6.9 / SEA by 7.0 | 40.5 / 41.5 | J.J. McCarthy / Sam Darnold |  |
| Sun 13 Dec 8:20 PM ET | BUF @ **GB** | 38% | 42% | 41% | 40% | BUF 25 – GB 21 | BUF by 4.0 / BUF by 3.0 | 46.0 / 46.5 | Josh Allen / Jordan Love |  |
| Mon 14 Dec 8:15 PM ET | PIT @ **JAX** | 79% | 73% | 72% | 72% | PIT 16 – JAX 27 | JAX by 10.8 / JAX by 7.0 | 43.8 / 42.5 | Mason Rudolph / Trevor Lawrence |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.
- 1 price(s) clear that bar before tax but not after, e.g. CHI@MIA: MIA on kalshi at 0.08 is +2.4c before tax, +0.6c after.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

13 finished games with a saved pre-kickoff prediction; 13 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 13 | 0.559 | 0.189 | 69% |
| Sportsbook (no-vig) | 13 | 0.545 | 0.184 | 69% |
| Kalshi (mid) | 13 | 0.540 | 0.182 | 69% |
| Polymarket (mid) | 13 | 0.541 | 0.182 | 69% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 13 | 0.559 | 0.189 | 69% |
| Sportsbook (no-vig) | 13 | 0.545 | 0.184 | 69% |
| Kalshi (mid) | 13 | 0.540 | 0.182 | 69% |
| Polymarket (mid) | 13 | 0.541 | 0.182 | 69% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 178 | 0.612 | 0.212 | 67% |
| Sportsbook (no-vig) | 178 | 0.609 | 0.210 | 69% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 179 | 9.6 | 9.3 | 12.3 | 11.9 | 80-91-7 (47%) |
| Total (over/under) | 179 | 11.0 | 10.5 | 13.7 | 13.2 | 82-97-0 (46%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 56% vs 55% (62) | 71% vs 65% (65) | 67% vs 74% (36) | 93% vs 84% (15) |
| Sportsbook (no-vig) | 59% vs 56% (59) | 67% vs 65% (60) | 76% vs 75% (41) | 83% vs 84% (18) |
| Kalshi (mid) | 0% vs 52% (1) | 50% vs 66% (6) | 100% vs 72% (4) | 100% vs 86% (2) |
| Polymarket (mid) | 0% vs 54% (1) | 50% vs 66% (6) | 100% vs 73% (4) | 100% vs 86% (2) |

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
