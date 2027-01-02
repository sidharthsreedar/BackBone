"""Does any single part of the vertebra go with muscle size, beyond body size and overall bone size?

Usage:  python pilot/parts.py measure FOLDER parts.csv              (volumes and lengths of every part, from vertebral_parts.ipynb)
        python pilot/parts.py test parts.csv measurements.csv       (the planned tests and the figure)

FOLDER holds NAME_parts.nii.gz and NAME_bones.nii.gz for each person. measurements.csv is the table that first_look.py reads.
The tests follow plan/study-plan.md, written before any part was measured: eight main pairs (Holm), 140 volume comparisons,
and the lengths and widths as secondary measures. Every test adds one part to age, sex, height, weight, total vertebral
volume and L1-L5 length. Exploratory: this was not registered.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import ndimage as nd
from scipy import stats

OUT = Path(__file__).resolve().parent / "results"
PARTS = ["body", "pedicles", "lamina", "spinous", "transverse", "sup_artic", "inf_artic"]
LEVELS = {"L1": 31, "L2": 30, "L3": 29, "L4": 28, "L5": 27}
MIXED = ("sub-046", "sub-092", "sub-086")  # the dataset's vertebra labels are mixed up in these three
TOUCH = np.ones((3, 3, 3))
MUSCLES = {"multifidus": "Multifidus", "erector_spinae": "Erector spinae", "psoas": "Psoas", "quadratus_lumborum": "Quadratus lumborum"}
NAMES = {"body": "Body", "pedicles": "Pedicles", "lamina": "Lamina", "spinous": "Spinous process", "transverse": "Transverse processes",
         "sup_artic": "Superior articular processes", "inf_artic": "Inferior articular processes",
         "spinous_length": "Spinous process length", "transverse_length": "Transverse process length", "lamina_width": "Lamina width"}
PAIRS = [("multifidus", "lamina"), ("multifidus", "spinous"), ("multifidus", "sup_artic"), ("erector_spinae", "spinous"),
         ("erector_spinae", "transverse"), ("psoas", "body"), ("psoas", "transverse"), ("quadratus_lumborum", "transverse")]
BASE = ["age", "male", "height_m", "weight_kg", "vertebrae_volume_cm3", "L1_L5_length_mm"]


# ---------- measuring ----------
def levels_from_outlines(parts, bones, zoom, reach=4):
    """Each point of a part goes to the nearest vertebra outline (within 4 mm). Pieces at least 75% in one vertebra go to it whole."""
    box = nd.find_objects((parts > 0).astype(int))[0]
    p, b = parts[box], bones[box]
    dist, at = nd.distance_transform_edt(b == 0, sampling=zoom, return_indices=True)
    near = np.where(dist <= reach, b[tuple(at)], 0)
    out = np.zeros(parts.shape, np.uint8)
    out[box] = np.where(p > 0, near, 0)
    for part in range(1, 8):
        lab, _ = nd.label(parts == part, TOUCH)
        for i, bx in enumerate(nd.find_objects(lab), 1):
            piece = lab[bx] == i
            count = np.bincount(out[bx][piece], minlength=34)
            if count.argmax() and count.max() >= .75 * piece.sum():
                out[bx][piece] = count.argmax()
    return out


def levels_from_bodies(parts, zoom):
    """For mixed-up labels: count the vertebral bodies up from L5, then follow contact: body, pedicle, lamina, processes."""
    cm3 = zoom.prod() / 1000
    out = np.zeros(parts.shape, np.uint8)
    lab, n = nd.label(parts == 1, TOUCH)
    size = np.bincount(lab.ravel()) * cm3
    big = [i for i in range(1, n + 1) if size[i] > 8]
    height = dict(zip(big, nd.center_of_mass(parts == 1, lab, big)))
    for k, i in enumerate(sorted(big, key=lambda i: height[i][2])):
        out[lab == i] = 27 + k
    joins = {2: [1], 3: [2], 4: [3], 5: [2, 3], 6: [2, 3], 7: [3]}
    for part, near in joins.items():
        lab, _ = nd.label(parts == part, TOUCH)
        for i, bx in enumerate(nd.find_objects(lab), 1):
            if (lab[bx] == i).sum() * cm3 < .02:
                continue
            g = tuple(slice(max(x.start - 1, 0), x.stop + 1) for x in bx)
            piece = lab[g] == i
            ring = nd.binary_dilation(piece, TOUCH) & ~piece & (out[g] > 0) & np.isin(parts[g], near)
            if ring.any():
                out[g][piece] = np.bincount(out[g][ring]).argmax()
    return out


def span(x):
    low, high = np.percentile(x, [1, 99])
    return high - low


def measure_one(folder, person):
    import nibabel as nib
    img = nib.load(f"{folder}/{person}_parts.nii.gz")
    parts = np.asanyarray(img.dataobj).astype(np.uint8)
    bones = np.asanyarray(nib.load(f"{folder}/{person}_bones.nii.gz").dataobj).astype(np.uint8)
    zoom = np.array(img.header.get_zooms()[:3], float)
    level = levels_from_bodies(parts, zoom) if person in MIXED else levels_from_outlines(parts, bones, zoom)
    count = np.zeros((60, 8))
    np.add.at(count, (level.ravel(), parts.ravel()), 1)
    row = {"person": person}
    for L, v in LEVELS.items():
        for k, name in enumerate(PARTS, 1):
            row[f"{name}_{L}_cm3"] = count[v, k] * zoom.prod() / 1000
    for L, v in LEVELS.items():
        idx = np.argwhere((level == v) & (parts > 0))
        kind, x = parts[tuple(idx.T)], idx * zoom
        center = x[kind == 1].mean(0)
        s = x[kind == 4]
        if len(s) > 20:  # along the line from the body to the process, seen from the side
            d = s.mean(0) - center
            d[0] = 0
            row[f"spinous_length_{L}_mm"] = span(s @ (d / np.linalg.norm(d)))
        t, both = x[kind == 5], []
        for side in (t[:, 0] < center[0], t[:, 0] >= center[0]):
            h = t[side]
            if len(h) > 20:  # along the line from the body to the process, seen from above
                d = h.mean(0) - center
                d[2] = 0
                both.append(span(h @ (d / np.linalg.norm(d))))
        if len(both) == 2:
            row[f"transverse_length_{L}_mm"] = np.mean(both)
        m = x[kind == 3]
        if len(m) > 20:  # left to right
            row[f"lamina_width_{L}_mm"] = span(m[:, 0])
    return row


def measure(folder, out):
    people = sorted(f.name.split("_parts")[0] for f in Path(folder).glob("*_parts.nii.gz"))
    pd.DataFrame([measure_one(folder, p) for p in people]).to_csv(out, index=False)
    print(len(people), "people measured")


# ---------- testing ----------
def added(d, part, outcome, base=BASE):
    """Partial correlation of a part with a muscle after the base columns, with a 95% interval and two p values (ordinary, HC3)."""
    z = lambda v: (v - v.mean(0)) / v.std(0, ddof=1)
    X = np.c_[np.ones(len(d)), z(d[[c for c in base if d[c].std() > 0] + [part]].to_numpy(float))]
    y = z(d[outcome].to_numpy(float))
    n, k = X.shape
    inv = np.linalg.inv(X.T @ X)
    beta = inv @ X.T @ y
    e = y - X @ beta
    t = beta[-1] / np.sqrt(e @ e / (n - k) * inv[-1, -1])
    lever = (X @ inv * X).sum(1)
    robust = inv @ (X.T * (e / (1 - lever)) ** 2) @ X @ inv
    r = t / np.sqrt(t * t + n - k)
    low, high = np.tanh(np.arctanh(r) + np.array([-1.96, 1.96]) / np.sqrt(n - k - 1))
    return dict(n=n, partial_r=r, low=low, high=high, p=2 * stats.t.sf(abs(t), n - k),
                p_robust=2 * stats.t.sf(abs(beta[-1] / np.sqrt(robust[-1, -1])), n - k))


def holm(p):
    p, out, worst = np.asarray(p), np.empty(len(p)), 0
    for i, j in enumerate(np.argsort(p)):
        worst = max(worst, min(1, (len(p) - i) * p[j]))
        out[j] = worst
    return out


def left_over(d, column):
    X = d[BASE].to_numpy(float)
    X = np.c_[np.ones(len(d)), (X - X.mean(0)) / X.std(0)]
    return d[column] - X @ np.linalg.lstsq(X, d[column].to_numpy(float), rcond=None)[0]


def load(parts_file, measurements):
    m = pd.read_csv(measurements).set_index("person")
    d = m[m.status == "ok"].join(pd.read_csv(parts_file).set_index("person").drop(columns=["age", "sex", "height_m", "weight_kg", "note"], errors="ignore"))
    d["male"] = (d.sex == "M").astype(float)
    for p in PARTS:
        d[p] = d[[f"{p}_{L}_cm3" for L in LEVELS]].sum(axis=1)
    for p in ("spinous_length", "transverse_length", "lamina_width"):
        d[p] = d[[f"{p}_{L}_mm" for L in LEVELS]].mean(axis=1)
    return d


def test(parts_file, measurements):
    from first_look import explained
    d = load(parts_file, measurements)
    run = lambda m, column, **about: dict(**about, **added(d, column, m + "_volume_cm3"))
    main = pd.DataFrame([run(m, p, test="main pair", muscle=m, part=p, measure="volume, L1-L5", level="L1-L5") for m, p in PAIRS])
    size = pd.DataFrame([run(m, p, test="planned length or width", muscle=m, part=p, measure="mean of L1-L5, mm", level="L1-L5")
                         for m in MUSCLES for p in ("spinous_length", "transverse_length", "lamina_width")])
    every = pd.DataFrame([run(m, f"{p}_{L}_cm3", test="exploratory", muscle=m, part=p, measure="volume, one level", level=L)
                          for m in MUSCLES for p in PARTS for L in LEVELS])
    main["p_holm"], size["p_holm"] = holm(main.p), holm(size.p)
    every["q_fdr_140"] = stats.false_discovery_control(every.p)
    t = pd.concat([main, size, every])
    draw(d, main, size)
    t["muscle"], t["part"] = t.muscle.map(MUSCLES), t.part.map(NAMES)
    t = t[["test", "muscle", "part", "measure", "level", "n", "partial_r", "low", "high", "p", "p_robust", "p_holm", "q_fdr_140"]]
    t = t.round(dict(partial_r=3, low=3, high=3, p=5, p_robust=5, p_holm=4, q_fdr_140=4))
    t.to_csv(OUT / "parts_tests.csv", index=False)
    print(t.head(20).to_string(), "\nof 140, p < 0.05:", (every.p < .05).sum())
    y = "multifidus_volume_cm3"
    for group, g in (("everyone", d), ("women", d[d.sex == "F"]), ("men", d[d.sex == "M"])):
        base = [c for c in BASE if group == "everyone" or c != "male"]
        print(group, "multifidus explained in held-out people:", round(explained(g, base, y), 1), "->", round(explained(g, base + ["lamina_width"], y), 1))


def draw(d, main, size):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
    fig, ax = plt.subplots(1, 2, figsize=(10.2, 5.9), gridspec_kw=dict(width_ratios=[1.15, 1]), layout="constrained")
    rows = [("Eight main pairs (volume)", None)] + [(None, r) for r in main.itertuples()]
    rows += [("Lengths and widths (secondary)", None)] + [(None, r) for r in size[size.muscle.isin(["multifidus", "erector_spinae"])].itertuples()]
    names = []
    for i, (title, r) in enumerate(rows):
        names.append(title or f"{NAMES[r.part]}, {MUSCLES[r.muscle].lower()}")
        if r:
            second = r.part.endswith(("length", "width"))
            color = "#B35C00" if (r.part, r.muscle) == ("lamina_width", "multifidus") else "#6B6B6B" if second else "#2B6CB0"
            ax[0].errorbar(r.partial_r, i, xerr=[[r.partial_r - r.low], [r.high - r.partial_r]], fmt="s" if second else "o", color=color, ms=5.5, lw=1.4)
    ax[0].set_yticks(range(len(rows)), names)
    for label, (title, _) in zip(ax[0].get_yticklabels(), rows):
        label.set_fontweight("bold" if title else "normal")
    ax[0].tick_params(axis="y", length=0)
    ax[0].axvline(0, color="#999999", lw=.8, zorder=0)
    ax[0].grid(axis="x", color="#e6e6e6", lw=.6)
    ax[0].set(xlim=(-.45, .65), ylim=(len(rows) - .4, -.6), xlabel="Link with muscle volume beyond body and bone size\n(partial correlation, 95% interval)")
    ax[0].set_title("No main pair passed the test", loc="left")
    x, y = left_over(d, "lamina_width"), left_over(d, "multifidus_volume_cm3")
    for sex, mark, color, name in (("F", "o", "#CC79A7", "Women"), ("M", "^", "#0072B2", "Men")):
        k = d.sex == sex
        ax[1].scatter(x[k], y[k], marker=mark, s=34, color=color, edgecolor="black", linewidth=.5, label=f"{name} ({k.sum()})")
    line, rng = np.linspace(x.min(), x.max(), 50), np.random.default_rng(1)
    picks = [rng.integers(0, len(x), len(x)) for _ in range(2000)]
    band = np.percentile([np.polyval(np.polyfit(x.values[i], y.values[i], 1), line) for i in picks], [2.5, 97.5], axis=0)
    ax[1].fill_between(line, *band, color="#B35C00", alpha=.18, lw=0)
    ax[1].plot(line, np.polyval(np.polyfit(x, y, 1), line), color="#B35C00", lw=2)
    ax[1].set(xlabel="Lamina width, compared with what\nbody and bone size predict (mm)", ylabel="Multifidus volume, compared with what\nbody and bone size predict (cm³)")
    ax[1].set_title("Wider lamina, larger multifidus", loc="left")
    ax[1].legend(loc="lower right")
    fig.savefig(OUT / "parts.png", dpi=200)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("measure", "test"):
        sys.exit(__doc__)
    {"measure": measure, "test": test}[sys.argv[1]](*sys.argv[2:])
