# refining-margins: details

The short version is in [README.md](README.md). This file holds the full write-up.

Contents: [Part 1. ORLEN's refining margin, nowcast from public prices](#part-1-orlens-refining-margin-nowcast-from-public-prices) · [Part 2. Crack spreads as a trade and as a forecast](#part-2-crack-spreads-as-a-trade-and-as-a-forecast) · [What the literature says, and what is left open](#what-the-literature-says-and-what-is-left-open) · [Data](#data) · [Design](#design) · [Results](#results) · [The soybean crush](#the-soybean-crush) · [What this means for a portfolio manager (both parts)](#what-this-means-for-a-portfolio-manager-both-parts) · [Limitations](#limitations) · [Corrections](#corrections) · [Usage](#usage) · [References](#references)

A refiner buys crude oil and sells gasoline and diesel; the difference is its margin. This repository studies that
margin from two sides:

1. **[ORLEN's refining margin, nowcast from public prices](#part-1-orlens-refining-margin-nowcast-from-public-prices).**
   ORLEN, the largest company in the WIG20, stopped publishing its monthly model margin after 2025. Free daily US
   product prices estimate the next published number on the last day of the period with half the error of waiting
   for it, and ORLEN's shares have priced the margin when ORLEN published it.
2. **[Crack spreads as a trade and as a forecast](#part-2-crack-spreads-as-a-trade-and-as-a-forecast).** NYMEX
   crack spreads, 1983-2024: what kind of series they are, whether mean reversion or seasonality can be traded, and
   whether wide product margins forecast the price of crude.

![ORLEN refining margin, published values and nowcasts](results/orlen/orlen_nowcast.png)

## Part 1. ORLEN's refining margin, nowcast from public prices

ORLEN published a monthly model refining margin until December 2025. In 2026 it switched to a quarterly "CEE
refining margin indicator" that also includes the crude differential and freight, so between publications investors
have no official number. `crack orlen` estimates the next published value on the last day of the period from free
daily EIA spot prices (via FRED):

> nowcast for period *t* = last published margin + β' × (change in average gasoline crack, diesel crack and Brent
> from *t*-1 to *t*)

with β from an expanding regression of past margin changes on past crack changes, estimated only on data before
*t*. European product prices (ARA diesel, Eurobob) are not free; US Gulf Coast (USGC) or New York Harbor (NYH)
cracks stand in for them, because the Atlantic basin trades the same barrels.

### The nowcast halves the error of waiting for the number

Out of sample, 2014-2025, US Gulf Coast cracks (USD/bbl; DM t > 0 means the nowcast is more accurate than the last
published value; Newey-West):

| Frequency | Period | n | RMSE nowcast | RMSE last published | DM t | Direction right |
|---|---|---:|---:|---:|---:|---:|
| Quarterly | 2014-2025 | 48 | 1.59 | 4.28 | 1.67 | 77% |
| Quarterly | 2014-2021 | 32 | 1.20 | 1.67 | 3.04 | 69% |
| Quarterly | 2022-2025 | 16 | 2.17 | 7.02 | 1.82 | 94% |
| Monthly | 2014-2025 | 144 | 1.72 | 3.44 | 2.60 | 81% |
| Monthly | 2014-2021 | 96 | 1.00 | 1.61 | 4.06 | 77% |
| Monthly | 2022-2025 | 48 | 2.63 | 5.51 | 2.75 | 88% |

- New York Harbor cracks do almost as well (quarterly RMSE 1.87, monthly 2.40); Gulf Coast diesel is closer to the
  export barrel that reaches Europe.
- **ORLEN's formula changed in 2022.** One level regression leaves a mean residual of -4.3 USD/bbl in 2021 and +1.9
  to +3.3 in 2023-2025, and from 2022 the workbook relabels the differential (no longer Brent/Urals) and stops
  reporting the downstream margin. A model in changes is robust to such a break; a model in levels is not.

### The new CEE indicator

The CEE indicator has only been published for three quarters, too few to estimate anything, so its nowcast chains
from the last published CEE value with the betas of the old margin:

| Quarter | Previous quarter | Nowcast (USGC) | Nowcast (NYH) | Published |
|---|---:|---:|---:|---:|
| 2026 Q2 | 12.9 | 22.7 | 21.2 | 14.5 |
| 2026 Q3 | 14.5 | 32.8 | 25.7 | 35.9 |
| 2026 Q4 | 35.9 | **21.9** | **20.3** | not yet |

- Q3 was caught; Q2 was not: US cracks jumped in Q2 2026 while the CEE indicator, which carries freight and the
  differential, barely moved. Two checks are not a test.
- The Q4 nowcast uses the 44 trading days to 1 December 2026: US diesel cracks fell from 85 to 75 USD/bbl and
  gasoline cracks collapsed.

### ORLEN's shares price the margin when ORLEN publishes it

The nowcast surprise (nowcast minus the last published value) is known at the end of a month; ORLEN published the
monthly margin in the first days of the next month. Regressions of ORLEN's excess return over MSCI Poland in PLN on
the surprise (% per USD/bbl, Newey-West t):

| Excess return over | 2011-2025 | 2011-2015 | 2016-2021 | 2022-2025 |
|---|---|---|---|---|
| The first 6 trading days of the next month | +0.39 (t = 5.6) | t = 2.8 | t = 4.1 | t = 5.1 |
| The rest of the next month | t = 1.2 | | | |
| The whole next month | +0.55 (t = 3.8) | t = -0.2 | t = 3.2 | t = 3.6 |
| The whole next month, with the Brent change as control | t = 3.9 (Brent: t = -0.9) | | | |

- **The lag sits in the publication window.** It is positive in every subperiod in the first six days; in
  2011-2015 a reversal later in the month cancelled it.
- **It is not the oil-price effect.** Driesprong, Jacobsen and Maat (2008) find that oil price changes predict
  stock returns; the month-end change in Brent adds nothing here. Gradual diffusion of commodity news (Hong and
  Stein 1999; Valcarcel, Vivian and Wohar 2017; Ho 2023) would spread the lag over weeks: investors appear to wait
  for ORLEN's own number.
- **A lead to follow, not a strategy.** Long ORLEN and short the market for a month after a positive surprise earned
  a Sharpe ratio of 0.52 after 20 bp per unit of turnover over 2011-2025, all of it from 2019 on (1.12; 0.01 in
  2011-2018). Several specifications were looked at, ORLEN is part of the benchmark, and if the lag comes from the
  monthly publication it ends with the quarterly indicator; whether a quarterly version exists around ORLEN's
  results is the next test.
- **Politics sits between the margin and the shareholder.** In 2022-2025 the same-month link between the margin and
  the shares turned negative (t = -1.6). In November 2023 ORLEN fell 9.3% in a day on a plan to make it fund the
  household energy price freeze ([Bloomberg](https://www.bnnbloomberg.ca/poland-s-top-refiner-orlen-plunges-on-new-windfall-tax-plan-1.2004895)), and in 2026 the government capped fuel prices and
  proposed a 60% levy on excess revenue of oil companies for March-December 2026
  ([Reuters via Euronext](https://live.euronext.com/en/financial-news/poland-revive-windfall-tax-oil-firms-use-proceeds-fuel-price-relief)). A high 2026 margin is not the same as a high 2026 profit for shareholders.
  ORLEN's 2026 methodology also lowered the margin levels it reports for earlier periods ([XTB](https://www.xtb.com/en/market-analysis/orlen-beats-expectations-with-its-best-quarter-since-2023)), which is
  why the CEE nowcast chains from the last published CEE value instead of from the old series.

### Data and limits

- **ORLEN**: the public macro-data workbook ([3Q26 file](https://www.orlen.pl/content/dam/internet/orlen/pl/pl/relacje-inwestorskie/prezentacje/dane-makro/2026/3q26/Raport-pelny-dane-makro-3Q26.xlsx)), extracted to `data/orlen/` by
  `crack orlen-download` (a newer quarterly file: `--workbook-url`).
- **Prices**: EIA spot prices from FRED (DCOILBRENTEU, DGASUSGULF, DDFUELUSGULF, DGASNYH, DDFUELNYH) in
  `data/fred/`, public domain, refreshed by `crack orlen-download`.
- **Shares**: ORLEN (PKN.WA) and iShares MSCI Poland (EPOL) converted to PLN, from Yahoo Finance. They are not
  redistributed: `crack orlen-download --equity` saves them to the git-ignored `data/equity/`; without them the
  share tests are skipped.
- Full tables: [`results/orlen/summary.md`](results/orlen/summary.md).
- **Limits.** Three quarters of the new indicator are not a test of it. The US-Europe basis and freight can
  diverge in a supply shock, as in Q2 2026. The proxy says nothing about ORLEN's actual crude slate, hedges or
  inventory effects (LIFO), which drive reported earnings.

## Part 2. Crack spreads as a trade and as a forecast

The crack spread, the price of the products minus the price of the crude, is a refiner's gross margin, and NYMEX
futures let anyone trade it. Three questions follow for a commodity portfolio manager:

1. **What kind of series is a crack spread?** Is it stationary, how fast does it mean-revert, how seasonal is it,
   and does the crude benchmark matter?
2. **Can it be traded?** Are mean reversion and seasonality in the spread a source of returns, out of sample and
   after costs, the way earlier studies found? And what did simply holding the spread earn?
3. **Does it forecast the price of crude?** The industry idea that wide product margins pull crude prices up is
   known as the Verleger hypothesis. When a spread is wide, which leg moves to close it?

The data are daily NYMEX futures for WTI, RBOB gasoline and heating oil/ULSD:
- the 3-2-1 and gasoline cracks cover October 2005 to April 2024;
- the heating oil crack covers 1983 to April 2024.

**Answer in one paragraph.**
- **Cracks are slow-moving, regime-dependent margins, not tight mean-reverting spreads.** Half-lives run from 3 to
  6 months since 2005. The heating oil crack has had no detectable mean level since 2005, and the WTI-based 3-2-1
  only looks non-stationary because of the 2011-2014 WTI discount. Against Brent it is stationary over 2005-2014,
  with a half-life of 5 weeks.
- **The gasoline crack's ±$6/bbl seasonal swing is not tradable with futures.** It is in the quoted front-month
  spread, but the futures curve prices it. A seasonal rule earns nothing reliable: its net Sharpe ratio is 0.14
  (t = 0.5) for gasoline and negative for the other two.
- **Mean reversion earned little in the heating oil crack in 1992-2004 and nothing since.** The z-score rule had a net
  Sharpe ratio of 0.53 (t = 1.8) in 1992-2004. That is the period of the original studies (Girma and Paulson 1999).
  It was -0.10 and -0.30 in the two decades after. For gasoline and the 3-2-1, the median rule in a grid of 24 is
  close to zero, and choosing the rule walk-forward makes it worse.
- **Holding the crack long is what paid.** The long 3-2-1 crack earned about $14/bbl a year with a Sharpe ratio of
  0.78 in 2011-2024. 91% of that was roll yield: products were more backwardated than crude, and crude was often in
  contango.
- **Product spreads do not forecast WTI.** Out of sample, at 1 to 24 months, every spread model is worse than the
  no-change forecast (mean squared forecast error 2-30% higher). When the heating oil crack is wide, it is diesel
  that falls; crude does not move.

## What the literature says, and what is left open

- **Cointegration of crude and products.** Asche, Gjølberg and Völker (2003) find the crude price weakly
  exogenous, with constant spreads in some but not all relationships. Ederington, Fernando, Hoelscher, Lee and Linn
  (2019) review the evidence: most studies find causality running from crude to product prices. Población and
  Serna (2016) cast doubt on the stationarity of the refining margin in NYMEX data and model it with a
  non-stationary factor.
  Büyükşahin, Lee, Moser and Robe (2013) document the unheard-of discounts of WTI to Brent from the fall of
  2008 on.
- **Seasonality and trading.** Girma and Paulson (1998) document seasonality in petroleum futures spreads and
  profits from trading it. In a second study (1999) they find historically profitable, statistically significant
  risk-arbitrage opportunities in the crack spreads.
  - Dunis, Laws and Evans (2006) model and trade the gasoline crack with nonlinear cointegration and neural
    networks.
  - Karathanasopoulos, Dunis and Khalil (2016) use a sliding-window approach.
  - Wang and Wu (2012) find long-run anti-persistence (mean reversion) in gasoline cracks, disturbed by extreme
    events.
  - Haigh and Holt (2002) study hedging the crack with multivariate GARCH.
- **The soybean crush, the agricultural analogue.** Simon (1999) finds deviations from equilibrium transitory, and
  trading rules profitable, over 1985-1995. Mitchell (2010) revisits this over a longer period with a wider variety
  of entry and exit limits. The broader framework is statistical arbitrage of mean-reverting spreads (Gatev,
  Goetzmann and Rouwenhorst 2006; Krauss 2017).
- **Forecasting crude with product spreads.** Baumeister, Kilian and Zhou (2018) test the Verleger hypothesis for
  the real price of oil. Not all spread models help, but some do, even at one- to two-year horizons. Their best
  model is a time-varying regression on gasoline and heating oil spot spreads, with MSPE reductions of up to 20%.

What is left open:
- **Futures returns, not quoted levels.** Trading evidence is mostly from the 1980s-1990s and from the quoted
  spread. The futures returns a position actually earns are rarely used.
- **After the original studies.** Few studies check whether the early profits survived the next two decades, the
  WTI dislocation, the 2020 crash and the 2022 diesel squeeze.
- **One sample for both questions.** Trading and forecasting are rarely evaluated together.

This project uses actual contract prices for the spread and roll-adjusted futures returns for P&L. Every rule is
chosen and every forecast made out of sample, costs included.

## Data

**Spread levels.** The EIA's daily series of the nearest NYMEX contract ("contract 1"). The next one ("contract 2")
is used only on roll days:

| Series | EIA id | Sample |
|---|---|---|
| WTI crude | RCLC1 | April 1983 to April 2024 |
| Heating oil / ULSD | EER_EPD2F_PE1_Y35NY_DPG | 1980 to April 2024 |
| RBOB gasoline | EER_EPMRR_PE1_Y35NY_DPG | October 2005 to April 2024 |
| Contract 2 of the three | RCLC2, EER_EPD2F_PE2_Y35NY_DPG, EER_EPMRR_PE2_Y35NY_DPG | 1985, February 1994 and October 2005 to April 2024 |
| WTI and Brent spot | RWTC, RBRTE | 1986 and 1987 on |

The EIA stopped publishing futures prices on 5 April 2024, which ends the sample. EIA data are public domain, and
the files are in `data/eia/` with checksums. Contract 2 was downloaded from the EIA, the others were obtained from a
public GitHub repository that stores EIA exports (`matiasputkonen/oljymalli`, commit `cbfc672`) and equal the EIA's
own files, checked on 25 December 2026. Spot checks against known settlements:
- WTI $145.29 on 3 July 2008;
- WTI -$37.63 on 20 April 2020;
- RBOB $2.789/gal on 5 April 2024.

**P&L.** Roll-adjusted generic futures returns (Bloomberg CL1, XB1, HO1) from Artur Sepp's
[TrendFollowingSystems](https://github.com/ArturSepp/TrendFollowingSystems), downloaded from a pinned commit with a
SHA-256 check.
- **Days without a roll.** The two sources agree: the P&L of a spread equals the change of the quoted spread, with a
  median difference of one cent a barrel.
- **Roll days.** The jump in the contract-1 level is not P&L, so the position needs the return of the new contract.
  The file has none: on the first session after a contract expires it repeats the last price, in 420 of 423 WTI rolls
  and in 96-98% of those of the products. Its other commodities have no such gap.
- **The fill.** `data.py` computes the missing return from the EIA's settlements: contract 1 today over contract 2 the
  session before, which are the same contract. On the 18 roll days on which both sources have a return, they agree to
  about 0.1 percentage point. Where the EIA lacks one of the two prices, the day is left out of the P&L instead of
  counting as zero (`results/returns_filled.csv`):

| Leg | Roll days | No return in the file | Filled | Left out |
|---|---:|---:|---:|---:|
| WTI, from 1989 | 423 | 420 | 403 | 17 |
| RBOB, from 2006 | 220 | 215 | 209 | 6 |
| Heating oil / ULSD, from 1986 | 453 | 434 | 276 | 158 |

- **Other gaps.** The file also repeats prices on 339 other days, nine in ten of them before 1994: WTI between the
  expiry and the end of the month, heating oil early in the month. They are filled with the change of contract 1.
- **Holidays.** The P&L has one row per futures session. A US holiday on which only Brent traded is none, and the
  session after it counts.

**Delivery-month mismatch.** WTI contract 1 rolls about a week before the product contracts. Between the WTI expiry
(computed from the NYMEX rule and checked on known dates) and month end, contract 1 of crude is a month further out
than the products. On those days (32% of days) the spread is flagged and trading signals are frozen. In eleven
months NYMEX closed on one more day before the 25th and the contract expired a session earlier; `calendar.py` lists
them.

## Design

**Spreads** in $/bbl of crude:
- gasoline crack: RBOB - WTI;
- heating oil crack: HO - WTI;
- 3-2-1 crack: (2 RBOB + 1 HO - 3 WTI)/3.

Brent versions replace WTI with Brent spot.

**Properties.**
- ADF and KPSS tests and AR(1) half-lives, on weekly data and by period.
- Johansen trace tests on log prices.
- Seasonal profiles: the quoted level by calendar month, and what a long futures spread earned in that month.

**Trading.** Positions are set at the close with information up to that close and earn the next day's return.
- **Position size.** One spread unit is one barrel of crude against the product barrels. P&L is the sum over legs
  of weight × price × roll-adjusted return. Capital is the one-year average crude price, so the 2020 collapse of
  crude does not inflate percentage returns. Each trade is sized at entry to 10% annualized ex-ante volatility.
- **Costs.** 2 bp of notional per leg per side, on every trade and on two monthly rolls per leg. Sensitivity runs
  from 0 to 10 bp.
- **Mean reversion.** z = deviation of the spread from its trailing L-day mean in L-day standard deviations. Short
  the spread above +k, long below -k, exit when z crosses zero.
  - The main rule, L = 60, k = 2, seasonally adjusted, is fixed in advance.
  - All 24 combinations of L ∈ {20, 60, 120, 250}, k ∈ {1, 1.5, 2} and raw/deseasonalized are reported.
  - A walk-forward version picks, each January, the rule with the best net Sharpe ratio over the previous five
    years.
  - The seasonal adjustment uses only complete earlier years.
- **Seasonal rule.** Hold the spread in the direction of its average change in the coming calendar month, estimated
  from earlier years. The end of a month is frozen (see [Data](#data)), so a new position waits for the first session
  after it.
- **Benchmark.** Buy and hold the spread. The P&L of holding it is split into the change of the quoted spread and
  the roll yield.
- **Evaluation samples.**
  - Gasoline and 3-2-1: out of sample from 2011, once five years are available for the seasonal profile.
  - Heating oil: from 1992.

**Forecasting crude (Verleger hypothesis).**
- **Data.** Monthly averages of the front-month futures.
- **Target and predictors.** The target is the log change of WTI over 1, 3, 6, 12 and 24 months. The predictors
  are the log heating oil spread (from 1986) and the log gasoline spread (from 2005).
- **Models.** Expanding-window and rolling ten-year (time-varying) OLS, estimated only on realized targets.
- **Out of sample.** From 1995 for the heating oil spread alone, and from 2012 for both spreads.
- **Tests.** Mean squared forecast error relative to no change, Clark-West (2007), and the Pesaran-Timmermann
  (1992) test of direction.
- **Which leg adjusts.** The same regressions with the crude price, the product price or the spread as target.

## Results

![Crack spreads](results/spreads.png)

### 1. Slow, regime-dependent margins

Weekly data, ADF p-value (H0: unit root), KPSS p-value (H0: stationary), and AR(1) half-life:

| Spread | Period | Mean $/bbl | ADF p | KPSS p | Half-life (weeks) |
|---|---|---:|---:|---:|---:|
| Gasoline crack | 2005-2014 | 15.9 | 0.010 | 0.01 | 14.3 |
| Gasoline crack | 2015-2024 | 19.3 | 0.004 | 0.01 | 11.6 |
| Heating oil crack | 1986-2004 | 3.5 | 0.000 | 0.10 | 4.3 |
| Heating oil crack | 2005-2014 | 19.5 | 0.268 | 0.01 | 25.6 |
| Heating oil crack | 2015-2024 | 25.7 | 0.208 | 0.01 | 13.1 |
| 3-2-1 crack | 2005-2014 | 17.1 | 0.047 | 0.01 | 18.2 |
| 3-2-1 crack | 2015-2024 | 21.5 | 0.260 | 0.01 | 14.4 |
| 3-2-1 crack vs **Brent** | 2005-2014 | 12.2 | 0.000 | 0.10 | 4.9 |
| 3-2-1 crack vs **Brent** | 2015-2024 | 17.3 | 0.274 | 0.01 | 11.8 |

- **Heating oil.** The crack was a tight, stationary spread until 2004, with a mean of $3.50 and a half-life of
  4 weeks. Since then its level has shifted, with means of $19.50 in 2005-2014 and $25.70 in 2015-2024. Neither
  test finds a stable mean.
- **Gasoline.** The crack is stationary by ADF, but with half-lives of about three months.
- **Benchmark choice.** Measured against Brent, the 3-2-1 crack in 2005-2014 is stationary with a 5-week
  half-life. Against WTI it is not. The difference is the 2011-2014 WTI discount (Büyükşahin et al. 2013), which
  shows up as a "margin" that no coastal refiner earned.
- **Johansen tests** find at least two cointegrating relations among log WTI, RBOB and heating oil in each period.
  The test for a third is borderline and is not taken at face value (`results/johansen.csv`).

### 2. The seasonal swing is in the quote, not in the futures returns

![Seasonality](results/seasonality.png)

- **The quoted swing.** The gasoline crack sits $4.50-6.40/bbl above its trailing mean from March to June and
  $5-6 below it from October to December (t = 4-8). That is the switch of the front contract from winter to summer
  grade and back.
- **The earned returns.** What a long futures crack earned in those months shows no such pattern. It was positive
  in most months, the carry discussed next, including November and December, when the quoted spread is at its
  lowest.
- **The futures curve prices the seasonality.** The seasonal rule earns nothing reliable out of sample after costs:

| Seasonal rule | Gasoline (2011-2024) | Heating oil (1992-2024) | 3-2-1 (2011-2024) |
|---|---:|---:|---:|
| Net Sharpe | 0.14 | -0.24 | -0.15 |
| t | 0.5 | -1.3 | -0.5 |

### 3. Holding the crack long earned carry

Long one spread unit, $/bbl per year (`results/carry.csv`):

| Spread | Period | P&L | Change of the quoted spread | Roll yield | Sharpe (buy and hold) |
|---|---|---:|---:|---:|---:|
| Gasoline crack | 2011-2024 | 14.9 | 1.4 | 13.5 | 0.74 |
| 3-2-1 crack | 2011-2024 | 13.9 | 1.3 | 12.7 | 0.78 |
| Heating oil crack | 1992-2004 | 0.8 | 0.7 | 0.1 | 0.16 |
| Heating oil crack | 2015-2024 | 14.1 | 0.6 | 13.5 | 0.53 |

The quoted crack barely trended. On days without a roll, the futures P&L equals the change of the quoted spread.
The difference accumulates on roll days, and it came from the shape of the curves:
- product futures were mostly backwardated, so the long product legs rolled into cheaper contracts;
- WTI was often in contango (2015-2020), so the short crude leg rolled into dearer ones.

This is the theory-of-storage carry of Gorton, Hayashi and Rouwenhorst (2013), applied to a spread. It is also
the biggest risk of the position, because a flattening of the product curves removes it.

### 4. Mean reversion: weak in 1992-2004, gone since

![Trading](results/trading.png)

**Main rule** (60-day z-score, entry at 2, deseasonalized, 10% volatility per trade, net of 2 bp per leg):

| Spread | Period | Net Sharpe | t | Trades/year | Max drawdown at 10% vol |
|---|---|---:|---:|---:|---:|
| Heating oil crack | 1992-2004 | 0.53 | 1.8 | 3.4 | -19.7% |
| Heating oil crack | 2005-2014 | -0.10 | -0.3 | 3.3 | -38.9% |
| Heating oil crack | 2015-2024 | -0.30 | -0.9 | 3.4 | -43.3% |
| Gasoline crack | 2011-2024 | 0.01 | 0.0 | 3.5 | -32.5% |
| 3-2-1 crack | 2011-2017 | -0.16 | -0.4 | 3.9 | -29.1% |
| 3-2-1 crack | 2018-2024 | -0.02 | -0.1 | 3.7 | -33.3% |

![Rule grid](results/trading_grid.png)

- **The rule grid.** Across all 24 rules the median net Sharpe ratio is 0.10 for gasoline, -0.10 for heating oil
  and -0.03 for the 3-2-1. No rule reaches more than 0.41.
- **Walk-forward choice is worse than a fixed rule.** Its net Sharpe ratio is -0.22, -0.28 and -0.36. The best
  rule of the last five years is noise about the next one.
- **Not the 2020 crash.** Dropping March-May 2020 changes nothing.
- **Costs.** At zero cost the main rule's Sharpe ratio is 0.05 (gasoline), 0.07 (heating oil) and -0.04 (3-2-1).
- **No alpha.** Against buy and hold of the same spread, no rule has a significant alpha (t between 0.4 and 1.1).
- **The roll days left out.** Heating oil has 158 of them, 86 before February 1994, when the EIA's contract 2 starts.
  With 152 of the 158 taken from contract prices in pysystemtrade (outside this repository), the 1992-2004 Sharpe
  ratio is 0.47 (t = 1.6).

The 1992-2004 heating oil result has the sign of the 1990s evidence of Girma and Paulson (1999), but it is weak and not
significant at 5%, and nothing of it is left since 2005.

### 5. Wide cracks close through product prices; they do not forecast crude

**Which leg moves.** Full sample, Newey-West t-statistics: the slope of each leg's future log change on today's
log spread (`results/adjustment.csv`):

| Spread | Horizon | Crude | t | Product | t | Spread | t | Futures P&L t |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Heating oil | 1 month | 0.00 | -0.1 | -0.12 | -3.6 | -0.12 | -2.9 | -1.5 |
| Heating oil | 6 months | -0.12 | -0.6 | -0.57 | -3.7 | -0.45 | -5.3 | -1.1 |
| Gasoline | 1 month | 0.22 | 1.9 | 0.04 | 0.4 | -0.18 | -4.3 | -2.1 |
| Gasoline | 6 months | 0.37 | 0.9 | -0.51 | -1.2 | -0.87 | -7.0 | -1.5 |

- **Heating oil: diesel falls.** A wide heating oil crack closes because diesel falls. Crude does not move, as in
  Asche et al. (2003) and the review of Ederington et al. (2019).
- **Gasoline: a weak hint of crude rising.** There is some sign of crude rising after wide gasoline cracks, the
  direction of the Verleger hypothesis, but it is weak (t = 1.9 at one month).
- **The futures curve expects most of the convergence.** The quoted spread mean-reverts strongly (t = -3 to -7), the
  futures P&L of a spread position far less: of ten slopes only gasoline at one month passes 5% (t = -2.1).
  Deferred contracts already price most of the convergence, and the trading rules above do not earn the rest.

**Forecasting WTI** (out of sample, `results/forecast_crude.csv`):
- **Accuracy.** The mean squared forecast error relative to no change is between 1.02 and 1.30 for every model,
  horizon and window: no spread model beats no change.
- **Significance.** No Clark-West p-value is below 0.31.
- **Direction.** Sign hit rates range from 27% to 53%, and no Pesaran-Timmermann p-value is below 0.46.

Baumeister et al. (2018) find gains for the real price of oil with spot-price spreads and time-varying
parameters, in data up to the early 2010s. For the nominal WTI futures price, 1995-2024, the hypothesis does not hold
out of sample.

## The soybean crush

The crush spread (soybean meal + soybean oil - soybeans) needs the actual price of each contract, just as the
crack does. No free source in reach of this project has unadjusted CBOT soybean, meal and oil futures:
- the generic futures used for returns are back-adjusted;
- the EIA covers only energy.

A crush computed from back-adjusted prices would contain the accumulated roll gaps of three contracts and would
not be the crushing margin, so it is left out rather than done wrong. With contract-level settlements, for example
an export from a broker or Barchart, the code needs only new spread weights:
- board crush = 0.022 × meal ($/short ton) + 0.11 × oil (¢/lb) - beans (¢/bu), per bushel;
- the same tests and rules then apply.

Simon (1999) and Mitchell (2010) are the benchmarks to compare with.

## What this means for a portfolio manager (both parts)

1. **Treat a crack as a carry trade with event risk, not as a mean-reverting pair.** Its return came from the shape
   of the futures curves, and its risk comes from regime shifts: the WTI dislocation, the 2020 crash, the 2022
   diesel squeeze.
2. **Systematic z-score mean reversion on cracks is not an edge.** It was weak in 1992-2004 and has earned nothing
   since. Visible mean reversion in the quoted spread is mostly in the futures curve already.
3. **Measure the crack against the crude your refinery actually buys.** Against Brent the margin behaves far more
   regularly than against WTI.
4. **Do not use crack spreads to call crude.** Wide margins close through product prices.
5. **For ORLEN, compute the margin yourself instead of waiting for it.** Public US cracks give the next published
   value at the end of the period with half the error of the last published number, and the shares have moved
   when the number came out. Weigh it against the political risk that now caps what a high margin is worth to
   shareholders.

## Limitations

- **Sample end.** EIA futures prices end in April 2024, so the spread levels and the trading sample end there.
- **Contract 1 only.** The spread uses contract 1 of each market, and the mismatch window is handled by freezing
  signals rather than by using matched delivery months. Contract-level data would allow same-month spreads and a
  direct measure of curve carry.
- **Roll days left out.** Where the EIA lacks a price, a roll day has no P&L. This matters for the heating oil crack in
  1992-2004, where 99 of 3254 sessions are missing.
- **20 April 2020.** WTI settled at -$37.63. A roll-adjusted series cannot show that, so the file books the move of two
  days, from $18.27 to $10.01, on 21 April.
- **Stylized costs.** A crack traded as a single NYMEX spread instrument would cost less than three separate legs.
  Hurricane-related closures and the 2015 RBOB data error in the EIA series are not cleaned beyond the checks above.
- **Nominal prices.** The forecasts use nominal WTI futures. Baumeister et al. forecast the real price, which
  matters at long horizons.

## Corrections

**29 December 2026.** In the walk-forward version of the mean-reversion rule, every year was counted with the December
position of its own rule, even when another rule had been traded in that December. The position is now carried over New
Year, and a change to the new rule's position costs a trade. This changes 25 January sessions. The net Sharpe ratio goes
from -0.23 to -0.22 for gasoline and from -0.37 to -0.36 for the 3-2-1 crack, and stays at -0.28 for heating oil. The
conclusion is the same, and no other result changed.

**26 December 2026.** The seasonal rule changed its position on the last day of a month, inside the days on which trading
signals are frozen. It now waits for the first session after them, like the mean-reversion rule. Its net Sharpe ratio goes
from 0.21 to 0.14 for gasoline, from -0.33 to -0.24 for heating oil and from -0.22 to -0.15 for the 3-2-1 crack. The
conclusion is the same: the rule earns nothing reliable. No other result changed.

**25 December 2026.** Two errors in the P&L of the crack spreads are corrected. Roll days counted as zero returns,
because the futures file has none on those days. And the first session after a day without an EIA price was left out:
after US holidays on which Brent traded, and after gaps in the EIA series. The spread levels, the forecasts of crude
and the ORLEN part were not affected.

| Result | Before | Now |
|---|---:|---:|
| Long 3-2-1 crack, 2011-2024: $/bbl a year / Sharpe | 17.1 / 0.90 | 13.9 / 0.78 |
| Heating oil mean reversion, 1992-2004: net Sharpe / t | 0.93 / 2.8 | 0.53 / 1.8 |
| 3-2-1 mean reversion, 2018-2024: net Sharpe | 0.57 | -0.02 |
| Gasoline seasonal rule, 2011-2024: net Sharpe | -0.01 | 0.21 |

The earlier version called the 1992-2004 mean reversion an edge that had disappeared. After the correction it was
never a significant one.

## Usage

```bash
pip install -e ".[orlen]"   # or pip install -r requirements-lock.txt for the tested versions
crack download              # pinned roll-adjusted futures (EIA prices are in data/eia/)
crack run                   # all tables and figures in about 10 seconds; results/*.csv and results/summary.md
crack orlen                 # ORLEN refining margin nowcast; results/orlen/
crack orlen-download        # refresh FRED prices and ORLEN's workbook (--equity: ORLEN shares from Yahoo)
pytest
```

`crack run --cost-bp 5` changes the cost per leg.

| Module | Contents |
|---|---|
| `data.py` | EIA prices with checksums, roll-adjusted returns and the fill of their missing days, monthly averages |
| `calendar.py` | WTI expiry rule, roll days and delivery-month mismatch |
| `spreads.py` | spread definitions, unit roots, Johansen, half-lives, seasonal profile |
| `strategy.py` | P&L, sizing, costs, z-score and seasonal rules, walk-forward choice |
| `forecast.py` | Verleger forecasts, Pesaran-Timmermann, which leg adjusts |
| `report.py` | tables, figures, summary |
| `orlen/sources.py` | ORLEN workbook extraction and download, FRED spot prices, Yahoo share prices |
| `orlen/model.py` | cracks from daily prices, change-based nowcast, accuracy and Diebold-Mariano, formula breaks, CEE check |
| `orlen/equity.py` | ORLEN's excess return and the margin surprise, publication window, long/short strategy |
| `orlen/report.py` | `results/orlen`: tables, figure, summary |

## References

- Asche F., Gjølberg O., Völker T. (2003), Price relationships in the petroleum market: an analysis of crude oil and
  refined product prices, Energy Economics 25(3), 289-301.
- Baumeister C., Kilian L., Zhou X. (2018), Are product spreads useful for forecasting oil prices? An empirical
  evaluation of the Verleger hypothesis, Macroeconomic Dynamics 22(3), 562-580.
- Büyükşahin B., Lee T. K., Moser J. T., Robe M. A. (2013), Physical markets, paper markets and the WTI-Brent
  spread, The Energy Journal 34(3), 129-152.
- Clark T., West K. (2007), Approximately normal tests for equal predictive accuracy in nested models, Journal of
  Econometrics 138(1), 291-311.
- Driesprong G., Jacobsen B., Maat B. (2008), Striking oil: another puzzle?, Journal of Financial Economics 89(2),
  307-327.
- Dunis C., Laws J., Evans B. (2006), Modelling and trading the gasoline crack spread: a non-linear story,
  Derivatives Use, Trading & Regulation 12, 126-145.
- Ederington L. H., Fernando C. S., Hoelscher S. A., Lee T. K., Linn S. C. (2019), A review of the evidence on the
  relation between crude oil prices and petroleum product prices, Journal of Commodity Markets 13, 1-15.
- Gatev E., Goetzmann W., Rouwenhorst K. G. (2006), Pairs trading: performance of a relative-value arbitrage rule,
  Review of Financial Studies 19(3), 797-827.
- Girma P. B., Paulson A. S. (1998), Seasonality in petroleum futures spreads, Journal of Futures Markets 18(5),
  581-598.
- Girma P. B., Paulson A. S. (1999), Risk arbitrage opportunities in petroleum futures spreads, Journal of Futures
  Markets 19(8), 931-955.
- Gorton G. B., Hayashi F., Rouwenhorst K. G. (2013), The fundamentals of commodity futures returns, Review of
  Finance 17(1), 35-105.
- Haigh M. S., Holt M. T. (2002), Crack spread hedging: accounting for time-varying volatility spillovers in the
  energy futures markets, Journal of Applied Econometrics 17(3), 269-289.
- Ho S. W. (2023), Is there smart money? How information in the commodity futures market is priced into the cross
  section of stock returns with delay, Journal of Financial and Quantitative Analysis, published online 31 January
  2023.
- Hong H., Stein J. C. (1999), A unified theory of underreaction, momentum trading, and overreaction in asset
  markets, Journal of Finance 54(6), 2143-2184.
- Karathanasopoulos A., Dunis C., Khalil S. (2016), Modelling, forecasting and trading with a new sliding window
  approach: the crack spread example, Quantitative Finance 16(12), 1875-1886.
- Krauss C. (2017), Statistical arbitrage pairs trading strategies: review and outlook, Journal of Economic Surveys
  31(2), 513-545.
- Mitchell J. B. (2010), Soybean futures crush spread arbitrage: trading strategies and market efficiency, Journal
  of Risk and Financial Management 3(1), 63-96.
- Pesaran M. H., Timmermann A. (1992), A simple nonparametric test of predictive performance, Journal of Business
  and Economic Statistics 10(4), 461-465.
- Población J., Serna G. (2016), Is the refining margin stationary?, International Review of Economics and Finance
  44, 169-186.
- Carver R., pysystemtrade (GitHub), contract prices used to check the roll-day returns.
- Sepp A., TrendFollowingSystems (GitHub), source of the roll-adjusted futures returns.
- Simon D. P. (1999), The soybean crush spread: empirical evidence and trading strategies, Journal of Futures
  Markets 19(3), 271-289.
- U.S. Energy Information Administration, daily NYMEX futures and spot prices.
- Valcarcel V. J., Vivian A. J., Wohar M. E. (2017), Predictability and underreaction in industry-level returns:
  evidence from commodity markets, Journal of Commodity Markets 6, 1-15.
- Wang Y., Wu C. (2012), What can we learn from the history of gasoline crack spreads? Long memory, structural
  breaks and modeling implications, Economic Modelling 29(2), 349-360.
