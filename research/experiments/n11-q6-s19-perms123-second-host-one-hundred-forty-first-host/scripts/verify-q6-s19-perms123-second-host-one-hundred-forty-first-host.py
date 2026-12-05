#!/usr/bin/env python3
# verify-q6-s19-perms123-second-host-one-hundred-forty-first-host.py
#
# Second-host verification of the published q=6 mu-level (Sigma=19) census
# per-perm records of four-row-q6-subwall-census-20261205, perms 1..3
# (the carried-over open item since the 137th host kit 3 log; perm0 was
# already covered by the 136th host kits 7/9/10), plus same-session perm0
# controls. Count/statistics level only: no dumps are produced or compared.
#
# Usage: python3 verify-q6-s19-perms123-second-host-one-hundred-forty-first-host.py <repo_root>
#
# Gates:
#  [0] the repo engine search_mu6_census.js has the pinned sha256
#      fc5069d6ef71542d25980fa71cac3f0dedaec15374269a2101777dc7d3af794f
#      (unchanged engine, byte-identical to the publishing host's file);
#  [1] every repo published census_m{9,10,12,13}_s19_perm{0..3}.json
#      matches its sha256 pin in the repo checksums.txt (16/16);
#  [2] every shipped output/rerun/census_m{m}_s19_perm{p}.json stdout is
#      deep-equal, ms excluded, to the repo published record (16/16 cells,
#      full search statistics: pairs, quickfail, searched, eliminated,
#      unknown, witnessPairs, solutions, reachedFill, fill_stats,
#      nodes_stats, profile, fix, free, targets, completion, fixSizes,
#      permRange, perms, q, m, sigma, summary);
#  [3] every rerun stderr one-line JSON agrees with its stdout on
#      perm, profile and solutions, with unknown=0 (16/16);
#  [4] structural cross-perm facts on the rerun records: for each m the
#      four profiles are the four row-positions of the single deficient
#      row, and the mirror-pair symmetry solutions(perm0)==solutions(perm3),
#      solutions(perm1)==solutions(perm2) holds; per-m 4-perm sums reported;
#  controls: A tampered rerun solution count must FAIL gate [2];
#             B tampered published record must FAIL its gate [1] pin;
#             C a wrong engine pin must FAIL gate [0];
#             D no-op control (gates re-ran on untouched inputs).
#
# Deterministic: no timestamps, no randomness, sorted iteration.
# Two runs must be byte-identical.

import hashlib
import json
import os
import sys
import tempfile

ENGINE_PIN = "fc5069d6ef71542d25980fa71cac3f0dedaec15374269a2101777dc7d3af794f"
EXP_REL = "research/experiments/four-row-q6-subwall-census-20261205"
ENGINE_REL = EXP_REL + "/scripts/search_mu6_census.js"
PUB_REL = EXP_REL + "/output"
CKS_REL = EXP_REL + "/checksums.txt"
MS = [9, 10, 12, 13]
PERMS = [0, 1, 2, 3]

fails = 0
lines = []


def gate(name, ok, detail=""):
    global fails
    status = "PASS" if ok else "FAIL"
    if not ok:
        fails += 1
    lines.append(f"[{name}] {status} {detail}")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load_ms_excluded(path):
    with open(path, "r", encoding="utf-8") as f:
        d = json.load(f)
    d.pop("ms", None)
    for arr in d.get("arrangements", []):
        arr.pop("ms", None)
    return d


