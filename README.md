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

_Updated 2026-11-30 01:34 UTC._

## Week 12

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Wed 25 Nov 8:00 PM ET | GB @ **LA** | 68% | 56% | – | – | GB 20 – LA 26 | LA by 6.2 / LA by 2.5 | 46.6 / 43.5 | Jordan Love / Matthew Stafford | **GB 13 – LA 26** |
| Thu 26 Nov 1:00 PM ET | CHI @ **DET** | 62% | 48% | – | – | CHI 24 – DET 28 | DET by 4.1 / CHI by 1.5 | 52.9 / 56.5 | Caleb Williams / Jared Goff | **CHI 39 – DET 35** |
| Thu 26 Nov 4:30 PM ET | PHI @ **DAL** | 76% | 79% | – | – | PHI 20 – DAL 30 | DAL by 9.5 / DAL by 8.5 | 49.4 / 49.5 | Joe Milton III / Dak Prescott | **PHI 39 – DAL 38** |
| Thu 26 Nov 8:20 PM ET | KC @ **BUF** | 64% | 58% | 60% | 60% | KC 21 – BUF 26 | BUF by 5.0 / BUF by 3.0 | 47.8 / 46.5 | Patrick Mahomes / Josh Allen | **KC 10 – BUF 13** |
| Fri 27 Nov 3:00 PM ET | DEN @ **PIT** | 41% | 32% | 32% | 32% | DEN 23 – PIT 20 | DEN by 3.0 / DEN by 4.5 | 42.7 / 37.5 | Bo Nix / Mason Rudolph | **DEN 5 – PIT 27** |
| Sun 29 Nov 1:00 PM ET | ATL @ **MIN** | 74% | 72% | 74% | 74% | ATL 16 – MIN 24 | MIN by 8.5 / MIN by 6.5 | 39.5 / 41.5 | Michael Penix Jr. / Kirk Cousins | **ATL 14 – MIN 28** |
| Sun 29 Nov 1:00 PM ET | BAL @ **HOU** | 72% | 74% | 74% | 74% | BAL 20 – HOU 27 | HOU by 7.7 / HOU by 6.5 | 47.0 / 47.5 | Jacoby Brissett / C.J. Stroud | **BAL 23 – HOU 26** |
| Sun 29 Nov 1:00 PM ET | NO @ **CIN** | 79% | 81% | 84% | 82% | NO 19 – CIN 30 | CIN by 10.9 / CIN by 9.5 | 49.0 / 48.5 | Tyler Shough / Joe Burrow | **NO 9 – CIN 19** |
| Sun 29 Nov 1:00 PM ET | NYG @ **IND** | 33% | 30% | 30% | 30% | NYG 24 – IND 18 | NYG by 6.0 / NYG by 5.5 | 42.7 / 41.5 | J.J. McCarthy / Anthony Richardson | **NYG 34 – IND 30** |
| Sun 29 Nov 1:00 PM ET | NYJ @ **MIA** | 44% | 31% | 30% | 30% | NYJ 23 – MIA 21 | NYJ by 2.0 / NYJ by 5.5 | 43.4 / 39.5 | Geno Smith / Kyle McCord | **NYJ 23 – MIA 12** |
| Sun 29 Nov 1:00 PM ET | TEN @ **JAX** | 88% | 87% | 88% | 88% | TEN 16 – JAX 32 | JAX by 16.0 / JAX by 14.0 | 48.0 / 48.5 | Cam Ward / Trevor Lawrence | **TEN 20 – JAX 37** |
| Sun 29 Nov 4:05 PM ET | NE @ **LAC** | 51% | 38% | 38% | 38% | NE 23 – LAC 23 | LAC by 0.4 / NE by 3.0 | 46.0 / 36.5 | Tommy DeVito (Drake Maye out) / DJ Uiagalelei | **NE 35 – LAC 10** |
| Sun 29 Nov 4:25 PM ET | SEA @ **SF** | 60% | 48% | 48% | 46% | SEA 21 – SF 25 | SF by 3.3 / SEA by 1.5 | 46.1 / 40.5 | Sam Darnold / Mac Jones | **SEA 17 – SF 20** |
| Sun 29 Nov 4:25 PM ET | WAS @ **ARI** | 33% | 27% | 28% | 26% | WAS 26 – ARI 20 | WAS by 5.8 / WAS by 6.5 | 45.3 / 42.5 | Jayden Daniels / Josh Johnson | **WAS 27 – ARI 17** |
| Sun 29 Nov 8:20 PM ET | LV @ **CLE** | 72% | 69% | 70% | 70% | LV 18 – CLE 26 | CLE by 7.8 / CLE by 6.0 | 44.5 / 37.5 | Fernando Mendoza / Deshaun Watson | in progress |
| Mon 30 Nov 8:15 PM ET | CAR @ **TB** | 65% | 61% | 62% | 62% | CAR 20 – TB 25 | TB by 5.2 / TB by 3.0 | 44.4 / 43.5 | Bryce Young / Baker Mayfield |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 13

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 03 Dec 8:15 PM ET | KC @ **LA** | 56% | 48% | 46% | 46% | KC 22 – LA 24 | LA by 2.1 / KC by 1.5 | 46.0 / 43.5 | Patrick Mahomes / Matthew Stafford |  |
| Sun 06 Dec 1:00 PM ET | CIN @ **CLE** | 33% | 31% | 32% | 32% | CIN 26 – CLE 20 | CIN by 6.0 / CIN by 5.5 | 45.5 / 45.5 | Joe Burrow / Deshaun Watson |  |
| Sun 06 Dec 1:00 PM ET | DET @ **ATL** | 29% | 34% | 32% | 32% | DET 27 – ATL 20 | DET by 7.5 / DET by 4.5 | 47.1 / 51.5 | Jared Goff / Michael Penix Jr. |  |
| Sun 06 Dec 1:00 PM ET | GB @ **NO** | 43% | 30% | 28% | 28% | GB 24 – NO 21 | GB by 2.4 / GB by 6.5 | 45.3 / 45.5 | Jordan Love / Tyler Shough |  |
| Sun 06 Dec 1:00 PM ET | JAX @ **CHI** | 46% | 63% | 64% | 64% | JAX 25 – CHI 23 | JAX by 1.4 / CHI by 3.5 | 48.0 / 49.5 | Trevor Lawrence / Caleb Williams |  |
| Sun 06 Dec 1:00 PM ET | LAC @ **TB** | 77% | 73% | 74% | 74% | LAC 14 – TB 24 | TB by 10.2 / TB by 6.5 | 38.9 / 40.5 | DJ Uiagalelei (Justin Herbert out) / Baker Mayfield |  |
| Sun 06 Dec 1:00 PM ET | SF @ **NYG** | 38% | 30% | 30% | 30% | SF 27 – NYG 22 | SF by 4.2 / SF by 6.0 | 49.3 / 45.5 | Mac Jones (Brock Purdy out) / J.J. McCarthy |  |
| Sun 06 Dec 1:00 PM ET | WAS @ **TEN** | 40% | 29% | 29% | 29% | WAS 25 – TEN 22 | WAS by 3.4 / WAS by 6.0 | 46.3 / 48.5 | Jayden Daniels / Cam Ward |  |
| Sun 06 Dec 4:05 PM ET | MIA @ **DEN** | 84% | 88% | 90% | 90% | MIA 13 – DEN 26 | DEN by 13.1 / DEN by 14.5 | 39.0 / 38.5 | Kyle McCord / Bo Nix |  |
| Sun 06 Dec 4:05 PM ET | PHI @ **ARI** | 52% | 37% | 37% | 37% | PHI 20 – ARI 21 | ARI by 0.6 / PHI by 3.5 | 41.2 / 38.5 | Joe Milton III / Jacoby Brissett (Carson Beck out) |  |
| Sun 06 Dec 4:25 PM ET | BUF @ **NE** | 22% | 18% | 16% | 18% | BUF 28 – NE 18 | BUF by 10.3 / BUF by 10.5 | 46.7 / 44.5 | Josh Allen / Tommy DeVito (Drake Maye out) |  |
| Sun 06 Dec 4:25 PM ET | CAR @ **MIN** | 70% | 69% | 70% | 69% | CAR 18 – MIN 25 | MIN by 6.9 / MIN by 5.5 | 42.3 / 43.5 | Bryce Young / Kirk Cousins |  |
| Sun 06 Dec 8:20 PM ET | HOU @ **PIT** | 46% | 40% | 42% | 40% | HOU 22 – PIT 21 | HOU by 1.2 / HOU by 3.0 | 42.7 / 41.5 | C.J. Stroud / Mason Rudolph |  |
| Mon 07 Dec 8:15 PM ET | DAL @ **SEA** | 63% | 72% | 74% | 72% | DAL 23 – SEA 27 | SEA by 4.4 / SEA by 6.5 | 49.8 / 51.5 | Dak Prescott / Sam Darnold |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

