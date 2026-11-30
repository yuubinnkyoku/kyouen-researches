#!/bin/sh
# K1455 kit 再生成 (決定的・約2〜4分): probe + verify を各1回実行
set -e
python3 -u probe_d6_equivalence.py
python3 -u verify_d6_equivalence.py
echo FRESH-RUN OK
