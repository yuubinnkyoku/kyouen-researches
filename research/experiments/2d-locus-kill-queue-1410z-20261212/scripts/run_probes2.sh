#!/bin/bash
# run_probes2.sh — (11,10) 完了待ち → b=10 列拡張（最大4面・各900s・15:50Zゲート）→ (9,12)@24 残り全振り（17:44Zキャップ）
cd /home/user/kyouen_fastlane/work

# 1) (11,10) node の終了を待つ（最大 1300s）
WAITED=0
while [ $WAITED -lt 1300 ]; do
  FOUND=0
  for p in /proc/[0-9]*; do
    cmd=$(tr '\0' ' ' < $p/cmdline 2>/dev/null)
    case "$cmd" in
      "node scripts/kill_forced.js 11 10"*) FOUND=1; break ;;
    esac
  done
  [ $FOUND -eq 0 ] && break
  sleep 10
  WAITED=$((WAITED+10))
done
echo "=== (11,10) wait done (${WAITED}s) $(date -u +%H:%M:%SZ) ==="

run_face() { # a b T budget
  local A=$1 B=$2 TT=$3 BUD=$4
  local tag="${A}x${B}_${TT}"
  if [ -f "output/kq_${tag}.json" ]; then echo "SKIP $tag (exists)"; return; fi
  echo "=== START $tag budget=${BUD}s $(date -u +%H:%M:%SZ) ==="
  node scripts/kill_forced.js "$A" "$B" "$BUD" "output/kq_${tag}.json" sym "$TT" > "output/kq_${tag}.log" 2>&1
  echo "=== DONE $tag $(date -u +%H:%M:%SZ) ==="
}

# 2) b=10 列拡張（ゲート 15:50Z・各900s）
GATE=$(date -u -d "2026-12-12T15:50:00Z" +%s 2>/dev/null || echo $(( $(date +%s) + 3500 )))
for spec in "17 10 34" "19 10 37" "21 10 40" "23 10 43"; do
  set -- $spec
  NOW=$(date +%s)
  [ $NOW -ge $GATE ] && { echo "GATE closed, skip $1x$2"; break; }
  run_face $1 $2 $3 900
done

# 3) (9,12)@24 残り全振り（17:44Z キャップ・60s スラック）
NOW=$(date +%s)
if date -u -d "2026-12-12T17:44:00Z" +%s >/dev/null 2>&1; then
  CAP=$(date -u -d "2026-12-12T17:44:00Z" +%s)
else
  CAP=$((NOW + 6000))
fi
BUD=$(( CAP - NOW - 60 ))
[ "$BUD" -lt 600 ] && BUD=600
run_face 9 12 24 "$BUD"
echo "PROBES2_FINISHED $(date -u +%H:%M:%SZ)"
