"""Independent construction of W(E6) from its E6 root-lattice reflection representation.

No repo code is imported.  Matrices act on the simple-root basis of the E6 root lattice;
the simple reflections are integral 6x6 matrices built from the E6 Cartan matrix.
"""
import json
import os
import time

SCRATCH = r"C:\Users\yuubi\zeta_round38"
OUT = r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218\output"

# E6 Cartan matrix: chain 1-3-4-5-6 with node 2 attached to node 4.
A = [
    [2, 0, -1, 0, 0, 0],
    [0, 2, 0, -1, 0, 0],
    [-1, 0, 2, -1, 0, 0],
    [0, -1, -1, 2, -1, 0],
    [0, 0, 0, -1, 2, -1],
    [0, 0, 0, 0, -1, 2],
]
N = 6


def right_s(M, i):
    """M * s_i, where s_i = I - e_i (row i of A)."""
    ai = A[i]
    return tuple(
        tuple(M[k][l] - M[k][i] * ai[l] for l in range(N))
        for k in range(N)
    )


def left_s(M, i):
    """s_i * M, where s_i = I - e_i (row i of A)."""
    ai = A[i]
    rows = list(M)
    rows[i] = tuple(
        M[i][l] - sum(ai[j] * M[j][l] for j in range(N))
        for l in range(N)
    )
    return tuple(rows)


def matmul(X, Y):
    return tuple(
        tuple(sum(X[i][k] * Y[k][j] for k in range(N)) for j in range(N))
        for i in range(N)
    )


def det_bareiss(M):
    """Exact determinant of an integer matrix (Bareiss)."""
    A = [list(row) for row in M]
    n = len(A)
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    A[k], A[r] = A[r], A[k]
                    sign = -sign
                    break
            else:
                return 0
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
        prev = piv
    return sign * A[n - 1][n - 1]


def trace(M):
    return sum(M[i][i] for i in range(N))


def matpow(M, d):
    R = tuple(tuple(1 if i == j else 0 for j in range(N)) for i in range(N))
    B = M
    while d:
        if d & 1:
            R = matmul(R, B)
        B = matmul(B, B)
        d >>= 1
    return R


def rank_int(M):
    """Exact rank over Q via fraction-free Gaussian elimination."""
    A = [list(row) for row in M]
    n, m = len(A), len(A[0])
    r = 0
    for c in range(m):
        piv = None
        for i in range(r, n):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r + 1, n):
            if A[i][c]:
                # eliminate using gcd-free cross multiplication
                a = A[r][c]
                b = A[i][c]
                for j in range(c, m):
                    A[i][j] = A[i][j] * a - A[r][j] * b
        r += 1
        if r == n:
            break
    return r


