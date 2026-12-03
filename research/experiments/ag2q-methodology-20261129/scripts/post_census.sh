#!/bin/bash
# post_census.sh — full census 完了後の後続計算チェーン（wave 2）。
# すべて逐次実行（同時 CPU は常に ≤ 4 スレッド）。
# 実行は手動（誤って長時間探索を起こさないため AGENTS.md の規約に従う）。
set -e
cd "$(dirname "$0")/.."

echo "== 1. Burnside s=2 (kmax=10, 4 threads)"
./burnside_orbits.exe output/board_ag2q8_independent.txt 2 10 4 \
  1,64,2016,37632,404544,2145024,4158336,1666560,584640,125440,12544 \
  > output/burnside_s2_ag2q8.txt 2> logs/burnside_s2_stderr.log

echo "== 2. Burnside s=3 (kmax=10, 4 threads)"
./burnside_orbits.exe output/board_ag2q8_independent.txt 3 10 4 \
  1,64,2016,41664,630336,7338240,66984960,478007040,2608119360,10428893440,28599993856 \
  > output/burnside_s3_ag2q8.txt 2> logs/burnside_s3_stderr.log

echo "== 3. union-find 軌道分解 s=2 (kmax=10, --sig)"
./orbit_decomp.exe output/board_ag2q8_independent.txt 2 10 --sig \
  > output/orbits_s2_ag2q8.txt 2> logs/orbits_s2_stderr.log

echo "== 4. union-find 軌道分解 s=3 (kmax=6)"
./orbit_decomp.exe output/board_ag2q8_independent.txt 3 6 \
  > output/orbits_s3_ag2q8_k6.txt 2> logs/orbits_s3_stderr.log

echo "== 5. s=3 E(S) 署名（probe → exact/sample は別途判断）"
echo "（このステップは reps を見て手動で実行する）"
echo "DONE"
