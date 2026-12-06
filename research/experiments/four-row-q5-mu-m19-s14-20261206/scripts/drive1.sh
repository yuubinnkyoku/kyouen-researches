#!/bin/bash
cd /home/user/kwork/q5m19
spec="$1"
IFS=':' read -r perm pf pt <<< "$spec"
OUT=output/m19/s14/p${perm}_${pf}.jsonl PAIR_FROM=$pf PAIR_TO=$pt \
  timeout 280 node scripts/search_mu5.js run 19 14 $perm $((perm+1)) \
  > output/m19/s14/p${perm}_${pf}.log 2>&1
rc=$?
echo "rc=$rc spec=$spec" >> output/m19/s14/chunk_rc.log
mkdir -p /home/user/knowledge/kyouen-research/_fastlane-q5-m19-s14-kit/chunks
cp -f output/m19/s14/p${perm}_${pf}.jsonl /home/user/knowledge/kyouen-research/_fastlane-q5-m19-s14-kit/chunks/ 2>/dev/null
tail -1 output/m19/s14/p${perm}_${pf}.log
