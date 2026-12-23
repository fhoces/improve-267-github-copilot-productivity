# The Impact of AI on Developer Productivity: Evidence from GitHub Copilot, code for the posted data

The authors (Peng, Kalliamvakou, Cihon and Demirer, 2023, https://arxiv.org/abs/2302.06590) posted the records of their experiment and
no code. This is code written from the paper that runs on those records. It is not the authors' code.
Read the [report](../IMPROVEMENT-REPORT.md) for what matches and what does not.

## Run it
Python 3.11 with the packages of `requirements.txt`, then `bash run_all.sh`. It takes a few seconds. The first run needs the web.

| Script | What it does | Writes |
|---|---|---|
| `code/00_fetch.py` | downloads the authors' file and stops if it is not the file used here | `inputs/authors/` |
| `code/01_main.py` | mean times, the reduction, the t-test, the interval, the result without outliers, the success rate | `out/main.csv`, `out/intervals.csv` |
| `code/02_figures.py` | Figure 6, and the four panels of Figure 5 whose variable is in the file | `out/figure6*`, `out/figure5*`, `out/participants.csv` |
| `code/03_table1.py` | part of Table 1, not the authors' specification | `out/table1_partial.csv` |
| `code/04_checks.py` | every number against the printed one | `out/checks.txt` |
| `code/05_diagnostic.py` | why the printed p-value and interval differ slightly | `out/diagnostic_36th_control.csv` |

`code/common.py` holds the address of the data and the numbers printed in the paper. `out/choices.tsv` lists the choices the paper
does not settle.

## The data are not in this repository
The file holds records of 70 people and carries no licence. It has no names, but a record joins a date, an age band, years of
experience and languages. The code downloads it from the first author's page. `inputs/` is in `.gitignore`: do not commit it.
The outputs hold group figures only.
