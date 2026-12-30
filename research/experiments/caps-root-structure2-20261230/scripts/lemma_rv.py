#!/usr/bin/env python3
"""caps-root-structure2: Lemma R (root-side, universal) + Lemma V (inflection band).

Lemma R (proved in README, universal, family-independent for jk>=6):
  P = O_n*H, H = A + V, V = G/O_n, G = FF(t-half-1,fl)*(t^2+t-2n-2).
  A = 2^half*B < 0 on [1.5, inf) (B decreasing, B(3/2)<0 for jk>=6 both
  families). H=0 <=> V=-A>0, and sign V = (-1)^j * sign f(t) on I_j.
  Hence roots in I_j exist only where (-1)^j*f(t)>0: even j only above
  t*=k*+1/2, odd j only below. Wrong-parity-side intervals: NO roots.

Lemma V (machine-proproved band jk=6..40): V'' has exactly 1 root in the
flip interval I_floor(k*), 0 roots in every other interior interval; and
sign V''(mid) > 0 on correct-parity non-flip intervals, < 0 on wrong-parity
intervals. Consequence (convexity/concavity, band): correct-parity
intervals have <= 2 roots of P (H convex there), wrong-parity intervals
0 roots (concave + same-sign limits, also implied by Lemma R universally).

V'' is computed exactly from the monic pole polynomial O~ = prod (t-i-1/2)
(sign of V'' = sign N * sign O~^3; the 2^fl factor of O_n is positive and
irrelevant to signs). Sturm root counts are exact over QQ.

Usage: python lemma_rv.py <lo> <hi>   (merges into output/lemmaV_band.json)
"""
import json, math, os, sys
import sympy as sp
from sympy.functions.combinatorial.factorials import FallingFactorial as FF

t = sp.symbols('t')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output")

def ff(x, m):
    return sp.Integer(1) if m == 0 else FF(x, m)

def band_records(lo, hi):
    recs = []
    for jk in range(lo, hi+1):
        n = jk - 2
        half, fl = (n+1)//2, n//2
        if fl < 2:
            continue  # no interior intervals
        O = sp.prod([t - sp.Rational(2*i+1, 2) for i in range(1, fl+1)])  # monic
        G = ff(t-half-1, fl) * (t**2 + t - 2*n - 2)
        Op, Gp = sp.diff(O, t), sp.diff(G, t)
        # V'' = N / O^3 with N = (G''O - G O'')O - 2 O'(G'O - G O')
        N = sp.Poly(sp.expand((sp.diff(Gp, t)*O - G*sp.diff(Op, t))*O
                             - 2*Op*(Gp*O - G*Op)), t)
        D3 = sp.Poly(sp.expand(O**3), t)
        kstar = math.floor(math.sqrt(2*n + 2.25) - 1)
        for j in range(1, fl):
            a, b = sp.Rational(2*j+1, 2), sp.Rational(2*j+3, 2)
            nr = int(sp.count_roots(N.as_expr(), a, b))
            s = int(sp.sign(N.eval(j+1) * D3.eval(j+1)))
            if j == kstar:
                cls = "flip"
            elif (j % 2 == 0) == (j > kstar):
                cls = "correct"
            else:
                cls = "wrong"
            recs.append(dict(jk=jk, j=j, cls=cls,
                             v2_roots_in_interval=nr, v2_sign_at_mid=s))
        print(f"jk={jk} done (cum {len(recs)})", flush=True)
    return recs

def merge(recs):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "lemmaV_band.json")
    old = json.load(open(path)) if os.path.exists(path) else []
    seen = {(r["jk"], r["j"]) for r in recs}
    merged = [r for r in old if (r["jk"], r["j"]) not in seen] + recs
    merged.sort(key=lambda r: (r["jk"], r["j"]))
    json.dump(merged, open(path, "w"), indent=1)
    return merged

def check_claims(recs):
    stats = {"flip_not1": [], "nonflip_roots": [], "correct_nonpos": [],
             "wrong_nonneg": [], "n_records": len(recs)}
    for r in recs:
        if r["cls"] == "flip":
            if r["v2_roots_in_interval"] != 1:
                stats["flip_not1"].append(r)
        else:
            if r["v2_roots_in_interval"] != 0:
                stats["nonflip_roots"].append(r)
            if r["cls"] == "correct" and r["v2_sign_at_mid"] != 1:
                stats["correct_nonpos"].append(r)
            if r["cls"] == "wrong" and r["v2_sign_at_mid"] != -1:
                stats["wrong_nonneg"].append(r)
    return stats

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    recs = merge(band_records(lo, hi))
    stats = check_claims(recs)
    print(json.dumps(stats))
    jks = sorted({r["jk"] for r in recs})
    print("band covered jk:", jks[0], "..", jks[-1], f"({len(jks)} jk values)")
