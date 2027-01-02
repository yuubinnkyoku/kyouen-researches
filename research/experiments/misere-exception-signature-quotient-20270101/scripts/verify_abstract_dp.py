#!/usr/bin/env python3
"""Check the independent abstract-DP replay against its pre-registered counts."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"
EXPECTED = {
    1: 15,
    2: 120,
    3: 680,
    4: 3060,
    5: 11628,
    6: 38760,
    7: 116280,
    8: 319770,
    9: 817190,
    10: 1961256,
}
EXPECTED_RAW_SHA256 = "96ab0ac0af3d185dfbb904cd31062ba070b4105060fe4bd32b79e1306030afc7"
EXPECTED_LF_CANONICAL_SHA256 = "387952dd3c31b6c3e9281f4768e8375a590be33c823acea7d845347b7cb491e2"


def main() -> None:
    raw = (OUT / "abstract_dp.txt").read_bytes()
    raw_sha256 = hashlib.sha256(raw).hexdigest()
    lf_canonical_sha256 = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    cases = {}
    mismatch_lines = []
    unrecognized_lines = []
    for line in raw.decode("utf-8").splitlines():
        match = re.fullmatch(r"k=(\d+) states=(\d+) mismatches=(\d+)", line)
        if match:
            k, states, mismatches = map(int, match.groups())
            assert k not in cases
            cases[k] = {"states": states, "mismatches": mismatches}
        elif line.startswith("MISMATCH"):
            mismatch_lines.append(line)
        else:
            unrecognized_lines.append(line)
    failures = []
    if unrecognized_lines:
        failures.append({"check": "unrecognized_lines", "actual": unrecognized_lines, "expected": []})
    if set(cases) != set(EXPECTED):
        failures.append({"check": "case_set", "actual": sorted(cases), "expected": sorted(EXPECTED)})
    for k, expected in EXPECTED.items():
        if k not in cases:
            continue
        if cases[k]["states"] != expected:
            failures.append({"check": f"k={k}/states", "actual": cases[k]["states"], "expected": expected})
        if cases[k]["mismatches"] != 0:
            failures.append({"check": f"k={k}/mismatches", "actual": cases[k]["mismatches"], "expected": 0})
    if mismatch_lines:
        failures.append({"check": "mismatch_lines", "actual": mismatch_lines, "expected": []})
    if raw_sha256 not in {EXPECTED_RAW_SHA256, EXPECTED_LF_CANONICAL_SHA256}:
        failures.append({
            "check": "raw_sha256",
            "actual": raw_sha256,
            "expected": sorted({EXPECTED_RAW_SHA256, EXPECTED_LF_CANONICAL_SHA256}),
        })
    if lf_canonical_sha256 != EXPECTED_LF_CANONICAL_SHA256:
        failures.append({
            "check": "lf_canonical_sha256",
            "actual": lf_canonical_sha256,
            "expected": EXPECTED_LF_CANONICAL_SHA256,
        })
    report = {
        "all_pass": not failures,
        "raw_sha256": raw_sha256,
        "lf_canonical_sha256": lf_canonical_sha256,
        "cases": cases,
        "total_states": sum(case["states"] for case in cases.values()),
        "expected_total_states": sum(EXPECTED.values()),
        "failures": failures,
    }
    report["all_pass"] = report["all_pass"] and report["total_states"] == report["expected_total_states"]
    (OUT / "abstract_verification.json").write_bytes(
        (json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    if not report["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
