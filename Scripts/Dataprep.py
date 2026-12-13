"""Load the three course files from GitHub and build the two prepared datasets."""
import pandas as pd

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
IND = ["gdppc_ppp", "life_exp", "u5mr", "ter_gross", "internet", "lfp_female", "fertility", "urban"]
OWN = ["MAR", "LUX", "MUS", "SLV", "GTM", "PAK"]  # focus country first, Pakistan benchmark last
FOCUS = "MAR"

def load():
    return (pd.read_csv(BASE + "wdi_multi.csv"), pd.read_csv(BASE + "countries.csv"),
            pd.read_csv(BASE + "mpd2023.csv"))

def cross_section(wdi):
    w = wdi[wdi.year.between(2019, 2024)].sort_values("year")
    # latest non-missing value of each indicator, taken separately
    cs = w.groupby("iso3")[IND].last()
    cs = cs.dropna()
    names = wdi.drop_duplicates("iso3").set_index("iso3")["country"]
    cs.insert(0, "country", names.reindex(cs.index))
    return cs

def panel(mpd):
    m = mpd[mpd.year.between(1950, 2022) & ~mpd.countrycode.isin(["RUS", "SUN", "CSK", "YUG"])]
    p = m.pivot(index="year", columns="countrycode", values="gdppc")
    return p.dropna(axis=1)  # keep countries with all 73 years

if __name__ == "__main__":
    wdi, ctry, mpd = load()
    cs, pn = cross_section(wdi), panel(mpd)
    assert len(cs) == 137, len(cs)
    assert pn.shape == (73, 141), pn.shape
    cs.to_csv("Data/cross_section.csv")
    pn.to_csv("Data/panel.csv")
    print("Cross-section countries:", len(cs))
    print("Panel: %d years x %d countries" % pn.shape)
    print("Own countries in cross-section:", all(c in cs.index for c in OWN))
    print("Own countries in panel:", all(c in pn.columns for c in OWN))
    print("Saved Data/cross_section.csv and Data/panel.csv")
