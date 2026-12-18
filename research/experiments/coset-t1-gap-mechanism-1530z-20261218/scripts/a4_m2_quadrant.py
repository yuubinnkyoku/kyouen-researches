#!/usr/bin/env python3
"""Addendum-4 S1+S2: Lemma M2 census and Theorem Q quadrant-identity census.

S1 (M2): for every odd m <= LIMIT_M2 with |B| >= 2, no two B-points have
y-coordinate difference == 4 mod 8. (Hand proof: x = 0 mod 4 => x^2 = 0 mod 16,
so y1^2 = y2^2 mod 16; odd squares are 1 (y = +-1 mod 8) or 9 (y = +-3 mod 8)
mod 16, so y1 = +-y2 mod 8 and the difference is 0, 2 or 6 mod 8, never 4.)

S2 (Q): for every odd m <= LIMIT_Q with |B| >= 5, every 5-subset of B inside a
closed quadrant satisfies: all x distinct, all y distinct, R_x >= 16,
R_y >= 8, span_rot == R_x + R_y, delta == min(R_x, R_y) (hence >= 8).

Output: outputs/a4-m2-quadrant.json
"""
import sys, json, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from kyouen_lib import spf_sieve, coset_B
from a4_lib import subset_spans

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    LIMIT_M2 = 200000
    LIMIT_Q = 3000
    spf = spf_sieve(max(LIMIT_M2, LIMIT_Q) + 1)

    # S1: M2 census
    m2_bad = []
    m2_classes = 0
    for m in range(1, LIMIT_M2 + 1, 2):
        B = coset_B(m, spf)
        if len(B) < 2:
            continue
        m2_classes += 1
        ys = sorted(set(p[1] for p in B))
        for i in range(len(ys)):
            for j in range(i + 1, len(ys)):
                if (ys[j] - ys[i]) % 8 == 4:
                    m2_bad.append([m, ys[i], ys[j]])
                    if len(m2_bad) > 20:
                        break
            if len(m2_bad) > 20:
                break
        if len(m2_bad) > 20:
            break
    print("S1: classes", m2_classes, "M2 violations:", len(m2_bad))

    # S2: quadrant identity census
    q_bad = []
    q_classes = 0
    q_subsets = 0
    for m in range(1, LIMIT_Q + 1, 2):
        B = coset_B(m, spf)
        if len(B) < 5:
            continue
        q_classes += 1
        seen = set()
        for name, xf, yf in (("UL", lambda x: x <= 0, lambda y: y >= 0),
                             ("UR", lambda x: x >= 0, lambda y: y >= 0),
                             ("LL", lambda x: x <= 0, lambda y: y <= 0),
                             ("LR", lambda x: x >= 0, lambda y: y <= 0)):
            pts = [p for p in B if xf(p[0]) and yf(p[1])]
            if len(pts) < 5:
                continue
            for comb in itertools.combinations(sorted(pts), 5):
                key = tuple(sorted(comb))
                if key in seen:
                    continue
                seen.add(key)
                q_subsets += 1
                xs = [p[0] for p in comb]
                ys = [p[1] for p in comb]
                sp, srot, rx, ry = subset_spans(comb)
                ok = (len(set(xs)) == 5 and len(set(ys)) == 5 and rx >= 16
                      and ry >= 8 and srot == rx + ry and srot - sp == min(rx, ry))
                if not ok:
                    q_bad.append({"m": m, "quad": name, "S": [list(p) for p in comb],
                                  "rx": rx, "ry": ry, "span": sp, "span_rot": srot})
                    if len(q_bad) > 20:
                        break
            if len(q_bad) > 20:
                break
        if len(q_bad) > 20:
            break
    print("S2: classes", q_classes, "quadrant 5-subsets", q_subsets, "Q violations:", len(q_bad))

    out = {"m2_limit": LIMIT_M2, "m2_classes": m2_classes, "m2_violations": len(m2_bad),
           "m2_examples": m2_bad[:20],
           "q_limit": LIMIT_Q, "q_classes": q_classes, "q_subsets": q_subsets,
           "q_violations": len(q_bad), "q_examples": q_bad[:20]}
    path = os.path.join(HERE, "..", "outputs", "a4-m2-quadrant.json")
    json.dump(out, open(path, "w"), indent=1)
    print("output:", path)


if __name__ == "__main__":
    main()
