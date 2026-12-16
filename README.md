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

_Updated 2026-12-16 20:11 UTC._

## Week 15

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 17 Dec 8:15 PM ET | SF @ **LAC** | 18% | 16% | 16% | 16% | SF 31 – LAC 19 | SF by 12.3 / SF by 10.5 | 50.0 / 50.5 | Brock Purdy / Justin Herbert |  |
| Sat 19 Dec 5:00 PM ET | SEA @ **PHI** | 17% | 17% | 16% | 15% | SEA 26 – PHI 13 | SEA by 12.8 / SEA by 11.5 | 38.5 / 39.5 | Sam Darnold / Joe Milton III |  |
| Sat 19 Dec 8:20 PM ET | CHI @ **BUF** | 61% | 58% | 58% | 60% | CHI 22 – BUF 26 | BUF by 3.9 / BUF by 3.0 | 48.8 / 56.5 | Caleb Williams / Josh Allen |  |
| Sun 20 Dec 1:00 PM ET | ATL @ **WAS** | 70% | 68% | 70% | 70% | ATL 17 – WAS 24 | WAS by 7.2 / WAS by 5.5 | 41.9 / 41.5 | Andy Dalton / Jayden Daniels |  |
| Sun 20 Dec 1:00 PM ET | BAL @ **PIT** | 59% | 56% | 57% | 57% | BAL 20 – PIT 23 | PIT by 3.1 / PIT by 2.5 | 43.1 / 39.5 | Jacoby Brissett / Mason Rudolph |  |
| Sun 20 Dec 1:00 PM ET | CIN @ **CAR** | 48% | 36% | 36% | 36% | CIN 27 – CAR 26 | CIN by 0.7 / CIN by 3.5 | 52.7 / 55.5 | Joe Burrow / Bryce Young |  |
| Sun 20 Dec 1:00 PM ET | CLE @ **NYG** | 55% | 58% | 58% | 58% | CLE 20 – NYG 22 | NYG by 1.6 / NYG by 3.0 | 41.6 / 41.5 | Shedeur Sanders / J.J. McCarthy |  |
| Sun 20 Dec 1:00 PM ET | IND @ **TEN** | 53% | 50% | 50% | 48% | IND 22 – TEN 23 | TEN by 1.1 / IND by 1.5 | 45.5 / 48.5 | Anthony Richardson / Cam Ward |  |
| Sun 20 Dec 1:00 PM ET | JAX @ **HOU** | 40% | 58% | 57% | 58% | JAX 24 – HOU 20 | JAX by 3.4 / HOU by 3.0 | 44.4 / 42.5 | Trevor Lawrence / C.J. Stroud |  |
| Sun 20 Dec 1:00 PM ET | MIA @ **GB** | 86% | 87% | 88% | 88% | MIA 15 – GB 29 | GB by 14.2 / GB by 13.5 | 44.3 / 42.5 | Kyle McCord / Jordan Love |  |
| Sun 20 Dec 1:00 PM ET | NO @ **TB** | 73% | 75% | 74% | 72% | NO 18 – TB 26 | TB by 8.2 / TB by 6.5 | 43.6 / 42.5 | Spencer Rattler / Baker Mayfield |  |
| Sun 20 Dec 4:05 PM ET | NYJ @ **ARI** | 42% | 34% | 34% | 34% | NYJ 24 – ARI 21 | NYJ by 2.8 / NYJ by 4.5 | 45.5 / 43.5 | Geno Smith / Kedon Slovis |  |
| Sun 20 Dec 4:25 PM ET | DAL @ **LA** | 70% | 62% | 64% | 64% | DAL 23 – LA 30 | LA by 6.9 / LA by 3.5 | 53.3 / 51.5 | Dak Prescott / Matthew Stafford |  |
| Sun 20 Dec 4:25 PM ET | DEN @ **LV** | 25% | 27% | 26% | 26% | DEN 28 – LV 19 | DEN by 9.0 / DEN by 7.0 | 47.8 / 45.5 | Bo Nix / Fernando Mendoza |  |
| Sun 20 Dec 8:20 PM ET | DET @ **MIN** | 53% | 66% | 66% | 66% | DET 22 – MIN 23 | MIN by 1.1 / MIN by 4.5 | 44.4 / 44.5 | Jared Goff / Kirk Cousins |  |
| Mon 21 Dec 8:15 PM ET | NE @ **KC** | 79% | 82% | 84% | 84% | NE 16 – KC 27 | KC by 10.7 / KC by 10.5 | 43.2 / 37.5 | Tommy DeVito / Patrick Mahomes |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 16

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 24 Dec 8:15 PM ET | HOU @ **PHI** | 35% | 27% | 26% | 26% | HOU 23 – PHI 18 | HOU by 5.3 / HOU by 6.5 | 41.5 / 41.5 | ? / ? |  |
| Fri 25 Dec 1:00 PM ET | GB @ **CHI** | 65% | 68% | 70% | 69% | GB 21 – CHI 26 | CHI by 5.0 / CHI by 4.5 | 47.9 / 49.5 | ? / ? |  |
| Fri 25 Dec 4:30 PM ET | BUF @ **DEN** | 43% | 42% | 40% | 42% | BUF 24 – DEN 22 | BUF by 2.2 / BUF by 2.5 | 46.4 / 48.5 | ? / ? |  |
| Fri 25 Dec 8:15 PM ET | LA @ **SEA** | 64% | 67% | 68% | 66% | LA 18 – SEA 22 | SEA by 4.7 / SEA by 4.5 | 40.2 / 40.5 | ? / ? |  |
| Sat 26 Dec 4:30 PM ET | CIN @ **IND** | 40% | 21% | 18% | 18% | CIN 25 – IND 22 | CIN by 3.5 / CIN by 7.5 | 46.9 / 51.5 | ? / ? |  |
| Sat 26 Dec 8:00 PM ET | WAS @ **MIN** | 66% | 72% | 71% | 70% | WAS 17 – MIN 23 | MIN by 5.5 / MIN by 6.5 | 39.9 / 43.5 | ? / ? |  |
| Sun 27 Dec 1:00 PM ET | ARI @ **NO** | 63% | 61% | 60% | 60% | ARI 22 – NO 26 | NO by 4.6 / NO by 3.5 | 47.9 / 43.5 | ? / ? |  |
| Sun 27 Dec 1:00 PM ET | CAR @ **PIT** | 56% | 54% | 54% | 53% | CAR 22 – PIT 24 | PIT by 2.0 / PIT by 1.5 | 46.3 / 43.5 | ? / ? |  |
| Sun 27 Dec 1:00 PM ET | CLE @ **BAL** | 55% | 54% | 52% | 52% | CLE 21 – BAL 22 | BAL by 1.8 / BAL by 2.5 | 43.2 / 42.5 | ? / ? |  |
| Sun 27 Dec 1:00 PM ET | LAC @ **MIA** | 48% | 39% | 38% | 37% | LAC 21 – MIA 20 | LAC by 0.7 / LAC by 3.5 | 40.6 / 41.5 | ? / ? |  |
| Sun 27 Dec 1:00 PM ET | NE @ **NYJ** | 38% | 56% | 56% | 55% | NE 25 – NYJ 21 | NE by 4.1 / NYJ by 2.5 | 45.7 / 41.5 | ? / ? |  |
| Sun 27 Dec 1:00 PM ET | TB @ **ATL** | 44% | 37% | 34% | 35% | TB 22 – ATL 20 | TB by 2.0 / TB by 3.5 | 41.9 / 43.5 | ? / ? |  |
| Sun 27 Dec 4:05 PM ET | TEN @ **LV** | 52% | 57% | 57% | 57% | TEN 25 – LV 26 | LV by 0.7 / LV by 2.5 | 51.6 / 49.5 | ? / ? |  |
| Sun 27 Dec 4:25 PM ET | SF @ **KC** | 47% | 44% | 40% | 42% | SF 24 – KC 24 | SF by 0.9 / SF by 2.5 | 48.2 / 48.5 | ? / ? |  |
| Sun 27 Dec 8:20 PM ET | JAX @ **DAL** | 34% | 38% | 38% | 38% | JAX 29 – DAL 23 | JAX by 5.7 / JAX by 3.5 | 52.4 / 54.5 | ? / ? |  |
| Mon 28 Dec 8:15 PM ET | NYG @ **DET** | 72% | 71% | 73% | 74% | NYG 21 – DET 29 | DET by 8.0 / DET by 6.5 | 50.8 / 49.5 | ? / ? |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.
- 1 price(s) clear that bar before tax but not after, e.g. SF@KC: KC on kalshi at 0.40 is +2.4c before tax, -1.0c after.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

