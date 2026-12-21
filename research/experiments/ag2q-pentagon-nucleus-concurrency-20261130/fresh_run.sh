#!/bin/sh
# K1453 kit fresh-run: probe + independent verifier (deterministic, ~3 min total)
set -e
echo "== probe_pentagon.py =="
python3 probe_pentagon.py
echo "== verify_pentagon.py =="
python3 verify_pentagon.py
echo "FRESH-RUN OK"
