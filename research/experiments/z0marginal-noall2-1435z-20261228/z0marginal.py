#!/usr/bin/env python3
"""
z0marginal.py - z=0 row NO-ALL2 census at s=21..34 over the FULL DS-WIN window.

CONTEXT (K3642). The z=0 strong form NO-ALL2 (at even R, all A/B children never
equal 2) was the only substantive open row of the {2}-absence law O != {2}.
Coverage before this experiment: o2census.py verified the z=0 row directly for
s <= 20, d <= 16, which covers the DS-WIN mixed window d <= s-4 for all s <= 20
(since s-4 <= 16 there). Corollary DS-WIN (K3644, proved) confines all-AB-2 to
d <= s+z-4 (mixed X) / d <= s+z-3 (pure stock); pure stock is separately proved
impossible by Theorem AO (K3641: the single B-child value is in {0,1}). So the
open z=0 cells were exactly mixed X with s >= 21 and 1 <= d <= s-4.

NOTE ON AN EARLIER MARGINAL-ONLY PASS: a first pass checked only d in [17, s-4]
for s=21..34 (346,710 cells, 0 hits). That pass implicitly treated d <= 16 at
s >= 21 as already covered, but no published census covers that box (o2census
stops at s=20). This census therefore sweeps the FULL window d in [1, s-4] -
and the full sweep REFUTES the law: the first all-AB-2 configurations appear
at s=23 (see output). Both R parities are swept (d ranges over [1, s-4], so
R = s+d takes both): even-R hits violate the strong form, odd-R hits violate
the main form O != {2}. Both are counted separately.

ENGINE DISCLOSURE. The census engine Hds uses the DS shortcut (Theorem DS,
K3644): H(R,X,z) = s(X) mod 2 whenever d = R-s(X) >= max(1, s(X)+z-2). This is
a proved theorem (dscheck.py V1..V7, independent iterative-DP cross-check), so
the shortcut is sound; the census is therefore a DS-DEPENDENT verification. No
circularity: Theorem DS is proved independently of this census; the shortcut is
its application. M0 checks Hds against the raw pinned engine (engine.py,
git-blob 447f639d) exhaustively on a small box, and M0T proves M0's detection
power by tampering. Every M1 hit is re-verified with the raw engine (F2 in
z0fast.py for s>=32; the s<=31 hits were re-verified in the recorded raw pass).

Checks:
- M0  (sanity): Hds vs raw H, exhaustive s <= 12, z <= 3, d <= 18 (19,584 cells).
- M0T (sanity): tamper - a broken shortcut ((s+1) mod 2) MUST be detected by
       the M0 box (detection-power proof).
- M4  (sanity): the detection logic finds the known all-AB-2 witnesses at z=1
       (X=(1,1,1), d=1, R=4) and z=2 (X=(3), d=1, R=4); z=0 small box s <= 12,
       d <= 8 re-check gives 0 (consistency with o2census).
- M1  (chunk): z=0 all-AB-2 census, mixed X (some token >= 2), s in [SLO,SHI],
       d in [1, s-4] (full DS-WIN mixed window), both R parities counted.
- M2  (chunk): pure-stock consistency X=(1^k), k in [SLO,SHI], d in [1, k-3]
       (pure-stock DS-WIN window): expected 0 by Theorem AO.
- M3  (chunk): boundary overshoot, mixed X, d in {s-3, s-2}: expected 0
       (d = s-3 by DS-WIN confinement, d = s-2 by the DS stable region).

Usage:
  python3 z0marginal.py sanity         # M0 + M0T + M4
  python3 z0marginal.py chunk SLO SHI  # M1 + M2 + M3 for s in [SLO, SHI]

Engine pin: engine.py (git-blob 447f639d).
"""
import sys
import time
from functools import lru_cache

sys.setrecursionlimit(5000000)

exec(open("engine.py").read())   # raw H, partitions (pin 447f639d)


