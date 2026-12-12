#!/usr/bin/env python3
"""check_diag_witnesses_det.py -- INDEPENDENT third-party verification of the
diagonal constructive-chain capacity witnesses published in commits
d595c48f/a701f695 (ext88_8x8_15.json + extdiag_9x9_16 .. extdiag_17x17_24,
kit research/experiments/2d-strips-sumbound-a6-20261212/).

The predicate used here is NEITHER of the two published ablib predicates
(Ptolemy-equality BigInt, rational circumcenter). It is the generalized-
circle determinant: 4 distinct planar points lie on a common circle OR
line iff det[[x^2+y^2, x, y, 1]] == 0 (exact integer cofactor expansion).
A third, mechanically different implementation of the forbidden-4
predicate of the q=4 curve game.

Witnesses are read from input/ (the 10 published JSON records, sha256 ==
the kit MANIFEST pins; transport integrity machine-verified separately).
Per record: a == b, T == len(witness) == a+7, status SAT, indices distinct
and in range, colProfile string == published, quadsScanned == C(T,4) ==
published, then a full C(T,4) scan with the determinant predicate.

Deterministic, stdlib only. Exit 0 iff all witnesses clean.
11x11 empty board UNKNOWN; these are constructive LOWER bounds
(cap(a,a) >= a+7 for a=8..17); no verdict consumed.
"""
import json
import os
import sys
from math import comb

IN = os.environ.get("DET_XCHECK_INPUT", os.path.join(os.path.dirname(__file__), "..", "input"))
FILES = [
    "ext88_8x8_15.json",
    "extdiag_9x9_16.json",
    "extdiag_10x10_17.json",
    "extdiag_11x11_18.json",
    "extdiag_12x12_19.json",
    "extdiag_13x13_20.json",
    "extdiag_14x14_21.json",
    "extdiag_15x15_22.json",
    "extdiag_16x16_23.json",
    "extdiag_17x17_24.json",
]


def det4(m):
    """Exact integer determinant of a 4x4 matrix (cofactor expansion)."""
    def det3(a):
        return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
                - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
                + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    d = 0
    for j in range(4):
        if m[0][j] == 0:
            continue
        minor = [row[:j] + row[j + 1:] for row in m[1:]]
        d += (-1) ** j * m[0][j] * det3(minor)
    return d


def forbidden_generalized_circle(p1, p2, p3, p4):
    """4 planar points on a common circle or line (generalized circle)."""
    rows = []
    for (x, y) in (p1, p2, p3, p4):
        rows.append([x * x + y * y, x, y, 1])
    return det4(rows) == 0


def main():
    print("# check_diag_witnesses_det.py -- independent generalized-circle determinant xcheck")
    ok = bad = 0
    for fn in FILES:
        rec = json.load(open(os.path.join(IN, fn)))
        a, b, T = rec["a"], rec["b"], rec["T"]
        idxs = rec["witness"]
        tag = "(%d,%d)@%d" % (a, b, T)
        errs = []
        if a != b:
            errs.append("not diagonal")
        if rec.get("status") != "SAT":
            errs.append("status %s" % rec.get("status"))
        if len(idxs) != T:
            errs.append("len %d != T %d" % (len(idxs), T))
        if T != a + 7:
            errs.append("T %d != a+7 %d" % (T, a + 7))
        if len(set(idxs)) != len(idxs):
            errs.append("duplicate indices")
        if any(i < 0 or i >= a * b for i in idxs):
            errs.append("index out of range")
        pts = [(i // b, i % b) for i in idxs]
        n = len(pts)
        quads = 0
        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    for l in range(k + 1, n):
                        quads += 1
                        if forbidden_generalized_circle(pts[i], pts[j], pts[k], pts[l]):
                            errs.append("FORBIDDEN quad %s" % [idxs[i], idxs[j], idxs[k], idxs[l]])
        if quads != comb(T, 4):
            errs.append("quads %d != C(T,4) %d" % (quads, comb(T, 4)))
        if quads != rec["quadsScanned"]:
            errs.append("quadsScanned %d != published %d" % (quads, rec["quadsScanned"]))
        cols = {}
        for i in idxs:
            cols.setdefault(i // b, []).append(i % b)
        myprof = ",".join("%d:%d" % (c, len(z)) for c, z in sorted(cols.items()))
        if myprof != rec["colProfile"]:
            errs.append("colProfile %s != published %s" % (myprof, rec["colProfile"]))
        if errs:
            bad += 1
            print("BAD  %s [%s]: %s" % (tag, fn, errs[:5]))
        else:
            ok += 1
            print("OK   %s [%s]: %d pts, %d quads full-scan, 0 forbidden (det predicate), colProfile match"
                  % (tag, fn, n, quads))
    print("FINALDIAGDET_OK=%d BAD=%d" % (ok, bad))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
