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

_Updated 2026-11-29 02:09 UTC._

## Week 12

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 26 Nov 8:20 PM ET | KC @ **BUF** | 64% | 58% | 60% | 60% | KC 21 – BUF 26 | BUF by 5.0 / BUF by 3.0 | 47.8 / 46.5 | Patrick Mahomes / Josh Allen | **KC 10 – BUF 13** |
| Fri 27 Nov 3:00 PM ET | DEN @ **PIT** | 41% | 32% | 32% | 32% | DEN 23 – PIT 20 | DEN by 3.0 / DEN by 4.5 | 42.7 / 37.5 | Bo Nix / Mason Rudolph | **DEN 5 – PIT 27** |
| Sun 29 Nov 1:00 PM ET | ATL @ **MIN** | 74% | 72% | 74% | 74% | ATL 16 – MIN 24 | MIN by 8.5 / MIN by 6.5 | 39.5 / 41.5 | Michael Penix Jr. / Kirk Cousins |  |
| Sun 29 Nov 1:00 PM ET | BAL @ **HOU** | 72% | 74% | 74% | 74% | BAL 20 – HOU 27 | HOU by 7.7 / HOU by 6.5 | 47.0 / 47.5 | Jacoby Brissett / C.J. Stroud |  |
| Sun 29 Nov 1:00 PM ET | NO @ **CIN** | 79% | 81% | 84% | 82% | NO 19 – CIN 30 | CIN by 10.9 / CIN by 9.5 | 49.0 / 48.5 | Tyler Shough / Joe Burrow |  |
| Sun 29 Nov 1:00 PM ET | NYG @ **IND** | 33% | 30% | 30% | 30% | NYG 24 – IND 18 | NYG by 6.0 / NYG by 5.5 | 42.7 / 41.5 | J.J. McCarthy / Anthony Richardson |  |
| Sun 29 Nov 1:00 PM ET | NYJ @ **MIA** | 44% | 31% | 30% | 30% | NYJ 23 – MIA 21 | NYJ by 2.0 / NYJ by 5.5 | 43.4 / 39.5 | Geno Smith / Kyle McCord |  |
| Sun 29 Nov 1:00 PM ET | TEN @ **JAX** | 88% | 87% | 88% | 88% | TEN 16 – JAX 32 | JAX by 16.0 / JAX by 14.0 | 48.0 / 48.5 | Cam Ward / Trevor Lawrence |  |
| Sun 29 Nov 4:05 PM ET | NE @ **LAC** | 51% | 39% | 38% | 38% | NE 23 – LAC 23 | LAC by 0.4 / NE by 3.0 | 46.0 / 35.5 | Tommy DeVito (Drake Maye out) / DJ Uiagalelei |  |
| Sun 29 Nov 4:25 PM ET | SEA @ **SF** | 60% | 47% | 48% | 48% | SEA 21 – SF 25 | SF by 3.3 / SEA by 1.5 | 46.1 / 41.5 | Sam Darnold / Mac Jones |  |
| Sun 29 Nov 4:25 PM ET | WAS @ **ARI** | 33% | 26% | 26% | 26% | WAS 26 – ARI 20 | WAS by 5.8 / WAS by 6.5 | 45.3 / 41.5 | Jayden Daniels / Josh Johnson |  |
| Sun 29 Nov 8:20 PM ET | LV @ **CLE** | 72% | 71% | 70% | 70% | LV 18 – CLE 26 | CLE by 7.7 / CLE by 6.0 | 44.5 / 38.5 | Fernando Mendoza / Deshaun Watson |  |
| Mon 30 Nov 8:15 PM ET | CAR @ **TB** | 63% | 60% | 60% | 60% | CAR 19 – TB 24 | TB by 4.6 / TB by 3.0 | 43.3 / 43.5 | Bryce Young / Baker Mayfield |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 13

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 03 Dec 8:15 PM ET | KC @ **LA** | 56% | 50% | 48% | 48% | KC 22 – LA 24 | LA by 2.1 / LA by 1.5 | 46.0 / 44.5 | Patrick Mahomes / Matthew Stafford |  |
| Sun 06 Dec 1:00 PM ET | CIN @ **CLE** | 32% | 31% | 32% | 32% | CIN 26 – CLE 20 | CIN by 6.2 / CIN by 6.0 | 46.4 / 46.5 | Joe Burrow / Deshaun Watson |  |
| Sun 06 Dec 1:00 PM ET | DET @ **ATL** | 30% | 36% | 34% | 34% | DET 27 – ATL 20 | DET by 7.2 / DET by 3.5 | 47.0 / 49.5 | Jared Goff / Michael Penix Jr. |  |
| Sun 06 Dec 1:00 PM ET | GB @ **NO** | 44% | 33% | 32% | 33% | GB 24 – NO 22 | GB by 2.1 / GB by 4.5 | 46.2 / 46.5 | Jordan Love / Tyler Shough |  |
| Sun 06 Dec 1:00 PM ET | JAX @ **CHI** | 46% | 58% | 62% | 63% | JAX 25 – CHI 23 | JAX by 1.4 / CHI by 3.0 | 47.8 / 49.5 | Trevor Lawrence / Caleb Williams |  |
| Sun 06 Dec 1:00 PM ET | LAC @ **TB** | 77% | 69% | 70% | 71% | LAC 14 – TB 24 | TB by 10.2 / TB by 5.5 | 38.9 / 40.5 | DJ Uiagalelei (Justin Herbert out) / Baker Mayfield |  |
| Sun 06 Dec 1:00 PM ET | SF @ **NYG** | 36% | – | 30% | 30% | SF 27 – NYG 22 | SF by 4.8 / – | 48.4 / – | Mac Jones (Brock Purdy out) / J.J. McCarthy |  |
| Sun 06 Dec 1:00 PM ET | WAS @ **TEN** | 39% | 33% | 32% | 32% | WAS 25 – TEN 21 | WAS by 3.7 / WAS by 4.5 | 46.0 / 47.5 | Jayden Daniels / Cam Ward |  |
| Sun 06 Dec 4:05 PM ET | MIA @ **DEN** | 82% | 89% | 90% | 89% | MIA 14 – DEN 26 | DEN by 12.2 / DEN by 14.5 | 39.6 / 38.5 | Kyle McCord / Bo Nix |  |
| Sun 06 Dec 4:05 PM ET | PHI @ **ARI** | 52% | 40% | 38% | 38% | PHI 20 – ARI 21 | ARI by 0.6 / PHI by 3.0 | 41.2 / 37.5 | Joe Milton III / Jacoby Brissett (Carson Beck out) |  |
| Sun 06 Dec 4:25 PM ET | BUF @ **NE** | 22% | 15% | 13% | 14% | BUF 28 – NE 18 | BUF by 10.3 / BUF by 12.5 | 46.7 / 44.5 | Josh Allen / Tommy DeVito (Drake Maye out) |  |
| Sun 06 Dec 4:25 PM ET | CAR @ **MIN** | 69% | 68% | 70% | 68% | CAR 18 – MIN 24 | MIN by 6.6 / MIN by 5.5 | 42.0 / 43.5 | Bryce Young / Kirk Cousins |  |
| Sun 06 Dec 8:20 PM ET | HOU @ **PIT** | 45% | 36% | 38% | 36% | HOU 22 – PIT 20 | HOU by 1.7 / HOU by 3.5 | 42.7 / 42.5 | C.J. Stroud / Mason Rudolph |  |
| Mon 07 Dec 8:15 PM ET | DAL @ **SEA** | 63% | 70% | 71% | 72% | DAL 23 – SEA 27 | SEA by 4.4 / SEA by 6.0 | 49.8 / 51.5 | Dak Prescott / Sam Darnold |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.
- 1 price(s) clear that bar before tax but not after, e.g. JAX@CHI: JAX on polymarket at 0.38 is +2.8c before tax, -0.8c after.

## 2026 season record

2 finished games with a saved pre-kickoff prediction; 2 had all four numbers. Lower log loss and Brier score are better.

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 2 | 0.665 | 0.237 | 50% |
| Sportsbook (no-vig) | 2 | 0.838 | 0.317 | 50% |
| Kalshi (mid) | 2 | 0.829 | 0.313 | 50% |
| Polymarket (mid) | 2 | 0.829 | 0.313 | 50% |

On every game where each source had a number:

| Source | Games | Log loss | Brier | Picked winner |
|---|---:|---:|---:|---:|
| Model | 2 | 0.665 | 0.237 | 50% |
| Sportsbook (no-vig) | 2 | 0.838 | 0.317 | 50% |
| Kalshi (mid) | 2 | 0.829 | 0.313 | 50% |
| Polymarket (mid) | 2 | 0.829 | 0.313 | 50% |

Value flags: 0 settled, paper result +0.00 before tax and +0.00 after tax, in dollars per $1 contract.

## About

- **Honest track record:** each game is scored on the last prediction and prices saved before
  kickoff ([data/](data/)). Nothing is recomputed after the fact.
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
