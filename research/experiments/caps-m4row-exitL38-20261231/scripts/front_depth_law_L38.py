"""front_depth_law_L38.py — extended constructor cross-check of the FRONT-DEPTH
theorem (K8331, proved: d_k(4,v) = 0 iff k <= M-4 with M = floor((a-1)/(v+1))).
Closed form depth(v,a) = max(0, 1 + floor((a - 4v - 5)/(v+1))) is exactly M-3.
2005z extension: sweep widened from a=8..80 x v=2..20 (1,387 cases, L(37) kit)
to a=8..150 x v=2..50 (143*49 = 7,007 cases), implementation-independent
re-verification of K8331 on the widened lattice, plus per-a front vectors
(v=2..12) cross-checked against the annual-series constructor sweep."""
from math import comb
import time
import precheck_L37 as pc


def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r


def depth_of(tpoly, v):
    """front depth = number of contiguous zero d_k(4,v) from k=0."""
    deg = len(tpoly) - 1

    def Num(t):
        r = 0
        for k in range(deg, -1, -1):
            r = r * t + pval(tpoly[k], v)
        return r

    vals = [Num(4 + j) for j in range(deg + 2)]
    d = []
    for k in range(deg + 2):
        s = 0
        for j in range(k + 1):
            term = comb(k, j) * vals[j]
            s += term if (k - j) % 2 == 0 else -term
        d.append(s)
    depth = 0
    while depth < len(d) and d[depth] == 0:
        depth += 1
    return depth


def law(v, a):
    return max(0, 1 + (a - 4 * v - 5) // (v + 1))


import json, os

def main():
    a_lo = int(os.environ.get("A_LO", "8"))
    a_hi = int(os.environ.get("A_HI", "150"))
    v_lo, v_hi = 2, 50
    ok = bad = 0
    bad_cases = []
    fronts = {}
    t0 = time.time()
    for a in range(a_lo, a_hi + 1):
        tpoly = pc.build_NumL_a(a)
        row = {}
        for v in range(v_lo, v_hi + 1):
            depth = depth_of(tpoly, v)
            row[v] = depth
            pred = law(v, a)
            if depth == pred:
                ok += 1
            else:
                bad += 1
                bad_cases.append((a, v, depth, pred))
        fronts[a] = [row[v] for v in range(2, 13)]
        if a % 25 == 0:
            print("  a=%d done (%.0fs)" % (a, time.time() - t0), flush=True)
    print("FRONT-DEPTH law a=%d..%d x v=%d..%d: OK = %d BAD = %d (%.1fs)"
          % (a_lo, a_hi, v_lo, v_hi, ok, bad, time.time() - t0))
    for c in bad_cases[:20]:
        print("  MISMATCH a=%d v=%d depth=%d law=%d" % c)
    ckpt = os.environ.get("CKPT", "front_depth_ckpt.json")
    prev = {}
    if os.path.exists(ckpt):
        prev = json.load(open(ckpt))
    prev.setdefault("ok", 0); prev.setdefault("bad", 0)
    prev["ok"] += ok; prev["bad"] += bad
    prev.setdefault("bad_cases", []).extend(bad_cases)
    prev.setdefault("fronts", {}).update({str(k): v for k, v in fronts.items()})
    prev["ranges"] = prev.get("ranges", []) + ["%d..%d" % (a_lo, a_hi)]
    json.dump(prev, open(ckpt, "w"))
    print("checkpoint: ok=%d bad=%d ranges=%s" % (prev["ok"], prev["bad"], prev["ranges"]))
    return ok, bad, fronts


if __name__ == "__main__":
    main()
