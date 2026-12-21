#!/bin/sh
# K1445 fresh run: deterministic regeneration of both outputs + hash check.
set -e
cd "$(dirname "$0")"
P1=$(sha256sum out/probe_k1445.json | cut -d' ' -f1)
V1=$(sha256sum out/verify_k1445.json | cut -d' ' -f1)
node probe_k1445.js > /dev/null
python3 verify_k1445.py > /dev/null
P2=$(sha256sum out/probe_k1445.json | cut -d' ' -f1)
V2=$(sha256sum out/verify_k1445.json | cut -d' ' -f1)
echo "probe  before=$P1 after=$P2"
echo "verify before=$V1 after=$V2"
[ "$P1" = "$P2" ] && [ "$V1" = "$V2" ] && echo "FRESH-RUN OK" || { echo "FRESH-RUN MISMATCH"; exit 1; }
