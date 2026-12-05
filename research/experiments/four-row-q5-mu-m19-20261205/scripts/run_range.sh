#!/bin/bash
# run_range.sh — parallel range specs: "sigma:permStart:permEnd:outfile"
cd /home/user/q5
for spec in "$@"; do
  IFS=':' read -r sig ps pe outf <<< "$spec"
  ( OUT="output/m19/$outf" timeout 250 node scripts/search_mu5.js run 19 "$sig" "$ps" "$pe" >> "output/m19/${outf}.log" 2>&1; echo "rc=$? spec=$spec" >> "output/m19/chunk_rc.log" ) &
done
wait
cp -f output/m19/*.jsonl /home/user/knowledge/kyouen-research/_fastlane-q5-m19-kit/ 2>/dev/null