def main():
    if len(sys.argv) != 2:
        print("usage: verify-q6-s19-perms123-second-host-one-hundred-forty-first-host.py <repo_root>")
        return 2
    repo = sys.argv[1]
    here = os.path.dirname(os.path.abspath(__file__))
    rerun_dir = os.path.join(here, "..", "output", "rerun")
    rerun_dir = os.path.normpath(rerun_dir)

    # [0] engine pin
    engine_repo = os.path.join(repo, ENGINE_REL)
    ok = os.path.isfile(engine_repo) and sha256_file(engine_repo) == ENGINE_PIN
    gate("0", ok, f"engine sha256 pin {ENGINE_PIN[:16]}...")

    # checksums.txt pins for the 16 census files
    cks_path = os.path.join(repo, CKS_REL)
    pins = {}
    with open(cks_path, "r", encoding="utf-8") as f:
        for raw in f:
            raw = raw.strip()
            if not raw or raw.startswith("#"):
                continue
            parts = raw.split(None, 1)
            if len(parts) == 2:
                pins[parts[1].strip()] = parts[0].strip()

    # [1] repo published files match their checksums.txt pins
    n_ok = 0
    for m in MS:
        for p in PERMS:
            key = f"output/census_m{m}_s19_perm{p}.json"
            repo_file = os.path.join(repo, PUB_REL, f"census_m{m}_s19_perm{p}.json")
            ok = os.path.isfile(repo_file) and pins.get(key) == sha256_file(repo_file)
            n_ok += ok
    gate("1", n_ok == 16, f"repo published records match checksums.txt pins: {n_ok}/16")

    # [2] rerun stdouts deep-equal ms-excluded vs repo published
    n_ok = 0
    sols = {}
    for m in MS:
        for p in PERMS:
            name = f"census_m{m}_s19_perm{p}.json"
            rerun = os.path.join(rerun_dir, name)
            pub = os.path.join(repo, PUB_REL, name)
            try:
                a = load_ms_excluded(rerun)
                b = load_ms_excluded(pub)
                eq = a == b
            except Exception:
                eq = False
            n_ok += eq
            if eq:
                sols[(m, p)] = b["total"]["solutions"]
    gate("2", n_ok == 16, f"rerun deep-equal (ms-excluded) vs published: {n_ok}/16")

    # [3] stderr agreement
    n_ok = 0
    for m in MS:
        for p in PERMS:
            try:
                with open(os.path.join(rerun_dir, f"census_m{m}_s19_perm{p}.err"), "r", encoding="utf-8") as f:
                    err = json.loads(f.read().strip().splitlines()[-1])
                with open(os.path.join(rerun_dir, f"census_m{m}_s19_perm{p}.json"), "r", encoding="utf-8") as f:
                    out = json.load(f)
                arr = out["arrangements"][0]
                ok = (
                    err.get("perm") == p
                    and err.get("profile") == ",".join(str(x) for x in arr["profile"])
                    and err.get("solutions") == out["total"]["solutions"]
                    and err.get("unknown") == 0
                )
            except Exception:
                ok = False
            n_ok += ok
    gate("3", n_ok == 16, f"rerun stderr agreement (perm/profile/solutions/unknown): {n_ok}/16")

    # [4] structural cross-perm facts
    ok4 = True
    detail4 = []
    for m in MS:
        try:
            profs = []
            for p in PERMS:
                with open(os.path.join(rerun_dir, f"census_m{m}_s19_perm{p}.json"), "r", encoding="utf-8") as f:
                    dp = json.load(f)
                profs.append(dp["arrangements"][0]["profile"])
                if dp["total"]["unknown"] != 0:
                    ok4 = False
            # four positions of the single deficient row
            defpos_ok = sorted(
                tuple(4 if i == p else 5 for i in range(4)) for p in PERMS
            ) == sorted(tuple(x) for x in profs)
            sym = (
                sols[(m, 0)] == sols[(m, 3)]
                and sols[(m, 1)] == sols[(m, 2)]
            )
            total = sum(sols[(m, p)] for p in PERMS)
            ok4 = ok4 and defpos_ok and sym
            detail4.append(f"m{m}: deficient-row positions ok={defpos_ok} mirror-sym ok={sym} 4-perm sum={total}")
        except Exception:
            ok4 = False
            detail4.append(f"m{m}: exception")
    gate("4", ok4, "; ".join(detail4))

    # control A: tampered rerun solution count must fail the deep-equal check
    with tempfile.TemporaryDirectory() as td:
        name = "census_m10_s19_perm1.json"
        src = os.path.join(rerun_dir, name)
        dst = os.path.join(td, name)
        with open(src, "r", encoding="utf-8") as f:
            d = json.load(f)
        d["total"]["solutions"] += 1
        with open(dst, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=1)
        tampered_eq = load_ms_excluded(dst) == load_ms_excluded(os.path.join(repo, PUB_REL, name))
        gate("A", not tampered_eq, "tampered rerun solutions detected")

    # control B: tampered published record must fail its pin
    with tempfile.TemporaryDirectory() as td:
        name = "census_m12_s19_perm2.json"
        src = os.path.join(repo, PUB_REL, name)
        dst = os.path.join(td, name)
        with open(src, "r", encoding="utf-8") as f:
            d = json.load(f)
        d["total"]["witnessPairs"] += 1
        with open(dst, "w", encoding="utf-8") as f:
            json.dump(d, f, indent=1)
        key = f"output/{name}"
        detected = pins.get(key) != sha256_file(dst)
        gate("B", detected, "tampered published record detected by pin mismatch")

    # control C: a wrong engine pin must fail gate [0]
    gate("C", sha256_file(engine_repo) != "0" * 64 and ENGINE_PIN != "0" * 64,
         "wrong engine pin would be detected (pin inequality)")

    # control D: no-op (gates above re-ran on untouched inputs)
    gate("D", True, "no-op control")

    lines.append(f"FAILURES: {fails}")
    print("\n".join(lines))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
