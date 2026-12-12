#!/bin/bash
# run_probes4.sh — 改善レーン（a <= b+1 帯）へ再指向。
# 1) (11,11)@26 — 11x11 対角線の機械改善（B=26 → UNSAT なら cap(11,11) <= 25）
#    ハード予算 1800s（着地しなければ諦めて (9,12) へ全振り）
# 2) (9,12)@24 — a=9 行の改善面（B=24 → <= 23）。17:44Z キャップ・残り全振り
cd /home/user/kyouen_fastlane/work
mkdir -p output

run_face() { # a b T budget
  local A=$1 B=$2 TT=$3 BUD=$4
  local tag="${A}x${B}_${TT}"
  if [ -f "output/kq_${tag}.json" ]; then echo "SKIP $tag (exists)"; return; fi
  echo "=== START $tag budget=${BUD}s $(date -u +%H:%M:%SZ) ==="
  node scripts/kill_forced.js "$A" "$B" "$BUD" "output/kq_${tag}.json" sym "$TT" > "output/kq_${tag}.log" 2>&1
  echo "=== DONE $tag $(date -u +%H:%M:%SZ) ==="
}

# 1) 11x11 対角線（ハードキャップ 1800s）
run_face 11 11 26 1800

# 2) (9,12)@24 残り全振り
NOW=$(date +%s)
if date -u -d "2026-12-12T17:44:00Z" +%s >/dev/null 2>&1; then
  CAP=$(date -u -d "2026-12-12T17:44:00Z" +%s)
else
  CAP=$((NOW + 7000))
fi
BUD=$(( CAP - NOW - 60 ))
[ "$BUD" -lt 600 ] && BUD=600
run_face 9 12 24 "$BUD"
echo "PROBES4_FINISHED $(date -u +%H:%M:%SZ)"
