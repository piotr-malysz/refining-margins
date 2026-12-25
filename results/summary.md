# Results

## Roll days without a return in the futures file, filled from the EIA's contracts 1 and 2

| Leg | from | roll days | no return in the file | filled | left out (no EIA price) | other days filled |
|---|---:|---:|---:|---:|---:|---:|
| cl | 1989-01-05 | 423 | 420 | 403 | 17 | 203 |
| rb | 2005-10-06 | 220 | 215 | 209 | 6 | 5 |
| ho | 1986-07-07 | 453 | 434 | 276 | 158 | 131 |

## Unit roots and half-lives (weekly)

| Crude | Spread | Period | weeks | mean $/bbl | sd | ADF | ADF p | KPSS | KPSS p | half-life (weeks) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| WTI | gasoline | 2005-2014 | 483 | 15.86 | 10.07 | -3.41 | 0.010 | 1.07 | 0.010 | 14.3 |
| WTI | gasoline | 2015-2024 | 484 | 19.35 | 9.19 | -3.70 | 0.004 | 0.85 | 0.010 | 11.6 |
| WTI | gasoline | all | 966 | 17.61 | 9.79 | -5.16 | 0.000 | 0.84 | 0.010 | 13.5 |
| WTI | heating_oil | 1986-2004 | 954 | 3.51 | 2.10 | -4.93 | 0.000 | 0.30 | 0.100 | 4.3 |
| WTI | heating_oil | 2005-2014 | 483 | 19.54 | 9.68 | -2.04 | 0.268 | 1.85 | 0.010 | 25.6 |
| WTI | heating_oil | 2015-2024 | 484 | 25.68 | 14.75 | -2.20 | 0.208 | 1.53 | 0.010 | 13.1 |
| WTI | heating_oil | all | 1959 | 13.08 | 13.16 | -2.37 | 0.149 | 4.50 | 0.010 | 31.7 |
| WTI | 321 | 2005-2014 | 482 | 17.08 | 9.02 | -2.88 | 0.047 | 1.54 | 0.010 | 18.2 |
| WTI | 321 | 2015-2024 | 484 | 21.46 | 9.73 | -2.06 | 0.260 | 1.38 | 0.010 | 14.4 |
| WTI | 321 | all | 965 | 19.28 | 9.63 | -2.90 | 0.046 | 1.22 | 0.010 | 17.0 |
| Brent | gasoline | 2005-2014 | 483 | 10.96 | 6.56 | -5.03 | 0.000 | 0.25 | 0.100 | 6.4 |
| Brent | gasoline | 2015-2024 | 484 | 15.18 | 8.81 | -3.88 | 0.002 | 0.69 | 0.014 | 10.0 |
| Brent | gasoline | all | 966 | 13.08 | 8.05 | -6.02 | 0.000 | 0.72 | 0.012 | 9.1 |
| Brent | heating_oil | 1986-2004 | 883 | 5.08 | 2.39 | -3.85 | 0.002 | 0.62 | 0.021 | 5.0 |
| Brent | heating_oil | 2005-2014 | 482 | 14.65 | 5.16 | -2.59 | 0.095 | 0.34 | 0.100 | 8.0 |
| Brent | heating_oil | 2015-2024 | 484 | 21.52 | 13.43 | -1.77 | 0.397 | 1.56 | 0.010 | 11.5 |
| Brent | heating_oil | all | 1886 | 11.89 | 10.16 | -2.65 | 0.083 | 3.79 | 0.010 | 19.3 |
| Brent | 321 | 2005-2014 | 481 | 12.17 | 4.44 | -4.99 | 0.000 | 0.26 | 0.100 | 4.9 |
| Brent | 321 | 2015-2024 | 484 | 17.29 | 8.81 | -2.03 | 0.274 | 1.32 | 0.010 | 11.8 |
| Brent | 321 | all | 964 | 14.74 | 7.44 | -3.20 | 0.020 | 1.36 | 0.010 | 10.7 |

## Johansen trace tests, log WTI, RBOB, heating oil (weekly)

