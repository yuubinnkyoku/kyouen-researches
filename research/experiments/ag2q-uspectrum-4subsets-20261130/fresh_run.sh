#!/usr/bin/env bash
# fresh_run.sh — K1444 kit のクリーン再実行手順。
# 前提: node (>=18), python3 (>=3.8)。
set -euo pipefail
cd "$(dirname "$0")"
echo "== probe (deterministic, ~2 min; q=64 full census + q=2048 witness search) =="
node probe_k1444.js
echo "== verifier (independent implementation) =="
python3 verify_k1444.py
echo "FRESH-RUN OK"
sha256sum probe_k1444.js verify_k1444.py PROOF.md README.md out/probe_k1444.json out/verify_k1444.json
