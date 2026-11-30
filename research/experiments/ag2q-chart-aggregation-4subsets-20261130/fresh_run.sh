#!/usr/bin/env bash
# K1449 chart aggregation: fresh regeneration (deterministic, ~60s incl. q=128).
set -e
cd "$(dirname "$0")"
for q in 2 4 8 16 32 64 128; do python3 probe_chartagg.py "$q" >/dev/null; done
python3 probe_chartagg.py merge
sha256sum out/chart_agg_all.json