Lower log loss and Brier score are better. Ties are left out of the win-probability scores.

### Live: saved before kickoff

11 finished games with a saved pre-kickoff prediction; 11 had all four numbers. On those:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 11 | 0.450 | 0.138 | 82% |
| Sportsbook (no-vig) | 11 | 0.448 | 0.138 | 82% |
| Kalshi (mid) | 11 | 0.439 | 0.134 | 82% |
| Polymarket (mid) | 11 | 0.439 | 0.135 | 82% |

Each source on every game where it had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 11 | 0.450 | 0.138 | 82% |
| Sportsbook (no-vig) | 11 | 0.448 | 0.138 | 82% |
| Kalshi (mid) | 11 | 0.439 | 0.134 | 82% |
| Polymarket (mid) | 11 | 0.439 | 0.135 | 82% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

### Whole season: model and sportsbook

Adds 165 games from weeks 1–12, before this page started saving predictions. Those are reconstructed: the same model run as of the week before each game (no later results used), with the starting QBs who actually played and the sportsbook's closing line. Kalshi and Polymarket prices weren't saved for them.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 176 | 0.606 | 0.209 | 68% |
| Sportsbook (no-vig) | 176 | 0.604 | 0.208 | 69% |

### Scores: model against the betting lines

How far the projected margin (home minus away) and total points landed from the real result, next to the closing spread and total. Average miss and root-mean-square miss in points; lower is better. The record is the model's pick against the line, as if betting every game.