def main():
    t0 = time.time()
    I = tuple(tuple(1 if i == j else 0 for j in range(N)) for i in range(N))
    elems = [I]
    idx = {I: 0}
    ptr = 0
    while ptr < len(elems):
        M = elems[ptr]
        ptr += 1
        for i in range(N):
            Nn = right_s(M, i)
            if Nn not in idx:
                idx[Nn] = len(elems)
                elems.append(Nn)
    print("group order:", len(elems), "elapsed", round(time.time() - t0, 2))
    assert len(elems) == 51840, len(elems)

    # sanity: simple reflections are involutions and satisfy A
    for i in range(N):
        S = left_s(I, i)
        assert matmul(S, S) == I

    # conjugacy classes by BFS over conjugation by simple reflections
    t1 = time.time()
    visited = [False] * len(elems)
    classes = []
    for start in range(len(elems)):
        if visited[start]:
            continue
        visited[start] = True
        stack = [start]
        members = [start]
        while stack:
            x = stack.pop()
            M = elems[x]
            for i in range(N):
                C = right_s(left_s(M, i), i)
                y = idx[C]
                if not visited[y]:
                    visited[y] = True
                    stack.append(y)
                    members.append(y)
        classes.append(members)
    print("num classes:", len(classes), "sizes sum:", sum(len(c) for c in classes),
          "elapsed", round(time.time() - t1, 2))
    assert len(classes) == 25

    # character table for matching / verification
    ct = json.load(open(os.path.join(OUT, "w_e6_character_table.json"), encoding="utf-8"))
    cv = ct["character_values"]
    deg = ct["degrees"]
    labels_ct = ct["labels"]
    fs = json.load(open(os.path.join(OUT, "field_spectrum.json"), encoding="utf-8"))
    pc = {e["short_label"]: e for e in fs["per_class"]}
    W = 51840

    class_of = [None] * len(elems)
    for ci, members in enumerate(classes):
        for x in members:
            class_of[x] = ci

    class_data = []
    for ci, members in enumerate(classes):
        M = elems[members[0]]
        order = 1
        P = M
        while P != I:
            P = matmul(P, M)
            order += 1
        tr = trace(M)
        tprefix = []
        for d in range(1, 5):
            tprefix.append(1 + trace(matpow(M, d)))
        # power map, d = 1..12
        pm = {}
        for d in range(1, 13):
            pd = matpow(M, d)
            pm[str(d)] = class_of[idx[pd]]
        inv = matpow(M, order - 1)
        class_data.append({
            "ci": ci,
            "size": len(members),
            "order": order,
            "trace": tr,
            "t_prefix": tprefix,
            "charpoly_coeffs": None,
            "power_class": pm,
            "inverse_class": class_of[idx[inv]],
            "is_involution_class": order == 2,
        })

    # match classes to field_spectrum labels by (size, order, t_prefix)
    label_by_key = {}
    for c, e in pc.items():
        key = (e["size"], e["order"], tuple(e["t_prefix"]))
        assert key not in label_by_key, ("collision", key)
        label_by_key[key] = c
    unmatched = []
    for cd in class_data:
        key = (cd["size"], cd["order"], tuple(cd["t_prefix"]))
        if key in label_by_key:
            cd["label"] = label_by_key[key]
        else:
            unmatched.append((cd["ci"], key))
            cd["label"] = None
    print("unmatched classes:", unmatched)
    assert not unmatched, unmatched

    # verify trace of reflection rep = row3 character and det = row0 character
    # use sympy charpoly/det for class representatives only
    import sympy as sp
    for cd in class_data:
        ci = cd["ci"]
        M = elems[classes[ci][0]]
        label = cd["label"]
        j = labels_ct.index(label)
        spM = sp.Matrix(M)
        ch = spM.charpoly().all_coeffs()  # monic, descending
        cd["charpoly_coeffs"] = [int(x) for x in ch]
        cd["det"] = int(spM.det())
        cd["chi_row3"] = cv[3][j]
        cd["chi_row2"] = cv[2][j]
        cd["chi_row0"] = cv[0][j]
        cd["chi_row1"] = cv[1][j]
        assert cd["trace"] == cv[3][j], (label, cd["trace"], cv[3][j])
        assert cd["det"] == cv[0][j], (label, cd["det"], cv[0][j])
        assert cv[2][j] == cv[0][j] * cv[3][j], (label, cv[2][j])
        # t_prefix should equal 1+chi6(g^d) for row3
        for d in range(1, 5):
            cj = ci if d == 1 else None
        # class of g^d:
        for d in range(1, 5):
            cdi = class_data[cd["power_class"][str(d)]]
            assert cdi["trace"] == cv[3][labels_ct.index(cdi["label"])], (label, d)
            assert 1 + cdi["trace"] == cd["t_prefix"][d - 1], (label, d)

    # verify character orthogonality from group class sizes alone
    ok_rows = True
    for i in range(25):
        for j in range(25):
            val = sum(cd["size"] * cv[i][labels_ct.index(cd["label"])] * cv[j][labels_ct.index(cd["label"])]
                      for cd in class_data)
            if val != (W if i == j else 0):
                ok_rows = False
                print("row orth fail", i, j, val)
    ok_cols = True
    for cd in class_data:
        j = labels_ct.index(cd["label"])
        s = sum(cv[i][j] ** 2 for i in range(25))
        if s * cd["size"] != W:
            ok_cols = False
            print("col orth fail", cd["label"], s, cd["size"])
    ok_sizes = all(cd["size"] == pc[cd["label"]]["size"] for cd in class_data)
    ok_orders = all(cd["order"] == pc[cd["label"]]["order"] for cd in class_data)
    print("orthogonality rows:", ok_rows, "cols:", ok_cols,
          "class sizes match field_spectrum:", ok_sizes, "orders match:", ok_orders)

    # all classes real via actual inverse matrix
    real_ok = all(cd["inverse_class"] == cd["ci"] for cd in class_data)
    print("all classes real (g^-1 in same class):", real_ok)
    # also g^359 = g^{-1} since every element order divides 360
    for cd in class_data:
        M = elems[classes[cd["ci"]][0]]
        assert matpow(M, 359) == matpow(M, cd["order"] - 1)

    # is the reflection class exactly the 36 elements of order 2 / trace 4 / rank(M-I)=1?
    refl_idx = labels_ct.index("C16")
    refl_size = sum(1 for e in elems if trace(e) == 4 and det_bareiss(e) == -1)
    # count reflections by rank-1 condition on all elements with trace 4 & det -1 is expensive;
    # just verify every member of C16 has rank(M-I)=1 and trace 4.
    members16 = None
    for cd in class_data:
        if cd["label"] == "C16":
            members16 = classes[cd["ci"]]
            break
    ranks16 = []
    for x in members16:
        diff = tuple(tuple(elems[x][i][j] - (1 if i == j else 0) for j in range(N)) for i in range(N))
        ranks16.append(rank_int(diff))
    print("C16: label", pc["C16"]["label"], "size", len(members16), "order", pc["C16"]["order"],
          "trace(row3)", cv[3][refl_idx], "trace(row2)", cv[2][refl_idx],
          "rank(M-I) values", sorted(set(ranks16)), "count rank1:", sum(1 for r in ranks16 if r == 1))
    print("total group elements trace4 det-1:", refl_size)

    # Save data
    for cd in class_data:
        cd["representative"] = None  # keep file small; not needed
    out = {
        "cartan": A,
        "group_order": len(elems),
        "num_classes": len(classes),
        "classes": class_data,
        "checks": {
            "orthogonality_rows": ok_rows,
            "orthogonality_cols": ok_cols,
            "class_sizes_match_field_spectrum": ok_sizes,
            "orders_match_field_spectrum": ok_orders,
            "all_classes_real": real_ok,
            "C16_all_rank1_reflections": all(r == 1 for r in ranks16) and len(members16) == 36,
        },
    }
    with open(os.path.join(SCRATCH, "w_e6_group_classes.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print("saved", os.path.join(SCRATCH, "w_e6_group_classes.json"))
    print("elapsed total", round(time.time() - t0, 2))


if __name__ == "__main__":
    main()
