#!/usr/bin/env python3
"""Arithmetic / claim-consistency audit for the W_24 s-spectrum claims.

Inputs (all paths relative to this script's directory):
  * my_s{1..7}.txt        -- output of verify_w24.c (independent engine)
  * engine_s7.txt         -- output of the supplied grundy_s_stats.c rerun
  * ../../design-kyouen-witt-20261125/output/grundy_w24_s{1..7}.txt
  * ../../design-kyouen-witt-20261125/output/grundy_w24_s7_gsize.txt
  * structure_check.txt   -- output of verify_w24 --structure

Claim (A) (K1343): for s = 1..6 the Grundy value is uniform in each size class:
    s=1: G(k) = (k+1) mod 2
    s=2,4,5,6: G(k) = k mod 2
    s=3: G(k) = (k+1) mod 2

Claim (B) (K1342): s=7 size-by-size decomposition as listed below, totals
    G0=3662291, G1=1662832, G2=2606912, safe=7932035.

The script checks the claims against (i) the stored evidence files and
(ii) the independent recomputation, and checks all arithmetic.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(
    HERE, "..", "..", "design-kyouen-witt-20261125", "output"))


def P(name):
    return os.path.join(HERE, name)


def parse_engine_out(path):
    """Parse a grundy_w24_sK.txt / verify_w24 output."""
    d = {"SIZE": {}, "GRUNDY": {}, "GSIZE": {}, "PROBE": {}}
    with open(path) as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            key = t[0]
            if key in ("POINTS", "CIRCLES", "SAFE", "MAXK"):
                d[key] = int(t[1])
            elif key == "SIZE":
                k = int(t[1])
                d["SIZE"][k] = {"count": int(t[2]),
                                "maximal": int(t[3]),
                                "g0": int(t[4])}
            elif key == "GRUNDY":
                d["GRUNDY"][int(t[1])] = int(t[2])
            elif key == "GSIZE":
                d["GSIZE"][(int(t[1]), int(t[2]))] = int(t[3])
            elif key == "PROBE":
                d["PROBE"][int(t[1])] = int(t[2])
            elif key == "ROOT":
                d["ROOT"] = (int(t[1]), int(t[2]))
    return d


def parse_gsize_file(path):
    """Parse grundy_w24_s7_gsize.txt (SAFE + GSIZE lines)."""
    d = {"GSIZE": {}}
    with open(path) as f:
        for line in f:
            t = line.split()
            if not t:
                continue
            if t[0] == "SAFE":
                d["SAFE"] = int(t[1])
            elif t[0] == "GSIZE":
                d["GSIZE"][(int(t[1]), int(t[2]))] = int(t[3])
    return d


CLAIM_A = {
    1: (lambda k: (k + 1) % 2, "G(k) = (k+1) mod 2"),
    2: (lambda k: k % 2, "G(k) = k mod 2"),
    3: (lambda k: (k + 1) % 2, "G(k) = (k+1) mod 2"),
    4: (lambda k: k % 2, "G(k) = k mod 2"),
    5: (lambda k: k % 2, "G(k) = k mod 2"),
    6: (lambda k: k % 2, "G(k) = k mod 2"),
}

CLAIM_B_NESTED = {
    0: {0: 1},
    1: {1: 24},
    2: {0: 276},
    3: {1: 2024},
    4: {0: 10626},
    5: {1: 42504},
    6: {0: 134596},
    7: {1: 346104},
    8: {0: 734712},
    9: {1: 728640, 2: 566720},
    10: {0: 1700160, 1: 170016},
    11: {0: 30912, 2: 2040192},
    12: {0: 1020096, 1: 373520},
    13: {0: 30912},
}
CLAIM_B = {(k, g): c for k, gs in CLAIM_B_NESTED.items() for g, c in gs.items()}
CLAIM_B_TOTALS = {0: 3662291, 1: 1662832, 2: 2606912}
CLAIM_B_SAFE = 7932035

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("PASS  " if ok else "FAIL  ") + name + (
        ("   [" + detail + "]") if detail else ""))
    return ok


def main():
    claimed = {}
    for s in range(1, 7):
        claimed[s] = parse_engine_out(os.path.join(OUT, "grundy_w24_s%d.txt" % s))
    claimed7 = parse_engine_out(os.path.join(OUT, "grundy_w24_s7.txt"))
    claimed7g = parse_gsize_file(os.path.join(OUT, "grundy_w24_s7_gsize.txt"))

    mine = {}
    for s in range(1, 8):
        mine[s] = parse_engine_out(P("my_s%d.txt" % s))
    eng7 = parse_engine_out(P("engine_s7.txt"))

    # ---------------- structure ----------------
    with open(P("structure_check.txt")) as f:
        st = f.read()
    check("board structure: n=24, 759 blocks of 8, degree 253",
          "STRUCT n 24" in st and "STRUCT blocks 759" in st
          and "STRUCT block_length 8 OK" in st
          and "STRUCT point_degree 253 OK" in st)
    lam = {}
    for line in st.splitlines():
        t = line.split()
        if len(t) >= 4 and t[0] == "STRUCT" and t[1].startswith("lambda_"):
            lam[int(t[1].split("_")[1])] = (int(t[2]), t[3])
    check("board structure: lambda_1..5 = 253,77,21,5,1 (S(5,8,24))",
          lam == {1: (253, "OK"), 2: (77, "OK"), 3: (21, "OK"),
                  4: (5, "OK"), 5: (1, "OK")}, str(lam))
    check("board structure: octad intersections in {0,2,4}",
          "STRUCT intersections_even_le4 OK" in st)
    check("board structure: overall OK", "STRUCT overall OK" in st)

    # ---------------- per-s: evidence self-consistency ----------------
    for s in range(1, 7):
        d = claimed[s]
        sizes = d["SIZE"]
        total = sum(v["count"] for v in sizes.values())
        check("s=%d claimed SAFE == sum SIZE counts" % s,
              total == d["SAFE"], "%d vs %d" % (total, d["SAFE"]))
        gtot = sum(d["GRUNDY"].values())
        check("s=%d claimed GRUNDY totals sum to SAFE" % s,
              gtot == d["SAFE"], "%d vs %d" % (gtot, d["SAFE"]))
        g0 = sum(v["g0"] for v in sizes.values())
        check("s=%d claimed sum of SIZE.grundy0 == GRUNDY 0" % s,
              g0 == d["GRUNDY"].get(0, 0),
              "%d vs %d" % (g0, d["GRUNDY"].get(0, 0)))
        g1 = sum(v["count"] - v["g0"] for v in sizes.values())
        check("s=%d claimed sum of (count-grundy0) == GRUNDY 1" % s,
              g1 == d["GRUNDY"].get(1, 0),
              "%d vs %d" % (g1, d["GRUNDY"].get(1, 0)))
        check("s=%d claimed Grundy support is {0,1}" % s,
              set(d["GRUNDY"]) == {0, 1}, str(sorted(d["GRUNDY"])))

    # ---------------- claim A: evidence ----------------
    for s in range(1, 7):
        pred, formula = CLAIM_A[s]
        d = claimed[s]
        ok = True
        bad = []
        for k in sorted(d["SIZE"]):
            v = d["SIZE"][k]
            want = pred(k)
            # all positions of size k got value `want`?
            # g0 == count iff want==0, g0 == 0 iff want==1
            if (v["g0"] == v["count"]) != (want == 0):
                ok = False
                bad.append(k)
            if not (0 <= v["g0"] <= v["count"]):
                ok = False
                bad.append(k)
        check("claim A s=%d (%s) holds on claimed SIZE lines" % (s, formula),
              ok, ("bad sizes " + str(bad)) if bad else "")

    # ---------------- claim A: independent recomputation ----------------
    for s in range(1, 7):
        pred, formula = CLAIM_A[s]
        d = mine[s]
        ok = True
        details = []
        for k in sorted(d["SIZE"]):
            gs = {g: c for (kk, g), c in d["GSIZE"].items() if kk == k}
            want = pred(k)
            if set(gs) != {want}:
                ok = False
                details.append("size %d has %s, want {%d}" % (k, gs, want))
        check("claim A s=%d (%s) holds in independent enumeration" % (s, formula),
              ok, "; ".join(details))
        # uniformity
        unif = all(len([g for (kk, g), c in d["GSIZE"].items()
                        if kk == k and c > 0]) == 1 for k in d["SIZE"])
        check("s=%d Grundy uniform within each size class (independent)" % s,
              unif)

    # ---------------- claim A: independent == claimed ----------------
    for s in range(1, 7):
        a, b = mine[s], claimed[s]
        check("s=%d independent SAFE == claimed SAFE" % s,
              a["SAFE"] == b["SAFE"], "%d vs %d" % (a["SAFE"], b["SAFE"]))
        check("s=%d independent SIZE lines == claimed SIZE lines" % s,
              a["SIZE"] == b["SIZE"])
        check("s=%d independent GRUNDY totals == claimed GRUNDY totals" % s,
              a["GRUNDY"] == b["GRUNDY"], "%s vs %s" % (a["GRUNDY"], b["GRUNDY"]))
        # per-size G0 from independent GSIZE must match SIZE.grundy0
        ok = all(sum(c for (kk, g), c in a["GSIZE"].items()
                     if kk == k and g == 0) == v["g0"]
                 for k, v in a["SIZE"].items())
        check("s=%d independent per-size G0 == SIZE.grundy0" % s, ok)
        # no positions with Grundy >= 2
        check("s=%d independent Grundy values are 0/1 only" % s,
              set(a["GRUNDY"]) == {0, 1}, str(sorted(a["GRUNDY"])))

    # ---------------- claim B: literal claim vs stored file ----------------
    stored = claimed7g["GSIZE"]
    check("claim B: stored gsize SAFE == 7932035",
          claimed7g.get("SAFE") == CLAIM_B_SAFE,
          str(claimed7g.get("SAFE")))
    check("claim B: stored GSIZE dict == literal claim B",
          stored == CLAIM_B,
          "diff: " + str({k: (stored.get(k), CLAIM_B.get(k))
                          for k in set(stored) | set(CLAIM_B)
                          if stored.get(k) != CLAIM_B.get(k)}))
    check("claim B: stored GSIZE keys exactly sizes 0..13",
          sorted({k for k, g in stored}) == list(range(14)))

    # per-size sums vs s=7 SIZE counts
    size7 = claimed7["SIZE"]
    ok = True
    detail = []
    for k in sorted(size7):
        ssum = sum(c for (kk, g), c in stored.items() if kk == k)
        if ssum != size7[k]["count"]:
            ok = False
            detail.append("size %d: %d vs %d" % (k, ssum, size7[k]["count"]))
    check("claim B: per-size GSIZE sums == claimed s=7 SIZE counts", ok,
          "; ".join(detail))

    # sums per Grundy value vs GRUNDY lines
    ok = True
    detail = []
    for g in sorted(claimed7["GRUNDY"]):
        ssum = sum(c for (kk, gg), c in stored.items() if gg == g)
        if ssum != claimed7["GRUNDY"][g]:
            ok = False
            detail.append("g=%d: %d vs %d" % (g, ssum, claimed7["GRUNDY"][g]))
    check("claim B: per-value GSIZE sums == claimed s=7 GRUNDY totals", ok,
          "; ".join(detail))

    ok = True
    for g in range(64):
        ssum = sum(c for (kk, gg), c in stored.items() if gg == g)
        if ssum != CLAIM_B_TOTALS.get(g, 0):
            ok = False
    check("claim B: per-value sums == stated totals G0/G1/G2", ok,
          str({g: sum(c for (kk, gg), c in stored.items() if gg == g)
               for g in (0, 1, 2)}))
    check("claim B: stated totals sum to stated safe",
          sum(CLAIM_B_TOTALS.values()) == CLAIM_B_SAFE)
    check("claim B: stored SAFE == sum of all GSIZE counts",
          sum(stored.values()) == CLAIM_B_SAFE,
          "%d vs %d" % (sum(stored.values()), CLAIM_B_SAFE))

    # ---------------- claim B: independent vs claimed ----------------
    for g, c in CLAIM_B_TOTALS.items():
        check("s=7 independent GRUNDY %d == %d" % (g, c),
              mine[7]["GRUNDY"].get(g) == c,
              "%s vs %s" % (mine[7]["GRUNDY"].get(g), c))
    check("s=7 independent SAFE == 7932035",
          mine[7]["SAFE"] == CLAIM_B_SAFE,
          "%d vs %d" % (mine[7]["SAFE"], CLAIM_B_SAFE))
    check("s=7 independent GSIZE == literal claim B",
          mine[7]["GSIZE"] == CLAIM_B,
          "diff: " + str({k: (mine[7]["GSIZE"].get(k), CLAIM_B.get(k))
                          for k in set(mine[7]["GSIZE"]) | set(CLAIM_B)
                          if mine[7]["GSIZE"].get(k) != CLAIM_B.get(k)}))
    check("s=7 independent SIZE lines == claimed s=7 SIZE lines",
          mine[7]["SIZE"] == claimed7["SIZE"])
    check("s=7 independent MAXK == 13", mine[7].get("MAXK") == 13,
          str(mine[7].get("MAXK")))

    # ---------------- fresh rerun of supplied engine on s=7 ----------------
    check("engine rerun s=7 GSIZE == stored gsize file",
          eng7["GSIZE"] == stored)
    check("engine rerun s=7 GSIZE == literal claim B",
          eng7["GSIZE"] == CLAIM_B)
    check("engine rerun s=7 SAFE == 7932035", eng7["SAFE"] == CLAIM_B_SAFE)
    check("engine rerun s=7 SIZE/GRUNDY == claimed s=7 file",
          eng7["SIZE"] == claimed7["SIZE"] and
          eng7["GRUNDY"] == claimed7["GRUNDY"])
    check("independent s=7 GSIZE == engine rerun s=7 GSIZE",
          mine[7]["GSIZE"] == eng7["GSIZE"])

    # ---------------- exact closed forms for s=7 size counts ----------------
    from math import comb
    ok = True
    detail = []
    for k in range(0, 8):
        if size7[k]["count"] != comb(24, k):
            ok = False
            detail.append("size %d" % k)
    for k in range(8, 12):
        want = comb(24, k) - 759 * comb(16, k - 8)
        if size7[k]["count"] != want:
            ok = False
            detail.append("size %d: %d vs %d" % (k, size7[k]["count"], want))
    check("s=7 size counts 0..7 = C(24,k), 8..11 = C(24,k)-759*C(16,k-8)",
          ok, "; ".join(detail))
    check("s=7 size 12 count == 1393616", size7[12]["count"] == 1393616,
          str(size7[12]["count"]))
    check("s=7 size 13 count == 30912", size7[13]["count"] == 30912,
          str(size7[13]["count"]))

    # ---------------- overall ----------------
    nfail = sum(1 for _, ok, _ in results if not ok)
    print()
    print("checks: %d, pass: %d, fail: %d" %
          (len(results), len(results) - nfail, nfail))
    with open(P("comparison_results.txt"), "w") as f:
        for name, ok, detail in results:
            f.write(("PASS" if ok else "FAIL") + "\t" + name +
                    ("\t" + detail if detail else "") + "\n")
        f.write("\nchecks: %d, pass: %d, fail: %d\n" %
                (len(results), len(results) - nfail, nfail))
    return 0 if nfail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
