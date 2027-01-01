"""First look at the pilot: how much of trunk muscle size do models 1 to 3 explain?

Usage:  python pilot/first_look.py path/to/measurements.csv     (run the models, then draw)
        python pilot/first_look.py                              (only draw, from pilot/results/models.csv)

The measurements file has one row per person: status, age, sex, height_m, weight_kg, vertebrae_volume_cm3,
L1_L5_length_mm and one *_volume_cm3 column per muscle. Rows whose status is not "ok" are left out.
Every percentage is for people the model had not seen: 10-fold cross-validation, repeated 200 times.
Intervals: 300 bootstrap samples of people. Copies of one person always stay in the same fold.
Exploratory. Nothing here was registered in advance.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent / "results"
MUSCLES = {"multifidus": "Multifidus", "erector_spinae": "Erector spinae", "psoas": "Psoas",
           "quadratus_lumborum": "Quadratus lumborum", "trunk_muscle": "All four muscles"}
M1 = ["age", "male"]
M2 = M1 + ["height_m", "weight_kg"]
M3 = M2 + ["vertebrae_volume_cm3", "L1_L5_length_mm"]
MODELS = {"M1": M1, "M2": M2, "M3": M3}


def explained(data, columns, outcome, repeats=200, folds=10, seed=1):
    x = data[columns].to_numpy(float)
    x = np.c_[np.ones(len(x)), (x - x.mean(0)) / x.std(0)]
    y = data[outcome].to_numpy()
    rng, scores = np.random.default_rng(seed), []
    for _ in range(repeats):
        pred, mean = np.empty(len(y)), np.empty(len(y))
        for test in np.array_split(rng.permutation(len(y)), folds):
            train = np.setdiff1d(np.arange(len(y)), test)
            pred[test] = x[test] @ np.linalg.lstsq(x[train], y[train], rcond=None)[0]
            mean[test] = y[train].mean()
        scores.append(1 - ((y - pred) ** 2).sum() / ((y - mean) ** 2).sum())
    return 100 * np.mean(scores)


def bootstrap(data, models, outcome, samples=300, seed=5):
    rng, n, rows = np.random.default_rng(seed), len(data), []
    for _ in range(samples):
        pick = rng.integers(0, n, n)
        fold = (rng.permutation(n) % 10)[pick]
        y = data[outcome].to_numpy()[pick]
        mean, pred = np.empty(n), {k: np.empty(n) for k in models}
        for f in np.unique(fold):
            test, train = fold == f, fold != f
            mean[test] = y[train].mean()
            for k, cols in models.items():
                x = data[cols].to_numpy(float)[pick]
                mu, sd = x[train].mean(0), x[train].std(0)
                design = np.c_[np.ones(train.sum()), (x[train] - mu) / sd]
                beta = np.linalg.lstsq(design, y[train], rcond=None)[0]
                pred[k][test] = np.c_[np.ones(test.sum()), (x[test] - mu) / sd] @ beta
        rows.append([100 * (1 - ((y - p) ** 2).sum() / ((y - mean) ** 2).sum()) for p in pred.values()])
    return np.array(rows)


def run(path):
    d = pd.read_csv(path)
    d = d[d.status == "ok"].copy()
    d["male"] = (d.sex == "M").astype(float)
    for m in MUSCLES:
        d[m + "_average_area"] = d[m + "_volume_cm3"] * 10 / d.L1_L5_length_mm  # cm2
    rows = []
    for group, g in (("everyone", d), ("women", d[d.sex == "F"]), ("men", d[d.sex == "M"])):
        models = {k: [c for c in cols if group == "everyone" or c != "male"] for k, cols in MODELS.items()}
        for m in MUSCLES:
            for outcome, column in (("volume", m + "_volume_cm3"), ("average_area", m + "_average_area")):
                b = bootstrap(g, models, column)
                row = dict(group=group, people=len(g), muscle=m, outcome=outcome)
                for i, (k, cols) in enumerate(models.items()):
                    row[k] = round(explained(g, cols, column))
                    row[k + "_low"], row[k + "_high"] = np.percentile(b[:, i], [2.5, 97.5]).round().astype(int)
                low, high = np.percentile(b[:, 2] - b[:, 1], [2.5, 97.5]).round(1)
                rows.append(dict(row, M3_minus_M2_low=low, M3_minus_M2_high=high))
    pd.DataFrame(rows).to_csv(OUT / "models.csv", index=False)
    measures = ["age", "height_m", "weight_kg", "vertebrae_volume_cm3", "L1_L5_length_mm"] + [m + "_volume_cm3" for m in MUSCLES]
    people = [dict(sex=s, people=len(g), measure=c, mean=round(g[c].mean(), 2), sd=round(g[c].std(), 2),
                   lowest=round(g[c].min(), 2), highest=round(g[c].max(), 2)) for s, g in d.groupby("sex") for c in measures]
    pd.DataFrame(people).to_csv(OUT / "people.csv", index=False)


def draw():
    t = pd.read_csv(OUT / "models.csv")
    t = t[t.group == "everyone"]
    styles = {"M1": ("Model 1: age, sex", "#222222", "o"), "M2": ("Model 2: + height, weight", "#B35C00", "s"),
              "M3": ("Model 3: + bone volume, spine length", "#2B6CB0", "^")}
    fig, axes = plt.subplots(1, 2, figsize=(8.6, 4.4), sharey=True)
    for ax, outcome, title in zip(axes, ("volume", "average_area"), ("Muscle volume, L1 to L5", "Volume divided by spine length")):
        s = t[t.outcome == outcome].set_index("muscle").loc[list(MUSCLES)]
        for j, (k, (label, color, marker)) in enumerate(styles.items()):
            y = np.arange(len(s)) + (j - 1) * 0.22
            ax.errorbar(s[k], y, xerr=[s[k] - s[k + "_low"], s[k + "_high"] - s[k]], fmt=marker, color=color, ms=5.5, lw=1.4, label=label)
        ax.set_yticks(range(len(s)), list(MUSCLES.values()))
        ax.set_title(title, loc="left", fontsize=10.5)
        ax.set_xlim(-16, 100)
        ax.grid(axis="x", color="#e6e6e6", lw=0.6)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].invert_yaxis()
    fig.supxlabel("Explained in held-out people (%), bars: 95% interval", fontsize=10, y=0.1)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncols=3, frameon=False, fontsize=9)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(OUT / "models.png", dpi=200)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    if len(sys.argv) == 2:
        run(sys.argv[1])
    elif len(sys.argv) > 2:
        sys.exit(__doc__)
    draw()
