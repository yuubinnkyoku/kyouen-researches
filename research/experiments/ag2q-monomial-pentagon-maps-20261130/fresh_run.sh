#!/bin/sh
# K1464 fresh run: rebuild outputs from the published bytes.
set -e
mkdir -p out
python3 probe_k1464.py > out/probe_stdout.txt
python3 verify_k1464.py > out/verify_stdout.txt
sha256sum out/probe_k1464.json out/verify_k1464.json
