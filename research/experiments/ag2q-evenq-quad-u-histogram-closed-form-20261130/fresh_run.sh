#!/bin/sh
# K1447 FRESH-RUN: regenerate all outputs from scratch and check sha256 against MANIFEST.
set -e
cd "$(dirname "$0")"
rm -rf out
mkdir -p out
for ph in p1 p2 p3 p4; do
  node probe_k1447.js "$ph"
done
node probe_k1447.js merge
python3 verify_k1447.py
echo "FRESH-RUN regeneration complete; compare sha256 with MANIFEST.md"
sha256sum out/probe_k1447.json out/verify_k1447.json
