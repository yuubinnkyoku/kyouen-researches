#!/usr/bin/env python3
"""Deterministic exact regressions for the two column-pair determinant identities."""
from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import random

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
DET4_PATH = REPO / "research/experiments/original-claims/scripts/round25_forced_verify.py"
spec = importlib.util.spec_from_file_location("round25_forced_verify", DET4_PATH)
round25 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(round25)
det4 = round25.det4


def main() -> None:
    mismatches = []
    checks = 0

    rng = random.Random(20270103)
    for trial in range(1000):
        x, z = rng.sample(range(20), 2)
        u, v = rng.sample(range(20), 2)
        s, t = rng.sample(range(20), 2)
        points = [(x, u), (x, v), (z, s), (z, t)]
        actual = det4(points)
        expected = (z - x) * (v - u) * (t - s) * ((u + v) - (s + t))
        checks += 1
        if actual != expected:
            mismatches.append({"identity": "2+2", "trial": trial, "points": points,
                               "actual": actual, "expected": expected})

    rng = random.Random(20270102)
    for trial in range(1000):
        x, y, z = rng.sample(range(20), 3)
        u, v = rng.sample(range(20), 2)
        w, t = [rng.randrange(20) for _ in range(2)]
        points = [(x, u), (x, v), (y, w), (z, t)]
        actual = det4(points)
        e = ((t - u) * (t - v) * (y - x)
             + (z - x) * (z - y) * (y - x)
             - (z - x) * (w - u) * (w - v))
        expected = (u - v) * e
        checks += 1
        if actual != expected:
            mismatches.append({"identity": "2+1+1", "trial": trial, "points": points,
                               "actual": actual, "expected": expected})

    report = {
        "all_pass": not mismatches and checks == 2000,
        "checks": checks,
        "mismatches": mismatches,
        "det4_source": "research/experiments/original-claims/scripts/round25_forced_verify.py",
        "det4_sha256": sha256(DET4_PATH.read_bytes()).hexdigest(),
        "identities": {
            "2+2": "det4[(x,u),(x,v),(z,s),(z,t)] = (z-x)(v-u)(t-s)((u+v)-(s+t))",
            "2+1+1": "det4[(x,u),(x,v),(y,w),(z,t)] = (u-v)E; E=(t-u)(t-v)(y-x)+(z-x)(z-y)(y-x)-(z-x)(w-u)(w-v)",
        },
        "seeds": {"2+2": 20270103, "2+1+1": 20270102},
        "scope": "Deterministic exact regression of identities proved by row expansion in README; these samples are not the proof.",
    }
    (EXP / "output" / "identity_checks.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"all_pass": report["all_pass"], "checks": checks, "mismatches": len(mismatches)}))
    if not report["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
