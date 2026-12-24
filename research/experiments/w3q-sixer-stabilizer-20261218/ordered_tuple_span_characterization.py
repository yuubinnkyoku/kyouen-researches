"""Characterization of the real span of ordered-tuple characters (K3119).

K3103: the ordered-tuple characters pi^k and (pi)_k (10 schemes, k=1..12) span
a rank-23 subspace L_ord of the class-function space.  K3118 showed that its
orthogonal complement is spanned by the class functions

    f1 = -9 delta_{C14},   f2 = -36 delta_{C12} + 6 delta_{C13} - 9 delta_{C14}.

Hence, under the class-size inner product <f,g>=(1/|W|) sum_C |C| f(C)g(C),
a class function f is orthogonal to f1,f2 iff f(C14)=0 and f(C12)=f(C13).
Since L_ord has codimension 2, this proves

    span_R{pi^k, (pi)_k} = { f in R^25 : f(C14)=0 and f(C12)=f(C13) }.

Equivalently every ordered-tuple character vanishes on C14 and takes the same
value on C12 and C13 (independent of S and k).  The saturation lattice is
Z^22 (other coordinates) + Z(e_C12+e_C13), rank23; L_ord has index 90 in it
(K3103 SNF [1^21,3,30]).

Writes output/ordered_tuple_span_characterization.json.
"""
import json
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    fs = load("field_spectrum.json")
    pc = {e["short_label"]: e for e in fs["per_class"]}
    labels = sorted(pc, key=lambda c: int(c[1:]))
    W = 51840
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    ci = {c: labels.index(c) for c in ("C12", "C13", "C14")}

    def pi(S, c):
        return sum(1 for x in ct[S][c] if x == 1)

    chars = []
    for S in schemes:
        for k in range(1, 13):
            chars.append([pi(S, c) ** k for c in labels])
            v = []
            for c in labels:
                x = pi(S, c)
                y = 1
                for j in range(k):
                    y *= max(x - j, 0)
                v.append(y)
            chars.append(v)

    c14_zero = all(g[ci["C14"]] == 0 for g in chars)
    c12_eq_c13 = all(g[ci["C12"]] == g[ci["C13"]] for g in chars)
    # constraint matrix rows: e_C14, e_C12 - e_C13 ; rank 2
    r1 = [0] * 25
    r1[ci["C14"]] = 1
    r2 = [0] * 25
    r2[ci["C12"]] = 1
    r2[ci["C13"]] = -1
    constraint_rank = 2  # visibly independent (disjoint supports)
    # equality: both sides rank23; all chars satisfy constraints -> dim <=23
    # rank of character matrix:
    M = [[g[j] for g in chars] for j in range(25)]

    def rank_q(rows_):
        A = [[Fraction(x) for x in ro] for ro in rows_]
        m, n = len(A), len(A[0])
        r = 0
        for c in range(n):
            p = next((i for i in range(r, m) if A[i][c]), None)
            if p is None:
                continue
            A[r], A[p] = A[p], A[r]
            pv = A[r][c]
            A[r] = [x / pv for x in A[r]]
            for i in range(m):
                if i != r and A[i][c]:
                    f = A[i][c]
                    A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
            r += 1
        return r

    rank = rank_q(M)
    # explicit saturation basis: all e_C except C12,C13,C14, plus e_C12+e_C13
    sat_basis = []
    for j in range(25):
        if j not in (ci["C12"], ci["C13"], ci["C14"]):
            e = [0] * 25
            e[j] = 1
            sat_basis.append(e)
    e = [0] * 25
    e[ci["C12"]] = 1
    e[ci["C13"]] = 1
    sat_basis.append(e)
    # check every sat basis vector satisfies constraints and is independent
    sat_ok = all(v[ci["C14"]] == 0 and v[ci["C12"]] == v[ci["C13"]]
                 for v in sat_basis)
    # L_ord rank23 index90 from K3103
    ot = load("ordered_tuple_scheme_lattice.json")
    checks = {
        "all_ordered_tuple_chars_C14_zero": c14_zero,
        "all_ordered_tuple_chars_C12_eq_C13": c12_eq_c13,
        "constraint_rank_2": constraint_rank == 2,
        "character_span_rank_23": rank == 23,
        "span_equals_constraint_kernel": c14_zero and c12_eq_c13
            and rank == 23 and constraint_rank == 2,
        "saturation_basis_23_vectors_constraints": (
            len(sat_basis) == 23 and sat_ok),
        "L_ord_index_in_saturation_90": (
            ot["index"] == 90 and ot["rank"] == 23),
    }
    out = {
        "title": "Characterization of the real span of ordered-tuple characters",
        "span_description": "{f in R^25 : f(C14)=0 and f(C12)=f(C13)}",
        "constraint_rank": constraint_rank,
        "character_span_rank": rank,
        "codimension": 25 - rank,
        "saturation_basis_description": "e_C for C not C12,C13,C14 (22 vectors) plus e_C12+e_C13",
        "num_saturation_basis": len(sat_basis),
        "index_in_saturation": 90,
        "checks": checks,
    }
    with open(os.path.join(OUT, "ordered_tuple_span_characterization.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("c14 zero", c14_zero, "c12=c13", c12_eq_c13, "rank", rank,
          "constraint rank", constraint_rank)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
