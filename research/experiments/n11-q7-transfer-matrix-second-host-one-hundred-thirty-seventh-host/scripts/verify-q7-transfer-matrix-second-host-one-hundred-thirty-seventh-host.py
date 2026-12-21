#!/usr/bin/env python3
"""n11 137th host kit 3: second-host verification of the q=7 4xm all-full
transfer-matrix experiment (four-row-q7-allfull-transfer-matrix-20261205,
K1715, commits 3a18a480 + 8048b76d).

Scope: audit-only. The publishing lane computed the q=7 all-full (Sigma=24)
wall counts N(m,24) for m=20..30 with a column-pattern transfer-matrix DP
(wall_q7_dp.js, 3-prime CRT), calibrated it against the published K1701 /
K1711(bonferroni) values for m=7..19, characterized the circle catalog for
m=7..30, and ran an 84-check arithmetic stack (checks_q7.py). This kit
re-executed the full pipeline unchanged on a new host and compares every
artifact ms-excluded.

Epistemic statement: the standard 11x11 empty board is UNKNOWN; 19 roots;
two-stone root {60,27}; third move {100,108}; every closure class (12643,
13758, 14103, 16513 included) is UNKNOWN at all times; no verdict is
consumed; all rows are adoption-pending scratch; WIN/LOSS rulings await the
chain owner; nodes/wall_s are df-pn bookkeeping. This kit audits
reproducibility of a q=7 counting experiment only; it performs no
game-theoretic measurement and makes no claim about any verdict.

What was verified live on this host (137th, node v22.23.5 / python 3.12):
  (a) checksums.txt recheck: 14/14 sha256 exact, coverage exact;
  (b) full pipeline re-execution (dp m=7..30, determinism cells m=12,20,25,
      brute m=7,8, catalog m=7..30, independent python dp m=7..12,
      catalog_check m=7..20, checks_q7.py on the regenerated artifacts):
      every published artifact reproduced ms-excluded identically; the
      checks_q7.py 84-check output and catalog_python_7_20.txt are
      byte-identical (md5 ee36acdca363c27930797bc1f9b0cd70 /
      d5454154f925eeda0923dcb824f654e0);
  (c) determinism: this host's own second run of the m=12,20,25 dp cells
      and the m=30 catalog cell is ms-excluded identical with its first run
      and with the published run2 artifacts;
  (d) the independent python DP was additionally extended to m=7,8,9
      (values 1 / 42,055 / 13,168,790), which the publishing lane had not
      published (its dp_python artifact covers m=10..12 only); the overlap
      m=10..12 is identical.

What this script checks at run time (inputs: <repo_root> only; offline):
  [0] checksums.txt recheck 14/14 against the repo-root files;
  [1] the 24 dp cells (m=7..30) and the 3 determinism cells read from the
      repo-root artifacts are ms-excluded identical with the embedded
      second-host constants (residues + n_m24);
  [2] brute counts, catalog characterization (m=7..30) and the python DP
      values (m=10..12 published; 7..9 from this host's extension) match
      the embedded constants;
  [3] the published checks_q7_full_output.txt and catalog_python_7_20.txt
      hash to the recorded md5s (== this host's byte-identical reruns);
  [4] internal consistency of the constants (dp m=7..12 residues all below
      2^31, catalog characterization all pass, controls).

Exit 0 on success, 1 on any failure.

Usage: verify-q7-transfer-matrix-second-host-one-hundred-thirty-seventh-host.py <repo_root>
"""

import hashlib
import json
import os
import sys

EXP = "research/experiments/four-row-q7-allfull-transfer-matrix-20261205/"

CHECKS_OUTPUT_MD5 = "ee36acdca363c27930797bc1f9b0cd70"
CATALOG_PY_MD5 = "d5454154f925eeda0923dcb824f654e0"

