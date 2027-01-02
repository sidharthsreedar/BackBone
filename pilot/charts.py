"""The charts on the front page, in light and dark.

Usage:  python pilot/charts.py parts.csv measurements.csv     (work out the numbers, then draw)
        python pilot/charts.py                                (only draw, from pilot/results)
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

OUT = Path(__file__).resolve().parent / "results"
MUSCLES = {"multifidus": "Multifidus", "erector_spinae": "Erector spinae", "psoas": "Psoas", "quadratus_lumborum": "Quadratus lumborum"}
MEASURES = ["body", "pedicles", "lamina", "spinous", "transverse", "sup_artic", "inf_artic", "lamina_width", "spinous_length", "transverse_length"]
LABELS = ["Body", "Pedicles", "Lamina", "Spinous process", "Transverse processes", "Superior articular", "Inferior articular",
          "Lamina width", "Spinous process length", "Transverse process length"]
THEMES = {"light": dict(bg="#ffffff", ink="#1f2328", soft="#59636e", line="#d1d9e0", rest="#eaeef2", mid="#f6f8fa", low="#0072B2", high="#D55E00"),
          "dark": dict(bg="#0d1117", ink="#e6edf3", soft="#9198a1", line="#3d444d", rest="#21262d", mid="#1c2128", low="#58a6ff", high="#ff8c42")}


def numbers(parts_file, measurements):
    from parts import BASE, added, left_over, load
    d = load(parts_file, measurements)
    pd.DataFrame([dict(muscle=m, measure=p, **{k: round(v, 4) for k, v in added(d, p, m + "_volume_cm3").items()})
                  for p in MEASURES for m in MUSCLES]).to_csv(OUT / "parts_by_muscle.csv", index=False)
    pts = pd.DataFrame(dict(sex=d.sex, lamina_width_mm=left_over(d, "lamina_width").round(2), multifidus_cm3=left_over(d, "multifidus_volume_cm3").round(1)))
    pts.sort_values("lamina_width_mm").to_csv(OUT / "lamina_width_points.csv", index=False)


def style(t):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "figure.facecolor": t["bg"], "axes.facecolor": t["bg"], "savefig.facecolor": t["bg"],
                         "text.color": t["ink"], "axes.labelcolor": t["ink"], "xtick.color": t["soft"], "ytick.color": t["ink"], "axes.edgecolor": t["line"]})


def explained(name, t):
    style(t)
    m = pd.read_csv(OUT / "models.csv")
    m = m[(m.group == "everyone") & (m.outcome == "volume")].set_index("muscle")
    rows = {**MUSCLES, "trunk_muscle": "All four together"}
    steps = ["#8250df", "#bf8700", "#1a7f37"] if name == "light" else ["#a371f7", "#e3b341", "#3fb950"]
    text = ["#ffffff"] * 3 if name == "light" else ["#0d1117"] * 3
    fig, ax = plt.subplots(figsize=(10, 4.3))
    for i, k in enumerate(rows):
        a, b, c = m.loc[k, ["M1", "M2", "M3"]].astype(int)
        for left, width, color, ink in ((0, a, steps[0], text[0]), (a, b - a, steps[1], text[1]), (b, c - b, steps[2], text[2]), (c, 100 - c, t["rest"], t["soft"])):
            ax.barh(i, width, left=left, color=color, height=.66, edgecolor=t["bg"], linewidth=1.5)
            if width >= 5:
                ax.text(left + width / 2, i, f"{'+' if left and color != t['rest'] else ''}{width}", ha="center", va="center", color=ink, fontsize=11, fontweight="bold")
    ax.set_yticks(range(len(rows)), rows.values())
    ax.get_yticklabels()[-1].set_fontweight("bold")
    ax.invert_yaxis()
    ax.set(xlim=(0, 100), xlabel="Percent of the difference between people, in people the model had not seen")
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    keys = [plt.Rectangle((0, 0), 1, 1, color=c) for c in steps + [t["rest"]]]
    fig.legend(keys, ["Age, sex", "+ height, weight", "+ bone size, spine length", "Not explained yet"], loc="upper left", ncols=4, frameon=False, bbox_to_anchor=(.01, 1.0), fontsize=10.5, columnspacing=1.4)
    fig.tight_layout(rect=(0, 0, 1, .93))
    fig.savefig(OUT / f"explained-{name}.png", dpi=160)
    plt.close(fig)


def parts(name, t):
    style(t)
    r = pd.read_csv(OUT / "parts_by_muscle.csv").pivot(index="measure", columns="muscle", values="partial_r").loc[MEASURES, list(MUSCLES)]
    pts = pd.read_csv(OUT / "lamina_width_points.csv")
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 5.9), gridspec_kw=dict(width_ratios=[1.12, 1]))
    cmap = LinearSegmentedColormap.from_list("link", [t["low"], t["mid"], t["high"]])
    for i, measure in enumerate(MEASURES):
        y = i + (.45 if i > 6 else 0)
        for j, muscle in enumerate(MUSCLES):
            v = r.loc[measure, muscle]
            ax.add_patch(plt.Rectangle((j + .03, y + .04), .94, .92, color=cmap((v + .45) / .9)))
            strong = (measure, muscle) == ("lamina_width", "multifidus")
            if strong:
                ax.add_patch(plt.Rectangle((j + .03, y + .04), .94, .92, fill=False, edgecolor=t["ink"], lw=2.4, zorder=3))
            ax.text(j + .5, y + .5, f"{v:.2f}".replace("-", "\u2212"), ha="center", va="center", fontsize=10.5, fontweight="bold" if strong else "normal",
                    color="#0d1117" if (name == "dark" and abs(v) > .3) else "#ffffff" if (name == "light" and abs(v) > .36) else t["ink"])
    ax.set(xlim=(0, 4), ylim=(10.5, -.05))
    ax.set_yticks([i + .5 + (.45 if i > 6 else 0) for i in range(10)], LABELS)
    ax.set_xticks([.5, 1.5, 2.5, 3.5], ["Multifidus", "Erector\nspinae", "Psoas", "Quadratus\nlumborum"])
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.tick_params(axis="x", colors=t["ink"])
    ax.spines[:].set_visible(False)
    ax.set_title("Each part against each muscle", loc="left", fontsize=13, fontweight="bold", pad=14)
    for sex, mark, color, label in (("F", "o", "#CC79A7", "Women"), ("M", "^", "#56B4E9" if name == "dark" else "#0072B2", "Men")):
        k = pts[pts.sex == sex]
        bx.scatter(k.lamina_width_mm, k.multifidus_cm3, marker=mark, s=46, color=color, alpha=.9, edgecolor=t["bg"], linewidth=.8, label=f"{label} ({len(k)})")
    x, y = pts.lamina_width_mm.to_numpy(), pts.multifidus_cm3.to_numpy()
    line, rng = np.linspace(x.min(), x.max(), 50), np.random.default_rng(1)
    picks = [rng.integers(0, len(x), len(x)) for _ in range(2000)]
    band = np.percentile([np.polyval(np.polyfit(x[i], y[i], 1), line) for i in picks], [2.5, 97.5], axis=0)
    bx.fill_between(line, *band, color=t["high"], alpha=.18, lw=0)
    bx.plot(line, np.polyval(np.polyfit(x, y, 1), line), color=t["high"], lw=2.4)
    bx.axhline(0, color=t["line"], lw=.8, zorder=0)
    bx.axvline(0, color=t["line"], lw=.8, zorder=0)
    bx.spines[["top", "right"]].set_visible(False)
    bx.set(xlabel="Lamina width, mm above or below expected", ylabel="Multifidus, cm³ above or below expected")
    bx.set_title("Wider lamina, larger multifidus", loc="left", fontsize=13, fontweight="bold", pad=14)
    bx.legend(frameon=False, loc="lower right")
    fig.tight_layout(w_pad=3)
    fig.savefig(OUT / f"parts-{name}.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    if len(sys.argv) == 3:
        numbers(*sys.argv[1:])
    elif len(sys.argv) != 1:
        sys.exit(__doc__)
    for name, theme in THEMES.items():
        explained(name, theme)
        parts(name, theme)
