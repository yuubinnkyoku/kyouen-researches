#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p out
python3 probe_k1456.py out/probe_k1456.json
python3 verify_k1456.py out/verify_k1456.json
sha256sum out/probe_k1456.json out/verify_k1456.json
