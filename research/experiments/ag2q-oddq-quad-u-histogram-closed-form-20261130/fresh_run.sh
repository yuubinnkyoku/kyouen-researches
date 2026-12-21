#!/bin/sh
# K1446 FRESH-RUN: regenerate all outputs from scratch and check sha256 against MANIFEST.
# Usage: from a scratch dir, copy the kit files in (or run in place after `rm -rf out`).
set -e
cd "$(dirname "$0")"
rm -rf out
mkdir -p out
for ph in p1 p2 p3 p4 p5 p6; do
  node probe_k1446.js "$ph"
done
node probe_k1446.js merge
python3 verify_k1446.py
echo "FRESH-RUN regeneration complete; compare sha256 with MANIFEST.md"
sha256sum out/probe_k1446.json out/verify_k1446.json