| Period | weeks | trace r=0 | 5% crit | trace r<=1 | 5% crit | trace r<=2 | 5% crit | rank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2005-2014 | 483 | 52.96 | 29.80 | 20.22 | 15.49 | 4.27 | 3.84 | 3 |
| 2015-2024 | 484 | 61.45 | 29.80 | 28.90 | 15.49 | 3.13 | 3.84 | 2 |
| all | 966 | 84.80 | 29.80 | 26.14 | 15.49 | 7.22 | 3.84 | 3 |

## Seasonality: quoted level vs earned

| Spread | Month | level dev $/bbl | t | earned % | t |
|---|---:|---:|---:|---:|---:|
| gasoline | 1 | -4.30 | -5.38 | 0.36 | 0.22 |
| gasoline | 2 | -2.18 | -2.57 | 1.90 | 1.22 |
| gasoline | 3 | 4.48 | 4.78 | 1.44 | 0.74 |
| gasoline | 4 | 5.13 | 7.80 | 3.23 | 1.53 |
| gasoline | 5 | 6.36 | 5.16 | 3.04 | 1.88 |
| gasoline | 6 | 5.44 | 4.12 | -0.70 | -0.54 |
| gasoline | 7 | 4.17 | 4.06 | 2.15 | 1.31 |
| gasoline | 8 | 2.30 | 2.41 | 0.06 | 0.02 |
| gasoline | 9 | -3.63 | -3.12 | -1.24 | -0.50 |
| gasoline | 10 | -5.16 | -5.13 | 1.06 | 0.77 |
| gasoline | 11 | -6.00 | -6.86 | 2.87 | 2.40 |
| gasoline | 12 | -5.70 | -5.82 | 3.87 | 3.78 |
| heating_oil | 1 | 0.68 | 1.54 | -1.12 | -0.52 |
| heating_oil | 2 | 0.12 | 0.24 | 1.50 | 1.06 |
| heating_oil | 3 | -0.48 | -1.46 | 1.88 | 1.22 |
| heating_oil | 4 | -0.63 | -0.96 | 1.77 | 0.76 |
| heating_oil | 5 | -1.25 | -2.19 | -0.90 | -0.83 |
| heating_oil | 6 | -1.03 | -1.83 | 0.78 | 0.92 |
| heating_oil | 7 | -1.32 | -4.56 | 0.72 | 0.89 |
| heating_oil | 8 | 0.03 | 0.08 | 2.93 | 3.02 |
| heating_oil | 9 | 0.70 | 1.57 | -0.48 | -0.54 |
| heating_oil | 10 | 1.57 | 2.50 | 0.09 | 0.07 |
| heating_oil | 11 | 1.32 | 3.63 | 0.41 | 0.44 |
| heating_oil | 12 | 0.98 | 2.34 | 1.32 | 0.58 |
| 321 | 1 | -2.73 | -3.62 | 0.53 | 0.41 |
| 321 | 2 | -1.40 | -1.78 | 1.54 | 1.01 |
| 321 | 3 | 2.80 | 4.51 | 1.47 | 0.98 |
| 321 | 4 | 3.27 | 4.88 | 3.25 | 1.50 |
| 321 | 5 | 3.83 | 3.59 | 1.91 | 1.38 |
| 321 | 6 | 3.39 | 2.90 | -0.54 | -0.49 |
| 321 | 7 | 2.22 | 3.07 | 1.71 | 1.24 |
| 321 | 8 | 1.70 | 1.91 | 1.00 | 0.41 |
| 321 | 9 | -2.15 | -2.31 | -1.13 | -0.63 |
| 321 | 10 | -2.67 | -3.02 | 1.31 | 0.96 |
| 321 | 11 | -3.45 | -5.60 | 1.91 | 1.80 |
| 321 | 12 | -3.73 | -4.49 | 2.26 | 2.66 |

## Which leg closes a wide spread (full sample, Newey-West t)

