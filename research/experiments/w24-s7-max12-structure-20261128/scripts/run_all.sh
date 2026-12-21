#!/usr/bin/env bash
# run_all.sh — 本実験の完全再現（Git Bash, gcc, python 3）。
# stage2 のみ 4 並列プロセス（共有マシンの負荷上限 4）。stage1 は単一プロセス。
set -euo pipefail
REPO="$(git rev-parse --show-toplevel)"
EXP="$REPO/research/experiments/w24-s7-max12-structure-20261128"
BOARD="$REPO/research/experiments/design-kyouen-witt-20261125/output/board_w24.txt"
PY=${PY:-python}

cd "$EXP"
mkdir -p output build

gcc -O2 -Wall -o build/stage1_max12.exe scripts/stage1_max12.c
gcc -O2 -Wall -o build/stage2_intersect.exe scripts/stage2_intersect.c

echo "== stage 1: 極大 12-cap 全列挙 + 非極大分解 + (d11,cap) 全単射 + プロファイル（単一プロセス） =="
./build/stage1_max12.exe "$BOARD"

echo "== stage 2: 交差プロファイル + 定義による独立再計算（4 並列） =="
for i in 0 1 2 3; do
  ./build/stage2_intersect.exe "$BOARD" output/max12caps.bin output/nonmax12.bin \
    "$i" 4 "output/stage2_part$i.json" &
done
wait

echo "== 統合・突合（K1349 公開値・恒等式） =="
"$PY" -I scripts/assemble.py output

echo "== 独立 python クロスチェック（Golay 再導出・全 13-cap 終端性・標本全検査） =="
"$PY" -I scripts/check_indep.py output "$BOARD"

echo "done: $EXP/output/final_summary.json"
