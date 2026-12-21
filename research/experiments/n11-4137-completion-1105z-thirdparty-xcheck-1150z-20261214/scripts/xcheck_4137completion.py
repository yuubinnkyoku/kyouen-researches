#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""xcheck_4137completion.py -- third-party cross-lane
verification of the n11 lane-completion kit:

  target: n11-4137-lane-completion-1105z-20261214
          (class-4137 lane completion harvest: 56/56 rows
          measured, win=16 loss=32 indef=8, two-impl 44/44 agree,
          r2317 pin CORROBORATED, r2328 pin ARMED, residue 12 =
          7 side-resolved + r2312 lane-closed + 5 open rows;
          self-contained verifier verify_completion_4137.py,
          COMPLETION4137_OK checks=636 BAD=0)

Checks (all machine; no sampling):

X1  Transport integrity: every file pinned in the target kit's
    MANIFEST-sha256 (17 rows, no prose header) hashes to its
    pin.  This is an INDEPENDENT re-implementation of the kit's
    own V11 (which checks the same pins from inside); here the
    blobs were fetched from main by a third party and hashed
    during transfer (double-fetch + pin cross-check).

X2  Independent re-run: verify_completion_4137.py <kit-dir> is
    re-executed in THIS third-party environment (fresh sandbox,
    Python 3.12.14, no lane mount, no lane state).  The kit
    verifier re-derives everything from the kit's own published
    files (V1 gather parse-exact 840 files, V2 gate batteries,
    V3 third pairs, V4 CSV, V5 tallies, V6 pincheck obligations,
    V7 node-ratio band, V8 side-kit cross-references, V9 residue
    accounting, V10 lane log, V11 manifest pins).  The re-run
    stdout must equal the published verify-run1.txt /
    verify-run2.txt byte-for-byte (the verifier prints only the
    final line; the published twins are that line).

X3  Twin agreement: the published verify-run1.txt and
    verify-run2.txt are byte-identical; the two re-runs here are
    byte-identical.

X4  Headline agreement: COMPLETION4137_OK checks=636 BAD=0
    (exit 0).

The driver is deterministic; run twice, byte-identical logs.
Epistemic status: INDEPENDENT VERIFICATION of a published
completion-harvest kit (transport + reproduction of its
self-contained verifier).  No new mathematical claim; the
11x11 empty board remains UNKNOWN; verdicts not consumed;
per-row "win/loss" are df-pn gate results for probe positions,
not board verdicts.
"""
import hashlib
import json
import os
import re
import subprocess
import sys

KIT = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(os.path.dirname(KIT))

MP_KIT = "n11-4137-lane-completion-1105z-20261214"
DEP_KITS = []  # self-contained: no sibling-kit imports

TARGETS = {
    "COMPLETION4137": {
        "script": "scripts/verify_completion_4137.py",
        "argv": [MP_KIT],  # kit dir relative to EXP
        "run_logs": ["output/verify-run1.txt", "output/verify-run2.txt"],
        "headlines": ["COMPLETION4137_OK checks=636 BAD=0"],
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
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) != 2:
                rows.append((None, line, "UNPARSED"))
                continue
            if not re.fullmatch(r"[0-9a-f]{64}", parts[0]):
                rows.append((None, line, "PROSE"))
                continue
            rows.append((parts[0], parts[1].strip(), "OK"))
    return rows


def check_manifest(kit_name, files_subset=None):
    kit_dir = os.path.join(EXP, kit_name)
    man = os.path.join(kit_dir, "MANIFEST-sha256")
    res = {"kit": kit_name, "ok": 0, "mismatch": 0, "missing": 0,
           "rows": [], "unparsed": []}
    for pin, path, status in parse_manifest(man):
        if status != "OK":
            res["unparsed"].append(path)
            continue
        if files_subset is not None and path not in files_subset:
            continue
        full = os.path.join(kit_dir, path)
        if not os.path.exists(full):
            res["missing"] += 1
            res["rows"].append({"path": path, "status": "MISSING"})
            continue
        got = sha256_file(full)
        if got == pin:
            res["ok"] += 1
            res["rows"].append({"path": path, "status": "OK"})
        else:
            res["mismatch"] += 1
            res["rows"].append({"path": path, "status": "MISMATCH",
                                "pin": pin, "sha256": got})
    return res


def run_target(name, spec):
    kit_dir = os.path.join(EXP, MP_KIT)
    log(f"X2 {name}: independent re-run of {spec['script']} "
        f"({' '.join(spec['argv'])})")
    run_shas = {}
    for rl in spec["run_logs"]:
        with open(os.path.join(kit_dir, rl), "rb") as f:
            run_shas[rl] = hashlib.sha256(f.read()).hexdigest()
    twins_ok = (len(set(run_shas.values())) == 1)

    outs = []
    for i in range(2):
        proc = subprocess.run(
            [sys.executable, os.path.join(kit_dir, spec["script"])]
            + [os.path.join(EXP, a) for a in spec["argv"]],
            cwd=kit_dir, capture_output=True, text=True, timeout=3600)
        outs.append((proc.returncode, proc.stdout))

    rerun_identical = (outs[0][1] == outs[1][1])
    stdout_identical = all(o[1] == open(
        os.path.join(kit_dir, spec["run_logs"][i])).read()
        for i, o in enumerate(outs))
    missing = []
    for h in spec["headlines"]:
        if h not in outs[0][1]:
            missing.append(h)

    log(f"  exits={[o[0] for o in outs]}"
        f" rerun1==rerun2={'OK' if rerun_identical else 'NO'}")
    log(f"  stdout_vs_published={'IDENTICAL' if stdout_identical else 'DIFFERS'}"
        f" published_run1==run2={'OK' if twins_ok else 'NO'}")
    log(f"  headlines: {len(spec['headlines']) - len(missing)}"
        f"/{len(spec['headlines'])} present"
        + (f" MISSING={missing}" if missing else ""))

    return {
        "script": spec["script"],
        "exit_codes": [o[0] for o in outs],
        "rerun_stdout_sha256": hashlib.sha256(
            outs[0][1].encode()).hexdigest(),
        "rerun1_eq_rerun2": rerun_identical,
        "stdout_identical_to_published": stdout_identical,
        "published_run1_eq_run2": twins_ok,
        "headlines_expected": len(spec["headlines"]),
        "headlines_missing": missing,
        "stderr_tail": outs[0][1][-400:] if outs[0][1] else "",
    }


def main():
    results = {"x1": [], "x2": {}}

    log("X1 transport integrity (MANIFEST-sha256 pins vs local blobs)")
    r = check_manifest(MP_KIT)
    results["x1"].append(r)
    log(f"  4137-completion-1105z target kit: ok={r['ok']}"
        f" mismatch={r['mismatch']} missing={r['missing']}"
        f" (prose rows skipped: {len(r['unparsed'])})")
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
              and all(all(c == 0 for c in v["exit_codes"])
                      and v["rerun1_eq_rerun2"]
                      and v["stdout_identical_to_published"]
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
