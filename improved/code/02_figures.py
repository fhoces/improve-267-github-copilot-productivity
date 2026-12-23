"""Figure 6 (completion times) and the four panels of Figure 5 whose variable is in the posted file."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from common import OUT, load, write

d = load()

# People per bar in the authors' Figure 6, measured on the image in the PDF (p. 17).
# Heights are shares: treated bars are multiples of 1/35, control bars of 1/36.
STARTS = list(range(0, 800, 25))
FIG6 = {"treated": {0: 2, 25: 13, 50: 5, 75: 7, 100: 4, 125: 1, 150: 2, 175: 1},
        "control": {0: 2, 25: 3, 50: 5, 75: 5, 100: 6, 125: 1, 150: 3, 175: 3, 200: 3, 225: 1,
                    300: 1, 450: 1, 500: 1, 775: 1}}
edges = np.arange(0, 801, 25)          # 25-minute bins, left edge included
rows, counts = [], {}
for g, v in (("treated", 1), ("control", 0)):
    m = d.loc[d.treat == v, "minutes"]
    assert m.max() <= 800
    counts[g] = np.histogram(m, edges)[0]
    for s, k in zip(STARTS, counts[g]):
        a = FIG6[g].get(s, 0)
        if k or a:
            rows.append((g, s, s + 25, int(k), a, int(k) - a))
write("figure6_counts.csv", rows,
      ["group", "from_minute", "to_minute", "posted_file", "authors_figure", "difference"])

fig, ax = plt.subplots(figsize=(6.5, 4.2))
for g, col in (("treated", "#0072BD"), ("control", "#D95319")):
    ax.bar(edges[:-1], counts[g] / counts[g].sum(), width=25, align="edge", color=col,
           alpha=0.6, edgecolor="black", linewidth=0.7, label=g)
ax.set_xlabel("time to complete the task (minutes)")
ax.set_ylabel("share of the group")
ax.set_ylim(0, 0.4)
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "figure6.png", dpi=150)
plt.close(fig)

# Figure 5. The authors' bars add up to 105 people in every panel; the posted file has 70.
exp_edges = np.arange(0, 17, 2)
hour_edges = np.arange(0.5, 15, 1)
AGE = {"18-24": 35, "25-34": 62, "35-44": 8}
LANG = {"1": 5, "2": 26, "3": 22, "4": 26, "5": 9, ">5": 17}
EXP = [10, 33, 30, 13, 6, 7, 5, 1]
HOURS = [1, 5, 7, 17, 12, 15, 8, 20, 9, 5, 0, 3, 2, 1]
ours_exp = np.histogram(d.experience, exp_edges)[0]
ours_hours = np.histogram(d.hours, hour_edges)[0]
panels = [("age", list(AGE), [int((d.age == k).sum()) for k in AGE], list(AGE.values())),
          ("number of languages", list(LANG),
           [int((d.n_languages.astype(str) == k).sum()) for k in LANG], list(LANG.values())),
          ("years of experience", [f"{a} to {a+2}" for a in exp_edges[:-1]],
           [int(x) for x in ours_exp], EXP),
          ("hours of coding a day", [str(h) for h in range(1, 15)],
           [int(x) for x in ours_hours], HOURS)]
rows = [(name, lab, o, a, "yes" if o <= a else "NO")
        for name, labs, ours, theirs in panels for lab, o, a in zip(labs, ours, theirs)]
for name, _, ours, theirs in panels:
    rows.append((name, "sum of bars", sum(ours), sum(theirs), ""))
write("figure5_counts.csv", rows, ["panel", "bar", "posted_file", "authors_figure", "fits_inside"])

fig, axs = plt.subplots(2, 2, figsize=(9, 6))
for ax, (name, labs, ours, theirs) in zip(axs.flat, panels):
    ax.bar(labs, theirs, color="#dddddd", edgecolor="black", linewidth=0.5, label="authors' figure")
    ax.bar(labs, ours, color="#0072BD", alpha=0.7, label="posted file")
    ax.set_xlabel(name)
    ax.tick_params(axis="x", labelsize=7)
axs.flat[0].legend(fontsize=8)
fig.tight_layout()
fig.savefig(OUT / "figure5_four_panels.png", dpi=150)

write("participants.csv", [("share_aged_25_34_pct", f"{100*(d.age == '25-34').mean():.2f}"),
                           ("mean_experience_years", f"{d.experience.mean():.4f}"),
                           ("mean_hours_coding_a_day", f"{d.hours.mean():.4f}")],
      ["quantity", "value"])
print("figure tables and drawings written")
