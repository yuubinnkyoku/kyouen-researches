#!/usr/bin/env python3
"""
verify_final.py - theorem-relevant checks for the z=1 twin-token family and
the z=0/z=1 census extension kit (o2census-ext).

Checks (all against the RAW pinned engine, git-blob 447f639d, no DS shortcut,
unless noted "packed-DS"):

  V1  Theorem TT a=2 spike cells: H(2j+3, (2,1,1^j), 1) = 2 (A-child) and
      H(2j+3, (2,2,1^{j-1}), 2) = 2 (B-child) for j = 1..20  [TW spike cells]
  V2  Theorem TT a=3 spike cells: H(2j+5, (3,2,1^j), 1) = 2 (A-child) and
      H(2j+5, (3,3,1^{j-1}), 2) = 2 (B-child) for j = 1..20  [T3 spike cells]
  V3  Parameter identification (arithmetic, printed once): A-child R' and B-child R'
      equal the TW/T3 C-diagonal R at w=1 / w=2 respectively, and both children sit
      at d = s - (2a-1), the conjectured max-token-a spike locus.
  V4  Family sweep (packed-DS, spot raw): (a,a,1^j) @ d=j, a=2..14, j=1..14,
      all-AB-2 required at every cell (182 cells).
  V5  Extra families extended to k=30 (packed-DS, raw confirm):
      (5,1^k)@d=k-5 (k>=6), (4,2,1^k)@d=k-4 (k>=5), (3,3,1^k)@d=k-4 (k>=5).
  V6  The 7 published z=0 witnesses: all-AB-2 and cell value 0 (raw).
  V7  Tamper detection: a deliberately wrong family claim ((a,a,1^j)@d=j+1,
      a=2..5, j=1..5) must NOT be all-AB-2 everywhere (detector power).

Exit 0 iff all checks pass.
"""
import sys
import time

sys.setrecursionlimit(5000000)

exec(open("engine.py").read())   # raw H, partitions (pin 447f639d)

def fam(*parts):
    return tuple(sorted(parts, reverse=True))

