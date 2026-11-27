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

_Updated 2026-11-27 00:32 UTC._

## Week 12

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 26 Nov 8:20 PM ET | KC @ **BUF** | 64% | 58% | 60% | 60% | KC 21 – BUF 26 | BUF by 5.0 / BUF by 3.0 | 47.8 / 46.5 | Patrick Mahomes / Josh Allen |  |
| Fri 27 Nov 3:00 PM ET | DEN @ **PIT** | 43% | 31% | 32% | 32% | DEN 22 – PIT 20 | DEN by 2.2 / DEN by 4.5 | 42.8 / 36.5 | Bo Nix / Mason Rudolph |  |
| Sun 29 Nov 1:00 PM ET | ATL @ **MIN** | 74% | 73% | 76% | 74% | ATL 15 – MIN 24 | MIN by 8.6 / MIN by 7.0 | 38.7 / 41.5 | Michael Penix Jr. / Kirk Cousins |  |
| Sun 29 Nov 1:00 PM ET | BAL @ **HOU** | 73% | 74% | 74% | 74% | BAL 19 – HOU 27 | HOU by 8.3 / HOU by 6.5 | 45.4 / 47.5 | Jacoby Brissett / C.J. Stroud |  |
| Sun 29 Nov 1:00 PM ET | NO @ **CIN** | 78% | 82% | 84% | 82% | NO 19 – CIN 30 | CIN by 10.5 / CIN by 10.0 | 49.1 / 49.5 | Tyler Shough / Joe Burrow |  |
| Sun 29 Nov 1:00 PM ET | NYG @ **IND** | 37% | 29% | 28% | 28% | NYG 23 – IND 18 | NYG by 4.4 / NYG by 6.0 | 41.2 / 41.5 | J.J. McCarthy / Anthony Richardson |  |
| Sun 29 Nov 1:00 PM ET | NYJ @ **MIA** | 43% | 32% | 32% | 32% | NYJ 22 – MIA 20 | NYJ by 2.4 / NYJ by 4.5 | 42.4 / 39.5 | Geno Smith / Kyle McCord |  |
| Sun 29 Nov 1:00 PM ET | TEN @ **JAX** | 90% | 89% | 90% | 90% | TEN 15 – JAX 32 | JAX by 17.4 / JAX by 14.5 | 47.3 / 49.5 | Cam Ward / Trevor Lawrence |  |
| Sun 29 Nov 4:05 PM ET | NE @ **LAC** | 37% | 44% | 46% | 46% | NE 25 – LAC 21 | NE by 4.3 / NE by 2.5 | 46.0 / 35.5 | Drake Maye / Justin Herbert |  |
| Sun 29 Nov 4:25 PM ET | SEA @ **SF** | 72% | 58% | 57% | 57% | SEA 20 – SF 28 | SF by 7.8 / SF by 3.0 | 47.1 / 43.5 | Sam Darnold / Brock Purdy |  |
| Sun 29 Nov 4:25 PM ET | WAS @ **ARI** | 35% | 25% | 26% | 26% | WAS 25 – ARI 20 | WAS by 5.0 / WAS by 6.5 | 44.5 / 41.5 | Jayden Daniels / Gardner Minshew |  |
| Sun 29 Nov 8:20 PM ET | LV @ **CLE** | 69% | 68% | 68% | 68% | LV 18 – CLE 25 | CLE by 6.7 / CLE by 4.5 | 43.2 / 40.5 | Fernando Mendoza / Deshaun Watson |  |
| Mon 30 Nov 8:15 PM ET | CAR @ **TB** | 63% | 59% | 60% | 60% | CAR 19 – TB 24 | TB by 4.6 / TB by 3.0 | 43.3 / 43.5 | Bryce Young / Baker Mayfield |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## Week 13

