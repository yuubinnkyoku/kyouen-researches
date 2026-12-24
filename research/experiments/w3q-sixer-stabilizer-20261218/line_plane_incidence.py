"""The 27x45 line-tritangent incidence matrix: rank 21, SNF [1^21] (K3142).

B has rows = 27 lines, columns = 45 tritangent planes, B[l,P]=1 iff l in P.
Each row has 5 ones (each line lies in 5 tritangent planes) and each column 3
(each plane has 3 lines).

We verify:
  * rank_Q(B)=21; Smith normal form has 21 invariant factors, all 1;
    rank mod p =21 for p=2,3,5;
  * right kernel dim 24; left kernel dim 6;
  * B B^T = 5 I + A_Schlafli, where A_Schlafli = meet matrix of the 27 lines
    (SRG(27,10,1,5)); hence spec(BB^T) = 15^1, 6^20, 0^6;
  * as W(E6)-modules: pi_lines = 1+chi6(row3)+chi20(row11) (27),
    pi_tri45 = 1+chi20(row11)+chi24(row13) (45); the right kernel (dim24) is
    the multiplicity-free chi24(row13); the cokernel/left kernel (dim6) is
    chi6(row3); the image is 1+chi20(row11) (dim21).

Writes output/line_plane_incidence.json.
"""
import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
E6DIR = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for _p in (E6DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import e6  # noqa: E402
from tritangent_fixed_counts import tritangent_planes  # noqa: E402
from incidence_snf import invariant_factors, rank_mod  # noqa: E402

OUT = os.path.join(HERE, "output")


def nullspace(M):
    """Exact rational nullspace basis of a matrix M (list of rows)."""
    A = [[Fraction(x) for x in row] for row in M]
    m = len(A)
    n = len(A[0])
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        pv = A[r][c]
        A[r] = [x / pv for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        piv.append(c)
        r += 1
        if r == m:
            break
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [Fraction(0)] * n
        v[fc] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -A[i][fc]
        basis.append([str(x) for x in v])
    return basis


def main():
    planes = [frozenset(p) for p in tritangent_planes()]
    B = [[1 if l in P else 0 for P in planes] for l in range(27)]
    rank = rank_mod(B, 101)
    snf = invariant_factors(B)
    meet = e6.meet_matrix()
    # Schlafli graph parameters
    adj = [[1 if i != j and meet[i][j] == 1 else 0 for j in range(27)]
           for i in range(27)]
    deg = [sum(r) for r in adj]
    lam = set()
    mu = set()
    for i in range(27):
        for j in range(i + 1, 27):
            c = sum(adj[i][k] * adj[j][k] for k in range(27))
            if adj[i][j]:
                lam.add(c)
            else:
                mu.add(c)
    # BBt = 5I + meet
    BBt = [[sum(B[i][k] * B[j][k] for k in range(45)) for j in range(27)]
           for i in range(27)]
    bb_ok = all(BBt[i][j] == (5 if i == j else meet[i][j])
                for i in range(27) for j in range(27))
    # traces of BBt and its square
    tr1 = sum(BBt[i][i] for i in range(27))
    tr2 = sum(BBt[i][j] * BBt[j][i]
              for i in range(27) for j in range(27))

    left = nullspace([[B[i][j] for i in range(27)] for j in range(45)])
    right = nullspace(B)
    cen = json.load(open(os.path.join(OUT, "we6_set_census.json"),
                         encoding="utf-8"))
    lines_dec = cen["character_decompositions"]["lines27"]
    tri_dec = cen["character_decompositions"]["tri45"]
    lines_dim = sum(d["degree"] * d["multiplicity"] for d in lines_dec)
    tri_dim = sum(d["degree"] * d["multiplicity"] for d in tri_dec)
    # the multiplicity-free nonconstant constituents:
    exp_lines = [(1, 1), (3, 1), (11, 1)]
    exp_tri = [(1, 1), (11, 1), (13, 1)]
    got_lines = [(d["row"], d["multiplicity"]) for d in lines_dec]
    got_tri = [(d["row"], d["multiplicity"]) for d in tri_dec]
    checks = {
        "27x45_row5_col3": (len(B) == 27 and len(B[0]) == 45
                            and set(sum(r) for r in B) == {5}
                            and all(sum(B[i][j] for i in range(27)) == 3
                                    for j in range(45))),
        "rank_Q_21": rank == 21,
        "SNF_21_invariant_factors_all_1": snf == [1] * 21,
        "rank_mod_2_3_5_21": all(rank_mod(B, p) == 21 for p in (2, 3, 5)),
        "left_kernel_dim6_right_kernel_dim24": (
            len(left) == 6 and len(right) == 24),
        "BBt_5I_plus_Schlafli_meet": bb_ok,
        "Schlafli_SRG_27_10_1_5": (
            set(deg) == {10} and lam == {1} and mu == {5}),
        "BBt_traces_135_and_945": (tr1 == 135 and tr2 == 945),
        "line_tri_decompositions": (
            lines_dim == 27 and tri_dim == 45
            and got_lines == exp_lines and got_tri == exp_tri),
        "kernels_match_irreps": (
            len(right) == 24 and len(left) == 6
            and dict(exp_tri)[13] == 1 and dict(exp_lines)[3] == 1
            and tri_dim - len(right) == 21
            and lines_dim - len(left) == 21),
    }
    out = {
        "title": "27x45 line-tritangent incidence matrix rank21 SNF 1^21",
        "rank": rank,
        "snf": snf,
        "left_kernel_dim": len(left),
        "right_kernel_dim": len(right),
        "BBt_is_5I_plus_Schlafli": bb_ok,
        "Schlafli_parameters": {"degree": deg[0], "lambda": sorted(lam),
                                "mu": sorted(mu)},
        "BBt_traces": [tr1, tr2],
        "line_decomposition": got_lines,
        "tri_decomposition": got_tri,
        "checks": checks,
    }
    with open(os.path.join(OUT, "line_plane_incidence.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("rank", rank, "snf", snf)
    print("kernel dims", len(left), len(right), "BBt ok", bb_ok,
          "Schlafli", set(deg), lam, mu, "traces", tr1, tr2)
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