42 finished games with a saved pre-kickoff prediction; 42 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 42 | 0.568 | 0.193 | 69% |
| Sportsbook (no-vig) | 42 | 0.572 | 0.196 | 67% |
| Kalshi (mid) | 42 | 0.572 | 0.196 | 67% |
| Polymarket (mid) | 42 | 0.570 | 0.195 | 67% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 42 | 0.568 | 0.193 | 69% |
| Sportsbook (no-vig) | 42 | 0.572 | 0.196 | 67% |
| Kalshi (mid) | 42 | 0.572 | 0.196 | 67% |
| Polymarket (mid) | 42 | 0.570 | 0.195 | 67% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 207 | 0.606 | 0.210 | 67% |
| Sportsbook (no-vig) | 207 | 0.606 | 0.209 | 68% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 208 | 9.7 | 9.4 | 12.4 | 12.0 | 97-103-7 (48%) |
| Total (over/under) | 208 | 11.1 | 10.7 | 14.0 | 13.6 | 99-109-0 (48%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 53% vs 55% (72) | 74% vs 65% (73) | 68% vs 74% (44) | 94% vs 84% (18) |
| Sportsbook (no-vig) | 57% vs 56% (68) | 66% vs 65% (68) | 76% vs 75% (50) | 86% vs 85% (21) |
| Kalshi (mid) | 38% vs 56% (8) | 50% vs 65% (14) | 87% vs 73% (15) | 100% vs 88% (5) |
| Polymarket (mid) | 38% vs 56% (8) | 53% vs 65% (15) | 86% vs 74% (14) | 100% vs 87% (5) |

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