| Kickoff | Game | Model | Sportsbook | Kalshi | Polymarket | Projected score | Favorite by (model / line) | Total (model / line) | Starting QBs | Result |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Thu 03 Dec 8:15 PM ET | KC @ **LA** | 56% | 50% | 48% | 48% | KC 23 – LA 24 | LA by 1.9 / LA by 1.5 | 47.2 / 44.5 | Patrick Mahomes / Matthew Stafford |  |
| Sun 06 Dec 1:00 PM ET | CIN @ **CLE** | 32% | 31% | 31% | 32% | CIN 26 – CLE 20 | CIN by 6.2 / CIN by 6.0 | 46.5 / 46.5 | Joe Burrow / Deshaun Watson |  |
| Sun 06 Dec 1:00 PM ET | DET @ **ATL** | 30% | – | 35% | 36% | DET 27 – ATL 20 | DET by 7.2 / – | 47.0 / – | Jared Goff / Michael Penix Jr. |  |
| Sun 06 Dec 1:00 PM ET | GB @ **NO** | 44% | 33% | 32% | 34% | GB 24 – NO 22 | GB by 2.1 / GB by 4.5 | 46.3 / 46.5 | Jordan Love / Tyler Shough |  |
| Sun 06 Dec 1:00 PM ET | JAX @ **CHI** | 46% | – | 60% | 60% | JAX 25 – CHI 23 | JAX by 1.4 / – | 47.8 / – | Trevor Lawrence / Caleb Williams |  |
| Sun 06 Dec 1:00 PM ET | LAC @ **TB** | 72% | 69% | 70% | 72% | LAC 16 – TB 24 | TB by 7.8 / TB by 5.5 | 39.3 / 40.5 | Justin Herbert / Baker Mayfield |  |
| Sun 06 Dec 1:00 PM ET | SF @ **NYG** | 26% | 28% | 27% | 27% | SF 29 – NYG 20 | SF by 8.8 / SF by 6.5 | 49.1 / 47.5 | Brock Purdy / J.J. McCarthy |  |
| Sun 06 Dec 1:00 PM ET | WAS @ **TEN** | 39% | 33% | 33% | 34% | WAS 25 – TEN 21 | WAS by 3.7 / WAS by 4.5 | 46.0 / 47.5 | Jayden Daniels / Cam Ward |  |
| Sun 06 Dec 4:05 PM ET | MIA @ **DEN** | 85% | 88% | 90% | 90% | MIA 13 – DEN 27 | DEN by 14.0 / DEN by 14.5 | 40.8 / 39.5 | Kyle McCord / Bo Nix |  |
| Sun 06 Dec 4:05 PM ET | PHI @ **ARI** | 53% | – | 42% | 42% | PHI 19 – ARI 20 | ARI by 1.1 / – | 39.5 / – | Joe Milton III / Gardner Minshew |  |
| Sun 06 Dec 4:25 PM ET | BUF @ **NE** | 37% | 15% | 13% | 13% | BUF 27 – NE 22 | BUF by 4.5 / BUF by 12.5 | 49.1 / 44.5 | Josh Allen / Drake Maye |  |
| Sun 06 Dec 4:25 PM ET | CAR @ **MIN** | 69% | 68% | 68% | 69% | CAR 18 – MIN 24 | MIN by 6.6 / MIN by 5.5 | 42.0 / 43.5 | Bryce Young / Kirk Cousins |  |
| Sun 06 Dec 8:20 PM ET | HOU @ **PIT** | 40% | 34% | 33% | 34% | HOU 23 – PIT 20 | HOU by 3.5 / HOU by 4.5 | 43.2 / 41.5 | C.J. Stroud / Mason Rudolph |  |
| Mon 07 Dec 8:15 PM ET | DAL @ **SEA** | 63% | – | 70% | 70% | DAL 22 – SEA 26 | SEA by 4.3 / – | 48.8 / – | Dak Prescott / Sam Darnold |  |

**Price checks** (after fees and tax; taxes: gambling treatment, wins taxed 42.0%, losses save 31.5% (federal 35% x 90% deductible; state 6.99%, losses not deductible)):

- No venue price beats the sportsbook's fair price by 2¢ or more after fees and tax, and no cross-venue arbitrage survives tax.

## 2026 season record

No finished games recorded yet. Each game is scored on the last prediction and prices saved before its kickoff.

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
