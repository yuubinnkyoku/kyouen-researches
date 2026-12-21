#!/bin/sh
# K1450 kit fresh run: deterministic probe + independent verifier.
# Expected: probe 57/57 PASS, verifier ALL_OK, both byte-identical across runs.
set -e
cd "$(dirname "$0")"
python3 probe_extagg.py
python3 verify_k1450.py
sha256sum probe_extagg.py verify_k1450.py out/probe_extagg.json out/verify_k1450.json
echo "FRESH-RUN OK"
