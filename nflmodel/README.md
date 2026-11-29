# NFL efficiency model

A rebuild of a classic efficiency-based NFL game prediction model (a logistic regression on team
passing, rushing, turnover and penalty rates, published in 2007). On top of the rebuild come a
Bayesian team-rating filter and a QB and injury adjustment. It uses nflverse data and only the Python standard library.

| engine | flag | what it is |
|---|---|---|
| Kalman ratings | default | Bayesian filter on EPA and points ([kalman.py](kalman.py)) |
| EPA season-stats logit | `--engine logit` | the classic regression with EPA and a last-season prior ([model.py](model.py)) |
| Classic | `--classic` | the original: yardage stats, league-average prior |

The QB and injury adjustment ([adjust.py](adjust.py)) runs on top of whichever engine is used.

## Sources

The original method and coefficients were published at advancedfootballanalytics.com:

- [NFL Win Prediction Methodology (2007)](https://www.advancedfootballanalytics.com/2007/09/nfl-win-prediction-methodology.html)
- [Game Model Coefficients (2007)](https://www.advancedfootballanalytics.com/2007/10/game-model-coefficients.html)
- [How the Model Works, part 1 (2009)](https://www.advancedfootballanalytics.com/2009/01/how-model-works-detailed-example.html)
  and [part 2](https://www.advancedfootballanalytics.com/2009/01/how-model-works-detailed-example-part-2.html)
- [An Alternate Model (2007)](https://www.advancedfootballanalytics.com/2007/03/alternate-model.html)

The Kalman engine follows the idea of Glickman and Stern's state-space model of NFL scores (JASA, 1998).

## Results (walk-forward 2016–2025, using only data before each week)

| | log loss | Brier | accuracy | log loss, weeks 6+ | accuracy, weeks 6+ |
|---|---:|---:|---:|---:|---:|
| Classic                             | 0.656 | 0.232 | 59.7% | 0.639 | 63.1% |
| EPA season-stats logit              | 0.642 | 0.225 | 63.5% | 0.630 | 65.1% |
| Kalman ratings                      | 0.636 | 0.223 | 63.6% | 0.625 | 65.3% |
| Kalman + QB and injury adjustment   | **0.628** | **0.219** | **64.9%** | **0.612** | **66.9%** |
| market (no-vig closing moneyline)   | 0.609 | 0.211 | 66.8% | 0.594 | 68.7% |

**How honest these numbers are:**
- **Kalman:** priors are measured on 2002–2015 and its few settings were tuned on 2006–2015, so
  2016–2025 is a true out-of-sample test.
- **Adjustment weights:** scored leave-one-season-out, so they never see the season they predict.
- **Logit engines:** their dummy-game counts were tuned on 2016–2025 itself, which flatters them
  slightly. The Kalman engine's lead over them is therefore if anything understated.

The best version is still behind the betting market. Where it disagrees strongly with the market,
the usual cause is information it doesn't have.

## Kalman ratings (default)

Each team has five hidden strengths:
- pass offense and run offense, in EPA per play above league average
- pass defense and run defense, the EPA allowed
- points scored and points allowed per game, relative to league average

Each game is a noisy measurement, for example:

    home pass EPA/dropback = league mean + home pass offense + away pass defense + home edge + noise

The noise variance shrinks as the number of plays grows. After each game the filter updates a mean
and a variance for every strength. Between weeks the strengths drift a little. Between seasons they
are pulled back toward average by a measured carry-over, and their uncertainty grows again.

**Priors are measured, not tuned (empirical Bayes):**
- **game noise:** within-season variance of a team's game-by-game rates
- **true team spread:** variance of season averages minus the part explained by noise
- **carry-over:** correlation of true strength from one season to the next
- **home edge:** measured from the same data

| | game noise sd | team spread sd (off / def) | carry-over (off / def) |
|---|---:|---:|---:|
| pass EPA/dropback | 0.254 at 35 plays | 0.100 / 0.057 | 0.68 / 0.57 |
| run EPA/carry     | 0.149 at 35 plays | 0.043 / 0.036 | 0.57 / 0.62 |

Points per game were measured the same way.

**Tuned on 2006–2015 only:**
- weekly drift: 5% of the team spread
- carry-over multiplier: 1.0
- game-noise multiplier: 0.75

**From ratings to win probability:** expected margin =
`home field + Σ β·(home net strength − away net strength)`, with β fit by least squares on earlier
seasons. The win probability is `Φ(margin / sd)`, where sd combines game randomness (about 13 points)
with the uncertainty in both teams' ratings.

**Findings:**
- **Points help** (0.636 against 0.638 without them). They pick up special teams, return touchdowns
  and red-zone results that EPA per play misses.
- **Rating uncertainty barely matters.** It adds about 15 points² of variance against about 176 for a
  single game's randomness, so probabilities move by 0.2% at most. In the NFL, game-day randomness
  swamps not knowing how good teams are.
- **Simplification:** each team's strengths are tracked independently (a diagonal filter, like
  Glicko). The cross-team covariance a full Kalman filter would keep is dropped.

## QB and injury adjustment

A second logistic regression that takes the engine's logit as a fixed offset and adds
home-minus-away features:

- **QB:** every QB is rated by EPA per dropback over this season and the two before it (weights 1,
  0.6 and 0.3), regressed with 250 dropbacks of replacement-level play. Replacement level is
  measured from QBs with little playing time. The feature is the starter's rating minus the
  dropback-weighted rating of the QBs behind the team's stats. Starters come from the nflverse
  schedule, which lists projected starters for upcoming games. That projection often lags the injury
  report, so for upcoming games a projected starter listed Out or Doubtful on the team's latest
  report is replaced by the team's QB with the most dropbacks this season (or a replacement-level
  backup if none); the report table shows this as "backup (starter out)". Weight: about +3.1 per
  EPA/dropback.
- **Injuries:** players listed Out, Doubtful or Questionable (weights 1, 0.75 and 0.15) on the NFL's
  official injury report, times their usual snap share, summed by position group (OL, skill
  positions, DL, LB, DB), with QBs left out. The weights are small, from −0.02 to −0.21 per
  full-time starter missing.

## Projected scores (Kalman engine)

`predict` prints a second table: each team's projected points, the model's spread and total next to
the betting lines, and how far real results scatter around them. The Python API gives the same
numbers (`margin`, `total`, `score`, `margin_sd`, `total_sd`, `spread`, `total_line` on each
`GamePrediction`).

- **Margin:** expected home-minus-away points, from the same model that gives the win probability.
  The QB and injury adjustment then shifts it: if the adjustment moves the win probability by
  z standard deviations, the margin moves by z × the margin's sd.
- **Total:** a second least-squares fit of total points on the sum of both offenses and both
  defences for each component (pass, run, points), the league's scoring level so far that season,
  and whether the game is indoors (dome or closed roof). A small QB and injury correction is fit on
  2016 onward: each EPA/dropback of starter downgrade on either team moves the total about 4 points.
- **Scores:** home = (total + margin) / 2, away = (total − margin) / 2.
- **Uncertainty:** real margins and totals both scatter about 13.5 points (1 sd) around the
  projection. A projected 24–21 is the centre of a wide spread of outcomes, not a forecast of the
  exact score.

Walk-forward 2016–2025, in points (`backtest` prints this):

| | margin RMSE | total RMSE | model's side of the line wins |
|---|---:|---:|---|
| closing line | 12.74 | 13.17 | |
| Kalman | 13.14 | 13.46 | spread 50.2%, total 49.3% |
| Kalman + QB and injury | 13.02 | 13.41 | spread 48.4%, total 50.7% |

The lines are more accurate than the model, and taking the model's side of either line wins about
half the time, short of the 52.4% needed to beat standard −110 pricing. Even games where the model
differs from the line by 3+ points split about evenly. The projections are useful for seeing *why*
the model likes a team (a high-scoring game, a big margin), not as a betting edge against spreads or
totals. Fitting on only the most recent 5, 8 or 12 seasons was slightly worse than using all of
them. On average the model's spread leans about half a point further toward the home team than the
line does.

## The classic model (`--classic`) and the EPA logit (`--engine logit`)

A logistic regression of the game result on the difference between the two teams' season stats,
plus home field.

| term  | definition                                         | published 2007 | refit 2002–06 | refit 2016–25 |
|-------|----------------------------------------------------|---------------:|--------------:|--------------:|
| home  | home field (0 at a neutral site)                   | 0.37 | 0.38 | 0.23 |
| opass | offensive (pass yds − sack yds) / dropbacks        | 0.45 | 0.46 | 0.54 |
| orun  | offensive rush yds / carry                         | 0.27 | 0.29 | 0.16 |
| oint  | interceptions thrown / dropback                    | −15.8 | −18.1 | −26.0 |
| ofum  | offensive fumbles / play                           | −20.8 | −22.4 | −34.5 |
| dpass | defensive net yds / opponent dropback              | −0.54 | −0.54 | −0.47 |
| drun  | defensive rush yds / opponent carry                | −0.21 | −0.21 | −0.21 |
| dint  | interceptions taken / opponent dropback            | 18.3 | 19.5 | 26.1 |
| pen   | penalty yds / offensive play                       | −1.48 | −0.88 | −0.56 |

The original was written with Team A and Team B terms, with every game listed twice. Here those
coefficients are converted to a symmetric difference form: each pair of A and B values is averaged,
and the 0.74 home coefficient is split into ±0.37. Refitting on the same seasons reproduces the
published numbers, and they pick 69.7% of 2002–06 winners in-sample (69.5% was reported).

- **GWP:** a team's chance of beating an average team at a neutral site. The original adjusted it for
  opponents by iterating; that adjustment is used only in the logit `ratings` table, because it
  backtested slightly worse for predictions.
- **Training:** each team's full-season stats against every game in that season, refit on the 10
  prior seasons.
- **Regression to the mean:** dummy games are added to each team's stats: 8 for pass and run stats,
  20 for interceptions, fumbles and penalties.
- **What the EPA logit changes:** EPA per play replaces yards in the pass and run terms, and the
  dummy games are 50% the team's own rate from last season instead of pure league average.

## What didn't help

- Blending the model with the market. Even a 10% weight makes the market's predictions worse.
- The original's iterative opponent adjustment.
- Regressing QB ratings with 100 or 500 dropbacks instead of 250.
- Adding the starter's rating on top of the starter-versus-usual difference.
- The rating-uncertainty term (it works as intended but changes almost nothing).
- **A draft-position prior for young QBs** (`--draft-prior`, off by default). It is fit on 12 seasons
  of QBs in their first three years: EPA/dropback vs league = a + b·ln(pick), weighted by dropbacks.
  - **What it says:** a #1 pick plays about at league average as a young QB, pick 32 about −0.06,
    and an undrafted QB about −0.10. That is far kinder than the default for any QB with little
    history, which is replacement level, about −0.20.
  - **Result:** slightly worse (0.6288 vs 0.6277), including on the 1,359 games with a young starter
    (0.6201 vs 0.6179). Rookie-only and half-strength versions were no better.
  - **Why, probably:** the fit is weighted toward young QBs who kept playing, so it is too kind to
    the ones just entering the lineup. With the prior on, the model moves away from the market on
    exactly those games, so the market evidently rates young and backup starters about as harshly
    as the replacement-level default.

## Known gaps

- Injury reports appear as teams publish them, with final reports on Friday. Sunday games show no
  injuries until then, so rerun `predict` late in the week.
- Players on injured reserve aren't on the report. Their absence isn't counted, although they
  helped produce the team's earlier stats.
- Snap counts and injury reports are matched by player name.
- Rookie and backup QBs start at replacement level. A draft-position prior was tried and didn't
  help (see above).

## Use

From the repository root:

```
python -m nflmodel predict              # this week's games: win probabilities, starting QBs, projected scores
python -m nflmodel ratings              # Kalman team ratings with uncertainty
python -m nflmodel backtest             # walk-forward evaluation of all engines (about 30 s)
python -m nflmodel coefs                # the published 2007 coefficients next to the refits
python -m nflmodel --classic predict    # the original classic model
```

### Against Kalshi and Polymarket prices

`python -m markets.nfl` ([markets/nfl.py](../markets/nfl.py)) puts four numbers side by side for every
upcoming game (default: the next unplayed week and the one after):
- the sportsbook's no-vig home win probability
- this model's probability
- Kalshi's live bid and ask for the home team
- Polymarket's live bid and ask for the home team

It raises two kinds of flag:
- **value:** a venue's ask plus its taker fee is below the sportsbook's fair price by `--min-edge`
  or more (default 2¢). The flag says whether the model agrees.
- **arb:** buying home on one venue and away on the other costs less than $1 after fees.

The sportsbook line is the reference because it is the most accurate public price. The model is a
second opinion. Games that have kicked off are skipped.

```
python -m markets.nfl                          # next two weeks
python -m markets.nfl --weeks 12 --min-edge 0.01
python -m markets.nfl --json out.json --ntfy https://<your ntfy server>/<topic>
```

**Taxes** ([markets/tax.py](../markets/tax.py)) are applied to every flag. The defaults: gambling
treatment, 35% federal with 90% of losses deductible (the 2026 rule, which requires itemizing), and
6.99% Connecticut, where gambling losses aren't deductible. A win is taxed 42.0% and a loss saves
only 31.5%, so the win probability you need is higher than the price:

| cost | 0.20 | 0.35 | 0.50 | 0.65 | 0.80 |
|---|---:|---:|---:|---:|---:|
| break-even, gambling, itemizing | 22.8% | 38.9% | 54.1% | 68.7% | 82.5% |
| break-even, gambling, not itemizing (`--no-itemize`) | 30.1% | 48.1% | 63.3% | 76.2% | 87.3% |
| break-even, capital or 1256 treatment | 20.0% | 35.0% | 50.0% | 65.0% | 80.0% |

Under gambling treatment, cross-venue arbitrage also stops working. A 2¢ pre-tax arb (0.48 + 0.50)
loses about 4¢ after tax whichever side wins, because the losing leg's loss saves less tax than the
winning leg's profit costs. Under capital treatment the same arb keeps about 1.2¢. Whether
Kalshi and Polymarket contracts are gambling or capital assets is unsettled, so check with a tax
professional and set `--tax` to match: `gambling`, `capital`, `1256` (60/40 blend) or `none`.

**Caveats:**
- **Stale book line:** the line comes from nflverse's schedule, which updates a few times a day, so
  a value flag can just mean the line has moved. Check a live sportsbook before acting.
- **Fees:** Kalshi charges 0.07·p·(1−p) per contract. Polymarket's NFL markets currently charge a
  fee too (about 1.2¢ at 40¢), read from each market's fee schedule.
- **Read-only:** it fetches public prices and never places orders.

The data comes from nflverse-data releases: `stats_team`, `stats_player` (QB rows only),
`snap_counts`, `injuries`, `draft_picks` (QBs only) and `schedules/games.csv`. It is cached in `.cache/nflmodel/`, and the current
season's files refresh after 6 hours. The adjustment weights are cached in
`.cache/nflmodel/stage2.json`. Delete that file to refit them.
