#!/bin/bash
cd /home/user/knowledge/kyouen-research/q8-census-staging
for i in 0 1 2 3 4 5 6 7 8; do
  node depth5_search4.js $i
done
echo "ALL-REPS-DONE"