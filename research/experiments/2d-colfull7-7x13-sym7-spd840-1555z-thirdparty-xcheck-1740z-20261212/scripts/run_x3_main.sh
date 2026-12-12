#!/bin/sh
# run_x3_main.sh — X3: full independent rerun of the kit's main claim,
# (7,13)@21 colfull7 sym7. ~600-1100s single-core. Reproduces
# output/cf7_7x13_21_sym7_rerun.json; all fields except ms must match
# input/pub_cf7_7x13_21_sym7.json byte-exactly (see output/x3_verdict.json:
# X3-RERUN-OK, 19/19 fields identical, msPub=1038792 msRerun=603260).
cd "$(dirname "$0")/.."
mkdir -p scripts_tmp_$$ && cp input/colfull7.js input/ablib.js input/twod_capacity3.js scripts_tmp_$$/
time node scripts_tmp_$$/colfull7.js 7 13 7200 output/cf7_7x13_21_sym7_rerun.json sym7
rm -rf scripts_tmp_$$
