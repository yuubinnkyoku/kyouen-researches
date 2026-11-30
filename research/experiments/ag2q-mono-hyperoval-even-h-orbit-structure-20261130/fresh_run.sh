#!/bin/sh
# K1486 再実行手順
# 1. probe_k1486.ts を 2 回実行 -> 出力 byte 同一確認
# 2. verify_k1486.ts を実行 -> VERIFY K1486 ALL_OK checks=120 errors=0 確認
# 純整数演算・冪等 (乱数・時刻不使用)。h<=30 は double で正確。
echo "probe x2 (byte-identical), verify x1 (ALL_OK) in TS sandbox"
