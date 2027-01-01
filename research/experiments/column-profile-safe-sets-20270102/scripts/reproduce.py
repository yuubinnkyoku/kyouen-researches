#!/usr/bin/env python3
"""Re-run all C++ cases in a temporary directory and compare canonical JSON."""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"


def canonical(value: dict) -> bytes:
    value = dict(value)
    value.pop("elapsed_seconds", None)
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", required=True, help="compiled column_profile binary (Windows path on Windows Python)")
    args = parser.parse_args()
    binary = str(Path(args.binary).resolve())
    commands = [("census", 4, None), ("census", 5, None)]
    commands += [("dfs", n, (0, 0, 0)) for n in (4, 5, 6)]
    commands += [("dfs", n, (100000000, 60, 0)) for n in (7, 8)]
    commands += [("dfs", 9, (100000000, 60, 1))]
    cases = []
    with tempfile.TemporaryDirectory(prefix="column-profile-repro-") as temporary:
        root = Path(temporary)
        for mode, n, caps in commands:
            name = f"{mode}_n{n}.json"
            command = [binary, mode, str(n)]
            if caps is not None:
                command += [str(caps[0]), str(caps[1]), str(caps[2])]
            with (root / name).open("wb") as output:
                completed = subprocess.run(command, stdout=output, stderr=subprocess.PIPE, timeout=90)
            if completed.returncode != 0:
                raise RuntimeError(f"{command} failed: {completed.stderr.decode(errors='replace')}")
            published = json.loads((OUT / name).read_text(encoding="utf-8"))
            reproduced = json.loads((root / name).read_text(encoding="utf-8"))
            left, right = canonical(published), canonical(reproduced)
            cases.append({"file": name, "match": left == right,
                          "canonical_sha256": sha256(left).hexdigest(),
                          "reproduced_sha256": sha256(right).hexdigest()})
    report = {
        "all_pass": len(cases) == 8 and all(case["match"] for case in cases),
        "cases": cases,
        "scope": "All 8 C++ JSON artifacts regenerated in a temporary directory. Only elapsed_seconds is removed before canonical comparison; every mathematical field is compared. SAT and Python verification are separate artifacts.",
        "caps": {"n4_n6_dfs": [0, 0, 0], "n7_n8_dfs": [100000000, 60, 0], "n9_dfs": [100000000, 60, 1]},
    }
    (OUT / "reproduction.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"all_pass": report["all_pass"], "cases": len(cases),
                      "mismatches": [case["file"] for case in cases if not case["match"]]}))
    if not report["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
