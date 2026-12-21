#!/bin/sh
# K1451 kit fresh run: probe + independent verifier (deterministic).
set -e
python3 probe_delta.py
python3 verify_delta.py
sha256sum out/probe_delta.json out/verify_delta.json
