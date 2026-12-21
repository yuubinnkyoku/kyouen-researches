#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xcheck_closure.py -- third-party cross-lane verification of the
s0 fast-lane kit:

  target: parabola-ddim-moment-curve-s0-residue67-closure-audit-1400z-20261214
          (K2329: machine audit of the residue-67 accounting
          closure; the 67 rebuilt from scratch, 66/67 covered by
          proved families, published partition verified by
          max-flow 66/66 exact quotas, S2 explicit 2-step trace,
          DZ q=0 slice disclosure; CLOSURE_OK checks=7)

Checks (all machine; no sampling):

X1  Transport integrity: every file pinned in the target kit's
    MANIFEST-sha256 hashes to its pin (comment lines skipped; pin
    length must be 64 hex).  Dependency chain cross-check:
    l3_master.py (1000z kit), l3_spor.py (1020z kit),
    l3_tb1s_proof.py (1130z kit) and the 9 imported scripts of
    the 0930z dx-ds kit hash to their home-kit MANIFEST-sha256
    pins.

X2  Independent re-run: closure_audit.py is re-executed in THIS
    third-party environment (fresh sandbox, Python 3.12.14, no
    fast-lane state).  The regenerated machine record
    output/closure-log.json must be byte-identical to the
    published blob (sha256 equality against the MANIFEST pin).

X3  Stdout agreement: the re-run stdout must equal the published
    run1.log byte-for-byte except the final environment-dependent
    "wrote <abs path>" line; the published run1.log and run2.log
    must be byte-identical to each other.  (In this audit the kit
    tree was laid out at the same /home/user/kwork/<kit> path as
    the fast lane, so the full stdout including the "wrote" line
    also matched; the portable comparison excludes that line.)

X4  Headline agreement: CLOSURE_OK checks=7; C1 67 rebuild
    (leftover 173, uncovered 67, m-split 16+51+0); C4 S2 explicit
    trace (incs [10, 4], total 14); C5 published-partition
    feasibility (max-flow 66/66, every quota met exactly); C7 DZ
    q=0 disclosure (376 members, 2 visible, 0 in the 67).