| Spread | months | crude | t | product | t | spread | t | futures P&L | t | n |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| heating oil | 1 | -0.00 | -0.07 | -0.12 | -3.63 | -0.12 | -2.87 | -0.08 | -1.48 | 459 |
| heating oil | 3 | 0.00 | 0.00 | -0.31 | -3.49 | -0.31 | -4.57 | -0.13 | -1.22 | 457 |
| heating oil | 6 | -0.12 | -0.64 | -0.57 | -3.68 | -0.45 | -5.34 | -0.21 | -1.15 | 454 |
| heating oil | 12 | -0.17 | -0.54 | -0.61 | -2.15 | -0.44 | -5.72 | -0.34 | -1.10 | 448 |
| heating oil | 24 | -0.13 | -0.21 | -0.58 | -0.99 | -0.46 | -4.85 | -0.06 | -0.11 | 436 |
| gasoline | 1 | 0.22 | 1.86 | 0.04 | 0.38 | -0.18 | -4.29 | -0.11 | -2.13 | 221 |
| gasoline | 3 | 0.42 | 1.52 | -0.13 | -0.45 | -0.55 | -6.08 | -0.23 | -1.88 | 219 |
| gasoline | 6 | 0.37 | 0.94 | -0.51 | -1.19 | -0.87 | -6.98 | -0.32 | -1.46 | 216 |
| gasoline | 12 | 0.82 | 1.59 | 0.33 | 0.64 | -0.49 | -6.99 | -0.20 | -0.84 | 210 |
| gasoline | 24 | 0.93 | 1.74 | 0.32 | 0.57 | -0.61 | -5.64 | -0.23 | -0.60 | 198 |

## Do product spreads forecast WTI? (out of sample)

| months | Model | from | n | MSFE vs no change | CW t | CW p | sign hit | PT p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | heating oil spread | 1995-01 | 351 | 1.021 | -0.97 | 0.834 | 50.4% | 0.617 |
| 1 | heating oil spread, rolling 10y | 1995-01 | 351 | 1.054 | -1.66 | 0.952 | 48.4% | 0.715 |
| 1 | both spreads | 2012-01 | 147 | 1.022 | 0.49 | 0.313 | 51.0% | 0.465 |
| 1 | both spreads, rolling 10y | 2012-01 | 147 | 1.054 | -0.18 | 0.572 | 47.6% | 0.704 |
| 3 | heating oil spread | 1995-01 | 349 | 1.031 | -1.65 | 0.950 | 49.9% | 0.989 |
| 3 | heating oil spread, rolling 10y | 1995-01 | 349 | 1.097 | -1.79 | 0.963 | 49.0% | 0.864 |
| 3 | both spreads | 2012-01 | 145 | 1.044 | -0.17 | 0.566 | 51.0% | 0.543 |
| 3 | both spreads, rolling 10y | 2012-01 | 145 | 1.118 | -0.81 | 0.790 | 44.1% | 0.955 |
| 6 | heating oil spread | 1995-01 | 346 | 1.037 | -1.09 | 0.863 | 51.7% | 0.982 |
| 6 | heating oil spread, rolling 10y | 1995-01 | 346 | 1.115 | -1.86 | 0.968 | 46.5% | 0.988 |
| 6 | both spreads | 2012-01 | 142 | 1.124 | -1.51 | 0.935 | 45.8% | 0.941 |
| 6 | both spreads, rolling 10y | 2012-01 | 142 | 1.186 | -2.23 | 0.987 | 38.7% | 0.999 |
| 12 | heating oil spread | 1995-01 | 340 | 1.073 | -0.99 | 0.839 | 51.5% | 0.990 |
| 12 | heating oil spread, rolling 10y | 1995-01 | 340 | 1.159 | -1.55 | 0.939 | 47.6% | 0.972 |
| 12 | both spreads | 2012-01 | 136 | 1.147 | -0.28 | 0.610 | 50.0% | 0.522 |
| 12 | both spreads, rolling 10y | 2012-01 | 136 | 1.232 | -1.24 | 0.893 | 44.9% | 0.891 |
| 24 | heating oil spread | 1995-01 | 328 | 1.056 | -0.28 | 0.609 | 53.0% | 0.923 |
| 24 | heating oil spread, rolling 10y | 1995-01 | 328 | 1.103 | -0.04 | 0.517 | 49.4% | 0.942 |
| 24 | both spreads | 2012-01 | 124 | 1.302 | -1.98 | 0.976 | 28.2% | 1.000 |
| 24 | both spreads, rolling 10y | 2012-01 | 124 | 1.301 | -1.87 | 0.969 | 26.6% | 1.000 |

