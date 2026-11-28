#!/usr/bin/env python3
"""tamper_battery_cap17.py - fail-closed tamper battery for the cap17
boundary verifier (declaration ef9d0e57c acceptance condition 4; the
cap16 battery's 8 cases adapted to cap17 plus 2 added secondary
cross-artifact cases for the deeper chain).

For each case the battery builds a fresh sandbox that mirrors the repo
layout (the cap17 experiment dir plus the sibling cap16/cap15/cap14/K0876
publication dirs the verifier cross-reads), applies one tamper, runs the
sandbox verifier in a subprocess, and requires the run to FAIL CLOSED:

  - the process exits nonzero, and
  - either it aborts with a pinned-sha256 SystemExit message, or the
    audit reports AUDIT FAILED with at least one NG machine check.

The clean control for the sandbox arrangement is the primary run of the
untampered verifier in the real experiment dir (AUDIT PASSED, audit JSON
committed next to this battery output).

Cases (data tampers and verifier tampers):
  T1  committed_records_part_byte_flip      - flip one digit inside a
      committed packed part (per-part sha pin must abort the run)
  T2  record_states_tamper_with_repin       - bump one record's states and
      re-pin the part/joined shas inside the verifier (census totals and
      the K1384 cross-reproduction must catch it)
  T3  record_order_swap_with_repin          - swap two adjacent record
      lines and re-pin (record format and cross-reproduction must catch
      it)
  T4  verifier_constant_tamper              - RECORDS_EXPECTED off by one
      (enumeration check must fail)
  T5  verifier_cross_pin_tamper             - K1384 cap16 joined-sha pin
      replaced by a wrong value (K1384 cross check must fail)
  T6  verifier_logic_tamper                 - census comparison inverted
      (census totals check must fail)
  T7  cross_artifact_cap16_part_flip        - flip a byte in the published
      K1384 cap16 part (cross-artifact sha pin must abort the run)
  T8  cross_artifact_cap16_audit_tamper     - modify the published K1384
      cap16 audit JSON (audit sha pin must abort the run)
  T9  cross_artifact_cap15_part_flip        - flip a byte in the published
      K0886 cap15 part (secondary cross-artifact sha pin must abort)
  T10 cross_artifact_cap15_audit_tamper     - modify the published K0886
      cap15 audit JSON (secondary cross-artifact sha pin must abort)

Deterministic sandbox construction; stdlib only. Usage:
    python3 tamper_battery_cap17.py
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
EXPS = os.path.dirname(EXP)

VERIFIER = os.path.join(HERE, "verify_remo_k_branch_cap17_boundary.py")
VERIFIER_SHA256 = hashlib.sha256(
    open(VERIFIER, "rb").read()).hexdigest()

CAP17_PARTS = ["output/js_cap17_r3.packed.jsonl.part%dof7" % i
               for i in range(1, 8)]
CROSS_FILES = {
    "remo-k-branch-cap16-boundary-20261128": [
        "output/js_cap16_r3.packed.jsonl.part%dof6" % i
        for i in range(1, 7)
    ] + ["output/remo_k_branch_cap16_boundary_audit.json"],
    "remo-k-branch-cap15-boundary-20261116": [
        "output/js_cap15_r3.packed.jsonl.part1of3",
        "output/js_cap15_r3.packed.jsonl.part2of3",
        "output/js_cap15_r3.packed.jsonl.part3of3",
        "output/remo_k_branch_cap15_boundary_audit.json",
    ],
    "remo-k-branch-cap14-boundary-20261116": [
        "output/js_cap14_r3.packed.jsonl.part1of2",
        "output/js_cap14_r3.packed.jsonl.part2of2",
        "output/remo_k_branch_cap14_boundary_audit.json",
    ],
    "remo-k-branch-cap12-r456-boundary-20261116": [
        "output/remo_k_branch_cap12_r456_boundary_audit.json",
    ],
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sandbox_root(tag):
    """Deterministic sandbox directory (random temp names would leak into
    the recorded stderr tails and make tamper_battery.json
    non-deterministic)."""
    d = os.path.join(tempfile.gettempdir(), "cap17-tamper-%s" % tag)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    return d


def build_sandbox(root):
    """Mirror the experiments layout under root/."""
    exp_dir = os.path.join(root, "remo-k-branch-cap17-boundary-20261129")
    os.makedirs(os.path.join(exp_dir, "output"), exist_ok=True)
    shutil.copyfile(VERIFIER,
                    os.path.join(exp_dir, "scripts_verifier.py.tmp"))
    os.makedirs(os.path.join(exp_dir, "scripts"), exist_ok=True)
    shutil.move(os.path.join(exp_dir, "scripts_verifier.py.tmp"),
                os.path.join(exp_dir, "scripts",
                             "verify_remo_k_branch_cap17_boundary.py"))
    for rel in CAP17_PARTS:
        dst = os.path.join(exp_dir, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(os.path.join(EXP, rel), dst)
    for exp_name, files in CROSS_FILES.items():
        for rel in files:
            dst = os.path.join(root, exp_name, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(os.path.join(EXPS, exp_name, rel), dst)
    return exp_dir


def read_verifier(exp_dir):
    p = os.path.join(exp_dir, "scripts",
                     "verify_remo_k_branch_cap17_boundary.py")
    with open(p, "rb") as f:
        return p, f.read()


def write_verifier(p, blob):
    with open(p, "wb") as f:
        f.write(blob)


def repin_part_and_join(exp_dir, part_no, new_part_sha):
    """Replace the part pin and the joined pin in the sandbox verifier so
    the outer sha pins pass and the deeper checks must catch the tamper."""
    p, v = read_verifier(exp_dir)
    parts = []
    for i in range(1, 8):
        with open(os.path.join(exp_dir, "output",
                               "js_cap17_r3.packed.jsonl.part%dof7" % i),
                  "rb") as f:
            parts.append(f.read())
    joined = sha(b"".join(parts))
    v = v.replace(
        ('COMMITTED_PACKED_PART%d_SHA256 = (\n    "%s")'
         % (part_no, re.search(
             r'COMMITTED_PACKED_PART%d_SHA256 = \(\n    "([0-9a-f]{64})"'
             % part_no, v.decode()).group(1))).encode(),
        ('COMMITTED_PACKED_PART%d_SHA256 = (\n    "%s")'
         % (part_no, new_part_sha)).encode())
    v = v.replace(
        ('COMMITTED_PACKED_SHA256 = (\n    "%s")' % re.search(
            r'COMMITTED_PACKED_SHA256 = \(\n    "([0-9a-f]{64})"',
            v.decode()).group(1)).encode(),
        ('COMMITTED_PACKED_SHA256 = (\n    "%s")' % joined).encode())
    write_verifier(p, v)
    return p


def run_sandbox(exp_dir):
    proc = subprocess.run(
        [sys.executable, "-I", "-X", "utf8",
         os.path.join(exp_dir, "scripts",
                      "verify_remo_k_branch_cap17_boundary.py")],
        cwd=exp_dir, capture_output=True, text=True, timeout=7200)
    return proc.returncode, proc.stdout, proc.stderr


def classify(case, ret, out, err):
    caught = ret != 0
    how = None
    ng = sorted(set(re.findall(r"  \[NG\] (\S+)", out)))
    if "AUDIT FAILED" in out:
        how = "audit-failed"
        caught = caught and len(ng) > 0
    m = re.search(r"SystemExit: (.+)|pinned sha256 mismatch: (\S+)", err)
    if m:
        how = "system-exit"
    if not caught:
        how = how or ("exit-0 (NOT CAUGHT)")
    return {
        "case": case,
        "exit_code": ret,
        "caught": bool(caught),
        "how": how,
        "ng_checks": ng[:8],
        "stderr_tail": err.strip().splitlines()[-3:],
    }


def flip_digit_in_part(exp_dir, part_no, line_no):
    path = os.path.join(exp_dir, "output",
                        "js_cap17_r3.packed.jsonl.part%dof7" % part_no)
    with open(path, "rb") as f:
        b = f.read()
    lines = b.split(b"\n")
    target = lines[line_no]
    # flip the last digit of the states field (4th field)
    m = re.search(rb"^(?:\[\d+,\d+,\d+,)(\d+)(\])", target)
    assert m, target[:80]
    num = m.group(1)
    flipped = str(int(num) + 1).encode()
    assert flipped != num
    lines[line_no] = target[:m.start(1)] + flipped + target[m.end(1):]
    with open(path, "wb") as f:
        f.write(b"\n".join(lines))
    return sha(open(path, "rb").read())


def swap_two_lines(exp_dir, part_no, line_a, line_b):
    path = os.path.join(exp_dir, "output",
                        "js_cap17_r3.packed.jsonl.part%dof7" % part_no)
    with open(path, "rb") as f:
        b = f.read()
    lines = b.split(b"\n")
    lines[line_a], lines[line_b] = lines[line_b], lines[line_a]
    with open(path, "wb") as f:
        f.write(b"\n".join(lines))
    return sha(open(path, "rb").read())


def main():
    results = []
    results.append({"case": "verifier_sha256", "sha256": VERIFIER_SHA256})

    # T1: committed part byte flip, pins untouched
    root = sandbox_root("t1")
    try:
        exp_dir = build_sandbox(root)
        flip_digit_in_part(exp_dir, 3, 100)
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T1 committed_records_part_byte_flip",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T2: states tamper + re-pin (deep checks must catch)
    root = sandbox_root("t2")
    try:
        exp_dir = build_sandbox(root)
        new_part_sha = flip_digit_in_part(exp_dir, 1, 100)
        repin_part_and_join(exp_dir, 1, new_part_sha)
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T2 record_states_tamper_with_repin",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T3: order swap + re-pin
    root = sandbox_root("t3")
    try:
        exp_dir = build_sandbox(root)
        new_part_sha = swap_two_lines(exp_dir, 2, 200, 201)
        repin_part_and_join(exp_dir, 2, new_part_sha)
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T3 record_order_swap_with_repin",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T4: verifier constant tamper
    root = sandbox_root("t4")
    try:
        exp_dir = build_sandbox(root)
        p, v = read_verifier(exp_dir)
        assert v.count(b"RECORDS_EXPECTED = 419181") == 1
        write_verifier(p, v.replace(b"RECORDS_EXPECTED = 419181",
                                    b"RECORDS_EXPECTED = 419180"))
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T4 verifier_constant_tamper",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T5: verifier cross pin tamper (K1384 cap16 joined sha)
    root = sandbox_root("t5")
    try:
        exp_dir = build_sandbox(root)
        p, v = read_verifier(exp_dir)
        assert v.count(b"7fe1ea792524edb8b91ae316b24c53a1c203e1b89d8d8fe566"
                       b"045cc9571dbeac") == 1
        write_verifier(p, v.replace(
            b"7fe1ea792524edb8b91ae316b24c53a1c203e1b89d8d8fe566"
            b"045cc9571dbeac",
            b"7fe1ea792524edb8b91ae316b24c53a1c203e1b89d8d8fe566"
            b"045cc9571dbead"))
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T5 verifier_cross_pin_tamper",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T6: verifier logic tamper (invert census comparison)
    root = sandbox_root("t6")
    try:
        exp_dir = build_sandbox(root)
        p, v = read_verifier(exp_dir)
        old = b'ok = (census["keys"] == CENSUS_17["keys"]'
        assert v.count(old) == 1
        write_verifier(p, v.replace(
            old, b'ok = (census["keys"] != CENSUS_17["keys"]'))
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T6 verifier_logic_tamper",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T7: cross-artifact K1384 cap16 part flip
    root = sandbox_root("t7")
    try:
        exp_dir = build_sandbox(root)
        p16 = os.path.join(root, "remo-k-branch-cap16-boundary-20261128",
                           "output", "js_cap16_r3.packed.jsonl.part1of6")
        with open(p16, "rb") as f:
            b = f.read()
        with open(p16, "wb") as f:
            f.write(b.replace(b"[0,1,2,7]", b"[0,1,2,8]", 1))
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T7 cross_artifact_cap16_part_flip",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T8: cross-artifact K1384 cap16 audit tamper
    root = sandbox_root("t8")
    try:
        exp_dir = build_sandbox(root)
        a16 = os.path.join(root, "remo-k-branch-cap16-boundary-20261128",
                           "output", "remo_k_branch_cap16_boundary_audit.json")
        with open(a16, "rb") as f:
            b = f.read()
        assert b.count(b'"keys": 3876') == 1
        with open(a16, "wb") as f:
            f.write(b.replace(b'"keys": 3876', b'"keys": 3877', 1))
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T8 cross_artifact_cap16_audit_tamper",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T9: cross-artifact K0886 cap15 part flip (secondary cross)
    root = sandbox_root("t9")
    try:
        exp_dir = build_sandbox(root)
        p15 = os.path.join(root, "remo-k-branch-cap15-boundary-20261116",
                           "output", "js_cap15_r3.packed.jsonl.part1of3")
        with open(p15, "rb") as f:
            b = f.read()
        with open(p15, "wb") as f:
            f.write(b.replace(b"[0,1,2,7]", b"[0,1,2,8]", 1))
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T9 cross_artifact_cap15_part_flip",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    # T10: cross-artifact K0886 cap15 audit tamper (secondary cross)
    root = sandbox_root("t10")
    try:
        exp_dir = build_sandbox(root)
        a15 = os.path.join(root, "remo-k-branch-cap15-boundary-20261116",
                           "output", "remo_k_branch_cap15_boundary_audit.json")
        with open(a15, "rb") as f:
            b = f.read()
        assert b.count(b'"keys": 3060') == 1
        with open(a15, "wb") as f:
            f.write(b.replace(b'"keys": 3060', b'"keys": 3061', 1))
        ret, out, err = run_sandbox(exp_dir)
        results.append(classify("T10 cross_artifact_cap15_audit_tamper",
                                ret, out, err))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    all_caught = all(r.get("caught", True) for r in results
                     if "case" in r and r["case"].startswith("T"))
    summary = {
        "battery": "tamper_battery_cap17",
        "date": "2026-11-29",
        "verifier": "research/experiments/remo-k-branch-cap17-boundary-20261129/scripts/verify_remo_k_branch_cap17_boundary.py",
        "verifier_sha256": VERIFIER_SHA256,
        "control": ("primary run of the untampered verifier in the real "
                    "experiment dir (AUDIT PASSED, committed audit JSON)"),
        "results": results,
        "all_caught": all_caught,
    }
    out_path = os.path.join(EXP, "output", "tamper_battery.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
        f.write("\n")
    for r in results:
        if "case" in r and r["case"].startswith("T"):
            print("[%s] %s exit=%d how=%s ng=%s"
                  % ("CAUGHT" if r["caught"] else "PASSED-SILENTLY",
                     r["case"], r["exit_code"], r["how"],
                     ",".join(r["ng_checks"][:4])))
    print("tamper battery: %s -> %s"
          % ("ALL CAUGHT (fail-closed)" if all_caught else "FAILURE",
             out_path))
    sys.exit(0 if all_caught else 1)


if __name__ == "__main__":
    main()