| | Games | Model avg miss | Line avg miss | Model RMS miss | Line RMS miss | Model's picks (W-L-P) |
|---|---:|---:|---:|---:|---:|---|
| Margin (spread) | 177 | 9.5 | 9.2 | 12.3 | 11.8 | 80-89-7 (47%) |
| Total (over/under) | 177 | 11.0 | 10.4 | 13.7 | 13.2 | 81-96-0 (46%) |

Picks against the spread or total need to win 52.4% to beat the usual −110 price.

### Calibration: does 70% mean 70%?

Games grouped by how sure each source was of its favourite. Each cell is the favourite's actual win rate, then the average chance the source gave it, and the number of games. A well-calibrated source wins about as often as it says. Small groups are noisy.

| Source | 50%–60% | 60%–70% | 70%–80% | 80%–100% |
|---|---:|---:|---:|---:|
| Model | 56% vs 55% (62) | 72% vs 65% (64) | 69% vs 75% (35) | 93% vs 84% (15) |
| Sportsbook (no-vig) | 59% vs 56% (59) | 69% vs 65% (58) | 76% vs 75% (41) | 83% vs 84% (18) |
| Kalshi (mid) | 0% vs 52% (1) | 75% vs 65% (4) | 100% vs 72% (4) | 100% vs 86% (2) |
| Polymarket (mid) | 0% vs 54% (1) | 75% vs 65% (4) | 100% vs 73% (4) | 100% vs 86% (2) |

Earlier weeks: [1](reports/2026/week-01.md), [2](reports/2026/week-02.md), [3](reports/2026/week-03.md), [4](reports/2026/week-04.md), [5](reports/2026/week-05.md), [6](reports/2026/week-06.md), [7](reports/2026/week-07.md), [8](reports/2026/week-08.md), [9](reports/2026/week-09.md), [10](reports/2026/week-10.md), [11](reports/2026/week-11.md)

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