## Where buying the spread earned its return ($/bbl per year)

| Spread | Period | years | P&L | quoted spread change | roll yield |
|---|---:|---:|---:|---:|---:|
| gasoline | all | 13.3 | 14.90 | 1.40 | 13.51 |
| gasoline | 2011-2017 | 7.0 | 17.20 | 0.55 | 16.65 |
| gasoline | 2018-2024 | 6.3 | 12.35 | 2.35 | 10.01 |
| heating_oil | all | 31.8 | 4.89 | 0.88 | 4.01 |
| heating_oil | 1992-2004 | 12.5 | 0.82 | 0.67 | 0.14 |
| heating_oil | 2005-2014 | 10.0 | 1.48 | 1.44 | 0.04 |
| heating_oil | 2015-2024 | 9.3 | 14.05 | 0.57 | 13.48 |
| 321 | all | 13.3 | 13.94 | 1.29 | 12.66 |
| 321 | 2011-2017 | 7.0 | 14.19 | 0.88 | 13.31 |
| 321 | 2018-2024 | 6.3 | 13.67 | 1.74 | 11.93 |

## Trading

| Spread | Strategy | Period | SR net | SR gross | t | ann. return | ann. vol | max DD @10% | in market | trades/yr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gasoline | mean reversion (L=60, k=2, deseasonalized) | all | 0.01 | 0.05 | 0.02 | 0.1% | 8.9% | -32.5% | 45.0% | 3.5 |
| gasoline | mean reversion (L=60, k=2, deseasonalized) | 2011-2017 | -0.12 | -0.08 | -0.28 | -1.2% | 9.4% | -31.1% | 49.5% | 3.6 |
| gasoline | mean reversion (L=60, k=2, deseasonalized) | 2018-2024 | 0.17 | 0.21 | 0.42 | 1.4% | 8.3% | -22.0% | 40.1% | 3.5 |
| gasoline | mean reversion (L=60, k=2, deseasonalized) | all, without Mar-May 2020 | 0.06 | 0.10 | 0.21 | 0.5% | 8.2% | -34.6% | 44.9% | 3.5 |
| gasoline | seasonal rule | all | 0.21 | 0.26 | 0.79 | 2.7% | 12.7% | -28.2% | 100.0% | 2.6 |
| gasoline | seasonal rule | 2011-2017 | -0.08 | -0.04 | -0.22 | -1.1% | 12.9% | -27.7% | 100.0% | 2.1 |
| gasoline | seasonal rule | 2018-2024 | 0.56 | 0.60 | 1.43 | 6.9% | 12.4% | -21.5% | 100.0% | 3.3 |
| gasoline | seasonal rule | all, without Mar-May 2020 | 0.32 | 0.37 | 1.20 | 3.8% | 11.6% | -30.5% | 100.0% | 2.7 |
| gasoline | mean reversion, walk-forward choice | all | -0.23 | -0.18 | -0.81 | -2.1% | 9.4% | -49.1% | 60.0% | 4.1 |
| gasoline | mean reversion, walk-forward choice | 2011-2017 | -0.33 | -0.29 | -0.86 | -2.8% | 8.4% | -32.8% | 57.3% | 3.1 |
| gasoline | mean reversion, walk-forward choice | 2018-2024 | -0.13 | -0.08 | -0.33 | -1.4% | 10.4% | -32.2% | 63.0% | 5.2 |
| gasoline | mean reversion, walk-forward choice | all, without Mar-May 2020 | -0.19 | -0.14 | -0.69 | -1.7% | 8.9% | -47.3% | 60.1% | 4.1 |
| gasoline | buy and hold the spread | all | 0.74 | 0.74 | 2.75 | 20.5% | 27.9% | -15.7% |  |  |
| gasoline | buy and hold the spread | 2011-2017 | 0.84 | 0.84 | 2.21 | 22.5% | 26.9% | -10.8% |  |  |
| gasoline | buy and hold the spread | 2018-2024 | 0.63 | 0.63 | 1.67 | 18.4% | 28.9% | -15.1% |  |  |
| heating_oil | mean reversion (L=60, k=2, deseasonalized) | all | 0.03 | 0.07 | 0.15 | 0.3% | 11.4% | -58.7% | 48.0% | 3.4 |
| heating_oil | mean reversion (L=60, k=2, deseasonalized) | 1992-2004 | 0.53 | 0.58 | 1.84 | 5.0% | 9.4% | -19.7% | 47.4% | 3.4 |
| heating_oil | mean reversion (L=60, k=2, deseasonalized) | 2005-2014 | -0.10 | -0.04 | -0.34 | -0.9% | 9.0% | -38.9% | 48.2% | 3.3 |
| heating_oil | mean reversion (L=60, k=2, deseasonalized) | 2015-2024 | -0.30 | -0.27 | -0.90 | -4.7% | 15.5% | -43.3% | 48.7% | 3.4 |
| heating_oil | mean reversion (L=60, k=2, deseasonalized) | all, without Mar-May 2020 | 0.01 | 0.05 | 0.05 | 0.1% | 11.4% | -60.8% | 48.2% | 3.4 |
| heating_oil | seasonal rule | all | -0.33 | -0.27 | -1.83 | -4.5% | 13.6% | -78.4% | 100.0% | 4.3 |
| heating_oil | seasonal rule | 1992-2004 | 0.01 | 0.07 | 0.02 | 0.1% | 13.1% | -37.2% | 100.0% | 3.6 |
| heating_oil | seasonal rule | 2005-2014 | -0.50 | -0.42 | -1.62 | -5.8% | 11.7% | -49.3% | 100.0% | 4.4 |
| heating_oil | seasonal rule | 2015-2024 | -0.58 | -0.52 | -1.69 | -9.2% | 16.0% | -50.2% | 100.0% | 5.5 |
| heating_oil | seasonal rule | all, without Mar-May 2020 | -0.37 | -0.31 | -2.05 | -5.0% | 13.5% | -80.9% | 100.0% | 4.4 |
| heating_oil | mean reversion, walk-forward choice | all | -0.28 | -0.24 | -1.46 | -3.6% | 13.0% | -69.8% | 60.0% | 3.8 |
| heating_oil | mean reversion, walk-forward choice | 1992-2004 | -0.11 | -0.07 | -0.33 | -1.2% | 11.6% | -27.0% | 54.7% | 2.5 |
| heating_oil | mean reversion, walk-forward choice | 2005-2014 | -0.16 | -0.09 | -0.49 | -1.5% | 9.3% | -39.9% | 63.6% | 4.4 |
| heating_oil | mean reversion, walk-forward choice | 2015-2024 | -0.51 | -0.47 | -1.47 | -8.7% | 17.1% | -49.0% | 62.3% | 4.6 |
| heating_oil | mean reversion, walk-forward choice | all, without Mar-May 2020 | -0.30 | -0.25 | -1.52 | -3.8% | 12.9% | -71.0% | 59.7% | 3.8 |
| heating_oil | buy and hold the spread | all | 0.29 | 0.29 | 1.60 | 7.7% | 26.6% | -23.7% |  |  |
| heating_oil | buy and hold the spread | 1992-2004 | 0.16 | 0.16 | 0.53 | 3.7% | 23.6% | -26.4% |  |  |
| heating_oil | buy and hold the spread | 2005-2014 | 0.11 | 0.11 | 0.36 | 2.2% | 19.7% | -29.9% |  |  |
| heating_oil | buy and hold the spread | 2015-2024 | 0.53 | 0.53 | 1.62 | 18.9% | 35.5% | -14.6% |  |  |
| 321 | mean reversion (L=60, k=2, deseasonalized) | all | -0.09 | -0.04 | -0.30 | -0.9% | 10.0% | -38.0% | 47.6% | 3.7 |
| 321 | mean reversion (L=60, k=2, deseasonalized) | 2011-2017 | -0.16 | -0.11 | -0.36 | -1.5% | 9.6% | -29.1% | 50.9% | 3.9 |
| 321 | mean reversion (L=60, k=2, deseasonalized) | 2018-2024 | -0.02 | 0.02 | -0.05 | -0.2% | 10.5% | -33.3% | 44.0% | 3.7 |
| 321 | mean reversion (L=60, k=2, deseasonalized) | all, without Mar-May 2020 | -0.09 | -0.04 | -0.28 | -0.8% | 9.7% | -38.3% | 47.7% | 3.6 |
| 321 | seasonal rule | all | -0.22 | -0.16 | -0.80 | -2.8% | 12.5% | -52.8% | 100.0% | 4.1 |
| 321 | seasonal rule | 2011-2017 | -0.77 | -0.71 | -1.89 | -8.7% | 11.3% | -48.6% | 100.0% | 3.6 |
| 321 | seasonal rule | 2018-2024 | 0.28 | 0.34 | 0.72 | 3.8% | 13.6% | -27.2% | 100.0% | 4.9 |
| 321 | seasonal rule | all, without Mar-May 2020 | -0.12 | -0.06 | -0.43 | -1.4% | 11.2% | -49.5% | 100.0% | 4.2 |
| 321 | mean reversion, walk-forward choice | all | -0.37 | -0.32 | -1.27 | -4.5% | 12.2% | -52.7% | 60.1% | 3.5 |
| 321 | mean reversion, walk-forward choice | 2011-2017 | -0.40 | -0.36 | -1.01 | -4.8% | 11.8% | -36.3% | 67.3% | 3.0 |
| 321 | mean reversion, walk-forward choice | 2018-2024 | -0.33 | -0.29 | -0.79 | -4.1% | 12.6% | -35.6% | 52.1% | 4.1 |
| 321 | mean reversion, walk-forward choice | all, without Mar-May 2020 | -0.36 | -0.31 | -1.21 | -4.1% | 11.4% | -52.4% | 60.2% | 3.6 |
| 321 | buy and hold the spread | all | 0.78 | 0.78 | 2.90 | 18.9% | 24.2% | -12.8% |  |  |
| 321 | buy and hold the spread | 2011-2017 | 0.87 | 0.87 | 2.32 | 18.9% | 21.7% | -11.7% |  |  |
| 321 | buy and hold the spread | 2018-2024 | 0.71 | 0.71 | 1.82 | 19.0% | 26.7% | -11.6% |  |  |

