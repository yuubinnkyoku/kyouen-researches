#!/bin/bash
cd /home/user/work/kyouen-fast
OUT=output/repair_2swap_all.jsonl
: > $OUT
node scripts/repair_search.js "0,2,16,18,19,21,22,25,32,37,40,59,64,67,74,78,81,83,93,97" 2swap >> $OUT 2>/dev/null
node scripts/repair_search.js "3,4,16,19,20,23,37,39,40,47,51,61,66,72,74,78,81,88,98,99" 2swap >> $OUT 2>/dev/null
node scripts/repair_search.js "2,8,10,11,19,27,40,42,43,50,56,64,71,79,82,85,88,95,96,99" 2swap >> $OUT 2>/dev/null
echo REPAIR_ALL_DONE >> $OUT
