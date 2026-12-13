"""Question 1: three composite indices and world ranks."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from Dataprep import OWN, FOCUS

cs = pd.read_csv("Data/cross_section.csv", index_col=0)

goal = {  # indicator: (min, max); u5mr is reversed by its goalposts
    "gdppc_ppp": (np.log(100), np.log(75000)), "life_exp": (20, 85), "u5mr": (200, 0),
    "ter_gross": (0, 100), "internet": (0, 100), "lfp_female": (0, 100)}
sc = pd.DataFrame(index=cs.index)
for k, (lo, hi) in goal.items():
    x = np.log(cs[k]) if k == "gdppc_ppp" else cs[k]
    sc[k] = ((x - lo) / (hi - lo)).clip(0, 1)

five = list(goal)[:5]
sc["I1"] = sc[five].mean(axis=1)
sc["I2"] = np.exp(np.log(sc[five].clip(lower=1e-12)).mean(axis=1)) * (sc[five] > 0).all(axis=1)
sc["I3"] = sc[list(goal)].mean(axis=1)
rk = sc[["I1", "I2", "I3"]].rank(ascending=False, method="min").astype(int)
sc.to_csv("Data/scores.csv")

mine = rk.loc[OWN].copy()
mine.insert(0, "country", cs.loc[OWN, "country"])
print("World ranks out of", len(cs))
print(mine.to_string())
print("\nFocus country (%s): I1 = %d, I2 = %d, I3 = %d" % ((FOCUS,) + tuple(rk.loc[FOCUS])))
print("Mean absolute rank change, I1 to I2: %.2f" % (rk.loc[OWN, "I2"] - rk.loc[OWN, "I1"]).abs().mean())
print("Mean absolute rank change, I1 to I3: %.2f" % (rk.loc[OWN, "I3"] - rk.loc[OWN, "I1"]).abs().mean())
print("All 137 countries, mean abs change I1 to I2: %.2f, I1 to I3: %.2f" %
      ((rk.I2 - rk.I1).abs().mean(), (rk.I3 - rk.I1).abs().mean()))
rk.loc[OWN].to_csv("Data/q1_ranks.csv")

# Figure 1: slopegraph
fig, ax = plt.subplots(figsize=(8, 7))
cols = dict(zip(OWN, ["#c0392b", "#2c3e50", "#16a085", "#8e44ad", "#d68910", "#2e86c1"]))
x = [0, 1, 2]
for c in OWN:
    y = rk.loc[c, ["I1", "I2", "I3"]].values
    ax.plot(x, y, "-o", color=cols[c], lw=3 if c == FOCUS else 1.8, ms=6)
    ax.text(-0.05, y[0], "%s %d" % (cs.loc[c, "country"], y[0]), ha="right", va="center", color=cols[c], fontsize=9)
    ax.text(2.05, y[2], "%d %s" % (y[2], cs.loc[c, "country"]), ha="left", va="center", color=cols[c], fontsize=9)
ax.set_xticks(x, ["I1\narithmetic, 5", "I2\ngeometric, 5", "I3\narithmetic, 6"])
ax.invert_yaxis(); ax.set_xlim(-1.1, 3.1)
ax.set_ylabel("World rank (1 = highest, out of 137)")
ax.set_title("Figure 1. World ranks under three indices")
for s in ["top", "right", "bottom"]: ax.spines[s].set_visible(False)
ax.tick_params(bottom=False)
fig.tight_layout(); fig.savefig("Figures/Fig1_ranks.svg"); print("\nSaved Figures/Fig1_ranks.svg")
