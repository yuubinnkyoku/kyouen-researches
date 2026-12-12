#!/bin/bash
# run_probes3.sh — 環境リセット後の復帰 runner。
# 1) (11,10)@25・(17,10)@34 の再実行（リセット前完走・結果喪失・再計算は安価）
# 2) 横長盤レーン（分岐A・a >= 2b-3 では locus level は T*=a+2b-3 で K2159 式は非locus）:
#    b=10 列の a=18,19,20,21,... を昇順（singles=a-17 で単調増と推定）
# 3) (9,12)@24 は残り >= 4500s のときのみ（17:44Z キャップ）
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

# 1) 再実行（キュー面 + 境界面）
run_face 11 10 25 1200
run_face 17 10 34 600

# 2) 横長盤 b=10 列（T* = a+17）・ゲート 16:30Z・各900s
GATE=$(date -u -d "2026-12-12T16:30:00Z" +%s 2>/dev/null || echo $(( $(date +%s) + 5000 )))
for A in 18 19 20 21 22 23 24 25 26 27 28 29; do
  NOW=$(date +%s)
  [ $NOW -ge $GATE ] && { echo "GATE closed at a=$A"; break; }
  run_face $A 10 $((A+17)) 900
done

# 3) (9,12)@24 — 残り >= 4500s のときのみ
NOW=$(date +%s)
if date -u -d "2026-12-12T17:44:00Z" +%s >/dev/null 2>&1; then
  CAP=$(date -u -d "2026-12-12T17:44:00Z" +%s)
else
  CAP=$((NOW + 6000))
fi
BUD=$(( CAP - NOW - 60 ))
if [ "$BUD" -ge 4500 ]; then
  run_face 9 12 24 "$BUD"
else
  echo "SKIP 9x12_24 (remaining ${BUD}s < 4500s) — 次回セッションへ譲渡"
fi
echo "PROBES3_FINISHED $(date -u +%H:%M:%SZ)"
