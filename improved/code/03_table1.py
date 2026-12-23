"""Table 1, in part. NOT the authors' specification: the posted file lacks three of the eight
covariates (employment, income, college), and the printed p-values point to 64 people, not 70.
"Java" in the printed table is read as JavaScript: nobody in the file names Java as favourite."""
import numpy as np
import statsmodels.api as sm

from common import load, write

d = load()
p = d.treat.mean()
y = d.minutes * np.where(d.treat == 1, 1 / p, -1 / (1 - p))   # Horvitz-Thompson transformation
lang = d.language.str.strip().str.lower()
X = {"Programming experience (years)": d.experience, "Hours of programming per day": d.hours,
     "Age: 25-44": (d.age != "18-24").astype(float),
     "Language Preference: Java": (lang == "javascript").astype(float),
     "Language Preference: Python": (lang == "python").astype(float)}
M = sm.add_constant(np.column_stack([v.astype(float) for v in X.values()]))
f = sm.OLS(y.to_numpy(float), M).fit()
PRINTED = {"(Intercept)": (78.01, 67.84), "Programming experience (years)": (8.23, 4.36),
           "Hours of programming per day": (-11.70, 4.74), "Age: 25-44": (-74.55, 33.52),
           "Language Preference: Java": (-11.77, 33.16), "Language Preference: Python": (22.90, 42.19)}
rows = []
for name, b, s in zip(["(Intercept)", *X], f.params, f.bse):
    pb, ps = PRINTED[name]
    rows.append((name, f"{b:.2f}", f"{s:.2f}", pb, ps, "same" if b * pb > 0 else "opposite"))
write("table1_partial.csv", rows, ["term", "ours_5_covariates", "ours_se",
                                   "printed_8_covariates", "printed_se", "sign"])
print("table1_partial.csv written: 70 people, 5 of 8 covariates, not the authors' specification")
