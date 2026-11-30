#!/usr/bin/env bash
# K1442 fresh run: probe + independent verifier. Deterministic; byte-identical across runs.
set -euo pipefail
cd "$(dirname "$0")"
node probe_k1442.js        # writes out/probe_k1442.json
python3 verify_k1442.py    # V1..V10; exit 0 iff all OK
