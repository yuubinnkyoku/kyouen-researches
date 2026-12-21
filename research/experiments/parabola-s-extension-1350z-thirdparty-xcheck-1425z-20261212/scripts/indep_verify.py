"""Independent third-party verifier for parabola-s-extension-1350z-20261212.

Written from the mathematical definitions only; shares no code with the kit
(kit's geom.py / verify_witness.py / assemble_results.py / satsearch.mjs).

Board: points P_n = {(t, t^2) : t integer in [-n, n]}, m = 2n+1 points.
Classical lemma: 4 distinct points of y=x^2 are concyclic iff t1+t2+t3+t4=0
  (checked here by exact integer determinant of [[t^2+t^4, t, t^2, 1]]).
Safe set S: no 4-subset of S is concyclic (equivalently zero-sum in t).
Saturated (maximal): every t outside S lies on a circle through 3 points of S,
  i.e. exists triple {a,b,c} in S with a+b+c = -t.
s(n) = minimum size of a safe saturated set.

Axes:
  V1  forbidden-quad independent enumeration (sum==0), count per board n<=22
      cross-checked against published counts; concyclicity equivalence fully
      verified on n=15 and n=23 boards (all C(m,4) subsets, both directions).
  V2  witness verification (13 witnesses: n=15,19..22 published + n=23..28
      extension): distinct, in range, safe by BOTH predicates, saturated.
  V3  pigeonhole lemma re-derivation: saturated k-set needs m-k <= C(k,3);
      table for n=23..28, k=1..9; assert k<=7 impossible on all six boards.
  V4  s(n) logic: for each board the claimed s is the min k with a verified
      witness, and every smaller k is either pigeonhole-impossible or covered
      by an exhaustive not-found search recorded in the kit outputs.
"""
import itertools
import json
import math
import sys

OK = 0
BAD = 0


def rep(ok, label, detail=""):
    global OK, BAD
    if ok:
        OK += 1
        print(f"OK   {label} {detail}")
    else:
        BAD += 1
        print(f"BAD  {label} {detail}")


def det4(rows):
    """Exact integer 4x4 determinant by Laplace expansion (own implementation)."""
    total = 0
    for j in range(4):
        v = rows[0][j]
        if v == 0:
            continue
        minor = [r[:j] + r[j + 1:] for r in rows[1:]]
        # 3x3 determinant directly
        (a, b, c), (d, e, f), (g, h, i) = minor
        d3 = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
        total += ((-1) ** j) * v * d3
    return total


def concyclic(ts4):
    return det4([[t * t + t ** 4, t, t * t, 1] for t in ts4]) == 0


def forbidden_quads(n):
    """All 4-subsets of [-n,n] with zero t-sum (my own enumeration)."""
    pts = list(range(-n, n + 1))
    out = []
    for q in itertools.combinations(pts, 4):
        if sum(q) == 0:
            out.append(q)
    return out


def check_safe_both(ts):
    for q in itertools.combinations(sorted(ts), 4):
        if sum(q) == 0:
            return False, ("zerosum", q)
        if not concyclic(q):
            pass  # zero-sum non-concyclic impossible; checked globally in V1
    for q in itertools.combinations(sorted(ts), 4):
        if concyclic(q):
            return False, ("concyclic", q)
    return True, None


def check_saturated(n, ts):
    s = set(ts)
    for t in range(-n, n + 1):
        if t in s:
            continue
        if not any(a + b + c == -t for a, b, c in itertools.combinations(sorted(s), 3)):
            return False, t
    return True, None


