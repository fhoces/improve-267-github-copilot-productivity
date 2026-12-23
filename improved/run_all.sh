#!/bin/bash
# Runs everything. Needs Python 3 with the packages of requirements.txt and, the first time, the web.
set -euo pipefail
cd "$(dirname "$0")"
for s in 00_fetch 01_main 02_figures 03_table1 04_checks 05_diagnostic; do python3 "code/$s.py"; done
