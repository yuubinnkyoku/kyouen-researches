#!/usr/bin/env python3
"""Record and check raw and LF-canonical SHA-256 hashes for output files."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
OUT = EXP / "output"
MANIFEST_NAME = "output_manifest.json"
CHECK_NAME = "output_manifest_check.json"
EXCLUDED = {MANIFEST_NAME, CHECK_NAME}


def dump(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def snapshot(directory: Path) -> dict[str, dict]:
    files = {}
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.name in EXCLUDED:
            continue
        data = path.read_bytes()
        canonical = data.replace(b"\r\n", b"\n")
        files[path.name] = {
            "bytes": len(data),
            "raw_sha256": hashlib.sha256(data).hexdigest(),
            "lf_canonical_sha256": hashlib.sha256(canonical).hexdigest(),
        }
    return files


def compare(expected: dict[str, dict], actual: dict[str, dict], *, self_check: bool = False) -> dict:
    canonical_mismatches = []
    raw_only_mismatches = []
    for name in sorted(set(expected) | set(actual)):
        if name not in expected or name not in actual:
            canonical_mismatches.append({"file": name, "issue": "missing or extra file"})
            continue
        if expected[name]["lf_canonical_sha256"] != actual[name]["lf_canonical_sha256"]:
            canonical_mismatches.append({"file": name, "issue": "LF-canonical SHA-256 mismatch"})
        elif (expected[name]["raw_sha256"] != actual[name]["raw_sha256"]
              or expected[name]["bytes"] != actual[name]["bytes"]):
            raw_only_mismatches.append(name)
    canonical_all_pass = not canonical_mismatches
    return {
        "all_pass": canonical_all_pass and not self_check,
        "canonical_all_pass": canonical_all_pass,
        "raw_all_pass": canonical_all_pass and not raw_only_mismatches,
        "self_check": self_check,
        "expected_file_count": len(expected),
        "actual_file_count": len(actual),
        "canonical_mismatches": canonical_mismatches,
        "raw_only_mismatches": raw_only_mismatches,
        "note": "all_pass requires an external output directory and LF-canonical SHA-256 match; raw_all_pass additionally requires identical bytes and is host/line-ending dependent",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("write", "check"))
    parser.add_argument("--output-dir", type=Path,
                        help="external directory to hash during check; required for check")
    args = parser.parse_args()

    if args.action == "write":
        files = snapshot(OUT)
        dump(OUT / MANIFEST_NAME, {
            "algorithm": "sha256",
            "canonicalization": "replace CRLF with LF before hashing",
            "excluded_self_referential_files": sorted(EXCLUDED),
            "files": files,
        })
        print(json.dumps({"action": "write", "files": len(files)}, sort_keys=True))
        return

    if args.output_dir is None:
        parser.error("check requires --output-dir pointing to an external regenerated output directory")
    self_check = args.output_dir.resolve() == OUT.resolve()
    manifest = json.loads((OUT / MANIFEST_NAME).read_text(encoding="utf-8"))
    report = compare(manifest["files"], snapshot(args.output_dir), self_check=self_check)
    dump(OUT / CHECK_NAME, report)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    if not report["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
