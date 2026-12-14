#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xcheck_master_spor.py -- third-party cross-lane verification of the two
newest s0 fast-lane kits:

  target A: parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214
           (K2320 MASTER family + K2319 erratum; l3_master.py, 9 checks)
  target B: parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214
           (K2321 sporadic decomposition; l3_spor.py, 6 checks)

Checks (all machine; no sampling):

X1  Transport integrity: every file pinned in each target kit's
    MANIFEST-sha256 (as fetched fresh from main) hashes to its pin.
    Also cross-checks the 0930z dependency kit's pinned scripts that
    the two target scripts import (q20_extract, pair_push_family,
    anchor_ladders, family_visibility, l3_cover, l3_stk, l3_resid,
    l3_dx, l3_dxe_core) and the 0430z family-visibility data file
    (family-visibility-log.json) that anchor_ladders.load_dump() reads.

X2  Independent re-run: l3_master.py and l3_spor.py are re-executed
    in THIS third-party environment (fresh sandbox, Python 3.12,
    no fast-lane state).  The regenerated machine records
    output/master-log.json and output/spor-log.json must be
    byte-identical to the published blobs (sha256 equality against
    the MANIFEST pins).

X3  Stdout agreement: the re-run stdout must equal the published
    run1.log byte-for-byte except the single final environment-
    dependent "wrote <abs path>" line (the fast lane ran under
    /home/user/kwork/mkit/...; this audit runs elsewhere).  The
    published run1.log and run2.log must also be byte-identical
    to each other (the kit's double-run claim).

X4  Headline-number agreement: the reproduced stdout must contain
    the headline counts claimed in K2320/K2321 (master grid 8712,
    DX identity 252, master census members 23220 / visible 79,
    DZ replay 752; sporadic replay grids summing to 39696, census
    members 52510 / visible 576, residue cover {DZ1:4, TB1*:4,
    TB2:2, MASTER:7}, sporadic uncovered 0, accounting
    17+2+34+14 = 67 disjoint).

The driver is deterministic; run twice, byte-identical logs.
Epistemic status: this is an INDEPENDENT VERIFICATION of published
computed results (transport + reproduction).  It creates no new
mathematical claim and does not touch the 11x11 empty-board
question (UNKNOWN, untouched; verdicts not consumed).
"""
import hashlib
import json
import os
import subprocess
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(os.path.dirname(KIT))

DEP_KIT = "parabola-ddim-moment-curve-s0-l3-dx-ds-universal-0930z-20261214"
FV_KIT = "parabola-ddim-moment-curve-s0-family-visibility-0430z-20261214"

TARGETS = {
    "master": {
        "kit": "parabola-ddim-moment-curve-s0-l3-master-family-1000z-20261214",
        "script": "scripts/l3_master.py",
        "machine_log": "output/master-log.json",
        "run_logs": ["output/master-run1.log", "output/master-run2.log"],
        "headlines": [
            "grid=8712 ok=8712 bad=0",
            "grid=252 ok=252 bad=0",
            "members=23220",
            "visible(in census)=79 failures=0",
            "n=752 ok=752 failures=0",
        ],
    },
    "spor": {
        "kit": "parabola-ddim-moment-curve-s0-l3-sporadic-families-1020z-20261214",
        "script": "scripts/l3_spor.py",
        "machine_log": "output/spor-log.json",
        "run_logs": ["output/spor-run1.log", "output/spor-run2.log"],
        "headlines": [
            "G1: grid=298 ok=298 bad=0",
            "G2: grid=300 ok=300 bad=0",
            "H: grid=12675 ok=12675 bad=0",
            "J: grid=18800 ok=18800 bad=0",
            "JP: grid=100 ok=100 bad=0",
            "KT: grid=100 ok=100 bad=0",
            "L: grid=74 ok=74 bad=0",
            "M: grid=7200 ok=7200 bad=0",
            "N: grid=149 ok=149 bad=0",
            "G1: members=108 visible=2 failures=0",
            "G2: members=110 visible=2 failures=0",
            "H: members=9075 visible=332 failures=0",
            "J: members=18800 visible=219 failures=0",
            "JP: members=54 visible=1 failures=0",
            "KT: members=55 visible=1 failures=0",
            "L: members=54 visible=11 failures=0",
            "M: members=24200 visible=7 failures=0",
            "N: members=54 visible=1 failures=0",
            "uncovered: 0",
            "disjointness: OK (17+2+34+14 = 67)",
            "{'DZ1': 4, 'TB1*': 4, 'TB2': 2, 'MASTER': 7} (sum=17)",
        ],
    },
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
            if not line.strip():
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
    res = {"kit": kit_name, "rows": [], "ok": 0, "mismatch": 0, "missing": 0}
    for pin, path, status in parse_manifest(man):
        if status != "OK":
            res["rows"].append({"path": path, "status": "UNPARSED"})
            continue
        if files_subset is not None and path not in files_subset:
            continue
        full = os.path.join(kit_dir, path)
        if not os.path.exists(full):
            res["rows"].append({"path": path, "status": "MISSING"})
            res["missing"] += 1
            continue
        got = sha256_file(full)
        if got == pin:
            res["ok"] += 1
            res["rows"].append({"path": path, "status": "OK",
                                "sha256": got})
        else:
            res["mismatch"] += 1
            res["rows"].append({"path": path, "status": "MISMATCH",
                                "pin": pin, "sha256": got})
    return res


def run_target(name, spec):
    kit_dir = os.path.join(EXP, spec["kit"])
    log(f"X2 {name}: independent re-run of {spec['script']}")
    # published machine record (must be regenerated byte-identically)
    pub_log_path = os.path.join(kit_dir, spec["machine_log"])
    with open(pub_log_path, "rb") as f:
        pub_bytes = f.read()
    pub_sha = hashlib.sha256(pub_bytes).hexdigest()
    # published run logs
    run_shas = {}
    for rl in spec["run_logs"]:
        with open(os.path.join(kit_dir, rl), "rb") as f:
            run_shas[rl] = hashlib.sha256(f.read()).hexdigest()
    double_run_ok = (len(set(run_shas.values())) == 1)

    proc = subprocess.run(
        [sys.executable, os.path.join(kit_dir, spec["script"])],
        cwd=kit_dir, capture_output=True, text=True, timeout=3600)
    ok_run = (proc.returncode == 0)
    stdout = proc.stdout
    # regenerated machine record
    with open(pub_log_path, "rb") as f:
        new_bytes = f.read()
    new_sha = hashlib.sha256(new_bytes).hexdigest()
    machine_identical = (new_bytes == pub_bytes)

    # stdout agreement, excluding the final "wrote <path>" line
    with open(os.path.join(kit_dir, spec["run_logs"][0]), "r") as f:
        pub_stdout = f.read()
    pub_lines = pub_stdout.rstrip("\n").split("\n")
    new_lines = stdout.rstrip("\n").split("\n")
    if pub_lines and pub_lines[-1].startswith("wrote "):
        pub_body = pub_lines[:-1]
    else:
        pub_body = pub_lines
    if new_lines and new_lines[-1].startswith("wrote "):
        new_body = new_lines[:-1]
    else:
        new_body = new_lines
    stdout_identical = (pub_body == new_body)

    # headline numbers
    missing_headlines = [h for h in spec["headlines"] if h not in stdout]

    log(f"  exit={'0' if ok_run else str(proc.returncode)}"
        f" machine_log={'IDENTICAL' if machine_identical else 'DIFFERS'}"
        f" (sha256 {new_sha[:12]}...)")
    log(f"  stdout_vs_published={'IDENTICAL' if stdout_identical else 'DIFFERS'}"
        f" (final 'wrote <path>' line excluded)"
        f" published_run1==run2={'OK' if double_run_ok else 'NO'}")
    log(f"  headlines: {len(spec['headlines']) - len(missing_headlines)}"
        f"/{len(spec['headlines'])} present"
        + (f" MISSING={missing_headlines}" if missing_headlines else ""))

    return {
        "kit": spec["kit"],
        "exit_code": proc.returncode,
        "machine_log_published_sha256": pub_sha,
        "machine_log_rerun_sha256": new_sha,
        "machine_log_byte_identical": machine_identical,
        "stdout_identical_ex_wrote_line": stdout_identical,
        "published_run1_eq_run2": double_run_ok,
        "headlines_expected": len(spec["headlines"]),
        "headlines_missing": missing_headlines,
        "stderr_tail": proc.stderr[-400:] if proc.stderr else "",
    }


def main():
    results = {"x1": [], "x2": {}}

    log("X1 transport integrity (MANIFEST-sha256 pins vs fetched blobs)")
    for name, spec in TARGETS.items():
        r = check_manifest(spec["kit"])
        results["x1"].append(r)
        log(f"  {name}: ok={r['ok']} mismatch={r['mismatch']}"
            f" missing={r['missing']}")
    dep_files = {"scripts/" + s for s in [
        "q20_extract.py", "pair_push_family.py", "anchor_ladders.py",
        "family_visibility.py", "l3_cover.py", "l3_stk.py", "l3_resid.py",
        "l3_dx.py", "l3_dxe_core.py"]}
    r = check_manifest(DEP_KIT, dep_files)
    results["x1"].append(r)
    log(f"  dep-0930z (9 imported scripts): ok={r['ok']}"
        f" mismatch={r['mismatch']} missing={r['missing']}")
    fv = check_manifest(FV_KIT, {"output/family-visibility-log.json",
                                 "scripts/family_visibility.py"})
    results["x1"].append(fv)
    log(f"  fv-0430z (family_visibility.py + data log): ok={fv['ok']}"
        f" mismatch={fv['mismatch']} missing={fv['missing']}")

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
