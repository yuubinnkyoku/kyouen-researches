#!/usr/bin/env python3
"""Proposition G2 (top-cluster threat impossibility) machine verification.

G2 (universal, elementary, hand-proved in proof.md 6.5): in a W = 2 mod 4 class,
NO top-cluster 5-subset {(+-a, +-b), (0, m)} has span_rot <= W + 6.
Proof sketch: span_rot = 2a+2b (since m < a+b on the circle), span = max(2a, m+b).
Case B (span = 2a >= m+b): threat -> 2b <= 6 -> b in {1,3}; b=1 forces m^2-a^2=1
(degenerate); b=3 gives (m,a) = (5,4) whose W = 8 = 0 mod 4 (out of scope).
Case A (span = m+b >= 2a): threat -> delta = 2a+b-m <= 6 with delta = b-m mod 8
in {0,2,6}; delta=0,2 have no solutions (b would be <= 0); delta=6 has the unique
solution (a,b,m) = (4,3,5) -> W = 8 = 0 mod 4 (out of scope).

This closes the "top-cluster sliver" (opposite-sign b, span = W+2, delta = 2)
listed as open in K2626: it is not merely unobserved, it is impossible.

Verification: for every W = 2 mod 4 gap class m <= LIMIT, enumerate ALL top-cluster
configs (one per point (a,b) of B with a>0, b != 0) and check span_rot >= W+8.
Also record the global min of span_rot - W and the argmin classes.
Output: outputs/g2-topcluster-200000.json
"""
import sys, json, os, csv as _csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kyouen_lib import spf_sieve, coset_B, spans

def main():
    LIMIT = 200000
    spf = spf_sieve(LIMIT + 1)
    here = os.path.dirname(os.path.abspath(__file__))
    w2 = {}
    with open(os.path.join(here, "..", "outputs", "census-w2-20000.csv")) as f:
        for d in _csv.DictReader(f):
            w2[int(d["m"])] = (int(d["W"]), int(d["D"]))
    n_cls = 0; n_cfg = 0; viol = 0
    min_gap = None; min_classes = []
    for m in range(5, LIMIT + 1, 2):
        B = coset_B(m, spf)
        if len(B) < 5: continue
        if m in w2:
            W, D = w2[m]
        else:
            W, D = spans(B)
            if not (W % 4 == 2 and W != D): continue
        n_cls += 1
        for (x, y) in B:
            if x <= 0 or y == 0: continue
            a, b = x, abs(y)
            span_rot = 2 * a + 2 * b
            n_cfg += 1
            g = span_rot - W
            if g < min_gap - 0 if min_gap is not None else True:
                pass
            if min_gap is None or g < min_gap:
                min_gap = g; min_classes = [(m, a, b, g)]
            elif g == min_gap:
                if len(min_classes) < 20: min_classes.append((m, a, b, g))
            if span_rot <= W + 6:
                viol += 1
                if viol <= 5: print("VIOLATION m=", m, "a=", a, "b=", b, "W=", W, "span_rot=", span_rot)
    print(f"G2 check m<={LIMIT}: {n_cls} gap classes, {n_cfg} top-cluster configs, threats(span_rot<=W+6): {viol}")
    print(f"min(span_rot - W) = {min_gap}, argmin: {min_classes[:10]}")
    out = {"limit": LIMIT, "n_gap_classes": n_cls, "n_topcluster_configs": n_cfg,
           "threats_spanrot_le_Wp6": viol,
           "min_spanrot_minus_W": min_gap, "argmin": min_classes[:20],
           "proposition": "G2: in W=2 mod 4 classes every top-cluster has span_rot >= W+8 (hand-proved: delta in {0,2,6} Diophantine systems have no in-scope solutions; delta=6 unique solution (a,b,m)=(4,3,5) has W=8=0 mod 4). Closes the top-cluster sliver of K2626."}
    path = os.path.join(here, "..", "outputs", "g2-topcluster-200000.json")
    json.dump(out, open(path, "w"), indent=1)
    print("output:", path)

if __name__ == "__main__":
    main()
