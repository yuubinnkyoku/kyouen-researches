#!/bin/sh
# K1469 fresh run: rebuild outputs from the published bytes.
# verify_k1469.py takes about 3 minutes; give it time.
set -e
mkdir -p out
python3 probe_k1469.py > out/probe_stdout.txt
python3 verify_k1469.py > out/verify_stdout.txt
sha256sum out/probe_k1469.json out/verify_k1469.json
