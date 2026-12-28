"""Models 1 and 2: how much of L3 trunk muscle area do age, sex, height and weight explain?

Usage:  python analysis/models_1_2.py path/to/derstine_sma_reference_2024.csv

Data (not included here): https://doi.org/10.7302/ccds-9q38 (CC BY-NC 4.0)
Every R2 is for people the model had not seen: 10-fold cross-validation, repeated 20 times.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent / "results"
LEVELS = ["L1", "L2", "L3", "L4", "L5"]
MODELS = {
    "Model 1: age, sex": ["age", "male"],
    "Model 1 + height": ["age", "male", "h"],
    "Model 1 + weight": ["age", "male", "w"],
    "Model 2: height, weight": ["age", "male", "h", "w"],
    "Model 2: height^2, weight": ["age", "male", "h2", "w"],
    "Model 2: height x mass": ["age", "male", "hm"],
    "Model 2: BMI": ["age", "male", "bmi"],
}
OUTCOMES = {"L3": "L3 trunk muscle area", "Lmean": "Mean L1-L5 trunk muscle area"}


def load(path):
    d = pd.read_csv(path, index_col=0, low_memory=False)
    people = d.drop_duplicates("record_id").set_index("record_id")
    people = people[["sex", "age", "height_m", "weight_kg", "bmi"]].copy()
    area = d.pivot(index="record_id", columns="vertebranumber", values="sma")
    people["L3"] = area["L3"]
    people["Lmean"] = area[LEVELS].mean(axis=1, skipna=False)
    people["male"] = (people.sex == "M").astype(float)
    people["h"], people["w"] = people.height_m, people.weight_kg
    people["h2"], people["hm"] = people.h ** 2, people.h * people.w
    return people[(people.age >= 20) & (people.age <= 60)]


def held_out_predictions(data, columns, outcome, repeats=20, folds=10, seed=1):
    x = data[columns].to_numpy(float)
    x = np.c_[np.ones(len(x)), (x - x.mean(0)) / x.std(0)]
    y = data[outcome].to_numpy()
    rng = np.random.default_rng(seed)
    pred = np.zeros((repeats, len(y)))
    for r in range(repeats):
        fold = rng.permutation(len(y)) % folds
        for k in range(folds):
            train = fold != k
            beta = np.linalg.lstsq(x[train], y[train], rcond=None)[0]
            pred[r, ~train] = x[~train] @ beta
    return pred


def evaluate(data, outcome, group):
    data = data.dropna(subset=[outcome])
    y = data[outcome].to_numpy()
    rng = np.random.default_rng(7)
    draws = rng.integers(0, len(y), (4000, len(y)))
    total = np.array([((y[i] - y[i].mean()) ** 2).sum() for i in draws])
    rows, boots = [], {}
    for name, cols in MODELS.items():
        if group != "Everyone":
            cols = [c for c in cols if c != "male"]
        err = ((y - held_out_predictions(data, cols, outcome)) ** 2).mean(0)
        boots[name] = 1 - err[draws].sum(1) / total
        lo, hi = np.percentile(boots[name], [2.5, 97.5])
        first = next(iter(boots.values()))
        glo, ghi = np.percentile(boots[name] - first, [2.5, 97.5])
        r2 = 1 - err.sum() / ((y - y.mean()) ** 2).sum()
        rows.append(dict(outcome=OUTCOMES[outcome], group=group, n=len(y), model=name,
                         r2=round(r2, 4), r2_low=round(lo, 4), r2_high=round(hi, 4),
                         typical_error_cm2=round(float(np.sqrt(err.mean())), 2),
                         gain_over_model_1=round(r2 - (rows[0]["r2"] if rows else r2), 4),
                         gain_low=round(glo, 4), gain_high=round(ghi, 4)))
    return rows


def draw(table):
    t = table[(table.outcome == OUTCOMES["L3"]) & (table.model != "Model 2: BMI")]
    names = list(dict.fromkeys(t.model))
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    for j, (g, c, m) in enumerate([("Everyone", "#222222", "o"), ("Women", "#B35C00", "s"), ("Men", "#2B6CB0", "^")]):
        s = t[t.group == g].set_index("model").loc[names]
        y = np.arange(len(names)) + (j - 1) * 0.2
        ax.errorbar(100 * s.r2, y, xerr=100 * np.array([s.r2 - s.r2_low, s.r2_high - s.r2]),
                    fmt=m, color=c, ms=5.5, lw=1.4, label=f"{g} (n = {s.n.iloc[0]:,})")
    ax.set_yticks(range(len(names)), [n.replace("^2", "²").replace(" x ", " × ") for n in names])
    ax.invert_yaxis()
    ax.set_xlim(-4, 104)
    ax.grid(axis="x", color="#e6e6e6", lw=0.6)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlabel("L3 trunk muscle area explained in held-out people (%)\nbars: 95% confidence interval")
    fig.legend(loc="lower center", ncols=3, frameon=False, fontsize=9)
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(OUT / "models_1_2.png", dpi=200)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    people = load(sys.argv[1])
    OUT.mkdir(exist_ok=True)
    rows = []
    for outcome in OUTCOMES:
        for group, sex in (("Everyone", None), ("Women", "F"), ("Men", "M")):
            rows += evaluate(people if sex is None else people[people.sex == sex], outcome, group)
    table = pd.DataFrame(rows)
    table.to_csv(OUT / "models_1_2.csv", index=False)
    draw(table)
    print(table[["outcome", "group", "n", "model", "r2"]].to_string(index=False))


if __name__ == "__main__":
    main()
