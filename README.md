ECO346 Assignment 2, Fall 2026, Section B

Registration number: FA24-BED-066
Name: Shaiza Butt

Countries: Morocco (MAR, focus), Luxembourg (LUX), Mauritius (MUS), El Salvador (SLV), Guatemala (GTM), and Pakistan (PAK) as the common benchmark.

Language: Python (pandas, numpy, scipy, statsmodels, matplotlib).

## Folder structure

- Scripts: Dataprep.py (loads the three course files from GitHub and builds the prepared data), Q1.py, Q2.py, Q3.py, Q4.py
- Data: prepared datasets written by Dataprep.py and Q1.py
- Figures: all figures as SVG
- README.md: this file

## How to run

Run the scripts from the repository root, in this order:

    python Scripts/Dataprep.py
    python Scripts/Q1.py
    python Scripts/Q2.py
    python Scripts/Q3.py
    python Scripts/Q4.py

Dataprep.py reads the raw files directly from the course repository and checks the two sample sizes: 137 countries in the cross-section (Questions 1 and 2) and 141 countries in the panel (Questions 3 and 4). Both checks pass.

## Question 1: Ranking the world three ways

![Figure 1](Figures/Fig1_ranks.svg)

World ranks out of 137 (1 = highest):

| Country | I1 | I2 | I3 |
|---|---|---|---|
| Morocco (focus) | 80 | 80 | 89 |
| Luxembourg | 55 | 84 | 53 |
| Mauritius | 85 | 83 | 80 |
| El Salvador | 97 | 96 | 97 |
| Guatemala | 104 | 100 | 105 |
| Pakistan | 116 | 117 | 128 |

Focus country, Morocco: I1 = 80, I2 = 80, I3 = 89.

Written answer:

For my six countries, changing the formula moved ranks more than changing the indicators, with an average absolute move of 6.2 places for I1 to I2 against 4.8 for I1 to I3. That result comes almost entirely from Luxembourg, which falls from 55 to 84 because the geometric mean punishes its low tertiary score (0.22) against scores near 1 elsewhere. Across all 137 countries the order reverses (2.5 against 4.4), and Morocco itself is unchanged under I2 but drops nine places under I3. Its women's participation score is only 0.20, and that indicator is almost uncorrelated with the other five, so it adds new information instead of repeating it. Caveat: a league table shows position, not distance. Ranks 80 and 85 can be far apart or nearly tied, and the order depends on the goalposts and the formula.

## Question 2: How the indicators move together

![Figure 2a](Figures/Fig2a_heatmap.svg)

![Figure 2b](Figures/Fig2b_profiles.svg)

Least correlated indicator: women's labor force participation (lfp_female). Its average absolute Spearman correlation with the other seven indicators is 0.04, and no single correlation exceeds 0.13 in absolute value. The next lowest is urban at 0.56.

Written answer:

(i) Women's labor force participation is the outlier. The other seven indicators form one block of development measures, with u5mr, fertility and life expectancy tied closely to income, while participation is near zero against all of them. An index that includes it is not a duplicate of the others: it adds a separate dimension, but it also mixes two different things into one number, so a country's I3 rank can move for reasons unrelated to income. (ii) Luxembourg departs from the pattern. It has the top income, life expectancy and internet scores, yet its tertiary score (0.22) is below the world median (0.53), although tertiary enrollment is strongly tied to income (rho 0.76). (iii) I chose small multiples. They make each country's shape easy to read against the dashed world median, but they make it hard to compare one indicator across countries, since the eye has to jump between panels.

## Question 3: One country, four views (Morocco)

![Figure 3](Figures/Fig3_morocco.svg)

Base year: 1950.

Average annual growth rate of GDP per capita, 1950 to 2022: 1.79 percent. This comes from 100 x (ln 8,400 - ln 2,319) / 72, using the Maddison values (2,319 in 1950 and 8,400 in 2022).

Written answer:

(i) Panel (b), the log axis, is truer. On a linear axis the curve bends upward even under steady growth, and equal vertical distances mean different percentage changes, so a slowdown at a high level looks like acceleration. On a log axis a constant growth rate is a straight line, and slope reads directly as growth. (ii) I chose 1950 because it is the first year of the sample, so the index reads as total growth since the start (Morocco ends near 362) and matches the growth rate I report. A later base year, such as a boom year, would shrink the index values before it and make earlier growth look smaller. Choosing a trough year would do the opposite. (iii) The centered moving average needs two years on each side, so it stops in 2020 and cannot show 2021 and 2022. The HP trend uses an end-point estimate that depends on only one side, so it keeps going but is less reliable there and can be revised when new data arrive. Through the 2020 dip the HP trend stays smooth and keeps rising.

## Question 4: Your countries among the world's trajectories

![Figure 4a](Figures/Fig4a_trajectories.svg)

![Figure 4b](Figures/Fig4b_event_time.svg)

![Figure 4c](Figures/Fig4c_sigma.svg)

Doubling years (first year with GDP per capita at least twice the 1950 value): Morocco 1998, Luxembourg 1984, Mauritius 1979, El Salvador 1997, Guatemala 2011, Pakistan 1983.

Focus country (Morocco) doubling year: 1998.

Standard deviation of log GDP per capita across the six countries (sample standard deviation, n minus 1): 1950 = 0.85, 2022 = 0.85. For all 141 countries: 0.94 in 1950 and 1.27 in 2022.

Written answer:

(i) My six countries did not converge: the spread was 0.85 in both 1950 and 2022. It was not flat in between, rising to about 1.01 around 2000 and then narrowing as Pakistan and Mauritius grew faster than the richer members. The world as a whole diverged, with the spread rising from 0.94 to 1.27. (ii) Figure 4a lines everyone up by calendar year, so it hides timing. Figure 4b lines the countries up by the moment each doubled its income, and shows that Mauritius got there in 1979 while Guatemala needed until 2011, and how fast each grew after that. (iii) Six countries is a hand-picked group, not a sample. One country can move the statistic, since Luxembourg sits far above the rest, so the result says little about convergence in general.

## Notes

- Ranks use the minimum method for ties, with rank 1 for the highest index value.
- Where a score is zero, the geometric mean I2 is zero.
- The Spearman heatmap orders indicators by average-linkage hierarchical clustering on 1 minus the correlation.
- Event time in Figure 4b starts at 1950 for any country whose doubling year is within ten years of 1950, and stops at 2022 when t + 25 runs past the data.
