#!/bin/sh
# Regenerates both outputs from scratch. ~37s + ~35s.
set -e
python3 probe_k1458.py
python3 verify_k1458.py
echo "FRESH-RUN OK"
