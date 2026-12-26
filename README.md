# refining-margins

Can free public prices estimate ORLEN's refining margin now that ORLEN no longer publishes it monthly? And are NYMEX
crack spreads a source of returns, or a forecast of crude?

**Answer: ORLEN's margin can be nowcast from free US product prices with half the error of waiting for the published
number, and ORLEN's shares have moved when that number came out. Crack spreads paid as a carry trade, not as a
mean-reverting pair, and they do not forecast crude.** A mean-reversion rule earned little before 2005 and nothing
since, the gasoline seasonal is already in the futures curve, and wide product margins close through product prices.

## Key results

ORLEN: out of sample 2014-2025, US Gulf Coast cracks, USD/bbl. Cracks: daily NYMEX WTI, RBOB and heating oil/ULSD,
1983 to April 2024.

| Measure | Result |
|---|---|
| ORLEN margin, monthly RMSE: nowcast / last published value | **1.72** / 3.44 (DM t = 2.60), direction right 81 % |
| ORLEN margin, quarterly RMSE: nowcast / last published value | **1.59** / 4.28 (DM t = 1.67), direction right 77 % |
| ORLEN excess return over MSCI Poland in the first 6 trading days, per USD/bbl of nowcast surprise | +0.39 % (t = 5.6), 2011-2025 |
| Long 3-2-1 crack, 2011-2024 | about $14/bbl a year, Sharpe 0.78, 91 % of it roll yield |
| Heating oil crack z-score mean reversion, net Sharpe: 1992-2004 / the two decades after | 0.53 (t = 1.8) / -0.10 and -0.30 |
| Seasonal rule, net Sharpe: gasoline / heating oil / 3-2-1 crack | 0.14 (t = 0.5) / -0.24 / -0.15 |
| Spread models forecasting WTI at 1-24 months, against no change | mean squared error 2-30 % higher |

Cracks are slow, regime-dependent margins: half-lives of 3 to 6 months since 2005, and the WTI-based 3-2-1 looks
non-stationary only because of the 2011-2014 WTI discount. ORLEN's new quarterly CEE indicator has three published
quarters, too few to test; the nowcast for 2026 Q4 is 21.9 USD/bbl (Gulf Coast) and 20.3 (New York Harbor). Politics
now sits between the margin and the shareholder: price caps and a proposed 60 % levy on excess revenue in 2026.

![ORLEN refining margin, published values and nowcasts](results/orlen/orlen_nowcast.png)

*ORLEN's published margin and its nowcast from US Gulf Coast cracks at each quarter end.*

![Crack spreads: mean reversion rule against holding the crack](results/trading.png)

*The z-score mean-reversion rule on each crack, against holding the 3-2-1 crack long (dashed).*

## How it was done

- **ORLEN nowcast:** the last published margin plus estimated betas times the change in average Gulf Coast gasoline
  and diesel cracks and Brent (EIA via FRED); betas from an expanding regression on past data only; a model in
  changes, robust to ORLEN's 2022 formula change.
- **Cracks:** contract-1 levels from the EIA with P&L from roll-adjusted generic futures, whose missing roll days are
  filled from the EIA's contracts 1 and 2; days when WTI is a month further out than the products are flagged and
  signals frozen.
- **Tests:** unit roots, Johansen and half-lives; z-score and seasonal rules out of sample after costs, with a
  walk-forward choice; Verleger forecasts with Pesaran-Timmermann, and which leg closes a wide spread.

## More

- [DETAILS.md](DETAILS.md): how to install and run it, both parts in full, literature, data, design, every result,
  what it means for a portfolio manager, limitations, the module map and references
- [results/orlen/summary.md](results/orlen/summary.md) and `results/summary.md`: all tables

## Data and licence

EIA and FRED prices are public domain and stored in `data/eia/` and `data/fred/` with checksums; the EIA stopped
publishing futures prices in April 2024, which ends the crack sample. ORLEN's public macro-data workbook is extracted
to `data/orlen/`. Roll-adjusted futures come from Artur Sepp's
[TrendFollowingSystems](https://github.com/ArturSepp/TrendFollowingSystems) at a pinned commit. ORLEN and MSCI Poland
share prices from Yahoo Finance are not redistributed (`crack orlen-download --equity`). Code: MIT.
