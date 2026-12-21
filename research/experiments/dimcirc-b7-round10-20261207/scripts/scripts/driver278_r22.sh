#!/bin/sh
cd /home/user/knowledge/kyouen-research/_dimcirc-worklist-lane
export NODE_OPTIONS=--max-old-space-size=2048
SYM_REDUCE=1 RESUME_FILE=output/worklist/T26_278.state.json SAVE_INTERVAL_MS=15000 FLUSH_FILE=output/worklist/T26_278.state.json.witnesses.jsonl node scripts/decide_2bm_v5.js cat_2_7_8.json 26
