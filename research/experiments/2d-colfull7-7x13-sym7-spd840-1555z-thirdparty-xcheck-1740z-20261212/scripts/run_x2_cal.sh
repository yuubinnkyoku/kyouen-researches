#!/bin/sh
# run_x2_cal.sh — X2/X5 reruns: colfull7 calibrations (sym7), sym regression
# (sym), the (5,9)@15 sym7 probe (b=9 SPD observation), and the colfull6
# cross-engine (5,11)@15 sym run. Engines are the pinned copies in input/.
# Reproduces output/{cal36_rerun,cal511_rerun,cal36_sym_rerun,cal511_sym_rerun,
# cal59_sym7_probe,cal511_sym_cf6_rerun}.json (ms field excluded on comparison).
cd "$(dirname "$0")/.."
cp input/colfull7.js input/ablib.js input/twod_capacity3.js input/colfull6.js scripts_tmp_$$/ 2>/dev/null || mkdir -p scripts_tmp_$$ && cp input/*.js scripts_tmp_$$/
node scripts_tmp_$$/colfull7.js 3 6 60 output/cal36_rerun.json sym7
node scripts_tmp_$$/colfull7.js 5 11 60 output/cal511_rerun.json sym7
node scripts_tmp_$$/colfull7.js 3 6 60 output/cal36_sym_rerun.json sym
node scripts_tmp_$$/colfull7.js 5 11 60 output/cal511_sym_rerun.json sym
node scripts_tmp_$$/colfull7.js 5 9 60 output/cal59_sym7_probe.json sym7
node scripts_tmp_$$/colfull6.js 5 11 60 output/cal511_sym_cf6_rerun.json sym
rm -rf scripts_tmp_$$
echo "X2/X5 reruns done"
