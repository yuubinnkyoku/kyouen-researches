#!/usr/bin/env python3
"""caps-m4row en-scan transition-structure kit (k=28..35, EIGHT published tables).

Row-wise transition-point anatomy of ALL EIGHT published en_scan failure
tables (T28..T35-EXACT kit outputs): suffix law, N-independent count law
count(r) = k+2-r, exit sequences with gaps in {1,2}, the stall <-> missing-exit
bijection, the dipping-exit anomaly law (every count anomaly sits at
N = exit(r)-1), and the identical/deviant stall split. Extends the K8492
stall series (k=28..34: 0, 2+1, 4, 4, 7, 5, 10) with k=35: 9 identical
stalls + 3 deviant, and records two k=35 law breaks (band-start 48-k fails:
f_55 = 14 != 13; start gap = 3, first ever after {1,2} at k=28..34).

Gates (fail-closed, exit 1 on any failure):
  G1 literal integrity + suffix law + window/NEXP law + band-start law
  G2 count law + anomaly census (9 anomalies, all at exit-1, dipped counts)
  G3 exit law (contiguity, strict increase, gaps in {1,2}, first/last exit)
  G4 stall census + missing-exit bijection + K8492 series cross-check
  G5 recompute: import the 8 published kit modules from a repo checkout
     (git blob SHA pinned), machine-read their g4 parameters, rebuild
     famP/famS, recompute all 8 tables, compare to the embedded literals
     (0 mismatches); also re-extract the tables from the published output
     jsons and compare (machine provenance of every literal)
  G6 tamper battery: 10 single-entry mutations of the embedded tables,
     each must be detected by the structure gates

Usage:
    python3 verify_entrans.py <repo_root>            # full run incl. G5
    python3 verify_entrans.py <repo_root> --no-g5    # structure gates only

Output: entrans_verification.json next to this script's kit output dir
(--out PATH to override). Deterministic; rerun is byte-identical.
"""
import copy
import hashlib
import json
import re
import sys
import time
from pathlib import Path

KS = [28, 29, 30, 31, 32, 33, 34, 35]

