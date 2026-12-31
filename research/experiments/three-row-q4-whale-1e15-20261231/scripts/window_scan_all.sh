#!/bin/sh
# window_scan_all.sh — naive-engine 5e10-wide window scans around each 1e15 whale hit
cd /home/user/work/fl0740z || exit 1
HITS="303986011051617 451033333532481 713228017741671 674227909592904 962740117167312 647374381329024 161965334294279 324509799771213 700196071825864 743489867298627 986697936711693 475837075299312 360393189577269 888358387976137 932504263772169 959608533102821 958315411118784 520324645542832 842564785169889"
: > windows_1e15.txt
for h in $HITS; do
  lo=$((h - 25000000000))
  if [ $lo -lt 3 ]; then lo=3; fi
  hi=$((h + 25000000000))
  node window_scan.js $lo $hi win_$h.txt >> windows_1e15.txt 2>&1
  grep -P "^$h\t" win_$h.txt >> windows_1e15.txt || echo "WINDOW MISS: $h" >> windows_1e15.txt
  rm -f win_$h.txt
done
echo "DONE" >> windows_1e15.txt
