"""Question 3: four views of Morocco's GDP per capita, 1950-2022."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from statsmodels.tsa.filters.hp_filter import hpfilter
from Dataprep import FOCUS

BASE = 1950  # first year of the sample; the index then reads as growth since 1950
y = pd.read_csv("Data/panel.csv", index_col=0)[FOCUS]
ly = np.log(y)
ma = ly.rolling(5, center=True).mean()   # undefined in the first and last two years
trend = pd.Series(hpfilter(ly, lamb=100)[1], index=y.index)

g = 100 * (ly[2022] - ly[1950]) / 72
print("Focus country: %s, GDP per capita 1950 = %.0f, 2022 = %.0f" % (FOCUS, y[1950], y[2022]))
print("Base year: %d" % BASE)
print("Average annual growth 1950-2022: %.2f percent" % g)
print("\nLast five years, log GDP per capita:")
print(pd.DataFrame({"log_y": ly, "MA5": ma, "HP": trend}).loc[2018:2022].round(4).to_string())

fig, ax = plt.subplots(2, 2, figsize=(10, 7))
ax[0, 0].plot(y); ax[0, 0].set_title("(a) Level, linear axis")
ax[0, 1].plot(y); ax[0, 1].set_yscale("log"); ax[0, 1].set_title("(b) Level, log axis")
ax[1, 0].plot(100 * y / y[BASE]); ax[1, 0].axhline(100, color="grey", lw=0.8)
ax[1, 0].set_title("(c) Index, %d = 100" % BASE)
ax[1, 1].plot(ly, color="grey", lw=1, label="log GDP per capita")
ax[1, 1].plot(ma, color="#2e86c1", label="Centered 5-year MA")
ax[1, 1].plot(trend, color="#c0392b", label="HP trend (lambda = 100)")
ax[1, 1].legend(fontsize=8); ax[1, 1].set_title("(d) Log GDP per capita, MA and HP trend")
fig.suptitle("Figure 3. Morocco, GDP per capita (2011 international dollars), 1950-2022")
fig.tight_layout(); fig.savefig("Figures/Fig3_morocco.svg")
print("\nSaved Figures/Fig3_morocco.svg")
