"""Why the printed p-value and interval differ slightly from ours. A diagnostic: it changes no result.

An inference: the bars of the authors' Figure 6 are multiples of 1/36 for the control group, and the
posted file has 35 people there. The difference is one person in the bar from 75 to 100 minutes. This script puts one more control time in that bar, minute by
minute, and shows what the t-test and its interval would then print. That time is hypothetical."""
import numpy as np
from scipy import stats

from common import load, write

d = load()
t = d.loc[d.treat == 1, "minutes"].to_numpy(float)
c = d.loc[d.treat == 0, "minutes"].to_numpy(float)
rows = []
for x in range(75, 100):
    k = np.append(c, x)
    r = stats.ttest_ind(k, t, equal_var=True)
    ci = r.confidence_interval(0.95)
    lo, hi = 100 * ci.low / k.mean(), 100 * ci.high / k.mean()
    fits = f"{r.pvalue:.4f}" == "0.0017" and round(lo) == 21 and round(hi) == 89
    rows.append((x, f"{k.mean():.2f}", f"{100*(1-t.mean()/k.mean()):.2f}", f"{r.pvalue:.5f}",
                 f"{lo:.2f}", f"{hi:.2f}", "yes" if fits else "no"))
write("diagnostic_36th_control.csv", rows,
      ["hypothetical_minutes", "control_mean", "reduction_pct", "p_pooled", "ci_low_pct",
       "ci_high_pct", "gives_printed_p_and_interval"])
ok = [r[0] for r in rows if r[-1] == "yes"]
print(f"with a 36th control time of {min(ok)} to {max(ok)} minutes ({len(ok)} values) the test prints "
      "p 0.0017 and 21 to 89 percent" if ok else "no value of a 36th time gives the printed test")
