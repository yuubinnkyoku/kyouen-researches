#!/bin/bash
# Verify all swfaces69 window witnesses with the published independent predicate.
cd /home/user/kit65
: > out/verify_swfaces69.txt
ok=0; bad=0
for f in out/swfaces69/fw_*.json; do
  name=$(basename "$f" .json); rest=${name#fw_}
  w=${rest%%x*}; rest2=${rest#*x}; b=${rest2%%_*}; T=${rest##*_}
  r=$(python3 verify_witness.py "$w" "$b" "$T" --file "$f" 2>/dev/null | tail -1)
  echo "$name $r" >> out/verify_swfaces69.txt
  case "$r" in *WITNESS-OK*) ok=$((ok+1));; *) bad=$((bad+1)); echo "BAD: $name $r" >> out/verify_swfaces69.txt;; esac
done
echo "TOTAL_OK=$ok TOTAL_BAD=$bad" >> out/verify_swfaces69.txt
touch VERIFY_ALL69_DONE
