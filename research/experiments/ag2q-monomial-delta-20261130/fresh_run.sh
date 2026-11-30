#!/usr/bin/env bash
# K1453 kit regeneration: probe + verifier, byte-deterministic.
set -e
cd "$(dirname "$0")"
mkdir -p out
python3 probe_monomial_delta.py
python3 verify_monomial_delta.py
sha256sum out/probe_monomial_delta.json out/verify_monomial_delta.json
