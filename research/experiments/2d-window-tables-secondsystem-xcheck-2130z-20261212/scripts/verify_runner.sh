#!/bin/bash
# usage: verify_runner.sh <dir> <transcript>  — resumable, appends one line per file
DIR=$1; TR=$2
cd /home/user/work
# trim an incomplete last line if present
if [ -f "$TR" ] && [ -s "$TR" ]; then
  last=$(tail -1 "$TR")
  case "$last" in *"WITNESS-OK"}|*"INVALID"}*) ;; *) sed -i '$ d' "$TR";; esac
fi
for f in $DIR/fw_*.json; do
  name=$(basename "$f" .json)
  grep -q "^$name " "$TR" 2>/dev/null && continue
  rest=${name#fw_}; w=${rest%%x*}; rest2=${rest#*x}; b=${rest2%%_*}; T=${rest##*_}
  r=$(python3 kit1830/scripts/verify_witness.py "$w" "$b" "$T" --file "$f" 2>/dev/null | tail -1)
  echo "$name $r" >> "$TR"
done
