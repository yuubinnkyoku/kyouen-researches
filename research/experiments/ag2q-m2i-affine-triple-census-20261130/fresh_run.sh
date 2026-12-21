#!/bin/sh
set -e
python3 probe_k1480.py > probe_stdout.txt 2>&1
sha256sum out/probe_k1480.json
python3 verify_k1480.py > verify_stdout.txt 2>&1
sha256sum out/verify_k1480.json
echo "K1480_FRESH_RUN_OK"
