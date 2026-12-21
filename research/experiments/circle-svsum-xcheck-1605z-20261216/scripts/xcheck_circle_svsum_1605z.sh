#!/bin/bash
# xcheck_circle_svsum_1605z.sh — K2532 kit (circle-svsum-cap-1540z-20261216) 第三者xcheck driver
# 長期レーン 1605z セッション。公開データのみ使用（mount不使用・PC到達不可環境で実行）。
#
# 使い方: KIT_DIR に出版kitの中身（MANIFEST-sha256・README.md・output/・scripts/）を
# fetch して置いたディレクトリを指定して実行:
#   KIT_DIR=/path/to/fetched-kit bash scripts/xcheck_circle_svsum_1605z.sh
#
# 層:
#   X0: 全ファイル sha256 再計算 vs MANIFEST-sha256
#   X1: 出版verifierを3回再実行 → 出版 output/log.json と byte 比較
#   X2: 外部変異5種（π定数・予算分子・殻ドロップ・isqrt・交叉値）→ すべて kill 期待
#   SUM: XCHECK1605Z_OK / PASS=.. BAD=..
set -u
KIT_DIR="${KIT_DIR:-/home/user/xcheck-k2532}"
PASS=0; BAD=0
ok() { PASS=$((PASS+1)); echo "PASS $1"; }
bad() { BAD=$((BAD+1)); echo "BAD  $1"; }

echo "=== X0: fetch integrity / MANIFEST rehash ==="
cd "$KIT_DIR" || { echo "BAD  no kit dir"; exit 1; }
while read -r sha rel; do
  f="${rel#./}"
  if [ ! -f "$f" ]; then bad "X0-missing $f"; continue; fi
  h=$(sha256sum "$f" | cut -d' ' -f1)
  if [ "$h" = "$sha" ]; then ok "X0-hash $f"; else bad "X0-hash $f ($h != $sha)"; fi
done < MANIFEST-sha256

echo "=== X1: published verifier rerun 3x vs published log.json ==="
for i in 1 2 3; do
  node scripts/circle_svsum_cap.js > /tmp/xck1605_run$i.json 2>/dev/null
  rc=$?
  if [ $rc -ne 0 ]; then bad "X1-rc run$i rc=$rc"; continue; fi
  if cmp -s /tmp/xck1605_run$i.json output/log.json; then ok "X1-byte-identical run$i"; else bad "X1-byte-mismatch run$i"; fi
done

echo "=== X2: external mutations (all must be killed) ==="
S=scripts/circle_svsum_cap.js
mkdir -p /tmp/xck1605_mut
sed 's/new F(355n, 113n)/new F(354n, 113n)/' $S > /tmp/xck1605_mut/A.js
sed 's/2n \* 355n \* 577n \* 153n/2n * 355n * 577n * 153n + 10000n/' $S > /tmp/xck1605_mut/B.js
sed 's/if (s > RMAX2) continue;/if (s > RMAX2 || s === 25) continue;/' $S > /tmp/xck1605_mut/C.js
sed 's/^  return x;$/  return x + 1n;/' $S > /tmp/xck1605_mut/D.js
sed 's/Nk\[13\] === 218/Nk[13] === 217/' $S > /tmp/xck1605_mut/E.js
declare -A MUTDESC=( [A]=pi-354-113 [B]=budget+10000 [C]=shell-s25-drop [D]=isqrt+1 [E]=N13-cross-217 )
for m in A B C D E; do
  node /tmp/xck1605_mut/$m.js > /dev/null 2>/tmp/xck1605_mut/$m.err
  rc=$?
  if [ $rc -ne 0 ] && grep -q "CHECK FAILED" /tmp/xck1605_mut/$m.err; then
    ok "X2-mut-$m (${MUTDESC[$m]}) killed: $(grep -m1 'CHECK FAILED' /tmp/xck1605_mut/$m.err | head -c 80)"
  else
    bad "X2-mut-$m (${MUTDESC[$m]}) SURVIVED rc=$rc"
  fi
done

echo "=== SUM ==="
echo "XCHECK1605Z_OK PASS=$PASS BAD=$BAD"
[ $BAD -eq 0 ]
