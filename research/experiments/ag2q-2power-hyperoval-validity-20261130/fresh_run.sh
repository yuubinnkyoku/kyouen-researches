#!/bin/sh
# K1459 fresh run: rebuild both outputs from scratch.
# probe ~40s, verify ~60s on a single core (Python 3).
set -e
cd "$(dirname "$0")"
python3 probe_k1459.py
python3 verify_k1459.py
sha256sum out/probe_k1459.json out/verify_k1459.json
echo FRESH-RUN OK
