#!/bin/bash
# run_chunks.sh — parallel chunk specs: "sigma:perm:from:to:outfile"
cd /home/user/q5
for spec in "$@"; do
  IFS=':' read -r sig perm pf pt outf <<< "$spec"
  ( OUT="output/m19/$outf" PAIR_FROM=$pf PAIR_TO=$pt timeout 250 node scripts/search_mu5.js run 19 "$sig" "$perm" $((perm+1)) >> "output/m19/${outf}.log" 2>&1; echo "rc=$? spec=$spec" >> "output/m19/chunk_rc.log" ) &
done
wait
cp -f output/m19/*.jsonl /home/user/knowledge/kyouen-research/_fastlane-q5-m19-kit/ 2>/dev/null

