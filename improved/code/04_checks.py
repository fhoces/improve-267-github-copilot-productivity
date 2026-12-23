"""Every pair of numbers, ours against printed, with the verdict of the rule fixed before the run."""
import csv

from common import OUT, PRINTED as P


def table(name):
    with open(OUT / name) as f:
        return list(csv.DictReader(f))


m = {r["quantity"]: float(r["value"]) for r in table("main.csv")}
part = {r["quantity"]: float(r["value"]) for r in table("participants.csv")}
f6, f5 = table("figure6_counts.csv"), table("figure5_counts.csv")
lines, main_ok = [], True


def say(kind, what, ours, printed, ok):
    global main_ok
    if kind == "MAIN":
        main_ok &= ok
    lines.append(f"{'PASS' if ok else 'MISS'}  {kind:4}  {what}: ours {ours}, printed {printed}")


def close(x, y):
    return abs(x / y - 1) <= 0.04


for g in ("treated", "control"):
    x, y = m[f"mean_minutes_{g}"], P[f"mean_{g}"]
    say("MAIN", f"mean minutes, {g}", f"{x:.4f}", y, close(x, y) and f"{x:.2f}" == f"{y:.2f}")
x = m["reduction_pct"]
say("MAIN", "reduction in percent", f"{x:.3f}", P["reduction_pct"],
    close(x, P["reduction_pct"]) and f"{x:.1f}" == f"{P['reduction_pct']:.1f}")

for g in ("treated", "control"):
    say("S1", f"completers, {g}", int(m[f"completers_{g}"]), P["completed_each"],
        m[f"completers_{g}"] == P["completed_each"])
say("S2", "p-value, pooled t-test", f"{m['p_pooled']:.5f}", P["p_value"],
    f"{m['p_pooled']:.4f}" == f"{P['p_value']:.4f}")
lines.append(f"      S2    p-value, Welch, for information: {m['p_welch']:.5f}")
for e in ("low", "high"):
    x = m[f"ci_{e}_pct"]
    assert f"{x:.2f}" == table("intervals.csv")[0][f"{e}_pct"], "main.csv and intervals.csv differ"
    say("S3", f"interval of the reduction, {e} end", f"{x:.2f}", P[f"ci_{e}"], round(x) == P[f"ci_{e}"])
say("S4", "times above 300 minutes, control and treated",
    f"{int(m['above_300_control'])} and {int(m['above_300_treated'])}", "4 and 0",
    m["above_300_control"] == 4 and m["above_300_treated"] == 0)
say("S5", "robust without the times above 300: reduction and p",
    f"{m['without_above_300_reduction_pct']:.1f} percent, p {m['without_above_300_p_pooled']:.4f}",
    "robust, no number",
    m["without_above_300_reduction_pct"] > 0 and m["without_above_300_p_pooled"] < 0.05)
for g in ("treated", "control"):
    rows = [r for r in f6 if r["group"] == g]
    off = [r for r in rows if r["difference"] != "0"]
    note = "; ".join(f"minutes {r['from_minute']} to {r['to_minute']}: {r['posted_file']} against "
                     f"{r['authors_figure']}" for r in off)
    say("S6", f"Figure 6, {g}, people in the bars",
        f"{sum(int(r['posted_file']) for r in rows)}" + (f" ({note})" if note else ""),
        sum(int(r["authors_figure"]) for r in rows), not off)
say("S7", "success rate, points higher", f"{m['success_gap_points']:.2f}", P["success_gap"],
    round(m["success_gap_points"]) == P["success_gap"])
say("S7", "success rate, interval", f"{m['success_low']:.3f} to {m['success_high']:.3f}",
    f"{P['success_low']} to {P['success_high']}",
    round(m["success_low"], 2) == P["success_low"] and round(m["success_high"], 2) == P["success_high"])
say("S8", "percent aged 25 to 34", f"{part['share_aged_25_34_pct']:.1f}", "most",
    part["share_aged_25_34_pct"] > 50)
for k, q, what in (("mean_experience_years", "experience", "average years of experience"),
                   ("mean_hours_coding_a_day", "hours", "average hours of coding a day")):
    say("S8", what, f"{part[k]:.2f}", P[q], round(part[k]) == P[q])
bars = [r for r in f5 if r["bar"] != "sum of bars"]
over = [f"{r['panel']} {r['bar']}: {r['posted_file']} against {r['authors_figure']}"
        for r in bars if r["fits_inside"] == "NO"]
say("S9", "Figure 5, bars higher than the authors' (70 people against 105)",
    len(over), 0, not over)
lines += [f"            {o}" for o in over]
lines += ["", "MAIN OUTPUT: " + ("MATCH" if main_ok else "NO MATCH"),
          "Table 1 has no verdict: three of its eight covariates are not in the posted file."]
(OUT / "checks.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
