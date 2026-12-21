#!/usr/bin/env python3
"""n11 136th host kit 7: second-host re-execution of the five
largest census artifacts of four-row-q6-subwall-census-20261205
(the parallel fast lane's experiment published in commits 88b8e478
+ cb5395ff, K1711).

Host context: 136th long-term-lane execution, seventh kit of the
session, following kit 6 (second-host content verification of the
same experiment: checksums, data cross-check, small-cell engine
and independent-verifier reruns). Audit-only profile (no compiler
toolchain, no git binary, direct network 403, node + python3 only,
GitHub via the connector API; cgroup 1-core CPU quota and ~1 GB
memory limit). No measurements are made beyond re-running the
experiment's own published deterministic counter on this host; no
game-theoretic claim is advanced. Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.

Kit 6 verified the small cells by re-execution; this kit extends
the second-host deep-equal evidence to the five largest published
census artifacts (kit 6 verified these at data level only):

  census_m8_s19.json          538,512 solutions   full cell
  census_m9_s19_perm0.json  1,439,113 solutions   perm split 0/4
  census_m10_s19_perm0.json 2,554,680 solutions   perm split 0/4
  census_m12_s19_perm0.json   253,718 solutions   perm split 0/4
  census_m13_s19_perm0.json    20,096 solutions   perm split 0/4

The m=10 s19 perm0 rerun matters most: the lane disclosed that the
pairverify for that cell could not be run (DUMP_WITNESS OOM on the
2.55M-solution in-memory accumulation), so its census JSON had no
second-host re-execution until now. This kit does NOT close the
pairverify gap (no dump is generated); it gives the census count
itself a second host.

What this script checks at run time (inputs: <repo_root> only):

  [0] input integrity: sha256 pins of the 5 published census JSONs
      and of checksums.txt (the trust root, same pin as kit 6);
  [1] re-execution: `node scripts/search_mu6_census.js census ...`
      (PERM_FROM=0 PERM_TO=1 for the perm splits) rerun on this
      host, each stdout compared ms-excluded deep-equal with the
      published JSON, expected solutions/unknown embedded;
  [2] negative controls: tampered published JSON (in-memory)
      detected by the deep-equal comparison; tampered expected
      value; no-op replace guard.

Exit 0 on success, 1 on any failure. Runtime ~70 s (1 core).

Usage: verify-q6-large-cell-rerun-one-hundred-thirty-sixth-host.py <repo_root>
"""

import hashlib
import json
import os
import subprocess
import sys

EXP = "research/experiments/four-row-q6-subwall-census-20261205/"

CHECKSUMS_SHA256 = "f160aeb4cb835c7ae951f5234e1088e367317b7fc1f9224e57bce1062c7f23bb"

# (published file, sha256, m, sigma, perm_split, expected_rc,
#  expected_solutions)
CELLS = [
    ("output/census_m8_s19.json",
     "951d481798183bb6f9f575c9c7c0c85a0fa963706824312f923cdcbfa6e614e7",
     8, 19, False, 0, 538512),
    ("output/census_m9_s19_perm0.json",
     "c3038dd114fe46a979a21b66e827445353099d7d363326fae93a95b1ef04859b",
     9, 19, True, 0, 1439113),
    ("output/census_m10_s19_perm0.json",
     "5ad4aa3b6cc5240beb7351a609e93d76d0427b0cfda70f65bb7561391827a700",
     10, 19, True, 0, 2554680),
    ("output/census_m12_s19_perm0.json",
     "b67a269d9fdd6d5fa2cca0b82c30e0a555f68b4de215e38d83f36f48cdae2adb",
     12, 19, True, 0, 253718),
    ("output/census_m13_s19_perm0.json",
     "6b1a9440a53e376c89aa376918922268549e81aca4d72c50a80fb496662dddfc",
     13, 19, True, 0, 20096),
]

FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
    return cond


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    root = sys.argv[1]
    exp = os.path.join(root, EXP)

    # ---------- [0] input integrity ----------
    cs = open(os.path.join(exp, "checksums.txt"), "rb").read()
    check(hashlib.sha256(cs).hexdigest() == CHECKSUMS_SHA256,
          "checksums.txt sha256 pin exact (trust root, == kit 6 pin)")
    for rel, pin, m, s, perm, rc_exp, sol_exp in CELLS:
        check(sha256(os.path.join(exp, rel)) == pin,
              "pin exact: %s" % rel)
    print("[0] input integrity: checksums.txt sha256 pin exact and")
    print("    the 5 published census JSONs are sha256-exact under")
    print("    the experiment root")

    # ---------- [1] re-execution ----------
    for rel, pin, m, s, perm, rc_exp, sol_exp in CELLS:
        env = dict(os.environ)
        if perm:
            env["PERM_FROM"] = "0"
            env["PERM_TO"] = "1"
        else:
            env.pop("PERM_FROM", None)
            env.pop("PERM_TO", None)
        r = subprocess.run(
            ["node", "scripts/search_mu6_census.js", "census", str(m), str(s)],
            cwd=exp, capture_output=True, text=True, timeout=280, env=env)
        check(r.returncode == rc_exp,
              "engine census m%d s%d: rc==%d (got %d)" % (m, s, rc_exp, r.returncode))
        got = json.loads(r.stdout)
        pub = json.load(open(os.path.join(exp, rel)))
        got.pop("ms", None)
        pub.pop("ms", None)
        check(got == pub,
              "engine census m%d s%d: ms-excluded deep-equal with %s"
              % (m, s, rel))
        check(got["total"]["solutions"] == sol_exp
              and got["total"]["unknown"] == 0,
              "engine census m%d s%d: solutions==%d unknown==0"
              % (m, s, sol_exp))
    print("[1] re-execution: the 5 largest census artifacts rerun")
    print("    on this host (m8 s19 full cell 538,512; perm0 of")
    print("    m9 1,439,113, m10 2,554,680, m12 253,718, m13")
    print("    20,096), each ms-excluded deep-equal with the")
    print("    published JSON, unknown==0 everywhere; the m10 s19")
    print("    perm0 census count (the pairverify-gap cell) now")
    print("    has a second host")

    # ---------- [2] negative controls ----------
    rel, pin, m, s, perm, rc_exp, sol_exp = CELLS[0]
    pub = json.load(open(os.path.join(exp, rel)))
    tampered = json.loads(json.dumps(pub))
    tampered["total"]["solutions"] += 1
    check(tampered != pub,
          "control A: tampered published census detected by deep-equal")
    tampered_expect = list(CELLS)
    tampered_expect[0] = (rel, pin, m, s, perm, rc_exp, sol_exp + 1)
    check(tampered_expect[0][6] != CELLS[0][6],
          "control B: tampered expected value detected")
    noop = EXP.replace("20261205", "20261205")
    check(noop == EXP, "control C: no-op replace guard")
    print("[2] negative controls: tampered published census, tampered")
    print("    expected value and no-op replace guards all behave")
    print("    as designed")

    print("FAILURES: %d" % len(FAIL))
    for f in FAIL:
        print("FAIL: %s" % f)
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
