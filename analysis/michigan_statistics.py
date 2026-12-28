"""Supporting statistics from the Michigan dataset.

Usage:  python analysis/michigan_statistics.py path/to/derstine_sma_reference_2024.csv

Writes to analysis/results/: who the donors are, how muscle tracks age, height and weight
within each sex, how muscle scales with height, how each spine level behaves, how Model 2
does by ancestry group, and how many people the shape study needs.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from models_1_2 import LEVELS, OUT, held_out_predictions, load

ALL_LEVELS = ["T10", "T11", "T12"] + LEVELS


def ols(x, y):
    x = np.c_[np.ones(len(x)), x]
    beta = np.linalg.lstsq(x, y, rcond=None)[0]
    resid = y - x @ beta
    se = np.sqrt(np.diag(resid @ resid / (len(y) - x.shape[1]) * np.linalg.inv(x.T @ x)))
    t = stats.t.ppf(0.975, len(y) - x.shape[1])
    return beta[1:], beta[1:] - t * se[1:], beta[1:] + t * se[1:]


def r2(data, cols, outcome):
    y = data[outcome].to_numpy()
    err = ((y - held_out_predictions(data, cols, outcome)) ** 2).mean(0)
    return 1 - err.sum() / ((y - y.mean()) ** 2).sum()


def power(n, baseline, gain, shape_scores=10, others=12):
    df2 = n - shape_scores - others - 1
    f2 = gain / (1 - baseline - gain)
    return 1 - stats.ncf.cdf(stats.f.ppf(0.95, shape_scores, df2), shape_scores, df2, f2 * n)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    people = load(sys.argv[1])
    raw = pd.read_csv(sys.argv[1], index_col=0, low_memory=False)
    area = raw.pivot(index="record_id", columns="vertebranumber", values="sma")
    race = raw.drop_duplicates("record_id").set_index("record_id").race.fillna("Unknown")
    d = people.dropna(subset=["L3"]).copy()
    d["race"] = race.reindex(d.index)
    groups = (("Women", d[d.sex == "F"]), ("Men", d[d.sex == "M"]))
    out = {}

    out["donors"] = pd.DataFrame([
        dict(group=g, n=len(q), **{f"{k}_{s}": round(getattr(q[c], s)(), 2 if c == "h" else 1)
             for k, c in (("age", "age"), ("height_m", "h"), ("weight_kg", "w"), ("bmi", "bmi"), ("l3_area_cm2", "L3"))
             for s in ("mean", "std")}) for g, q in groups])

    rows = []
    for g, q in groups:
        b, lo, hi = ols(q[["age", "h", "w"]].to_numpy(), q.L3.to_numpy())
        for i, (c, name, k) in enumerate((("age", "10 years older", 10), ("h", "10 cm taller", 0.1), ("w", "10 kg heavier", 10))):
            rows.append(dict(group=g, change=name, r_alone=round(q[c].corr(q.L3), 2),
                             cm2=round(b[i] * k, 1), low=round(lo[i] * k, 1), high=round(hi[i] * k, 1)))
    out["within_sex"] = pd.DataFrame(rows)

    rows = []
    for g, q in groups:
        y = np.log(q.L3.to_numpy())
        for label, cols in (("height alone", ["h"]), ("height, with weight in the model", ["h", "w"])):
            b, lo, hi = ols(np.log(q[cols].to_numpy()), y)
            rows.append(dict(group=g, model=label, height_power=round(b[0], 2), low=round(lo[0], 2), high=round(hi[0], 2)))
    out["height_power"] = pd.DataFrame(rows)

    rows = []
    for level in ALL_LEVELS:
        q = people.assign(y=area[level].reindex(people.index)).dropna(subset=["y"])
        rows.append(dict(level=level, n=len(q), model_1=round(r2(q, ["age", "male"], "y"), 3),
                         model_2=round(r2(q, ["age", "male", "h", "w"], "y"), 3),
                         model_2_women=round(r2(q[q.sex == "F"], ["age", "h", "w"], "y"), 3),
                         model_2_men=round(r2(q[q.sex == "M"], ["age", "h", "w"], "y"), 3)))
    out["by_level"] = pd.DataFrame(rows)

    d["error"] = d.L3 - held_out_predictions(d, ["age", "male", "h", "w"], "L3").mean(0)
    rows = []
    for name, q in d.groupby("race"):
        if len(q) >= 20 and name != "Unknown":
            half = stats.t.ppf(0.975, len(q) - 1) * q.error.std() / np.sqrt(len(q))
            rows.append(dict(group=name, n=len(q), measured_minus_predicted_cm2=round(q.error.mean(), 1),
                             low=round(q.error.mean() - half, 1), high=round(q.error.mean() + half, 1)))
    out["model_2_by_ancestry"] = pd.DataFrame(rows).sort_values("n", ascending=False)

    rows = []
    for share in (0.05, 0.075, 0.10, 0.15):
        n = next(n for n in range(40, 5000) if power(n, 0.4, share * 0.6) >= 0.9)
        rows.append(dict(share_of_leftover_explained_by_shape=share, people_needed=n))
    out["people_needed"] = pd.DataFrame(rows)

    OUT.mkdir(exist_ok=True)
    for name, t in out.items():
        t.to_csv(OUT / f"{name}.csv", index=False)
        print(f"\n{name}\n{t.to_string(index=False)}")


if __name__ == "__main__":
    main()
