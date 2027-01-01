#!/usr/bin/env python3
"""Fail-closed control: popcount-preserving C6_x1 mask substitution must fail."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

EXP = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[4]
OUT = EXP / "output"


def main() -> None:
    with tempfile.TemporaryDirectory(prefix=".tamper-mask-", dir=EXP.parent) as temporary:
        root = Path(temporary)
        (root / "scripts").mkdir()
        (root / "output").mkdir()
        shutil.copy2(EXP / "scripts" / "verify.py", root / "scripts" / "verify.py")
        for name in ("results.json", "case_metadata.json", "cpp_cases.txt", "cpp_results.txt"):
            shutil.copy2(OUT / name, root / "output" / name)

        metadata_path = root / "output" / "case_metadata.json"
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        case = next(case for case in metadata["cases"] if case["id"] == "C6_x1")
        original = int(case["masks"][0])
        rotated = ((original << 1) & ((1 << 64) - 1)) | (original >> 63)
        assert rotated != original and rotated.bit_count() == original.bit_count()
        case["masks"] = [rotated]
        metadata_path.write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8")

        cases_path = root / "output" / "cpp_cases.txt"
        lines = cases_path.read_text(encoding="utf-8").splitlines()
        for index, line in enumerate(lines):
            if line.startswith("C6_x1 "):
                fields = line.split()
                fields[2] = str(rotated)
                lines[index] = " ".join(fields)
        cases_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

        completed = subprocess.run(
            [sys.executable, str(root / "scripts" / "verify.py")],
            cwd=REPO, text=True, capture_output=True, timeout=240)
        report = json.loads(completed.stdout.strip().splitlines()[-1])
        detected = sorted({item["check"] for item in report["mismatches"]})
        required = {"cpp/C6_x1/census_masks", "cpp/C6_x1/input_masks"}
        passed = completed.returncode == 1 and required.issubset(detected)
        result = {
            "all_pass": passed,
            "returncode": completed.returncode,
            "detected_checks": detected,
            "required_checks": sorted(required),
            "original_mask": original,
            "substituted_mask": rotated,
            "popcount_preserved": rotated.bit_count() == original.bit_count(),
            "note": "Temporary copy was deleted; the published outputs were not modified.",
        }
        (OUT / "tamper_mask_substitution.json").write_text(
            json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(result, ensure_ascii=False, sort_keys=True))
        if not passed:
            print(completed.stdout)
            print(completed.stderr, file=sys.stderr)
            raise SystemExit(1)


if __name__ == "__main__":
    main()