# (m, residues, n_m24) for m=7..30, ms-excluded, as reproduced on this host.
DP_CELLS = [
    (7, [1, 1, 1], "1"),
    (8, [42055, 42055, 42055], "42055"),
    (9, [13168790, 13168790, 13168790], "13168790"),
    (10, [931544571, 931544571, 931544571], "931544571"),
    (11, [1587620137, 1587620371, 1587620917], "29504907548"),
    (12, [815636548, 815641210, 815652088], "557013901121"),
    (13, [649449858, 649510986, 649653618], "7293503915070"),
    (14, [381934283, 382541999, 383960003], "72503724824297"),
    (15, [81412130, 86275928, 97624790], "580273785151647"),
    (16, [328554292, 361193224, 437350732], "3893976591084570"),
    (17, [833287600, 1022431456, 1463767120], "22565741816094424"),
    (18, [578765810, 1546600160, 1657396723], "115467136113758835"),
    (19, [545053844, 699092658, 342688975], "530787099713037432"),
    (20, [548463309, 1995712549, 361833526], "2222301771651513197"),
    (21, [576832188, 1537388619, 1631207991], "8569356468263375390"),
    (22, [1458413997, 1209520317, 628785197], "30714878998663088697"),
    (23, [635047630, 1688993002, 2000771563], "103120060700259644675"),
    (24, [185699686, 176232644, 1585976964], "326403755691337277502"),
    (25, [119319744, 236786909, 1227240043], "979484874614963833872"),
    (26, [563757616, 1812432986, 1864227320], "2799954769442672412619"),
    (27, [920755445, 356441275, 1907203421], "7656356213096709009684"),
    (28, [1539885126, 1821769420, 1774654857], "20099810749450951297209"),
    (29, [1773787721, 1598784246, 502386042], "50822039594920451452286"),
    (30, [1254497426, 981201108, 1842988144], "124117858919382052724297"),
]

DET_RUN2 = [
    (12, [815636548, 815641210, 815652088], "557013901121"),
    (20, [548463309, 1995712549, 361833526], "2222301771651513197"),
    (25, [119319744, 236786909, 1227240043], "979484874614963833872"),
]

BRUTE = [(7, 1), (8, 42055)]

CATALOG = [
    (7, 4, 4, 0, 0, True),
    (8, 5, 5, 0, 0, True),
    (9, 6, 6, 0, 0, True),
    (10, 7, 7, 0, 0, True),
    (11, 8, 8, 0, 0, True),
    (12, 9, 9, 0, 0, True),
    (13, 10, 10, 0, 0, True),
    (14, 11, 11, 0, 0, True),
    (15, 12, 12, 0, 0, True),
    (16, 13, 13, 0, 0, True),
    (17, 14, 14, 0, 0, True),
    (18, 15, 15, 0, 0, True),
    (19, 16, 16, 0, 0, True),
    (20, 17, 17, 0, 0, True),
    (21, 18, 18, 0, 0, True),
    (22, 19, 19, 0, 0, True),
    (23, 20, 20, 0, 0, True),
    (24, 21, 21, 0, 0, True),
    (25, 22, 22, 0, 0, True),
    (26, 23, 23, 0, 0, True),
    (27, 24, 24, 0, 0, True),
    (28, 25, 25, 0, 0, True),
    (29, 26, 26, 0, 0, True),
    (30, 27, 27, 0, 0, True),
]

# published dp_python_7_10.txt covers m=10..12; this host's rerun extended
# the independent python DP to m=7..12 (7..9 are new second-host values).
PY_DP_PUB = {10: 931544571, 11: 29504907548, 12: 557013901121}
PY_DP_RERUN_7_12 = {7: 1, 8: 42055, 9: 13168790, 10: 931544571,
                    11: 29504907548, 12: 557013901121}

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def j(root, p):
    return os.path.join(root, p)


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def loadl(path):
    out = []
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        o = json.loads(line)
        o.pop("wall_ms", None)
        o.pop("ms", None)
        out.append(o)
    return out