def main():
    # ---------- V1: forbidden quad enumeration + concyclicity equivalence ----------
    pub_counts = {15: 715, 19: 1467, 20: 1714, 21: 1988, 22: 2289}
    for n, expect in pub_counts.items():
        q = forbidden_quads(n)
        rep(len(q) == expect, f"V1.quads n={n}", f"mine={len(q)} published={expect}")
    # full equivalence check on n=15: all C(31,4) subsets
    n = 15
    pts = list(range(-n, n + 1))
    mismatch = 0
    for q in itertools.combinations(pts, 4):
        if (sum(q) == 0) != concyclic(q):
            mismatch += 1
    rep(mismatch == 0, "V1.equivalence n=15 full board", f"mismatches={mismatch} subsets={math.comb(31,4)}")
    # full equivalence check on n=23: all C(47,4) subsets
    n = 23
    pts = list(range(-n, n + 1))
    mismatch = 0
    for q in itertools.combinations(pts, 4):
        if (sum(q) == 0) != concyclic(q):
            mismatch += 1
    rep(mismatch == 0, "V1.equivalence n=23 full board", f"mismatches={mismatch} subsets={math.comb(47,4)}")
    # quad counts for extension boards (no published count; recorded for the kit)
    ext_counts = {}
    for n in range(23, 29):
        ext_counts[n] = len(forbidden_quads(n))
    print("V1 extension-board quad counts:", ext_counts)

    # ---------- V2: witnesses ----------
    witnesses = {
        15: [-15, -9, -3, 0, 3, 10, 11],
        19: [-19, -18, -8, -7, 6, 8, 10, 14],
        20: [-20, -18, -1, 0, 1, 3, 5, 11],
        21: [-21, -19, -1, 0, 1, 3, 6, 11],
        22: [-22, -20, -1, 0, 1, 3, 6, 12],
        23: [-23, -2, -1, 2, 4, 6, 9, 14],
        24: [-24, -14, 0, 1, 2, 4, 7, 14],
        25: [-25, -24, -20, -7, -5, 9, 11, 17, 25],
        26: [-26, -25, -20, -9, -1, 9, 19, 21, 23],
        27: [-27, -26, -16, -7, -2, 10, 12, 14, 27],
        28: [-28, -27, -7, -2, 3, 5, 7, 13, 14],
        29: [-29, -28, -9, 0, 2, 4, 8, 9, 14],
    }
    for n, ts in sorted(witnesses.items()):
        ts = sorted(ts)
        ok_range = all(-n <= t <= n for t in ts) and len(ts) == len(set(ts))
        safe, why = check_safe_both(ts)
        sat, who = check_saturated(n, ts)
        rep(ok_range and safe and sat, f"V2.witness n={n} k={len(ts)}",
            f"range/dup={ok_range} safe={safe} saturated={sat}" + (f" why={why} t={who}" if (not safe or not sat) else ""))

    # ---------- V3: pigeonhole lemma ----------
    # Lemma: if S (|S|=k) is saturated on board of m points, each of the m-k
    # outside points t needs a triple in S with a+b+c=-t; a fixed triple has a
    # single sum, hence blocks at most one outside point; so m-k <= C(k,3).
    for n in range(23, 30):
        m = 2 * n + 1
        impossible = [k for k in range(1, 8) if (m - k) > math.comb(k, 3)]
        rep(impossible == list(range(1, 8)), f"V3.pigeonhole n={n}",
            f"k<=7 all impossible={impossible == list(range(1, 8))}")
        k8 = (m - 8) <= math.comb(8, 3)
        k9 = (m - 9) <= math.comb(9, 3)
        print(f"     n={n}: k=8 feasible={k8} (m-k={m-8} <= 56), k=9 feasible={k9} (m-k={m-9} <= 84)")

    # ---------- V4: s(n) logic vs kit results ----------
    with open("kit/output/results_s.json") as fh:
        res = json.load(fh)["boards"]
    claims = {23: 8, 24: 8, 25: 9, 26: 9, 27: 9, 28: 9, 29: 9}
    for n, s_claim in claims.items():
        b = res[f"n{n}"]
        rep(b["s"] == s_claim, f"V4.claim n={n}", f"kit s={b['s']} expected {s_claim}")
        # min found k equals claim
        found_ks = [int(k) for k, r in b["searches"].items() if r["found"]]
        rep(min(found_ks) == s_claim, f"V4.minfound n={n}", f"found ks={sorted(found_ks)}")
        # every k < s: pigeonhole-impossible or exhaustive not-found search
        okall = True
        for k in range(1, s_claim):
            ph = (2 * n + 1 - k) <= math.comb(k, 3)
            sr = b["searches"].get(str(k))
            covered = (not ph) or (sr is not None and sr.get("found") is False and sr.get("exhausted"))
            if not covered:
                okall = False
                print(f"     n={n} k={k}: pigeonhole_possible={ph} search={sr}")
        rep(okall, f"V4.small-k coverage n={n}")

    print(f"\nINDEP_VERIFY OK={OK} BAD={BAD}")
    sys.exit(1 if BAD else 0)


if __name__ == "__main__":
    main()
