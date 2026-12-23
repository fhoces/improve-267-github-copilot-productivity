# Improvement report: GitHub Copilot and developer productivity

**Read this first.** The main result matches: 71.17 minutes with Copilot, 160.89 without, 55.8 percent less time. Several side numbers
of the paper do not: the p-value (0.00159 here, 0.0017 printed), the interval of the reduction (21.95 to 89.57 percent, 21 to 89
printed), the success rate, the average experience, the average hours of coding, and one bar of Figure 6. Section 4 lists each one.
Table 1 cannot be reproduced from the posted file.

| | |
|---|---|
| Study | The Impact of AI on Developer Productivity: Evidence from GitHub Copilot |
| Authors | Sida Peng, Eirini Kalliamvakou, Peter Cihon and Mert Demirer, 2023 |
| Version used | arXiv 2302.06590v1, 13 February 2023, https://arxiv.org/abs/2302.06590 |
| Census score before | 4 of 7: the authors posted the experiment's data file and no code |
| Census score after | 6 of 7: code written from the paper runs on the authors' file and gives the main result; marks "our code", "from the authors' processed file" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6, under the census project's improvement protocol |
| Cost | 3.16 dollars at API list prices: 1.66 for the searches, the code and its checks and 1.50 for the second check and this repository |

## 1. Summary
The authors posted the records of their experiment without code. This repository adds code written from the paper that downloads the
records and gives the main result: 71.17 minutes with Copilot, 160.89 without, 55.8 percent less time. The new score means that anyone
can go from the posted records to that number. The records are already prepared, so the score is 6 and not 7.

## 2. What the authors published
The paper, and one data file linked from the first author's research page (https://www.sidapeng.com/research-1): 70 records and 11
columns. Searched on 23 December 2026: GitHub (two searches and the first author's account), DataCite, Crossref and the Microsoft
Research page. None has code or another file, and no journal version was found. The arXiv source, opened on 2 December, holds images only.
OSF refuses scripts. The pages of the second and third authors and of the MIT Sloan School were not opened.

## 3. What was improved
- **Main result** (`improved/code/01_main.py`): mean time by group, the reduction, the t-test, its interval, the result without the four longest
  times, and the success rate.
- **Figures** (`improved/code/02_figures.py`): Figure 6, and the four panels of Figure 5 whose variable is in the file.
- **Table 1, in part** (`improved/code/03_table1.py`): five of the eight variables. It is not the authors' regression.
- **A diagnostic** (`improved/code/05_diagnostic.py`) of why the printed p-value and interval differ slightly from ours.

## 4. How it was checked
The rule was written before the code read a completion time. The two means were already known to match from an earlier look at the file.
Both means and the reduction must be within 4 percent and round to the printed numbers.

| Number | Ours | Paper | |
|---|---|---|---|
| Mean minutes, with Copilot | 71.1714 | 71.17 | passed, main |
| Mean minutes, control | 160.8857 | 160.89 | passed, main |
| Reduction in time | 55.763% | 55.8% | passed, main |
| Completers per group | 35 and 35 | 35 | passed |
| Times above 300 minutes | 4, all control | 4, all control | passed |
| Without those four | 38.2% less time, p 0.0022 | "robust", no number | passed |
| Figure 6, with Copilot | 35 people, every bar equal | 35 | passed |
| Figure 6, control | 35 people, 4 from 75 to 100 minutes | 36 people, 5 there | **fell short**, other bars equal |
| p-value | 0.00159 | 0.0017 | **fell short** |
| Interval of the reduction | 21.95 to 89.57% | 21 to 89% | **fell short** |
| Success rate, points higher | 7.78 (-0.098 to 0.254) | 7 (-0.11 to 0.25) | **fell short** |
| Average years of experience | 4.93 | 6 | **fell short** |
| Average hours of coding a day | 6.79 | 9 | **fell short** |
| Figure 5, four panels | 70 people | 105 people | cannot match; no bar of ours is higher |

- **A possible 36th control participant (an inference, no such record is public).** The bars of the authors' Figure 6 are multiples of
  1/36 for the control group. The posted file has 35 people there. The difference is one person in the bar from 75 to 100 minutes. With
  one more control time of 91 to 97 minutes, the t-test gives the printed p-value and interval. So the printed test may have used 36
  control participants, and the printed means 35. With 36 the reduction would be about 55.2 percent.
- **What the inference does not settle.** The interval alone is weak evidence: cutting our decimals instead of rounding them also gives
  21 and 89. The p-value and the figure carry the inference. A 36th person does not explain the success rate either: 35 of 45 against 36
  of 50 is 5.8 points, not 7.
- **The test.** The paper says "t-test" and names no variance (p. 5). Neither usual form gives 0.0017 on the posted file: 0.00159 with
  the pooled variance, 0.0021 with separate variances.
- **The hours of coding.** The paper's own Figure 5 averages about 6.4 hours a day (computed from its bars), not 9.
- **The code.** The t-tests and the interval were computed by formula and by a library, and are equal. A second
  agent, which did not build the code, ran everything again from an empty folder with a new download and got the same files. It also
  computed the means, the reduction, the p-value and the interval with separate code, and read the bars of Figure 6 again.

## 5. What it does not do
- It does not start from the raw records: the repository timestamps and test results of all 95 participants are not public. The time is
  taken as the authors computed it.
- It does not reproduce Table 1. The file has no employment, income or schooling, and the printed p-values point to 64 people.
  Our standard errors are about three times the printed ones, which is not explained here. The table says nothing for or against the authors' result.
- It does not cover Figures 7 and 8 or the exit survey, which were not posted.
- It takes the numbers assigned to each group, 45 and 50, from the paper.

## 6. Choices the paper does not state
Eleven are in `improved/out/choices.tsv`. The main result needs none of them beyond using every record. The test uses the pooled variance (Welch
gives p 0.0021). The interval is that of the difference divided by the control mean. An interval that also counts the uncertainty of
the control mean is narrower: 39 to 73 percent, or 35 to 69 percent by bootstrap. Two things were changed after the first run, and
neither touches the main result: "Java" in Table 1 is read as JavaScript, and the diagnostic was added.

## 7. How to get the data
`improved/code/00_fetch.py` downloads the file from the first author's page, with no sign-in, and stops if it has changed. The file carries no
licence and holds records of people, without names. This repository therefore does not hold it.

## 8. How to run it
From the folder `improved/`, with Python 3.11 and the packages of `requirements.txt`:

    bash run_all.sh

It takes a few seconds and downloads the data file the first time.

## 9. Files
- `improved/code/`: the scripts, in order of number. `improved/run_all.sh` runs them all.
- `improved/out/`: the results, group figures only. `checks.txt` has every number beside the printed one.
- `improved/SOURCES.tsv`: the address, size, date and checksum of the authors' file, which is not in this repository.
