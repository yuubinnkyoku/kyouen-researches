#!/usr/bin/env bash
# K1475 fresh-run reproduction.  IMPORTANT: a full reproduction takes about
# 2 x 108 s (probe) + 2 x 72 s (verify) plus table builds, which exceeds a
# 300 s single-command budget on the lane sandbox.  Run the stages one at a
# time (they are independent commands); "compare" checks byte identity of
# the two runs of each script and cross-checks the headline numbers.
set -e
cd "$(dirname "$0")"
mkdir -p out
case "${1:-all}" in
  probe1) python3 probe_d4audit.py && cp out/probe_d4audit.json out/probe_run1.json ;;
  probe2) python3 probe_d4audit.py && cp out/probe_d4audit.json out/probe_run2.json ;;
  verify1) python3 verify_d4audit.py && cp out/verify_d4audit.json out/verify_run1.json ;;
  verify2) python3 verify_d4audit.py && cp out/verify_d4audit.json out/verify_run2.json ;;
  compare)
    cmp out/probe_run1.json out/probe_run2.json && echo PROBE_BYTE_IDENTICAL
    cmp out/verify_run1.json out/verify_run2.json && echo VERIFY_BYTE_IDENTICAL
    sha256sum out/probe_run*.json out/verify_run*.json
    python3 - <<'EOF'
import json
p = json.load(open("out/probe_run1.json"))
v = json.load(open("out/verify_run1.json"))
assert p["q32"]["kge8_total"] == 930 and p["q32"]["k_hist"] == {"8": 930}
assert p["q128"]["kge8_total"] == 408432
assert p["q128"]["sectorA_total"] == 359156
assert p["q128"]["sectorB_total"] == 1016
assert p["q128"]["sectorC_total"] == 48260
assert p["d4_audit_gap_k8"] == {"q128": 0, "q32": 0, "q64": 0}
assert v["ALL_OK"] is True
print("FRESH_RUN_OK")
EOF
    ;;
  *) echo "usage: $0 probe1|probe2|verify1|verify2|compare"; exit 1 ;;
esac
