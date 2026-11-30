#!/bin/sh
# Regenerates both outputs from scratch. ~18s + ~27s.
set -e
python3 probe_k1457.py
python3 verify_k1457.py
echo "FRESH-RUN OK"
