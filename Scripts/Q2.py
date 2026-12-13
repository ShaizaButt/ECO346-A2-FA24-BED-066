"""Question 2: Spearman heatmap and country profiles."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import squareform
from Dataprep import OWN, FOCUS

cs = pd.read_csv("Data/cross_section.csv", index_col=0)
sc = pd.read_csv("Data/scores.csv", index_col=0)

x = cs.drop(columns="country").copy()
x["gdppc_ppp"] = np.log(x["gdppc_ppp"])
x = x.rename(columns={"gdppc_ppp": "ln_gdppc_ppp"})
rho = x.corr(method="spearman")

order = leaves_list(linkage(squareform(1 - rho.values, checks=False), "average"))
rho = rho.iloc[order, order]

off = (rho.abs().sum() - 1) / (len(rho) - 1)
print("Spearman correlations (clustered order):")
print(rho.round(2).to_string())
print("\nMean absolute correlation with the other seven indicators:")
print(off.sort_values().round(3).to_string())
print("\nLeast correlated indicator:", off.idxmin())

# Figure 2a
fig, ax = plt.subplots(figsize=(7.5, 6.5))
im = ax.imshow(rho, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(8), rho.columns, rotation=45, ha="right"); ax.set_yticks(range(8), rho.index)
for i in range(8):
    for j in range(8):
        v = rho.values[i, j]
        ax.text(j, i, "%.2f" % v, ha="center", va="center", fontsize=8, color="white" if abs(v) > 0.6 else "black")
fig.colorbar(im, ax=ax, shrink=0.8, label="Spearman rho")
ax.set_title("Figure 2a. Rank correlations across 137 countries")
fig.tight_layout(); fig.savefig("Figures/Fig2a_heatmap.svg")

# Figure 2b: small multiples, dashed line = world median score
six = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross", "internet", "lfp_female"]
lab = ["GDP", "Life exp", "U5 mort", "Tertiary", "Internet", "Women LFP"]
med = sc[six].median()
fig, axs = plt.subplots(2, 3, figsize=(10, 6), sharey=True)
for ax, c in zip(axs.flat, OWN):
    ax.bar(lab, sc.loc[c, six], color="#c0392b" if c == FOCUS else "#5d6d7e")
    ax.plot(lab, med, "k--", lw=1, marker="_")
    ax.set_title(cs.loc[c, "country"], fontsize=10); ax.set_ylim(0, 1)
    ax.tick_params(axis="x", rotation=60, labelsize=8)
fig.suptitle("Figure 2b. Goalpost scores by country (dashed line = world median of 137)")
fig.tight_layout(); fig.savefig("Figures/Fig2b_profiles.svg")
print("\nProfile scores, own countries (world median in last row):")
print(pd.concat([sc.loc[OWN, six], med.to_frame("world median").T]).round(2).to_string())
print("\nSaved Figures/Fig2a_heatmap.svg and Figures/Fig2b_profiles.svg")
