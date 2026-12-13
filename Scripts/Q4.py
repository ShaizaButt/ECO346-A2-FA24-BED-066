"""Question 4: all trajectories, event time and sigma convergence."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from Dataprep import OWN, FOCUS

p = pd.read_csv("Data/panel.csv", index_col=0)
names = pd.read_csv("Data/cross_section.csv", index_col=0)["country"]
names = names.reindex(OWN).fillna(pd.Series({"LUX": "Luxembourg"}))  # LUX is in both files; fallback only
cols = dict(zip(OWN, ["#c0392b", "#2c3e50", "#16a085", "#8e44ad", "#d68910", "#2e86c1"]))
lp = np.log(p)

# Figure 4a
fig, ax = plt.subplots(figsize=(9, 6.5))
ax.plot(p, color="#cccccc", lw=0.6); ax.set_yscale("log")
end = p.loc[2022, OWN].sort_values()
pos, last = {}, 0
for c, v in end.items():  # nudge labels apart on the log axis
    pos[c] = max(np.log(v), last + 0.09); last = pos[c]
for c in OWN:
    ax.plot(p[c], color=cols[c], lw=2.6 if c == FOCUS else 1.8)
    ax.text(2023, np.exp(pos[c]), names[c], color=cols[c], va="center", fontsize=9)
ax.set_xlim(1950, 2038); ax.set_ylabel("GDP per capita (log axis)")
ax.set_title("Figure 4a. 141 countries, 1950-2022")
fig.tight_layout(); fig.savefig("Figures/Fig4a_trajectories.svg")

# Figure 4b: event time around the doubling year
dy = {c: p.index[(p[c] >= 2 * p.loc[1950, c]).values][0] for c in OWN}
fig, ax = plt.subplots(figsize=(8, 5.5))
for c in OWN:
    s = p[c]; t0 = dy[c]
    w = s.loc[max(t0 - 10, 1950): min(t0 + 25, 2022)]
    ax.plot(w.index - t0, 100 * w / s[t0], color=cols[c], lw=2.6 if c == FOCUS else 1.8,
            label="%s (%d)" % (names[c], t0))
ax.axvline(0, color="grey", lw=0.8); ax.axhline(100, color="grey", lw=0.8)
ax.set_xlabel("Years since doubling year (t = 0)"); ax.set_ylabel("GDP per capita, index (t = 0 is 100)")
ax.legend(title="Country (doubling year)", fontsize=8)
ax.set_title("Figure 4b. Event time: doubling of the 1950 level")
fig.tight_layout(); fig.savefig("Figures/Fig4b_event_time.svg")

# Figure 4c: sample standard deviation (n - 1) of log GDP per capita
s6, s141 = lp[OWN].std(axis=1), lp.std(axis=1)
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(s6, color="#c0392b", lw=2, label="Six countries")
ax.plot(s141, color="#2c3e50", lw=2, label="All 141 countries")
ax.set_ylim(0, None); ax.set_ylabel("Std. dev. of log GDP per capita"); ax.legend()
ax.set_title("Figure 4c. Sigma convergence")
fig.tight_layout(); fig.savefig("Figures/Fig4c_sigma.svg")

print("Doubling years (first year GDP per capita >= 2 x 1950 value):")
for c in OWN: print("  %-12s %d" % (names[c], dy[c]))
print("\nFocus country (%s) doubling year: %d" % (FOCUS, dy[FOCUS]))
print("\nStd. dev. of log GDP per capita (sample, n - 1)")
print("  %-6s %8s %8s" % ("Year", "Six", "All 141"))
for yr in [1950, 1975, 2000, 2022]: print("  %-6d %8.2f %8.2f" % (yr, s6[yr], s141[yr]))
print("\nSix countries: 1950 = %.2f, 2022 = %.2f" % (s6[1950], s6[2022]))
print("\nSaved Figures/Fig4a_trajectories.svg, Fig4b_event_time.svg, Fig4c_sigma.svg")
