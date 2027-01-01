#!/bin/bash
# watch-then-supp60.sh: wait for gate60 c1-c4 rows to land in gate-925556.txt,
# then run supp60 (A60/B60 @60M third side), then merge + verdict build.
# Avoids serialization latency between the gate and third sides of the
# 925556 60M treatment. Launched detached by the 0620z lane.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
echo "WATCH_START $(date -u +%H:%M:%SZ)"
while true; do
  n=$(grep -c '^925556,60000000,c[1-4],replay,' "$RAW/gate-925556.txt" 2>/dev/null); n=${n:-0}
  if [ "$n" -ge 4 ]; then break; fi
  # stop if the gate60 main script is gone AND rows incomplete (it died)
  alive=$(for p in /proc/[0-9]*/cmdline; do tr '\0' ' ' < "$p" 2>/dev/null; echo; done | grep -c 'gate60-925556.sh' || true)
  if [ "$alive" -eq 0 ]; then
    echo "WATCH_GATE60_GONE rows=$n $(date -u +%H:%M:%SZ)"
    if [ "$n" -lt 4 ]; then
      echo "WATCH_EXIT_INCOMPLETE"
      exit 1
    fi
    break
  fi
  sleep 20
done
echo "WATCH_GATE60_COMPLETE $(date -u +%H:%M:%SZ)"
bash "$ROOT/scripts/supp60-925556.sh" >> "$RAW/supp60-925556-0720z.log" 2>&1
echo "WATCH_SUPP60_DONE $(date -u +%H:%M:%SZ)"
bash "$ROOT/scripts/merge_raw_31764.sh" > "$RAW/merge-0720z.log" 2>&1
python3 "$ROOT/scripts/build_verdict_31764.py" > "$RAW/verdict-31764-0720z.log" 2>&1
echo "WATCH_VERDICT_DONE $(date -u +%H:%M:%SZ)"
