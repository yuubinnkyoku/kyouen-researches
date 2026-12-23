"""Quadric test: is the special (all-ones row) sigma-orbit of the Coxeter
torus action an elliptic quadric ovoid?

For q=8 (loads stage1.json/stage2.json) and q=4 (rebuilds the model via
stage3_verify.full_pipeline): fit a quadratic form Q (10 coefficients, char 2)
through the special orbit by linear algebra, count the projective zeros of Q,
and compare the polar form of Q with the symplectic form.

Prints the full audit trail; the kit's outputs/q*-quadric-test.txt files are
the stdout of this script.
"""

import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from stage3_verify import full_pipeline  # noqa: E402  (also wires geom_even import)


def quadric_test(Fld, qsize, pts, ovoid_indices, A, label):
    print(f"===== {label}: quadric test on the special ovoid orbit =====")

    def monoms(v):
        return [Fld.mul(v[i], v[j]) for i in range(4) for j in range(i, 4)]

    ovoid = [pts[p] for p in ovoid_indices]
    rows = [monoms(p) for p in ovoid]
    M = [r[:] for r in rows]
    pivots = []
    r = 0
    for c in range(10):
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = Fld.inv(M[r][c])
        M[r] = [Fld.mul(x, inv) for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [Fld.sub(M[rr][j], Fld.mul(f, M[r][j])) for j in range(10)]
        pivots.append(c)
        r += 1
    free = [c for c in range(10) if c not in pivots]
    print(f"  fit rank on {len(ovoid)} orbit points: {len(pivots)}; free dims: {len(free)}")
    if len(free) != 1:
        print("  RESULT: quadric fit not unique up to scalar -> NOT a quadric point set")
        return None
    u = [0] * 10
    u[free[0]] = 1
    for rc, c in enumerate(pivots):
        u[c] = M[rc][free[0]]
    order = ["x0x0", "x0x1", "x0x2", "x0x3", "x1x1", "x1x2",
             "x1x3", "x2x2", "x2x3", "x3x3"]
    print("  Q coefficients:", dict(zip(order, u)))

    def Q(p):
        s = 0
        for t, mm in enumerate(monoms(p)):
            s = Fld.add(s, Fld.mul(u[t], mm))
        return s

    zeros = [i for i, p in enumerate(pts) if Q(p) == 0]
    print(f"  projective zeros of Q: {len(zeros)}")
    if set(zeros) != set(ovoid_indices):
        print("  RESULT: zero set differs from the special orbit -> NOT this quadric")
        return None

    def Bq(u_, v_):
        w_ = tuple(Fld.add(u_[i], v_[i]) for i in range(4))
        return Fld.add(Fld.add(Q(w_), Q(u_)), Q(v_))

    Mq = [[Bq(tuple(1 if rr == i else 0 for rr in range(4)),
               tuple(1 if cc == j else 0 for cc in range(4)))
           for j in range(4)] for i in range(4)]
    props = [a for a in range(1, qsize)
             if all(Fld.mul(a, A[i][j]) == Mq[i][j] for i in range(4) for j in range(4))]
    print(f"  scalars a with a*A == polar form of Q: {props}")
    if props:
        print(f"  RESULT: the special orbit is the point set of a quadric whose polar")
        print(f"  form is proportional to the symplectic form -> symplectic elliptic")
        print(f"  quadric ovoid Q^-(3,{label}) PASS")
        return u
    print("  RESULT: zero set matches but polar form NOT proportional -> quadric but")
    print("  not symplectic; treat with care")
    return u


def main():
    # ---------------- q = 8 ----------------
    st1 = json.load(open(os.path.join(HERE, "stage1.json")))
    st2 = json.load(open(os.path.join(HERE, "stage2.json")))
    from geom_even import Field
    F = Field(2, 3)
    F.selftest()
    A = st1["A"]
    pts = [tuple(p) for p in st2["pts"]]
    special = [i for i in range(9) if st2["P"][i] == [1] * 9]
    assert len(special) == 1
    quadric_test(F, 8, pts, st2["p_orbits"][special[0]], A, "q=8")

    # ---------------- q = 4 ----------------
    F4 = Field(2, 2)
    F4.selftest()
    q4 = full_pipeline(F4, 4, 17, "q=4 regression for quadric test")
    pts4 = [tuple(p) for p in q4["pts"]]
    quadric_test(F4, 4, pts4, q4["p_orbits"][q4["special"][0]], q4["A"], "q=4")


if __name__ == "__main__":
    main()
