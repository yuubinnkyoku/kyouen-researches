#!/bin/bash
# drive_pair.sh KID1 KEY1 LEGAL1 [KID2 KEY2 LEGAL2] -- run measure_one for 1-2
# keys within one call, each under timeout 280 (bash-call cap). Torn-row safe:
# after each run, incomplete trailing lines in gate/third raws are removed
# before the next resume (skip-grep would otherwise match a torn prefix).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
T=280
repair_torn() { # $1=kid
  for f in "$RAW/gate-$1.txt" "$RAW/third-$1.txt"; do
    [ -f "$f" ] || continue
    # drop a trailing line without newline (torn write from a killed pass)
    if [ -s "$f" ] && [ "$(tail -c1 "$f" | od -An -tuC | tr -d ' ')" != "10" ]; then
      sed -i '$d' "$f"; echo "TOREPAIR $1 $(basename "$f") (dropped torn trailing line)"
    fi
  done
}
run_one() {
  local kid="$1" key="$2" legal="$3"
  if [ -f "$RAW/done-$kid.txt" ]; then echo "SKIP $kid done"; return 0; fi
  timeout $T bash "$ROOT/scripts/measure_one_31764.sh" "$kid" "$key" "$legal" >> "$RAW/slice-$kid.log" 2>&1
  local rc=$?
  repair_torn "$kid"
  echo "RUN $kid rc=$rc $(date -u +%H:%M:%SZ)"
}
if [ $# -ge 3 ]; then run_one "$1" "$2" "$3" & fi
if [ $# -ge 6 ]; then run_one "$4" "$5" "$6" & fi
wait
exit 0
