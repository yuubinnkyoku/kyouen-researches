#!/bin/sh
# K1485 再実行手順 (TS sandbox で両ファイルを 2 回ずつ実行し byte 比較)
# 1. probe_k1485.ts を実行 -> out/probe_k1485.txt (2 走で byte 同一を確認)
# 2. verify_k1485.ts を実行 -> out/verify_k1485.txt (ALL_OK errors=0 を確認)
# 出力は冪等 (純整数演算・乱数・時刻不使用)。
echo "run probe_k1485.ts twice and diff the two outputs (must be byte-identical)"
echo "run verify_k1485.ts once; expect VERIFY K1485 ALL_OK checks=12 errors=0"