## Trading: alpha against buy and hold, long and short legs

| Spread | Strategy | alpha/yr | t | beta | long | short | SR long legs | SR short legs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gasoline | mean reversion (L=60, k=2, deseasonalized) | 1.1% | 0.41 | -0.05 | 22.6% | 22.4% | 0.41 | -0.25 |
| gasoline | seasonal rule | 1.3% | 0.38 | 0.07 | 60.2% | 39.8% | 0.63 | -0.36 |
| gasoline | mean reversion, walk-forward choice | -1.1% | -0.39 | -0.05 | 30.4% | 29.5% | 0.28 | -0.44 |
| heating_oil | mean reversion (L=60, k=2, deseasonalized) | 1.9% | 1.12 | -0.21 | 20.2% | 27.8% | 0.39 | -0.09 |
| heating_oil | seasonal rule | -3.1% | -1.40 | -0.18 | 49.1% | 50.9% | 0.07 | -0.36 |
| heating_oil | mean reversion, walk-forward choice | -1.8% | -0.90 | -0.25 | 29.0% | 31.0% | 0.03 | -0.27 |
| 321 | mean reversion (L=60, k=2, deseasonalized) | 1.3% | 0.50 | -0.12 | 23.5% | 24.1% | 0.66 | -0.45 |
| 321 | seasonal rule | -4.4% | -1.31 | 0.09 | 58.7% | 41.3% | 0.41 | -0.75 |
| 321 | mean reversion, walk-forward choice | -1.7% | -0.53 | -0.14 | 26.5% | 33.6% | 0.26 | -0.55 |

