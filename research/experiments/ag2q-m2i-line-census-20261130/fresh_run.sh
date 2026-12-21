#!/bin/sh
# K1460 fresh run: rebuild both outputs from scratch (probe ~3s, verify ~2s).
set -e
cd "$(dirname "$0")"
python3 probe_k1460.py
python3 verify_k1460.py
sha256sum out/probe_k1460.json out/verify_k1460.json
echo FRESH-RUN OK
