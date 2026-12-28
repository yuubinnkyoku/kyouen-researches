#!/bin/bash
. /home/user/skills/data-analysis/python/library/activate.sh
cd /home/user/work/kyouen-fast
PYTHONUNBUFFERED=1 python3 scripts/indep_bad4.py > output/indep_bad4.log 2>&1
PYTHONUNBUFFERED=1 python3 scripts/milp_k10.py 2400 > output/milp_k10_run1.log 2>&1 &
bash scripts/sls_multi.sh > output/sls_multi.log 2>&1
wait
echo ALL_BACKGROUND_DONE
