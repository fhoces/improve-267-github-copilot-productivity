# Improvement of "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot" (Peng, Kalliamvakou, Cihon and Demirer)

arXiv 2302.06590v1, 13 February 2023.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the
paper by the census project, that downloads the experiment records the authors posted and computes the main result. It matches: 71.17
minutes with Copilot, 160.89 without, 55.8 percent less time. **Several side numbers do not match**, among them the p-value (0.00159
against 0.0017) and the interval (21.95 to 89.57 percent against 21 to 89). Table 1 cannot be reproduced from the posted file.
Everything is in `improved/`. It holds none of the authors' materials and no record of any participant.

## Where to get the original materials

- **The paper**: https://arxiv.org/abs/2302.06590. The authors published no code. Section 2 of the report lists the places searched.
- **The experiment records**: linked as "Link to Data" on the first author's page, https://www.sidapeng.com/research-1. The file states no
  licence and holds one record for each of 70 people, without names. The code downloads it and stops if it has changed.
  Please do not commit it.

## Running

Python 3.11 with the packages of `improved/requirements.txt`. From `improved/`:

    bash run_all.sh      # a few seconds; needs the web the first time