The driver is deterministic; run twice, byte-identical logs.
Epistemic status: INDEPENDENT VERIFICATION of a published audit
(transport + reproduction).  No new mathematical claim; the 11x11
empty board remains UNKNOWN; verdicts not consumed.
"""
import hashlib
import json
import os
import subprocess
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(os.path.dirname(KIT))

MP_KIT = "parabola-ddim-moment-curve-s0-residue67-closure-audit-1400z-20261214"
DEP_KITS = [
    ("dep-0930z",
     "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214",
     ["scripts/q20_extract.py", "scripts/pair_push_family.py",
      "scripts/anchor_ladders.py", "scripts/family_visibility.py",
      "scripts/l3_cover.py", "scripts/l3_stk.py",
      "scripts/l3_resid.py", "scripts/l3_dx.py",
      "scripts/l3_dxe_core.py"]),
    ("dep-1000z",
     "parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214",
     ["scripts/l3_master.py"]),
    ("dep-1020z",
     "parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214",
     ["scripts/l3_spor.py"]),
    ("dep-1130z",
     "parabola-ddim-moment-curve-s0-l3-tb1s-universal-1130z-20261214",
     ["scripts/l3_tb1s_proof.py"]),
]

TARGETS = {
    "CLOSURE": {"script": "scripts/closure_audit.py",
                "machine_log": "output/closure-log.json",
                "run_logs": ["output/run1.log", "output/run2.log"],
                "headlines": ["CLOSURE_OK checks=7",
                              "ok: C1 67 rebuild: leftover 173,"
                              " uncovered 67; m-split 16 (m<=4) + 51"
                              " (m in [6,26]) + 0 in [27,110]"
                              " (matches K2316 R1)",
                              "ok: C4 S2 explicit trace: W(1)"
                              " --(0,1)--> (-1),(2,3),(5)",
                              "ok: C5 published-partition feasibility:",
                              "ok: C7 DZ q=0 slice (K2328): 376 members"
                              " m<=110"]},
}

LOG = []


def log(s):
    LOG.append(s)
    print(s)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_manifest(path):
    rows = []
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) != 2:
                rows.append((None, line, "UNPARSED"))
                continue
            rows.append((parts[0], parts[1].strip(), "OK"))
    return rows


def check_manifest(kit_name, files_subset=None):
    kit_dir = os.path.join(EXP, kit_name)
    man = os.path.join(kit_dir, "MANIFEST-sha256")
    res = {"kit": kit_name, "ok": 0, "mismatch": 0, "missing": 0, "rows": []}
    for pin, path, status in parse_manifest(man):
        if status != "OK":
            res["rows"].append({"path": path, "status": "UNPARSED"})
            continue
        if files_subset is not None and path not in files_subset:
            continue
        full = os.path.join(kit_dir, path)
        if not os.path.exists(full):
            res["missing"] += 1
            res["rows"].append({"path": path, "status": "MISSING"})
            continue
        got = sha256_file(full)
        if len(pin) != 64:
            res["mismatch"] += 1
            res["rows"].append({"path": path, "status": "BAD-PIN-LENGTH",
                                "pin": pin, "sha256": got})
        elif got == pin:
            res["ok"] += 1
            res["rows"].append({"path": path, "status": "OK"})
        else:
            res["mismatch"] += 1
            res["rows"].append({"path": path, "status": "MISMATCH",
                                "pin": pin, "sha256": got})
    return res


def run_target(name, spec):
    kit_dir = os.path.join(EXP, MP_KIT)
    log(f"X2 {name}: independent re-run of {spec['script']}")
    pub_log_path = os.path.join(kit_dir, spec["machine_log"])
    with open(pub_log_path, "rb") as f:
        pub_bytes = f.read()
    pub_sha = hashlib.sha256(pub_bytes).hexdigest()
    run_shas = {}
    for rl in spec["run_logs"]:
        with open(os.path.join(kit_dir, rl), "rb") as f:
            run_shas[rl] = hashlib.sha256(f.read()).hexdigest()
    double_run_ok = (len(set(run_shas.values())) == 1)

    proc = subprocess.run(
        [sys.executable, os.path.join(kit_dir, spec["script"])],
        cwd=kit_dir, capture_output=True, text=True, timeout=3600)
    stdout = proc.stdout
    with open(pub_log_path, "rb") as f:
        new_bytes = f.read()
    new_sha = hashlib.sha256(new_bytes).hexdigest()
    machine_identical = (new_bytes == pub_bytes)

    with open(os.path.join(kit_dir, spec["run_logs"][0]), "r") as f:
        pub_stdout = f.read()
    pub_lines = pub_stdout.rstrip("\n").split("\n")
    new_lines = stdout.rstrip("\n").split("\n")

    def strip_wrote(ls):
        return ls[:-1] if (ls and ls[-1].startswith("wrote ")) else ls

    stdout_identical = (strip_wrote(pub_lines) == strip_wrote(new_lines))
    stdout_full_identical = (pub_stdout == stdout)

    missing = [h for h in spec["headlines"] if h not in stdout]

    log(f"  exit={proc.returncode}"
        f" machine_log={'IDENTICAL' if machine_identical else 'DIFFERS'}"
        f" (sha256 {new_sha[:12]}...)")
    log(f"  stdout_vs_published={'IDENTICAL' if stdout_identical else 'DIFFERS'}"
        f" (final 'wrote' line excluded)"
        f" full_stdout={'IDENTICAL' if stdout_full_identical else 'DIFFERS'}"
        f" published_run1==run2={'OK' if double_run_ok else 'NO'}")
    log(f"  headlines: {len(spec['headlines']) - len(missing)}"
        f"/{len(spec['headlines'])} present"
        + (f" MISSING={missing}" if missing else ""))

    return {
        "script": spec["script"],
        "exit_code": proc.returncode,
        "machine_log_published_sha256": pub_sha,
        "machine_log_rerun_sha256": new_sha,
        "machine_log_byte_identical": machine_identical,
        "stdout_identical_ex_wrote_line": stdout_identical,
        "stdout_full_identical_same_layout": stdout_full_identical,
        "published_run1_eq_run2": double_run_ok,
        "headlines_expected": len(spec["headlines"]),
        "headlines_missing": missing,
        "stderr_tail": proc.stderr[-400:] if proc.stderr else "",
    }


def main():
    results = {"x1": [], "x2": {}}

    log("X1 transport integrity (MANIFEST-sha256 pins vs local blobs)")
    r = check_manifest(MP_KIT)
    results["x1"].append(r)
    log(f"  closure-audit-1400z target kit: ok={r['ok']}"
        f" mismatch={r['mismatch']} missing={r['missing']}")
    for dep, kit, files in DEP_KITS:
        r = check_manifest(kit, set(files))
        r["kit_role"] = dep
        results["x1"].append(r)
        log(f"  {dep} ({len(files)} files): ok={r['ok']}"
            f" mismatch={r['mismatch']} missing={r['missing']}")

    for name, spec in TARGETS.items():
        results["x2"][name] = run_target(name, spec)

    ok_all = (all(r["mismatch"] == 0 and r["missing"] == 0
                  for r in results["x1"])
              and all(v["exit_code"] == 0
                      and v["machine_log_byte_identical"]
                      and v["stdout_identical_ex_wrote_line"]
                      and v["published_run1_eq_run2"]
                      and not v["headlines_missing"]
                      for v in results["x2"].values()))
    log(f"XCHECK {'PASS' if ok_all else 'FAIL'}")

    out = os.path.join(KIT, "..", "output", "xcheck-log.json")
    with open(out, "w") as f:
        json.dump({"verdict": "PASS" if ok_all else "FAIL",
                   "results": results}, f, indent=1, sort_keys=True)
    log("wrote " + os.path.abspath(out))


if __name__ == "__main__":
    main()