## Trading: rule grid

| Spread | lookback | entry | deseasonalized | SR net | SR gross | trades/yr |
|---|---:|---:|---:|---:|---:|---:|
| gasoline | 20 | 1.0 | False | -0.02 | 0.06 | 12.6 |
| gasoline | 20 | 1.0 | True | -0.04 | 0.05 | 13.2 |
| gasoline | 20 | 1.5 | False | 0.10 | 0.18 | 9.3 |
| gasoline | 20 | 1.5 | True | 0.18 | 0.26 | 10.5 |
| gasoline | 20 | 2.0 | False | 0.38 | 0.45 | 7.2 |
| gasoline | 20 | 2.0 | True | 0.14 | 0.20 | 6.3 |
| gasoline | 60 | 1.0 | False | 0.03 | 0.08 | 5.5 |
| gasoline | 60 | 1.0 | True | 0.09 | 0.15 | 6.3 |
| gasoline | 60 | 1.5 | False | 0.15 | 0.20 | 4.5 |
| gasoline | 60 | 1.5 | True | 0.09 | 0.14 | 5.1 |
| gasoline | 60 | 2.0 | False | 0.06 | 0.10 | 3.2 |
| gasoline | 60 | 2.0 | True | 0.01 | 0.05 | 3.5 |
| gasoline | 120 | 1.0 | False | 0.02 | 0.06 | 3.5 |
| gasoline | 120 | 1.0 | True | 0.14 | 0.19 | 4.1 |
| gasoline | 120 | 1.5 | False | 0.15 | 0.19 | 2.6 |
| gasoline | 120 | 1.5 | True | 0.08 | 0.12 | 3.0 |
| gasoline | 120 | 2.0 | False | 0.18 | 0.22 | 2.3 |
| gasoline | 120 | 2.0 | True | 0.14 | 0.18 | 2.1 |
| gasoline | 250 | 1.0 | False | 0.11 | 0.15 | 2.2 |
| gasoline | 250 | 1.0 | True | 0.15 | 0.19 | 2.8 |
| gasoline | 250 | 1.5 | False | 0.18 | 0.22 | 1.7 |
| gasoline | 250 | 1.5 | True | 0.30 | 0.33 | 1.7 |
| gasoline | 250 | 2.0 | False | -0.05 | -0.03 | 0.8 |
| gasoline | 250 | 2.0 | True | 0.07 | 0.09 | 1.0 |
| heating_oil | 20 | 1.0 | False | -0.14 | -0.03 | 11.4 |
| heating_oil | 20 | 1.0 | True | -0.09 | 0.01 | 11.3 |
| heating_oil | 20 | 1.5 | False | -0.08 | 0.00 | 8.8 |
| heating_oil | 20 | 1.5 | True | 0.01 | 0.10 | 8.6 |
| heating_oil | 20 | 2.0 | False | 0.08 | 0.15 | 5.8 |
| heating_oil | 20 | 2.0 | True | 0.04 | 0.11 | 5.5 |
| heating_oil | 60 | 1.0 | False | -0.14 | -0.07 | 5.5 |
| heating_oil | 60 | 1.0 | True | -0.24 | -0.18 | 5.2 |
| heating_oil | 60 | 1.5 | False | -0.10 | -0.05 | 4.1 |
| heating_oil | 60 | 1.5 | True | -0.07 | -0.02 | 4.4 |
| heating_oil | 60 | 2.0 | False | -0.03 | 0.01 | 3.1 |
| heating_oil | 60 | 2.0 | True | 0.03 | 0.07 | 3.4 |
| heating_oil | 120 | 1.0 | False | -0.09 | -0.04 | 3.4 |
| heating_oil | 120 | 1.0 | True | -0.11 | -0.06 | 3.7 |
| heating_oil | 120 | 1.5 | False | -0.06 | -0.01 | 2.7 |
| heating_oil | 120 | 1.5 | True | -0.05 | -0.00 | 2.8 |
| heating_oil | 120 | 2.0 | False | -0.14 | -0.10 | 1.8 |
| heating_oil | 120 | 2.0 | True | 0.05 | 0.08 | 2.1 |
| heating_oil | 250 | 1.0 | False | -0.14 | -0.10 | 2.3 |
| heating_oil | 250 | 1.0 | True | -0.16 | -0.12 | 2.4 |
| heating_oil | 250 | 1.5 | False | -0.22 | -0.19 | 1.4 |
| heating_oil | 250 | 1.5 | True | -0.17 | -0.14 | 1.5 |
| heating_oil | 250 | 2.0 | False | -0.26 | -0.23 | 0.9 |
| heating_oil | 250 | 2.0 | True | -0.20 | -0.17 | 1.1 |
| 321 | 20 | 1.0 | False | 0.04 | 0.15 | 13.1 |
| 321 | 20 | 1.0 | True | 0.10 | 0.21 | 12.8 |
| 321 | 20 | 1.5 | False | 0.11 | 0.20 | 9.9 |
| 321 | 20 | 1.5 | True | 0.19 | 0.29 | 10.2 |
| 321 | 20 | 2.0 | False | 0.19 | 0.26 | 6.8 |
| 321 | 20 | 2.0 | True | 0.41 | 0.48 | 6.6 |
| 321 | 60 | 1.0 | False | -0.03 | 0.03 | 6.1 |
| 321 | 60 | 1.0 | True | -0.11 | -0.04 | 6.3 |
| 321 | 60 | 1.5 | False | 0.08 | 0.14 | 5.2 |
| 321 | 60 | 1.5 | True | -0.12 | -0.07 | 4.7 |
| 321 | 60 | 2.0 | False | -0.08 | -0.03 | 3.3 |
| 321 | 60 | 2.0 | True | -0.09 | -0.04 | 3.7 |
| 321 | 120 | 1.0 | False | -0.08 | -0.02 | 4.1 |
| 321 | 120 | 1.0 | True | -0.02 | 0.03 | 3.7 |
| 321 | 120 | 1.5 | False | -0.15 | -0.11 | 2.6 |
| 321 | 120 | 1.5 | True | -0.03 | 0.01 | 2.8 |
| 321 | 120 | 2.0 | False | 0.03 | 0.07 | 2.2 |
| 321 | 120 | 2.0 | True | -0.18 | -0.15 | 1.8 |
| 321 | 250 | 1.0 | False | -0.11 | -0.07 | 2.6 |
| 321 | 250 | 1.0 | True | -0.18 | -0.14 | 2.2 |
| 321 | 250 | 1.5 | False | -0.09 | -0.05 | 1.7 |
| 321 | 250 | 1.5 | True | 0.01 | 0.05 | 1.6 |
| 321 | 250 | 2.0 | False | -0.26 | -0.23 | 1.0 |
| 321 | 250 | 2.0 | True | 0.09 | 0.12 | 1.2 |

## Trading: cost sensitivity (main rule)

| Spread | bp per leg | SR net |
|---|---:|---:|
| gasoline | 0 | 0.05 |
| gasoline | 2 | 0.01 |
| gasoline | 5 | -0.05 |
| gasoline | 10 | -0.15 |
| heating_oil | 0 | 0.07 |
| heating_oil | 2 | 0.03 |
| heating_oil | 5 | -0.04 |
| heating_oil | 10 | -0.15 |
| 321 | 0 | -0.04 |
| 321 | 2 | -0.09 |
| 321 | 5 | -0.16 |
| 321 | 10 | -0.27 |
