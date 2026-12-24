"""Why C12, C13, C14 are invisible to ordered-tuple characters (K3120).

The 10-set fixed-count signature row of a class is
    (pi_S(C))_{S = 10 schemes}.
We check:
  * C14 is the UNIQUE class whose row is all zero;
  * C12 and C13 are the UNIQUE pair of classes with identical rows
    (row = (0,0,1,0,0,0,0,0,0,0), tri45=1 only).

Since every ordered-tuple character pi_S^k or (pi_S)_k is a function of the
10-vector (pi_S(C))_S alone, any class with a zero row is invisible, and two
classes with equal rows are indistinguishable.  Hence the 2-dimensional
orthogonal complement of the ordered-tuple character span (K3118/K3119) is
exactly supported on C12,C13,C14.

By contrast, subset/multiset schemes depend on cycle lengths and DO separate
these classes:
  * tri45, k=2: F(C12)=4 != F(C13)=0;
  * tri45, k=3: F(C14)=3 != 0.
These are minimal k witnesses (K3094).

Writes output/invisible_classes_signature.json.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(OUT, name), encoding="utf-8") as fh:
        return json.load(fh)


def subset_fixed(cycles, k):
    dp = [0] * (k + 1)
    dp[0] = 1
    for L in cycles:
        for j in range(k, L - 1, -1):
            dp[j] += dp[j - L]
    return dp[k]


def main():
    cen = load("we6_set_census.json")
    schemes = cen["schemes"]
    ct = cen["cycle_types"]
    labels = sorted(ct["lines27"], key=lambda c: int(c[1:]))
    rows = {c: tuple(sum(1 for x in ct[S][c] if x == 1) for S in schemes)
            for c in labels}
    zero_rows = [c for c in labels if all(v == 0 for v in rows[c])]
    groups = {}
    for c in labels:
        groups.setdefault(rows[c], []).append(c)
    dups = sorted([sorted(v) for v in groups.values() if len(v) > 1])
    # minimal k witness for C14 nonzero subset count
    witnesses = []
    for S in schemes:
        for k in range(1, 13):
            v = subset_fixed(ct[S]["C14"], k)
            if v:
                witnesses.append([k, S, v])
    witnesses.sort()
    # C12/C13 minimal differing subset count
    diff_w = []
    for S in schemes:
        for k in range(1, 13):
            a = subset_fixed(ct[S]["C12"], k)
            b = subset_fixed(ct[S]["C13"], k)
            if a != b:
                diff_w.append([k, S, a, b])
                break
    diff_w.sort()
    checks = {
        "C14_unique_zero_row": zero_rows == ["C14"],
        "C12_C13_unique_duplicate_row": dups == [["C12", "C13"]],
        "C12_C13_row_tri45_only": rows["C12"] == rows["C13"]
            == tuple(1 if S == "tri45" else 0 for S in schemes),
        "C14_tri45_k3_witness_3": witnesses[0] == [3, "tri45", 3],
        "C12_C13_tri45_k2_witness_4_vs_0": diff_w[0] == [2, "tri45", 4, 0],
    }
    out = {
        "title": "Why C12, C13, C14 are invisible to ordered-tuple characters",
        "zero_rows": zero_rows,
        "duplicate_row_groups": dups,
        "C12_C13_row": list(rows["C12"]),
        "C14_row": list(rows["C14"]),
        "C14_subset_nonzero_minimal_witnesses": witnesses[:5],
        "C12_C13_subset_difference_minimal_witnesses": diff_w[:5],
        "checks": checks,
    }
    with open(os.path.join(OUT, "invisible_classes_signature.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("zero rows", zero_rows, "dups", dups)
    print("C14 witnesses", witnesses[:3], "C12/C13 diff", diff_w[:3])
    print("checks:", checks)
    assert all(checks.values()), [k for k, v in checks.items() if not v]
    return out


if __name__ == "__main__":
    main()
