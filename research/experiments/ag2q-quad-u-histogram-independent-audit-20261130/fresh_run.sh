#!/usr/bin/env bash
# K1448 independent audit: fresh regeneration and sha256 comparison.
# Deterministic (no RNG). ~20s total.
set -e
cd "$(dirname "$0")"
for ph in p1 p2 p3 p4 merge; do python3 audit_k1448.py "$ph"; done
sha256sum out/audit_k1448.json