# ---------------- embedded literals (machine-generated) ----------------
# TRANS[k][N] = {row: negative_count} exactly as published in
# research/experiments/caps-m4row-t{k}exact-20270102/output/t{k}_verification.json
TRANS = TRANS = {
    28: {  # en_scan_base90, N=55..64
        55: {20: 10, 21: 9, 22: 8, 23: 7, 24: 6, 25: 5, 26: 4, 27: 3},
        56: {21: 9, 22: 8, 23: 7, 24: 6, 25: 5, 26: 4, 27: 3},
        57: {22: 8, 23: 7, 24: 6, 25: 5, 26: 4, 27: 3},
        58: {23: 7, 24: 6, 25: 5, 26: 4, 27: 3},
        59: {24: 6, 25: 5, 26: 4, 27: 3},
        60: {24: 2, 25: 5, 26: 4, 27: 3},
        61: {25: 3, 26: 4, 27: 3},
        62: {26: 4, 27: 3},
        63: {27: 3},
        64: {},
    },
    29: {  # en_scan_base94, N=55..68
        55: {19: 12, 20: 11, 21: 10, 22: 9, 23: 8, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        56: {20: 11, 21: 10, 22: 9, 23: 8, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        57: {20: 11, 21: 10, 22: 9, 23: 8, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        58: {21: 10, 22: 9, 23: 8, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        59: {22: 9, 23: 8, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        60: {23: 8, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        61: {23: 8, 24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        62: {24: 7, 25: 6, 26: 5, 27: 4, 28: 3},
        63: {25: 6, 26: 5, 27: 4, 28: 3},
        64: {26: 5, 27: 4, 28: 3},
        65: {27: 4, 28: 3},
        66: {28: 3},
        67: {},
        68: {},
    },
    30: {  # en_scan_base99, N=55..71
        55: {18: 14, 19: 13, 20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        56: {18: 14, 19: 13, 20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        57: {19: 13, 20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        58: {20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        59: {20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        60: {21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        61: {22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        62: {23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        63: {23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        64: {24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        65: {25: 7, 26: 6, 27: 5, 28: 4, 29: 3},
        66: {26: 6, 27: 5, 28: 4, 29: 3},
        67: {27: 5, 28: 4, 29: 3},
        68: {28: 4, 29: 3},
        69: {29: 3},
        70: {29: 3},
        71: {},
    },
    31: {  # en_scan_base103, N=55..74
        55: {17: 16, 18: 15, 19: 14, 20: 13, 21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        56: {17: 16, 18: 15, 19: 14, 20: 13, 21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        57: {18: 15, 19: 14, 20: 13, 21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        58: {18: 15, 19: 14, 20: 13, 21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        59: {19: 14, 20: 13, 21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        60: {20: 13, 21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        61: {20: 13, 21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        62: {21: 12, 22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        63: {22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        64: {22: 11, 23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        65: {23: 10, 24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        66: {24: 9, 25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        67: {25: 8, 26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        68: {26: 7, 27: 6, 28: 5, 29: 4, 30: 3},
        69: {26: 4, 27: 6, 28: 5, 29: 4, 30: 3},
        70: {27: 6, 28: 5, 29: 4, 30: 3},
        71: {28: 5, 29: 4, 30: 3},
        72: {29: 4, 30: 3},
        73: {30: 3},
        74: {},
    },
    32: {  # en_scan_base108, N=55..78
        55: {16: 18, 17: 17, 18: 16, 19: 15, 20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        56: {16: 18, 17: 17, 18: 16, 19: 15, 20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        57: {17: 17, 18: 16, 19: 15, 20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        58: {17: 17, 18: 16, 19: 15, 20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        59: {18: 16, 19: 15, 20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        60: {19: 15, 20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        61: {19: 15, 20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        62: {20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        63: {20: 14, 21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        64: {21: 13, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        65: {22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        66: {22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        67: {23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        68: {24: 10, 25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        69: {25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        70: {25: 9, 26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        71: {26: 8, 27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        72: {27: 7, 28: 6, 29: 5, 30: 4, 31: 3},
        73: {28: 6, 29: 5, 30: 4, 31: 3},
        74: {29: 5, 30: 4, 31: 3},
        75: {30: 4, 31: 3},
        76: {31: 3},
        77: {31: 3},
        78: {},
    },
    33: {  # en_scan_base112, N=55..81
        55: {15: 20, 16: 19, 17: 18, 18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        56: {15: 7, 16: 19, 17: 18, 18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        57: {16: 19, 17: 18, 18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        58: {16: 17, 17: 18, 18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        59: {17: 18, 18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        60: {17: 7, 18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        61: {18: 17, 19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        62: {19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        63: {19: 16, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        64: {20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        65: {20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        66: {21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        67: {22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        68: {22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        69: {23: 12, 24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        70: {24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        71: {24: 11, 25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        72: {25: 10, 26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        73: {26: 9, 27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        74: {27: 8, 28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        75: {28: 7, 29: 6, 30: 5, 31: 4, 32: 3},
        76: {29: 6, 30: 5, 31: 4, 32: 3},
        77: {29: 6, 30: 5, 31: 4, 32: 3},
        78: {30: 5, 31: 4, 32: 3},
        79: {31: 4, 32: 3},
        80: {32: 3},
        81: {},
    },
    34: {  # en_scan_base117, N=55..85
        55: {14: 22, 15: 21, 16: 20, 17: 19, 18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        56: {15: 21, 16: 20, 17: 19, 18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        57: {15: 21, 16: 20, 17: 19, 18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        58: {16: 20, 17: 19, 18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        59: {16: 20, 17: 19, 18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        60: {17: 19, 18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        61: {17: 19, 18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        62: {18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        63: {18: 18, 19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        64: {19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        65: {19: 17, 20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        66: {20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        67: {20: 16, 21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        68: {21: 15, 22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        69: {22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        70: {22: 14, 23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        71: {23: 13, 24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        72: {24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        73: {24: 12, 25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        74: {25: 11, 26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        75: {26: 10, 27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        76: {27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        77: {27: 9, 28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        78: {28: 8, 29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        79: {29: 7, 30: 6, 31: 5, 32: 4, 33: 3},
        80: {30: 6, 31: 5, 32: 4, 33: 3},
        81: {31: 5, 32: 4, 33: 3},
        82: {32: 4, 33: 3},
        83: {33: 3},
        84: {33: 3},
        85: {},
    },
    35: {  # en_scan_base121, N=55..88
        55: {14: 23, 15: 22, 16: 21, 17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        56: {14: 23, 15: 22, 16: 21, 17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        57: {14: 17, 15: 22, 16: 21, 17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        58: {15: 22, 16: 21, 17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        59: {15: 22, 16: 21, 17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        60: {16: 21, 17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        61: {16: 21, 17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        62: {17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        63: {17: 20, 18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        64: {18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        65: {18: 19, 19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        66: {19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        67: {19: 18, 20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        68: {20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        69: {20: 17, 21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        70: {21: 16, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        71: {22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        72: {22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        73: {23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        74: {23: 5, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        75: {24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        76: {25: 12, 26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        77: {26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        78: {26: 11, 27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        79: {27: 10, 28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        80: {28: 9, 29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        81: {29: 8, 30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        82: {30: 7, 31: 6, 32: 5, 33: 4, 34: 3},
        83: {30: 3, 31: 6, 32: 5, 33: 4, 34: 3},
        84: {31: 6, 32: 5, 33: 4, 34: 3},
        85: {32: 5, 33: 4, 34: 3},
        86: {33: 4, 34: 3},
        87: {34: 3},
        88: {},
    },
}

PINS = PINS = {
    "A0": {28: 92, 29: 96, 30: 101, 31: 105, 32: 110, 33: 114, 34: 119, 35: 123},
    "F55": {28: 20, 29: 19, 30: 18, 31: 17, 32: 16, 33: 15, 34: 14, 35: 14},
    "START_GAP": {28: 1, 29: 1, 30: 2, 31: 2, 32: 2, 33: 2, 34: 1, 35: 3},
    "IDENT": {28: 0, 29: 2, 30: 4, 31: 4, 32: 7, 33: 5, 34: 10, 35: 9},
    "DEVIANT": {28: 1, 29: 0, 30: 0, 31: 1, 32: 0, 33: 3, 34: 0, 35: 3},
    "ANOM": {28: 2, 29: 0, 30: 0, 31: 1, 32: 0, 33: 3, 34: 0, 35: 3},
    "WINDOW_END": {28: 64, 29: 68, 30: 71, 31: 74, 32: 78, 33: 81, 34: 85, 35: 88},
}

# K8492 (caps-m4row-enscan-threshold-k28-30-20270102) published stall
# series for k=28..34: k=29 is "2 nontrivial + 1 trivial post-pass pair".
K8492_SERIES = {28: 0, 29: 2, 30: 4, 31: 4, 32: 7, 33: 5, 34: 10}

# git blob SHAs of the eight published kit scripts (provenance pins for G5).
BLOB_SHA = BLOB_SHA = {
    28: "4f8a3dea47198ec456b85f90ed03fadb84b4c3a5",
    29: "a813577b5652901f2b24dae3698bc01e7fb0a72e",
    30: "9062e9f4825925fc4b7273aa462743817734ab00",
    31: "dcc6810625e2ce1703b29e230f060ba0c72c429f",
    32: "19749da882dc8bf38c5db540863cf1319a76d993",
    33: "653824be82e28d2004b1e3e217fa6dec877085bd",
    34: "751e0cc6a1c49da992257dbe55cc57d78faa7b90",
    35: "3f36104fef5db16957c966242804072d8c0546fe",
}

PUBKIT = "research/experiments/caps-m4row-t{k}exact-20270102/scripts/verify_t{k}exact.py"
PUBOUT = "research/experiments/caps-m4row-t{k}exact-20270102/output/t{k}_verification.json"


# ---------------- structure core (shared by gates and tamper battery) ----
def structure_failures(tables, pins):
    """Run G1-G4 checks on (tables, pins); return list of failure strings."""
    bad = []

    def fail(msg):
        bad.append(msg)

    for k in KS:
        scan = tables[k]
        Ns = sorted(scan)
        a0 = pins["A0"][k]
        nexp = a0 - k
        if Ns[0] != 55:
            fail("G1 k=%d window start %d != 55" % (k, Ns[0]))
        if Ns != list(range(55, pins["WINDOW_END"][k] + 1)):
            fail("G1 k=%d window not contiguous 55..%d" % (k, pins["WINDOW_END"][k]))
        # empty-set law: empty exactly at N >= NEXP inside the window
        for N in Ns:
            if (not scan[N]) != (N >= nexp):
                fail("G1 k=%d N=%d empty-set law (NEXP=%d)" % (k, N, nexp))
        # suffix law + firsts
        firsts = {}
        for N in Ns:
            rows = sorted(scan[N])
            if rows:
                if rows != list(range(rows[0], k)):
                    fail("G1 k=%d N=%d bad rows not a contiguous suffix" % (k, N))
            firsts[N] = rows[0] if rows else -1
        if firsts[55] != pins["F55"][k]:
            fail("G1 k=%d f55 %d != pin %d" % (k, firsts[55], pins["F55"][k]))
        # band-start law: 48-k holds for k=28..34, k=35 breaks it (f=14)
        if k <= 34 and firsts[55] != 48 - k:
            fail("G1 k=%d band-start law f55 != 48-k" % k)
        if k == 35 and firsts[55] != 14:
            fail("G1 k=35 band-start break f55 != 14")
        # G2: count law + anomaly census
        anoms = {}
        for N in Ns:
            for r, c in scan[N].items():
                if c != k + 2 - r:
                    anoms[(N, r)] = c
                    if not (1 <= c < k + 2 - r):
                        fail("G2 k=%d anomaly (%d,%d) count %d not a proper dip" % (k, N, r, c))
        if len(anoms) != pins["ANOM"][k]:
            fail("G2 k=%d anomaly census %d != pin %d" % (k, len(anoms), pins["ANOM"][k]))
        # G3: exit law
        exits = {}
        for r in range(firsts[55], k):
            badn = [N for N in Ns if r in scan[N]]
            if not badn:
                fail("G3 k=%d row %d never bad" % (k, r))
                continue
            if badn != list(range(badn[0], badn[-1] + 1)):
                fail("G3 k=%d row %d bad-Ns not contiguous" % (k, r))
            exits[r] = badn[-1] + 1
        seq = [exits[r] for r in sorted(exits)]
        if seq != sorted(seq) or len(set(seq)) != len(seq):
            fail("G3 k=%d exits not strictly increasing" % k)
        for g in (b - a for a, b in zip(seq, seq[1:])):
            if g not in (1, 2):
                fail("G3 k=%d exit gap %d not in {1,2}" % (k, g))
        if seq and seq[0] != 55 + pins["START_GAP"][k]:
            fail("G3 k=%d first exit %d != 55+gap %d" % (k, seq[0], 55 + pins["START_GAP"][k]))
        if seq and seq[-1] != nexp:
            fail("G3 k=%d last exit %d != NEXP %d" % (k, seq[-1], nexp))
        for (N, r) in anoms:
            if N != exits.get(r, -99) - 1:
                fail("G3 k=%d anomaly (%d,%d) not at exit-1" % (k, N, r))
        # G4: stall census + bijection
        ident, deviant = [], []
        for N, Nn in zip(Ns, Ns[1:]):
            if Nn != N + 1 or not scan[N]:
                continue
            if sorted(scan[N]) == sorted(scan[Nn]):
                (ident if scan[N] == scan[Nn] else deviant).append(N)
        if len(ident) != pins["IDENT"][k]:
            fail("G4 k=%d identical stalls %d != pin %d" % (k, len(ident), pins["IDENT"][k]))
        if len(deviant) != pins["DEVIANT"][k]:
            fail("G4 k=%d deviant stalls %d != pin %d" % (k, len(deviant), pins["DEVIANT"][k]))
        exitset = set(seq)
        missing = [N for N in Ns if scan[N] and N + 1 in scan and (N + 1) not in exitset]
        if sorted(missing) != sorted(ident + deviant):
            fail("G4 k=%d stall <-> missing-exit bijection broken" % k)
        for N in deviant:
            if not any((N + 1, r) in anoms for r in scan[N]):
                fail("G4 k=%d deviant stall %d without anomaly at N+1" % (k, N))
        for N in ident:
            if any((N + 1, r) in anoms for r in scan[N]):
                fail("G4 k=%d identical stall %d carries an anomaly at N+1" % (k, N))
        if k in K8492_SERIES and len(ident) != K8492_SERIES[k]:
            fail("G4 k=%d identical stalls %d != K8492 published %d" % (k, len(ident), K8492_SERIES[k]))
    return bad


def anatomy_record(tables, pins):
    rec = {}
    for k in KS:
        scan = tables[k]
        Ns = sorted(scan)
        firsts = {N: (min(scan[N]) if scan[N] else -1) for N in Ns}
        anoms = {"%d,%d" % (N, r): c for N in Ns for r, c in scan[N].items() if c != k + 2 - r}
        exits = {}
        for r in range(firsts[55], k):
            exits[r] = max(N for N in Ns if r in scan[N]) + 1
        seq = [exits[r] for r in sorted(exits)]
        ident, deviant = [], []
        for N, Nn in zip(Ns, Ns[1:]):
            if Nn == N + 1 and scan[N] and sorted(scan[N]) == sorted(scan[Nn]):
                (ident if scan[N] == scan[Nn] else deviant).append(N)
        rec[str(k)] = {
            "a0": pins["A0"][k], "nexp": pins["A0"][k] - k,
            "window": [Ns[0], Ns[-1]], "f55": firsts[55],
            "band_law_48_minus_k": (firsts[55] == 48 - k),
            "start_gap": seq[0] - 55,
            "rows": len(seq), "exits": {str(r): exits[r] for r in sorted(exits)},
            "gaps": [b - a for a, b in zip(seq, seq[1:])],
            "anomalies": anoms,
            "identical_stalls": ident, "deviant_stalls": deviant,
        }
    return rec


# ---------------- G5: recompute from the published kit modules -------------
def recompute_k(repo_root, k):
    """Import the published kit module, machine-read its g4 parameters,
    rebuild famP/famS, recompute the en_scan table. Returns (table, params)."""
    sys.path.insert(0, str(Path(repo_root) / ("research/experiments/caps-m4row-t%dexact-20270102/scripts" % k)))
    import importlib
    modname = "verify_t%dexact" % k
    try:
        mod = importlib.import_module(modname)
    finally:
        sys.path.pop(0)
    src = Path(repo_root, PUBKIT.format(k=k)).read_text()
    sbytes = Path(repo_root, PUBKIT.format(k=k)).read_bytes()
    blob = hashlib.sha1(b"blob %d\x00" % len(sbytes) + sbytes).hexdigest()
    if blob != BLOB_SHA[k]:
        raise AssertionError("G5 k=%d published script blob sha %s != pin %s" % (k, blob[:8], BLOB_SHA[k][:8]))
    kk = mod.K
    if kk != k:
        raise AssertionError("G5 k=%d module K=%d" % (k, kk))
    a0, nexp = mod.A0, mod.NEXP
    if a0 - k != nexp:
        raise AssertionError("G5 k=%d A0-k != NEXP" % k)
    m = re.search(r"apts = list\(range\((\d+), (\d+)\)\)", src)
    s = re.search(r"spts = list\(range\((\d+), (\d+)\)\)", src)
    if not m or not s:
        raise AssertionError("G5 k=%d apts/spts not found" % k)
    apts = list(range(int(m.group(1)), int(m.group(2))))
    spts = list(range(int(s.group(1)), int(s.group(2))))
    if len(apts) != k + 1 or len(spts) != k:
        raise AssertionError("G5 k=%d apt/spt counts %d/%d" % (k, len(apts), len(spts)))
    pf = re.search(r"Pv = \{a: (P\d+_s_coeffs\(a, \d+, \d+\)) for a in apts\}", src)
    sf = re.search(r"Sv = \{a: (R\d+p_s_coeffs\(a\)) for a in spts\}", src)
    if not pf or not sf:
        raise AssertionError("G5 k=%d P/S family call not found" % k)
    pargs = [int(x) for x in re.findall(r"\d+", pf.group(1))]
    if pargs != [k, k - 1, k - 1]:
        raise AssertionError("G5 k=%d P-family args %s" % (k, pargs))
    pfam = getattr(mod, "P%d_s_coeffs" % k)
    sfam = getattr(mod, "R%dp_s_coeffs" % (k - 1))
    nwin = re.search(r"for Nsc in range\(55, (\d+)\):", src)
    evr = re.search(r"for a in range\((\d+), (\d+)\)\]", src[nwin.end():] if nwin else "")
    if not nwin or not evr:
        raise AssertionError("G5 k=%d scan window/eval range not found" % k)
    win_end = int(nwin.group(1))
    base, eval_end = int(evr.group(1)), int(evr.group(2))
    if base != a0 - 2:
        raise AssertionError("G5 k=%d base %d != A0-2" % (k, base))
    if eval_end - base not in (k, k + 1):
        raise AssertionError("G5 k=%d eval points %d" % (k, eval_end - base))
    if win_end not in (nexp + 1, nexp + 2):
        raise AssertionError("G5 k=%d window end %d vs NEXP %d" % (k, win_end, nexp))
    x0 = apts[0]
    Pv = {a: pfam(a, k - 1, k - 1) for a in apts}
    Sv = {a: sfam(a) for a in spts}
    famP = [mod.newton_from_values([Pv[a][i] for a in apts]) for i in range(k)]
    famS = [mod.newton_from_values([Sv[a][i] for a in spts]) for i in range(k)]
    table = {}
    for Nsc in range(55, win_end):
        badr = {}
        for i in range(k):
            ev = [k ** Nsc * mod.newton_eval(famP[i], x0, a)
                  - k * (k - 1) ** Nsc * mod.newton_eval(famS[i], x0, a)
                  for a in range(base, eval_end)]
            nc = mod.newton_from_values(ev)
            nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nbad:
                badr[i] = nbad
        table[Nsc] = badr
    params = {"apts": [apts[0], apts[-1]], "spts": [spts[0], spts[-1]],
              "base": base, "eval_points": eval_end - base,
              "window": [55, win_end - 1], "blob_sha": blob}
    return table, params


# ---------------- G6: tamper battery ---------------------------------------
def tamper_battery(tables, pins):
    cases = []

    def mutated(name, fn):
        t = copy.deepcopy(tables)
        p = copy.deepcopy(pins)
        fn(t, p)
        fails = structure_failures(t, p)
        cases.append({"case": name, "detected": bool(fails),
                      "first_failure": fails[0] if fails else None})
        return cases[-1]

    def setc(k, N, r, c):
        def f(t, p):
            t[k][N][r] = c
        return f

    def delrow(k, N, r):
        def f(t, p):
            del t[k][N][r]
        return f

    def addrow(k, N, r, c):
        def f(t, p):
            t[k][N][r] = c
        return f

    mutated("m01: k29 N57 row20 count 11->10 (breaks count law + identical stall)",
            setc(29, 57, 20, 10))
    mutated("m02: k28 anomaly (60,24) 2->6 (anomaly disappears, census mismatch)",
            setc(28, 60, 24, 6))
    mutated("m03: k31 N69 row26 dropped (suffix law + anomaly census + exit)",
            delrow(31, 69, 26))
    mutated("m04: k34 N70 phantom row 5 (suffix law + count law)",
            addrow(34, 70, 5, 31))
    mutated("m05: k32 row31 removed from N77 (last exit != NEXP + gap law)",
            delrow(32, 77, 31))
    mutated("m06: k35 row14 removed from N55 (f55 pin + band-start break shape)",
            delrow(35, 55, 14))
    mutated("m07: k33 anomaly (58,16) 17->19 (becomes clean, census mismatch)",
            setc(33, 58, 16, 19))
    mutated("m08: k30 N60 row21 count 11->12 (count law)",
            setc(30, 60, 21, 12))
    mutated("m09: k34 N84 emptied early (empty-set law + last exit)",
            lambda t, p: t[34].__setitem__(84, {}))
    mutated("m10: k29 N56 row20 dropped (suffix law + stall bijection)",
            delrow(29, 56, 20))
    return cases


# ---------------- main ------------------------------------------------------
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    out_path = None
    for a in flags:
        if a.startswith("--out="):
            out_path = a[len("--out="):]
    repo_root = args[0] if args else None
    run_g5 = "--no-g5" not in flags
    if run_g5 and repo_root is None:
        print("usage: verify_entrans.py <repo_root> [--no-g5] [--out=PATH]")
        sys.exit(2)
    t0 = time.time()
    result = {"kit": "caps-m4row-entrans-20270102", "status": None, "gates": {}}

    fails = structure_failures(TRANS, PINS)
    n_struct = sum(len(TRANS[k][N]) for k in KS for N in TRANS[k])
    n_window = sum(len(TRANS[k]) for k in KS)
    n_rows = sum(len([r for r in range(min(TRANS[k][55]), k)]) for k in KS)
    result["gates"]["g1_g4_structure"] = {
        "status": "PASS" if not fails else "FAIL",
        "checks": n_struct + n_window + n_rows + n_window,
        "bad_entries_total": n_struct, "window_N_total": n_window,
        "rows_total": n_rows,
        "failures": fails,
    }

    tamper = tamper_battery(TRANS, PINS)
    result["gates"]["g6_tamper"] = {
        "status": "PASS" if all(c["detected"] for c in tamper) else "FAIL",
        "cases": tamper, "detected": sum(1 for c in tamper if c["detected"]),
        "total": len(tamper),
    }

    if run_g5:
        recompute_ok = True
        rk = {}
        params = {}
        for k in KS:
            t1 = time.time()
            try:
                table, prm = recompute_k(repo_root, k)
            except Exception as e:
                recompute_ok = False
                rk[str(k)] = {"status": "FAIL", "error": str(e)[:300]}
                continue
            mism = []
            for N in sorted(TRANS[k]):
                if table.get(N) != TRANS[k][N]:
                    mism.append(N)
            # also compare against the published output json in the repo
            pub = json.loads(Path(repo_root, PUBOUT.format(k=k)).read_text())
            pkey = [s for s in pub if s.startswith("en_scan")][0]
            pubtab = {int(N): {int(r): c for r, c in rec["bad_rows"].items()}
                      for N, rec in pub[pkey].items()}
            prov_ok = all(pubtab[N] == TRANS[k][N] for N in TRANS[k])
            ok = not mism and prov_ok
            recompute_ok = recompute_ok and ok
            rk[str(k)] = {"status": "PASS" if ok else "FAIL",
                          "recompute_mismatch_N": mism,
                          "published_json_provenance": prov_ok,
                          }
            params[str(k)] = prm
        result["gates"]["g5_recompute"] = {
            "status": "PASS" if recompute_ok else "FAIL",
            "kits": rk, "params": params,
        }

    result["anatomy"] = anatomy_record(TRANS, PINS)
    ok = all(g["status"] == "PASS" for g in result["gates"].values())
    result["status"] = "ALL PASS" if ok else "FAIL"
    print("seconds: %.2f" % (time.time() - t0))
    result["statement"] = ("row-wise transition anatomy of the eight published en_scan failure tables "
                           "(k=28..35): suffix law; count law count(r)=k+2-r N-independent; exits strictly "
                           "increasing with gaps in {1,2}; last exit = NEXP = a0(k)-k; every count anomaly at "
                           "N=exit(r)-1 (dipping exit); stalls <-> missing exits; identical/deviant stall "
                           "split 0/2/4/4/7/5/10/9 vs 1/0/0/1/0/3/0/3; k=35 breaks the 48-k band-start law "
                           "(f55=14) and the start-gap {1,2} law (gap 3)")
    if out_path is None:
        out_path = Path(__file__).parent.parent / "output/entrans_verification.json"
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("status:", result["status"])
    for gname, g in result["gates"].items():
        print(" ", gname, g["status"])
    if result["status"] != "ALL PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()