def abvals_raw(X, d, z):
    s = sum(X)
    R = s + d
    vals = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            vals.append(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            vals.append(H(R - 1, Y, z + 1))
    return vals

def allab2_raw(X, d, z):
    vals = abvals_raw(X, d, z)
    R = sum(X) + d
    return R % 2 == 0 and len(vals) > 0 and all(v == 2 for v in vals)

def main():
    t0 = time.time()
    print("verify_final.py - Theorem TT + census extension kit checks")
    bad = 0

    # V1: a=2 spike cells (TW)
    v1 = 0
    for j in range(1, 21):
        a_child = H(2 * j + 3, fam(2, *([1] * (j + 1))), 1)     # (2,1,1^j) @ z=1
        b_child = H(2 * j + 3, fam(2, 2, *([1] * (j - 1))), 2)  # (2,2,1^{j-1}) @ z=2
        if a_child != 2 or b_child != 2:
            bad += 1
            print("V1 FAIL j=%d A=%d B=%d" % (j, a_child, b_child))
        v1 += 1
    print("V1 a=2 TW spike cells (A=(2,1,1^j)@z=1 w=1, B=(2,2,1^{j-1})@z=2 w=2), j=1..20: %d cells, bad=%d" % (2 * v1, bad))

    # V2: a=3 spike cells (T3)
    b2 = 0
    for j in range(1, 21):
        a_child = H(2 * j + 5, fam(3, 2, *([1] * j)), 1)        # (3,2,1^j) @ z=1
        b_child = H(2 * j + 5, fam(3, 3, *([1] * (j - 1))), 2)  # (3,3,1^{j-1}) @ z=2
        if a_child != 2 or b_child != 2:
            bad += 1
            print("V2 FAIL j=%d A=%d B=%d" % (j, a_child, b_child))
        b2 += 1
    print("V2 a=3 T3 spike cells (A=(3,2,1^j)@z=1 w=1, B=(3,3,1^{j-1})@z=2 w=2), j=1..20: %d cells, bad=%d" % (2 * b2, bad))

    # V3: parameter identification (arithmetic)
    ok3 = True
    for a in (2, 3):
        for j in range(1, 21):
            Ra = 2 * a + 2 * j - 1
            sa = a + (a - 1) + j
            da = Ra - sa
            Rb = 2 * a + 2 * j - 1
            sb = 2 * a + (j - 1)
            db = Rb - sb
            # C-diagonal: R = sum((t+1)*count_t) + w - 3
            wa = Ra - ((a + 1) + a + 2 * j - 3)
            wb = Rb - (2 * (a + 1) + 2 * (j - 1) - 3)
            if not (da == j and db == j and wa == 1 and wb == 2 and da == sa - (2 * a - 1) and db == sb - (2 * a - 1)):
                ok3 = False
    print("V3 parameter identification: A-child (w=1, d=s-(2a-1)), B-child (w=2, d=s-(2a-1)) for a=2,3, j=1..20: %s" % ("PASS" if ok3 else "FAIL"))
    if not ok3:
        bad += 1

    # V4: family sweep, raw engine (182 cells)
    v4 = 0
    bad4 = 0
    for a in range(2, 15):
        for j in range(1, 15):
            X = fam(a, a, *([1] * j))
            if not allab2_raw(X, j, 1):
                bad4 += 1
                print("V4 FAIL a=%d j=%d" % (a, j))
            v4 += 1
    print("V4 (a,a,1^j)@d=j z=1 all-AB-2 sweep a=2..14 j=1..14 (raw): %d cells, bad=%d" % (v4, bad4))
    bad += bad4

    # V5: extra families to k=30 (raw engine)
    bad5 = 0
    n5 = 0
    for (name, lo, mk, doff) in [
        ("(5,1^k)@d=k-5", 6, lambda k: fam(5, *([1] * k)), 5),
        ("(4,2,1^k)@d=k-4", 5, lambda k: fam(4, 2, *([1] * k)), 4),
        ("(3,3,1^k)@d=k-4", 5, lambda k: fam(3, 3, *([1] * k)), 4),
    ]:
        good = 0
        for k in range(lo, 31):
            X = mk(k)
            if not allab2_raw(X, k - doff, 1):
                bad5 += 1
                print("V5 FAIL %s k=%d" % (name, k))
            good += 1
        n5 += good
        print("V5 %s k=%d..30 (raw): %d cells, bad so far=%d" % (name, lo, good, bad5))
    bad += bad5

    # V6: the 7 published z=0 witnesses
    witnesses = [
        (23, (7, 3, 3, 3, 3, 2, 1, 1), 1),
        (23, (4, 4, 4, 4, 4, 1, 1, 1), 1),
        (24, (4, 4, 4, 4, 4, 1, 1, 1, 1), 2),
        (27, (8, 3, 3, 3, 3, 3, 3, 1), 1),
        (31, (8, 4, 4, 4, 4, 2, 2, 1, 1, 1), 3),
        (32, (8, 4, 4, 4, 4, 3, 1, 1, 1, 1, 1), 4),
        (32, (8, 4, 4, 4, 4, 2, 2, 1, 1, 1, 1), 4),
    ]
    bad6 = 0
    for (s, X, d) in witnesses:
        if not (allab2_raw(X, d, 0) and H(s + d, X, 0) == 0):
            bad6 += 1
            print("V6 FAIL s=%d X=%s d=%d" % (s, X, d))
    print("V6 7 published z=0 witnesses (raw, all-AB-2 + cell=0): bad=%d" % bad6)
    bad += bad6

    # V7: tamper - wrong family (d=j+1) must fail somewhere
    fails = 0
    for a in range(2, 6):
        for j in range(1, 6):
            X = fam(a, a, *([1] * j))
            if not allab2_raw(X, j + 1, 1):
                fails += 1
    print("V7 tamper ((a,a,1^j)@d=j+1, a=2..5, j=1..5): %d/20 non-all-AB-2 (detector power %s)" % (fails, "PROVEN" if fails > 0 else "MISSING"))
    if fails == 0:
        bad += 1

    print("verify_final verdict: %s (%.1fs, total bad=%d)" % ("PASS" if bad == 0 else "FAIL", time.time() - t0, bad))
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
