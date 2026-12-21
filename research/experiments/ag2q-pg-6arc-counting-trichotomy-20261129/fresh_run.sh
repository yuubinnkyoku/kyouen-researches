#!/usr/bin/env bash
# K1430 byte-reproducible rerun. Total ~50 s. Requires python3 and node.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
python3 exp_pg6arc.py
node census_dfs.js
node pg_census_dfs.js
python3 verify_independent.py
python3 pg9_complete_single_orbit.py
echo "fresh_run: done. out/exp_pg6arc.json out/census_dfs.json out/pg_census_dfs.json out/verify_independent.json out/pg9_single_orbit.json"
