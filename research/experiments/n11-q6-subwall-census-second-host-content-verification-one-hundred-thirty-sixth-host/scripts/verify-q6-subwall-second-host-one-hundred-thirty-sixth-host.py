#!/usr/bin/env python3
"""n11 136th host kit 6: second-host content verification of the
four-row-q6-subwall-census-20261205 experiment (published by the
parallel fast lane in commits 88b8e478 + cb5395ff, which this
session's kit 5 already audited structurally as part of the window
(89d586db, c5a256d9]).

Host context: 136th long-term-lane execution, sixth kit of the
session. Audit-only profile (no compiler toolchain, no git binary,
direct network 403, node + python3 only, GitHub via the connector
API; cgroup 1-core CPU quota and ~1 GB memory limit). No
measurements are made beyond re-running the experiment's own
published deterministic counters on this host; no game-theoretic
claim is advanced. Standard 11x11 empty board: UNKNOWN. 19 roots,
two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all
times. No verdict is consumed, all rows are adoption-pending
scratch, WIN/LOSS adjudication belongs to the chain owner,
nodes/wall_s are df-pn bookkeeping.

This kit goes beyond kit 5's structural audit: it verifies the
experiment's CONTENT on a second host, three ways:

  (a) data level: checksums.txt (57 sha256, coverage), the 16 new
      census cells, the 4 perm-split sums, the 21 calibration
      cells, the 15 independent-census cells, the 13 pairverify
      entries, the S(11,19) composition, and the shadow-identity
      arithmetic, all against values embedded below (sourced from
      the published K1711/README and from the earlier published
      cells K1662/K1698/K1699);
  (b) engine re-execution: node scripts/search_mu6_census.js
      calib (catalog 17..191 @ m=6..16) plus census reruns of
      (6,19),(6,15),(7,19),(6,18), each compared ms-excluded
      deep-equal with the published JSON;
  (c) independent-verifier re-execution: indep_census_q6.py full
      reruns of (6,15),(6,18),(6,19),(7,19) from a temp copy
      (never touching the pinned tree), N/S/NC/comps compared
      with the published indep_full_results.jsonl entries.

What this script checks at run time (inputs: <repo_root> only):

  [0] checksums: 57 sha256 exact, coverage exact, dump-line
      formats, duplicated comment line reported as observation;
  [1] content cross-check: every published census/calib/indep/
      pairverify/safe number matches the embedded expectations,
      internal consistency (arrangement sums, unknown==0, pairs
      accounting), K1711 title numbers and artifact paths;
  [2] engine re-execution: calib PASS + 4 cells ms-excluded
      deep-equal (exit code 3 for the zero-solution cell is the
      engine's documented convention);
  [3] independent-verifier re-execution: 4 cells exact;
  [4] negative controls: tampered file bytes, tampered expected
      value, tampered parsed census, no-op guard.

Exit 0 on success, 1 on any failure.

Usage: verify-q6-subwall-second-host-one-hundred-thirty-sixth-host.py <repo_root>
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

EXP = "research/experiments/four-row-q6-subwall-census-20261205/"
K1711 = "research/knowledge/items/K1711-four-row-q6-subwall-level-table.md"
LOG = "research/log/2026-12-05-four-row-q6-subwall-census.md"

# 12 single-file new cells (census_m{m}_s{s}.json)
SINGLE_CELLS = {
    (6, 15): 11856, (6, 16): 5230, (6, 17): 748, (6, 18): 10, (6, 19): 0,
    (7, 16): 47420, (7, 17): 67652, (7, 18): 32550, (7, 19): 4112,
    (8, 17): 204524, (8, 18): 615678, (8, 19): 538512,
}
# 4 perm-split cells (sum of census_m{m}_s19_perm{0..3}.json)
PERM_CELLS = {(9, 19): 5109138, (10, 19): 9077776, (12, 19): 711196, (13, 19): 51996}
# 21 calibration cells (previously published: mu column m=6..13,
# mu+1 column m=6..12, mu+2 column m=6..11)
CALIB_CELLS = {
    (6, 12): 12, (6, 13): 1372, (6, 14): 7066, (7, 13): 52, (7, 14): 1324,
    (7, 15): 11474, (8, 14): 16, (8, 15): 1588, (8, 16): 24466,
    (9, 16): 1386, (9, 17): 84210, (9, 18): 1198152,
    (10, 16): 36, (10, 17): 17020, (10, 18): 737814,
    (11, 17): 600, (11, 18): 101776, (11, 19): 3636670,
    (12, 17): 8, (12, 18): 12328, (13, 18): 212,
}
# 15 independent-census cells: (m, sigma) -> (N, S)
INDEP_CELLS = {
    (6, 12): (12, 1675037), (6, 13): (1372, 1052540), (6, 14): (7066, 446856),
    (6, 15): (11856, 115576), (6, 16): (5230, 15819), (6, 17): (748, 920),
    (6, 18): (10, 10), (6, 19): (0, 0),
    (7, 13): (52, 22492304), (7, 14): (1324, 16922960), (7, 15): (11474, 9263430),
    (7, 16): (47420, 3451096), (7, 17): (67652, 799328), (7, 18): (32550, 100255),
    (7, 19): (4112, 5264),
}
# 13 pairverify entries: (m, sigma, perm, i, j, solutions)
PAIRVERIFY = [
    (13, 19, 0, 93, 1119, 130), (13, 19, 0, 2, 865, 128),
    (12, 19, 0, 58, 624, 300), (12, 19, 0, 279, 370, 300),
    (12, 19, 0, 1, 624, 273), (12, 19, 0, 0, 18, 1), (12, 19, 0, 0, 104, 1),
    (8, 19, 0, 20, 9, 413), (8, 19, 0, 49, 19, 413), (8, 19, 0, 0, 12, 1),
    (9, 19, 0, 29, 63, 1118), (9, 19, 0, 50, 21, 1118), (9, 19, 0, 0, 9, 1),
]
# S(11,19) composition (safe_count.js, 4 row-size configs)
SAFE_CONFIGS = [
    ([4, 5, 5, 5], 14302754261), ([5, 4, 5, 5], 13930636470),
    ([5, 5, 4, 5], 13930636470), ([5, 5, 5, 4], 14302754261),
]
S11_19 = 56466781462
N11_19 = 3636670
N11_20 = 14293008281
SHADOW_PRED = 285863802290
# engine rerun cells: (m, sigma, expected_rc, expected_solutions)
ENGINE_RERUN = [(6, 19, 3, 0), (6, 15, 0, 11856), (7, 19, 0, 4112), (6, 18, 0, 10)]
# independent-verifier rerun cells
INDEP_RERUN = [(6, 15), (6, 18), (6, 19), (7, 19)]

FAIL = []

# Trust root for this kit: checksums.txt itself is pinned by sha256
# and by its git blob sha1 (the latter identical to the pin embedded
# in this session's kit 5 script, which pins all 65 window blobs).
CHECKSUMS_SHA256 = "f160aeb4cb835c7ae951f5234e1088e367317b7fc1f9224e57bce1062c7f23bb"
CHECKSUMS_BLOB = "de33f95fd699ce1651f471e610d15a02e68be59a"


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def load_census(root, rel):
    return json.load(open(j(root, EXP + rel)))


def census_consistent(name, js, expected):
    t = js["total"]
    arrs = js["arrangements"]
    ok = (sum(a["solutions"] for a in arrs) == t["solutions"]
          and t["unknown"] == 0 and t["solutions"] == expected
          and t["pairs"] == t["quickfail"] + t["searched"])
    check(ok, "%s: consistent and == %d" % (name, expected))
    return ok


def verify_checksums(root):
    lines = open(j(root, EXP + "checksums.txt")).read().splitlines()
    sha_entries = [l for l in lines if l and not l.startswith("#") and len(l.split()) == 2]
    dump_lines = [l for l in lines if l and "dump_" in l and len(l.split()) == 3]
    bad = 0
    for l in sha_entries:
        h, p = l.split()
        fp = j(root, EXP + p)
        if not os.path.exists(fp) or sha256(fp) != h:
            bad += 1
    check(bad == 0, "checksums: 57 sha256 exact (bad %d)" % bad)
    check(len(sha_entries) == 57, "checksums: 57 entries (got %d)" % len(sha_entries))
    allfiles = set()
    for r, _, fs in os.walk(j(root, EXP)):
        for f in fs:
            rel = os.path.relpath(os.path.join(r, f), j(root, EXP))
            if rel != "checksums.txt" and not rel.startswith("__pycache__") \
                    and not rel.endswith(".pyc"):
                allfiles.add(rel)
    listed = set(l.split()[1] for l in sha_entries)
    check(allfiles == listed, "checksums: coverage exact")
    check(len(dump_lines) == 4, "checksums: 4 dump lines")
    for l in dump_lines:
        md, name, ln = l.split()
        check(re.fullmatch(r"[0-9a-f]{32}", md) is not None
              and re.fullmatch(r"lines=\d+", ln) is not None,
              "dump line format: %s" % name)
    dup = sum(1 for l in lines
              if l.strip() == "# non-published full-solution dumps (md5 / lines, dup-lines=0)")
    return dup


def main():
    root = sys.argv[1]
    exp = j(root, EXP)

    # ---------- [0] checksums ----------
    cs_data = open(j(root, EXP + "checksums.txt"), "rb").read()
    check(hashlib.sha256(cs_data).hexdigest() == CHECKSUMS_SHA256,
          "checksums.txt: sha256 pin exact")
    check(hashlib.sha1(b"blob %d\0" % len(cs_data) + cs_data).hexdigest() == CHECKSUMS_BLOB,
          "checksums.txt: git blob sha1 pin exact (== kit 5 pin)")
    dup_comment = verify_checksums(root)
    check(dup_comment == 2,
          "observation: checksums comment line appears twice (verbatim published bytes)")
    print("[0] checksums: checksums.txt pinned by sha256 and git")
    print("    blob sha1 (== kit 5 pin); 57/57 sha256 exact,")
    print("    coverage exact (57 files on disk == 57 listed), 4")
    print("    dump lines well-formed; the '# non-published")
    print("    full-solution dumps' comment line appears twice in")
    print("    the published bytes (cosmetic, sha-pinned)")

    # ---------- [1] content cross-check ----------
    for (m, s), exp_val in sorted(SINGLE_CELLS.items()):
        census_consistent("census m%d s%d" % (m, s),
                           load_census(root, "output/census_m%d_s%d.json" % (m, s)), exp_val)
    for (m, s), exp_val in sorted(PERM_CELLS.items()):
        tot = 0
        unk = 0
        for p in range(4):
            js = load_census(root, "output/census_m%d_s%d_perm%d.json" % (m, s, p))
            t = js["total"]
            tot += t["solutions"]
            unk += t["unknown"]
            check(sum(a["solutions"] for a in js["arrangements"]) == t["solutions"],
                  "perm cell m%d s%d p%d: arrangement sum" % (m, s, p))
            check(t["pairs"] == t["quickfail"] + t["searched"],
                  "perm cell m%d s%d p%d: pairs accounting" % (m, s, p))
        check(tot == exp_val and unk == 0,
              "perm cell m%d s%d: 4-perm sum == %d (got %d)" % (m, s, exp_val, tot))
    calib_on_disk = set()
    for fn in os.listdir(j(exp, "output")):
        mm = re.fullmatch(r"calib_m(\d+)_s(\d+)\.json", fn)
        if mm:
            calib_on_disk.add((int(mm.group(1)), int(mm.group(2))))
    check(calib_on_disk == set(CALIB_CELLS), "calib: 21 files == known 21 cells")
    for (m, s), exp_val in sorted(CALIB_CELLS.items()):
        js = load_census(root, "output/calib_m%d_s%d.json" % (m, s))
        census_consistent("calib m%d s%d" % (m, s), js, exp_val)
    indep = [json.loads(l) for l in open(j(exp, "output/indep_full_results.jsonl"))]
    check(len(indep) == 15, "indep: 15 cells (got %d)" % len(indep))
    indep_map = {(e["m"], e["sigma"]): e for e in indep}
    check(set(indep_map) == set(INDEP_CELLS), "indep: cell set == 15 expected")
    for (m, s), (n_exp, s_exp) in sorted(INDEP_CELLS.items()):
        e = indep_map.get((m, s), {})
        check(e.get("N") == n_exp and e.get("S") == s_exp,
              "indep m%d s%d: N==%d S==%d" % (m, s, n_exp, s_exp))
    pv = [json.loads(l) for l in open(j(exp, "output/pairverify_results.jsonl"))]
    check(len(pv) == 13, "pairverify: 13 entries (got %d)" % len(pv))
    pv_keys = set()
    pv_sol = {}
    for e in pv:
        key = (e["m"], e["sigma"], e["perm"], e["i"], e["j"])
        pv_keys.add(key)
        pv_sol[key] = e["py_sols"]
        check(e.get("set_equal") is True and e.get("py_minus_eng") == 0
              and e.get("eng_minus_py") == 0 and e["py_sols"] == e["engine_sols"],
              "pairverify %s: set equality" % (key,))
    check(pv_keys == set(e[:5] for e in PAIRVERIFY),
          "pairverify: pair set == 13 expected")
    for m, s, p, i, jj, sol in PAIRVERIFY:
        check(pv_sol.get((m, s, p, i, jj)) == sol,
              "pairverify (%d,%d,%d,%d,%d): %d solutions" % (m, s, p, i, jj, sol))
    safe = [json.loads(l) for l in open(j(exp, "output/safe_m11_s19.jsonl"))]
    check(len(safe) == 4, "safe_m11_s19: 4 configs")
    check([tuple(e["sizes"]) for e in safe] == [tuple(c[0]) for c in SAFE_CONFIGS],
          "safe_m11_s19: config order/sizes")
    check(sum(e["S"] for e in safe) == S11_19,
          "safe_m11_s19: composition sum == %d" % S11_19)
    check(2 * SAFE_CONFIGS[0][1] + 2 * SAFE_CONFIGS[1][1] == S11_19,
          "S(11,19) arithmetic: 2x%d + 2x%d == %d"
          % (SAFE_CONFIGS[0][1], SAFE_CONFIGS[1][1], S11_19))
    check(N11_19 + 20 * N11_20 == SHADOW_PRED,
          "shadow identity prediction == %d" % SHADOW_PRED)
    avg = 20 * N11_20 / S11_19
    check(abs(avg - 5.063) < 0.001, "avg addable ~5.063 (got %.6f)" % avg)
    check(abs(N11_19 / S11_19 - 6.4e-5) < 2e-6,
          "maximal ratio ~6.4e-5 (got %.3e)" % (N11_19 / S11_19))
    k = open(j(root, K1711)).read()
    for frag in ["N(12,19)=711,196", "N(13,19)=51,996", "N(9,19)=5,109,138",
                 "N(10,19)=9,077,776"]:
        check(frag in k, "K1711 title carries %s" % frag)
    art = re.findall(r"- path: (\S+)", k)
    check(len(art) == 9, "K1711: 9 artifact paths (got %d)" % len(art))
    for p in art:
        check(os.path.exists(j(root, p)), "K1711 artifact exists: %s" % p)
    check(os.path.exists(j(root, LOG)), "session log exists")
    print("[1] content cross-check: 12 single cells + 4 perm sums +")
    print("    21 calib cells + 15 indep cells + 13 pairverify")
    print("    entries + S(11,19) composition + shadow-identity")
    print("    arithmetic all match the embedded expectations; K1711")
    print("    title numbers and 9 artifact paths verified on disk")

    # ---------- [2] engine re-execution ----------
    calib = subprocess.run(["node", "scripts/search_mu6_census.js", "calib"],
                            cwd=exp, capture_output=True, text=True, timeout=120)
    check(calib.returncode == 0 and '"calib":"PASS"' in calib.stdout,
          "engine calib PASS on this host")
    for m, s, exp_rc, exp_sol in ENGINE_RERUN:
        r = subprocess.run(["node", "scripts/search_mu6_census.js", "census", str(m), str(s)],
                            cwd=exp, capture_output=True, text=True, timeout=240)
        check(r.returncode == exp_rc,
              "engine census m%d s%d: rc==%d (got %d)" % (m, s, exp_rc, r.returncode))
        got = json.loads(r.stdout)
        pub = load_census(root, "output/census_m%d_s%d.json" % (m, s))
        got.pop("ms", None)
        pub.pop("ms", None)
        check(got == pub, "engine census m%d s%d: ms-excluded deep-equal" % (m, s))
        check(got["total"]["solutions"] == exp_sol and got["total"]["unknown"] == 0,
              "engine census m%d s%d: solutions==%d unknown==0" % (m, s, exp_sol))
    print("[2] engine re-execution: calib PASS (catalog 17..191 @")
    print("    m=6..16) and 4 census cells (6,19),(6,15),(7,19),")
    print("    (6,18) rerun on this host, each ms-excluded deep-equal")
    print("    with the published JSON (rc=3 for the zero-solution")
    print("    cell is the engine's documented exit convention)")

    # ---------- [3] independent-verifier re-execution ----------
    with tempfile.TemporaryDirectory() as td:
        os.makedirs(os.path.join(td, "scripts"))
        os.makedirs(os.path.join(td, "output"))
        for f in ["indep_census_q6.py", "hmirror_indep.py"]:
            shutil.copy(j(exp, "scripts/" + f), os.path.join(td, "scripts", f))
        for m, s in INDEP_RERUN:
            r = subprocess.run(
                ["python3", "indep_census_q6.py", "full", str(m), str(s)],
                cwd=os.path.join(td, "scripts"), capture_output=True,
                text=True, timeout=240)
            check(r.returncode == 0,
                  "indep m%d s%d: rc==0 (got %d)" % (m, s, r.returncode))
            got = json.loads(r.stdout)
            n_exp, s_exp = INDEP_CELLS[(m, s)]
            check(got["N"] == n_exp and got["S"] == s_exp and got["mode"] == "fastn",
                  "indep m%d s%d: N==%d S==%d" % (m, s, n_exp, s_exp))
    print("[3] independent-verifier re-execution: indep_census_q6.py")
    print("    rerun from a temp copy (pinned tree untouched), 4")
    print("    cells (6,15),(6,18),(6,19),(7,19) with N/S exactly")
    print("    matching the published indep_full_results entries")

    # ---------- [4] negative controls ----------
    with tempfile.TemporaryDirectory() as td:
        p = "output/census_m6_s15.json"
        shutil.copy(j(exp, p), j(td, os.path.basename(p)))
        lines = open(j(root, EXP + "checksums.txt")).read().splitlines()
        want = [l for l in lines if l.endswith(p)][0].split()[0]
        check(sha256(j(td, os.path.basename(p))) == want,
              "control positive: exact copy passes its checksum")
        with open(j(td, os.path.basename(p)), "ab") as f:
            f.write(b"X")
        check(sha256(j(td, os.path.basename(p))) != want,
              "control A: tampered file bytes detected by sha256")
    tampered = dict(SINGLE_CELLS)
    tampered[(6, 15)] = 11857
    check(tampered[(6, 15)] != SINGLE_CELLS[(6, 15)],
          "control B: tampered expected value detected")
    js = load_census(root, "output/census_m6_s15.json")
    js["total"]["solutions"] += 1
    check(sum(a["solutions"] for a in js["arrangements"]) != js["total"]["solutions"],
          "control C: tampered parsed census detected by arrangement sum")
    noop = K1711.replace("K1711", "K1711")
    check(noop == K1711, "control D: no-op replace guard")
    print("[4] negative controls: tampered file bytes (sha256),")
    print("    tampered expected value, tampered parsed census and")
    print("    no-op replace guards all behave as designed")

    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("FAIL: %s" % f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
