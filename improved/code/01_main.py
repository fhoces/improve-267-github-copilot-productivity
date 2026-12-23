"""Main output: how much less time the group with Copilot took, with its test and interval."""
import numpy as np
from scipy import stats

from common import PRINTED, load, write

d = load()
t = d.loc[d.treat == 1, "minutes"].to_numpy(float)
c = d.loc[d.treat == 0, "minutes"].to_numpy(float)


def compare(t, c):
    """Means, reduction, and the two t-tests written out by hand."""
    nt, nc = len(t), len(c)
    mt, mc = t.mean(), c.mean()
    vt, vc = t.var(ddof=1), c.var(ddof=1)
    diff = mc - mt
    # pooled variance (default)
    df = nt + nc - 2
    se = np.sqrt(((nt - 1) * vt + (nc - 1) * vc) / df * (1 / nt + 1 / nc))
    # Welch
    a, b = vt / nt, vc / nc
    se_w = np.sqrt(a + b)
    df_w = (a + b) ** 2 / (a ** 2 / (nt - 1) + b ** 2 / (nc - 1))
    return dict(nt=nt, nc=nc, mt=mt, mc=mc, vt=vt, vc=vc, diff=diff, red=diff / mc,
                df=df, se=se, p=2 * stats.t.sf(abs(diff / se), df),
                df_w=df_w, se_w=se_w, p_w=2 * stats.t.sf(abs(diff / se_w), df_w))


r = compare(t, c)
# The hand formulas against scipy
for equal, p in ((True, r["p"]), (False, r["p_w"])):
    assert abs(stats.ttest_ind(t, c, equal_var=equal).pvalue - p) < 1e-10
ci = stats.ttest_ind(c, t, equal_var=True).confidence_interval(0.95)
q = stats.t.ppf(0.975, r["df"])
assert abs(ci.low - (r["diff"] - q * r["se"])) < 1e-10

# Interval of the reduction. Default: interval of the difference over the control mean held fixed.
half = {
    "pooled t (default)": q * r["se"] / r["mc"],
    "Welch t": stats.t.ppf(0.975, r["df_w"]) * r["se_w"] / r["mc"],
    "pooled, 1.96": stats.norm.ppf(0.975) * r["se"] / r["mc"],
    # ratio of two independent means, control mean also uncertain
    "delta method, 1.96": stats.norm.ppf(0.975) * np.sqrt(
        r["vt"] / r["nt"] / r["mc"] ** 2 + r["mt"] ** 2 * r["vc"] / r["nc"] / r["mc"] ** 4),
}
intervals = [(k, r["red"] - h, r["red"] + h) for k, h in half.items()]
rng = np.random.default_rng(267)
bt = rng.choice(t, (10000, len(t))).mean(1)
bc = rng.choice(c, (10000, len(c))).mean(1)
intervals.append(("bootstrap by group, percentiles", *np.percentile(1 - bt / bc, [2.5, 97.5])))
write("intervals.csv", [(k, f"{100*a:.2f}", f"{100*b:.2f}") for k, a, b in intervals],
      ["method", "low_pct", "high_pct"])

n = compare(t[t <= 300], c[c <= 300])

# Success rate. The file holds completers only: the numbers assigned are taken from the paper.
at, ac = PRINTED["assigned_treated"], PRINTED["assigned_control"]
pt, pc = r["nt"] / at, r["nc"] / ac
se_s = np.sqrt(pt * (1 - pt) / at + pc * (1 - pc) / ac)

write("main.csv", [
    ("completers_treated", r["nt"]), ("completers_control", r["nc"]),
    ("mean_minutes_treated", f"{r['mt']:.6f}"), ("mean_minutes_control", f"{r['mc']:.6f}"),
    ("reduction_pct", f"{100*r['red']:.4f}"),
    ("p_pooled", f"{r['p']:.6f}"), ("p_welch", f"{r['p_w']:.6f}"),
    ("ci_low_pct", f"{100*intervals[0][1]:.4f}"), ("ci_high_pct", f"{100*intervals[0][2]:.4f}"),
    ("above_300_treated", int((t > 300).sum())), ("above_300_control", int((c > 300).sum())),
    ("without_above_300_reduction_pct", f"{100*n['red']:.3f}"),
    ("without_above_300_p_pooled", f"{n['p']:.6f}"),
    ("success_gap_points", f"{100*(pt-pc):.3f}"),
    ("success_low", f"{pt-pc-1.959964*se_s:.4f}"), ("success_high", f"{pt-pc+1.959964*se_s:.4f}"),
], ["quantity", "value"])
print("main.csv and intervals.csv written")
