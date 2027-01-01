#!/usr/bin/env python3
"""Compare original and independent DFS artifacts without hiding SAT timeouts."""
from __future__ import annotations

from hashlib import sha256
import importlib.util
from itertools import combinations
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
OUT = EXP / "output"
PREVIOUS = REPO / "research/experiments/column-profile-safe-sets-20270102/output"
DET4_PATH = REPO / "research/experiments/original-claims/scripts/round25_forced_verify.py"
spec = importlib.util.spec_from_file_location("round25_forced_verify", DET4_PATH)
round25 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(round25)


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    mismatches = []
    checks = 0
    fields = ("forbidden_quadruples", "trigger_count", "nodes", "safe_configs", "completed", "stop_reason")
    calibration = []
    for n in range(4, 10):
        original = load(PREVIOUS / f"dfs_n{n}.json")
        independent = load(OUT / f"independent_dfs_n{n}.json")
        comparison = {"n": n, "matches": {}}
        for field in fields:
            checks += 1
            match = original[field] == independent[field]
            comparison["matches"][field] = match
            if not match:
                mismatches.append({"check": f"calibration/n{n}/{field}",
                                   "original": original[field], "independent": independent[field]})
        calibration.append(comparison)

    original = load(OUT / "dfs_n10.json")
    independent = load(OUT / "independent_dfs_n10.json")
    n10 = {"matches": {}}
    for field in fields + ("conclusive_negative", "conclusive_positive"):
        checks += 1
        match = original[field] == independent[field]
        n10["matches"][field] = match
        if not match:
            mismatches.append({"check": f"n10/{field}", "original": original[field], "independent": independent[field]})
    for text in independent["witnesses"]:
        checks += 1
        assignment = []
        for part in text.split(";"):
            _, pair = part.split(":")
            assignment.append(tuple(map(int, pair.split("-"))))
        points = [(x, y) for x, pair in enumerate(assignment) for y in pair]
        if len(points) != 20 or any(round25.det4(list(quad)) == 0 for quad in combinations(points, 4)):
            mismatches.append({"check": "n10/independent-witness", "witness": text})

    sat = load(OUT / "sat_run_status.json")
    sat_timeouts = [run["status"] == "timeout" and run["exit_code"] == 124 for run in sat["runs"]]
    checks += len(sat_timeouts)
    if sat["complete"] or not all(sat_timeouts) or (OUT / "sat_results.json").exists():
        mismatches.append({"check": "sat-timeout-scope", "complete": sat["complete"],
                           "timeouts": sat_timeouts, "sat_results_exists": (OUT / "sat_results.json").exists()})
    report = {
        "all_pass": not mismatches,
        "checks": checks,
        "mismatches": mismatches,
        "calibration": calibration,
        "n10": n10,
        "independent_reproduced": not mismatches and independent["completed"] and independent["nodes"] == original["nodes"],
        "sat_scope": "Both SAT backends timed out at 180 s. No SAT verdict is used; this report compares only the two DFS implementations and preserves that boundary.",
        "input_sha256": {path.name: sha256(path.read_bytes()).hexdigest() for path in sorted(OUT.glob("*.json")) if path.name != "verification.json"},
    }
    (OUT / "verification.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"all_pass": report["all_pass"], "checks": checks,
                      "independent_reproduced": report["independent_reproduced"],
                      "mismatches": mismatches[:10]}))
    if mismatches:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
