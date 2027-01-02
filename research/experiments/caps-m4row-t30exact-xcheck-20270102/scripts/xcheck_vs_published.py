"""xcheck_vs_published.py - object-level cross-check of the independent
rebuild (xcheck_t30exact.py) against the PUBLISHED T30-EXACT verifier.

Usage:
    python3 xcheck_vs_published.py <published_kit_dir> <out_json>

<published_kit_dir> must contain scripts/verify_t30exact.py and
output/t30_verification.json (the published kit
research/experiments/caps-m4row-t30exact-20270102).

Layers:
  (1) MANIFEST.sha256 of the published kit re-verified.
  (2) engine cross-check: independent numl/dk vs the published NumL_a/diff
      on a dense grid (a in [6,34] x t in [0,31] x v in [0,30], plus
      d_k for k in {14,20,27,28,29,30,31,32}).
  (3) object cross-check at a in {31,42,55,72,101,130}: C30 (vs the
      published P30_s_coeffs(a,30,30)), P30 (vs (a,29,29)), S29 (vs
      R29p_s_coeffs), full Q29/Q30 quotient polynomials at
      a in {31,60,101,130}, B30/B29 coefficient functions, and the
      E101_i(101) row values.
  (4) published output json: E_N failure table equality with the
      independently rebuilt table (re-verified here from the module).

Exit 0 with all_match true only if every layer agrees exactly.
"""

import hashlib
import importlib.util
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import xcheck_t30exact as ind


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    pub_dir = sys.argv[1]
    out_json = sys.argv[2]
    pub_script = os.path.join(pub_dir, "scripts", "verify_t30exact.py")
    pub_output = os.path.join(pub_dir, "output", "t30_verification.json")
    pub_manifest = os.path.join(pub_dir, "MANIFEST.sha256")

    result = {"published_kit": pub_dir, "layers": {}}

    def fail(msg):
        result["all_match"] = False
        result["error"] = msg
        with open(out_json, "w") as f:
            json.dump(result, f, indent=2, sort_keys=True)
            f.write("\n")
        print("MISMATCH: " + msg)
        sys.exit(1)

    # (1) manifest
    man = open(pub_manifest).read().split()
    entries = list(zip(man[0::2], man[1::2]))
    for digest, path in entries:
        data = open(os.path.join(pub_dir, path), "rb").read()
        if hashlib.sha256(data).hexdigest() != digest:
            fail("manifest mismatch for " + path)
    result["layers"]["manifest"] = {"files": len(entries), "match": True}

    # import published module
    spec = importlib.util.spec_from_file_location("pub_t30", pub_script)
    pub = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pub)

    # (2) engine cross-check
    n = 0
    for a in range(6, 35):
        for t in range(0, 32):
            for v in range(0, 31):
                if ind.numl(a, t, v) != pub.NumL_a(a, t, v):
                    fail("engine NumL mismatch a=%d t=%d v=%d" % (a, t, v))
                n += 1
    for k in (14, 20, 27, 28, 29, 30, 31, 32):
        for a in range(k + 1, k + 41, 7):
            for v in range(0, 31):
                if ind.dk(k, a, v) != pub.diff(k, 0, a, v):
                    fail("engine d_k mismatch k=%d a=%d v=%d" % (k, a, v))
                n += 1
    result["layers"]["engine"] = {"probes": n, "match": True}

    # (3) object cross-check
    n = 0
    for a in (31, 42, 55, 72, 101, 130):
        mine_c = ind.c30(a)
        pub_c = pub.P30_s_coeffs(a, 30, 30)
        if mine_c != pub_c:
            fail("C30 mismatch at a=%d" % a)
        mine_p = ind.p30(a)
        pub_p = pub.P30_s_coeffs(a, 29, 29)
        if mine_p != pub_p:
            fail("P30 mismatch at a=%d" % a)
        mine_s = ind.s29(a)
        pub_s = pub.R29p_s_coeffs(a)
        if mine_s != pub_s:
            fail("S29 mismatch at a=%d" % a)
        n += 3 * len(mine_c)
    for a in (31, 60, 101, 130):
        for t in (29, 30):
            mine_q, mine_r = ind.q_of(a, t)
            pub_q, pub_r = pub.Q_of(a, t)
            if [Fraction(x) for x in mine_q] != [Fraction(x) for x in pub_q]:
                fail("Q%d mismatch at a=%d" % (t, a))
            n += len(mine_q)
    for k in (29, 30):
        for j in range(1, k - 1):
            if ind.bcoeff(k, j) != pub.bcoeff(k, j):
                fail("bcoeff mismatch k=%d j=%d" % (k, j))
            n += 1
    # E101_i(101) row: 30 values, both builders
    for i in range(30):
        mine = 30 ** 71 * ind.p30(101)[i] - 30 * 29 ** 71 * ind.s29(101)[i]
        pubv = (30 ** 71 * pub.P30_s_coeffs(101, 29, 29)[i]
                - 30 * 29 ** 71 * pub.R29p_s_coeffs(101)[i])
        if mine != pubv:
            fail("E101_%d(101) mismatch" % i)
        n += 1
    result["layers"]["objects"] = {"probes": n, "match": True}

    # (4) published E_N table equality (independent rebuild already ran in
    # the main xcheck; re-verify the module's own scan here)
    pub_out = json.load(open(pub_output))
    pub_table = pub_out["en_scan_base99"]
    apts = list(range(42, 73))
    spts = list(range(42, 72))
    famP = [ind.newton_coeffs(apts, [ind.p30(a)[i] for a in apts])
            for i in range(30)]
    famS = [ind.newton_coeffs(spts, [ind.s29(a)[i] for a in spts])
            for i in range(30)]
    n = 0
    for Nsc in range(55, 72):
        ok = True
        bad = {}
        for i in range(30):
            ev = [30 ** Nsc * ind.newton_eval(famP[i], apts, a)
                  - 30 * 29 ** Nsc * ind.newton_eval(famS[i], spts, a)
                  for a in range(99, 130)]
            nc = ind.newton_coeffs(list(range(31)), ev)
            nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nbad:
                ok = False
                bad[i] = nbad
        pe = pub_table[str(Nsc)]
        pub_bad = {int(i): c for i, c in pe["bad_rows"].items()}
        if ok != pe["all_rows_pass"] or bad != pub_bad:
            fail("E_N table mismatch at N=%d" % Nsc)
        n += 1
    result["layers"]["en_table"] = {"rows": n, "match": True}

    result["all_match"] = True
    with open(out_json, "w") as f:
        json.dump(result, f, indent=2, sort_keys=True)
        f.write("\n")
    print("all_match: true (%d engine probes, %d object probes)" %
          (result["layers"]["engine"]["probes"],
           result["layers"]["objects"]["probes"]))


from fractions import Fraction  # noqa: E402  (used in layer 3 comparisons)

if __name__ == "__main__":
    main()
