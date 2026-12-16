#!/usr/bin/env bash
# xcheck_circle_chordbudget.sh — K2529 kit (circle-chordbudget-cap-1535z-20261216) 第三者xcheck
# 使い方: ./xcheck_circle_chordbudget.sh <stage_dir>
#   <stage_dir> は出版キットの fetch 済み正本（README.md・MANIFEST-sha256・scripts/・output/）。
# X0: MANIFEST-sha256 再hash（fetch 正本に対して）
# X1: 出版 scripts/circle_chordbudget_cap.js を 3 回再実行 → 出版 output/log.json と byte 比較
# X2: 外部変異 3 種（π 証明書定数・予算分子・予算分母）→ すべて検出されること
set -u
STAGE="${1:?usage: xcheck_circle_chordbudget.sh <stage_dir>}"
cd "$STAGE" || exit 1
PASS=0; BAD=0
say() { echo "[XCHECK] $*"; }
# X0
if sha256sum -c MANIFEST-sha256 > /tmp/x0.$$ 2>&1; then say "X0 MANIFEST re-hash: PASS (3/3)"; PASS=$((PASS+1)); else say "X0 MANIFEST re-hash: BAD"; cat /tmp/x0.$$; BAD=$((BAD+1)); fi
rm -f /tmp/x0.$$
# X1
for i in 1 2 3; do
  node scripts/circle_chordbudget_cap.js > /tmp/x1run$i.$$ 2>/dev/null
  if cmp -s /tmp/x1run$i.$$ output/log.json; then say "X1 rerun $i: byte-identical to published output/log.json"; PASS=$((PASS+1)); else say "X1 rerun $i: BAD (differs from published)"; BAD=$((BAD+1)); fi
done
rm -f /tmp/x1run*.$$
# X2: 外部変異（scratch copy・出版正本には触れない）
MUTDIR=$(mktemp -d)
for mut in pi num den; do
  cp -r "$STAGE" "$MUTDIR/$mut"
  case $mut in
    pi)  sed -i 's/const claimed = new F(355n, 113n);/const claimed = new F(354n, 113n);/' "$MUTDIR/$mut/scripts/circle_chordbudget_cap.js" ;;
    num) sed -i 's/62679510n, 12217560n/62689510n, 12217560n/' "$MUTDIR/$mut/scripts/circle_chordbudget_cap.js" ;;
    den) sed -i 's/62679510n, 12217560n/62679510n, 12217561n/' "$MUTDIR/$mut/scripts/circle_chordbudget_cap.js" ;;
  esac
  if node "$MUTDIR/$mut/scripts/circle_chordbudget_cap.js" > "$MUTDIR/$mut.out" 2>/dev/null; then
    say "X2 mutation $mut: NOT DETECTED (rc=0)"; BAD=$((BAD+1))
  else
    say "X2 mutation $mut: killed (checker rejects)"; PASS=$((PASS+1))
  fi
done
rm -rf "$MUTDIR"
say "SUMMARY XCHECK1535ZKIT PASS=$PASS BAD=$BAD"
[ "$BAD" -eq 0 ]