@lru_cache(maxsize=None)
def Hds(R, X, z):
    """DS-shortcut engine: raw recursion + Theorem DS (K3644) stable-region value."""
    if R == 0:
        return 0
    s = sum(X)
    d = R - s
    if d >= max(1, s + z - 2):
        return s % 2
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(Hds(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(Hds(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ Hds(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g


def abvals(X, d, z, eng):
    """Values of all A/B children of (s+d, X, z) under engine eng."""
    s = sum(X)
    R = s + d
    vals = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            vals.append(eng(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            vals.append(eng(R - 1, Y, z + 1))
    return vals


def allab2(X, d, z, eng=Hds):
    """Strong-form detector: even R and all A/B children equal 2."""
    vals = abvals(X, d, z, eng)
    R = sum(X) + d
    return R % 2 == 0 and len(vals) > 0 and all(v == 2 for v in vals)


def agreement_box(eng):
    """Exhaustive s<=12, z<=3, d<=18 agreement cells; returns (cells, mismatches, first)."""
    bad = 0
    n = 0
    first = None
    for z in range(0, 4):
        for s in range(0, 13):
            for X in partitions(s):
                for d in range(1, 19):
                    n += 1
                    if eng(s + d, X, z) != H(s + d, X, z):
                        bad += 1
                        if first is None:
                            first = (X, z, d, eng(s + d, X, z), H(s + d, X, z))
    return n, bad, first


def sanity():
    print("z0marginal.py sanity - M0 agreement / M0T tamper / M4 witness detection")
    t0 = time.time()
    n, bad, first = agreement_box(Hds)
    print("M0 Hds vs raw H: %d cells (s<=12, z<=3, d<=18), mismatches: %d" % (n, bad))
    if first:
        print("M0 first mismatch: X=%s z=%d d=%d ds=%d raw=%d" % first)
    ok0 = (bad == 0)

    @lru_cache(maxsize=None)
    def Hbad(R, X, z):
        if R == 0:
            return 0
        s = sum(X)
        d = R - s
        if d >= max(1, s + z - 2):
            return (s + 1) % 2   # TAMPERED shortcut
        opts = set()
        seen = set()
        for i, x in enumerate(X):
            if x in seen:
                continue
            seen.add(x)
            if x >= 2:
                Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
                opts.add(Hbad(R - 1, Y, z))
            else:
                Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
                opts.add(Hbad(R - 1, Y, z + 1))
        if z >= 1:
            opts.add(1 ^ Hbad(R - 1, X, z - 1))
        g = 0
        while g in opts:
            g += 1
        return g

    n2, bad2, _ = agreement_box(Hbad)
    print("M0T tamper: broken shortcut ((s+1) mod 2) mismatches on the same box: %d (detection power %s)" % (bad2, "PROVEN" if bad2 > 0 else "MISSING"))
    ok0t = (bad2 > 0)

    w1 = allab2((1, 1, 1), 1, 1)
    w2 = allab2((3,), 1, 2)
    hits = 0
    for s in range(1, 13):
        for X in partitions(s):
            for d in range(1, 9):
                vals = abvals(X, d, 0, Hds)
                if vals and all(v == 2 for v in vals):
                    hits += 1
                    print("M4 z=0 small-box HIT: s=%d X=%s d=%d" % (s, X, d))
    print("M4 witnesses: z=1 (1,1,1)@d=1 detected=%s ; z=2 (3)@d=1 detected=%s ; z=0 small box (s<=12, d<=8) all-AB-2 hits: %d" % (w1, w2, hits))
    ok4 = w1 and w2 and hits == 0
    print("sanity verdict: M0 %s / M0T %s / M4 %s (%.1fs)" % ("PASS" if ok0 else "FAIL", "PASS" if ok0t else "FAIL", "PASS" if ok4 else "FAIL", time.time() - t0))
    return ok0 and ok0t and ok4


def chunk(slo, shi):
    t0 = time.time()
    print("z0marginal.py chunk s in [%d, %d]" % (slo, shi))
    cells = 0
    hits_even = 0
    hits_odd = 0
    for s in range(slo, shi + 1):
        for X in partitions(s):
            if not any(x >= 2 for x in X):
                continue
            for d in range(1, s - 3):
                R = s + d
                cells += 1
                vals = abvals(X, d, 0, Hds)
                if vals and all(v == 2 for v in vals):
                    if R % 2 == 0:
                        hits_even += 1
                    else:
                        hits_odd += 1
                    print("M1 ALL-AB-2 HIT: s=%d X=%s d=%d R=%d (%s)" % (s, X, d, R, "even" if R % 2 == 0 else "odd"))
        print("  s=%d done %.1fs (Hds states %d)" % (s, time.time() - t0, Hds.cache_info().currsize))
    print("M1 mixed-X full-window census s in [%d,%d]: %d cells, all-AB-2 hits: even-R %d, odd-R %d" % (slo, shi, cells, hits_even, hits_odd))

    m2_cells = 0
    m2_hits = 0
    for k in range(slo, shi + 1):
        X = tuple([1] * k)
        for d in range(1, k - 2):
            m2_cells += 1
            vals = abvals(X, d, 0, Hds)
            if vals and all(v == 2 for v in vals):
                m2_hits += 1
                print("M2 PURE-STOCK HIT: k=%d d=%d" % (k, d))
    print("M2 pure-stock window (1^k, d in [1,k-3]) s in [%d,%d]: %d cells, hits: %d (AO predicts 0)" % (slo, shi, m2_cells, m2_hits))

    m3_cells = 0
    m3_hits = 0
    for s in range(slo, shi + 1):
        for X in partitions(s):
            if not any(x >= 2 for x in X):
                continue
            for d in (s - 3, s - 2):
                m3_cells += 1
                vals = abvals(X, d, 0, Hds)
                if vals and all(v == 2 for v in vals):
                    m3_hits += 1
                    print("M3 OVERSHOOT HIT: s=%d X=%s d=%d" % (s, X, d))
    print("M3 boundary overshoot (d in {s-3, s-2}) s in [%d,%d]: %d cells, hits: %d (DS-WIN/DS-NO2 predict 0)" % (slo, shi, m3_cells, m3_hits))
    print("chunk [%d,%d] verdict: M1 %s / M2 %s / M3 %s (%.1fs, Hds states %d)" % (
        slo, shi,
        "PASS" if hits_even == 0 and hits_odd == 0 else "FAIL",
        "PASS" if m2_hits == 0 else "FAIL",
        "PASS" if m3_hits == 0 else "FAIL",
        time.time() - t0, Hds.cache_info().currsize))
    return True


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "sanity"
    if mode == "sanity":
        sys.exit(0 if sanity() else 1)
    elif mode == "chunk":
        chunk(int(sys.argv[2]), int(sys.argv[3]))
        sys.exit(0)
    else:
        print("unknown mode", mode)
        sys.exit(2)