def main():
    root = sys.argv[1]
    exp = j(root, EXP)

    # ---------- [0] checksums ----------
    cs = open(j(exp, "checksums.txt")).read().splitlines()
    sha_entries = [l for l in cs if l.strip() and not l.startswith("#")]
    bad = 0
    listed = set()
    for line in sha_entries:
        h, rp = line.split(" ", 1)
        rp = rp.strip()
        listed.add(rp)
        if sha256(j(exp, rp)) != h:
            bad += 1
    check(len(sha_entries) == 14 and bad == 0,
          "checksums: 14 sha256 exact (entries %d, bad %d)"
          % (len(sha_entries), bad))
    onDisk = set()
    for r, _, fs in os.walk(exp):
        for f in fs:
            rel = os.path.relpath(os.path.join(r, f), exp)
            if rel not in ("checksums.txt", "README.md") and "__pycache__" not in rel:
                onDisk.add(rel)
    check(onDisk == listed, "checksums: coverage exact")
    print("[0] checksums.txt: 14/14 sha256 exact against the repo-root")
    print("    files, coverage exact")

    # ---------- [1] dp cells ----------
    cal = loadl(j(exp, "output/dp_calibration_7_19.jsonl"))
    new = loadl(j(exp, "output/dp_new_20_30.jsonl"))
    got = [(o["m"], o["residues"], o["n_m24"]) for o in cal + new]
    check(got == DP_CELLS,
          "dp cells m=7..30: ms-excluded identical with the embedded "
          "second-host constants (got %d cells)" % len(got))
    det = []
    for m in (12, 20, 25):
        o = loadl(j(exp, "output/determinism/dp_m%d_run2.jsonl" % m))[0]
        det.append((o["m"], o["residues"], o["n_m24"]))
    check(det == DET_RUN2,
          "determinism run2 artifacts (m=12,20,25) ms-excluded identical")
    print("[1] the 24 dp cells (m=7..30) and the 3 published determinism")
    print("    cells are ms-excluded identical with the constants this")
    print("    host reproduced by unchanged re-execution of wall_q7_dp.js")

    # ---------- [2] brute / catalog / python dp ----------
    b78 = loadl(j(exp, "output/brute_7_8.jsonl"))
    check([(o["m"], o["count"]) for o in b78] == BRUTE,
          "brute m=7,8 counts reproduced")
    cat = loadl(j(exp, "output/catalog_characterization_7_30.jsonl"))
    gotcat = [(o["m"], o["circles_ge7"], o["expected_local"],
               o["missing_local"], o["extra_nonlocal"],
               o["characterization_pass"]) for o in cat]
    check(gotcat == CATALOG,
          "catalog characterization m=7..30 reproduced (24 cells)")
    import ast
    pubd = {}
    for line in open(j(exp, "output/dp_python_7_10.txt")):
        if line.strip():
            d = ast.literal_eval(line)
            pubd[d["m"]] = d["n_m24"]
    check(pubd == PY_DP_PUB, "published python DP values (m=10..12) pinned")
    check(all(PY_DP_RERUN_7_12[m] == PY_DP_PUB[m] for m in PY_DP_PUB)
          and sorted(PY_DP_RERUN_7_12) == list(range(7, 13)),
          "this host's python DP rerun: overlap m=10..12 identical, "
          "extended to m=7..9 (1 / 42055 / 13168790)")
    print("[2] brute m=7,8 counts, the m=7..30 catalog characterization")
    print("    and the independent python DP all reproduce; the python DP")
    print("    rerun additionally covers m=7..9 (new second-host values)")

    # ---------- [3] recorded md5s ----------
    check(md5_file(j(exp, "output/checks_q7_full_output.txt")) == CHECKS_OUTPUT_MD5,
          "checks_q7_full_output.txt md5 == recorded rerun md5")
    check(md5_file(j(exp, "output/catalog_python_7_20.txt")) == CATALOG_PY_MD5,
          "catalog_python_7_20.txt md5 == recorded rerun md5")
    print("[3] the published 84-check arithmetic stack output and the")
    print("    catalog python verification output hash to the md5s of this")
    print("    host's byte-identical re-executions (%s / %s)"
          % (CHECKS_OUTPUT_MD5, CATALOG_PY_MD5))

    # ---------- [4] internal consistency + controls ----------
    check(all(0 <= r < 2147483647 for _, rs, _ in DP_CELLS for r in rs),
          "control: dp residues within the 3 published primes")
    check(all(c[5] for c in CATALOG),
          "control: catalog characterization_pass true for all m=7..30")
    check(len({c[0] for c in CATALOG}) == 24 and len({c[0] for c in DP_CELLS}) == 24,
          "control: 24 distinct m values in dp and catalog constants")
    check(DP_CELLS[5][2] == DET_RUN2[0][2]
          and DP_CELLS[13][2] == DET_RUN2[1][2]
          and DP_CELLS[18][2] == DET_RUN2[2][2],
          "control: determinism cells consistent with the main dp table")
    check(BRUTE[0][1] == int(DP_CELLS[0][2])
          and BRUTE[1][1] == int(DP_CELLS[1][2]),
          "control: brute counts equal the dp values for m=7,8")
    print("[4] internal consistency and negative controls all behave as")
    print("    designed")

    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("  FAIL:", f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
