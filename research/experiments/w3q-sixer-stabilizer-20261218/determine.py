"""How many extension degrees determine the arithmetic of a smooth cubic surface?

K2587 showed that t_1, ..., t_7 (the point counts over F_q, ..., F_{q^7}) determine the
Frobenius class, because Newton's identities recover the characteristic polynomial of U from
seven power sums.  Distinctness, however, can happen earlier than reconstruction, and K2584
exhibited two surfaces that agree at F_q but differ at F_{q^2}, which forces k >= 2.  This
module computes the exact minimal k for the 25 classes, and the same question for the number
of rational lines m = #Fix.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R131 = os.path.join(os.path.dirname(HERE), "w3q-e6-trace-set-20261217")
for path in (R131, HERE):
    if path in sys.path:
        sys.path.remove(path)
    sys.path.insert(0, path)

import e6  # noqa: E402
import sixer  # noqa: E402


def power_sums(perm, n_max, oracle):
    """t_k = tr(U^k) for k = 1..n_max."""
    out = []
    cur = perm
    for _ in range(n_max):
        out.append(oracle.trace(cur))
        cur = e6.compose(perm, cur)
    return out


def fixed_points(perm):
    return sum(1 for i, x in enumerate(perm) if i == x)


def analyse():
    group = list(e6.enumerate_group(e6.generators()))
    oracle = e6.TraceOracle()
    classes = sixer.conjugate_classes(group, oracle)
    rows = []
    for (order, ctype, t), members in classes.items():
        rep = members[0]
        ps = power_sums(rep, 7, oracle)
        rows.append({"order": order, "cycle_type": list(ctype), "size": len(members),
                     "power_sums": ps, "m": fixed_points(rep)})
    rows.sort(key=lambda r: (r["order"], -r["size"], r["power_sums"]))
    n = len(rows)
    out = {"classes": n, "k_min_class": None, "k_min_m": None, "table": []}
    for k in range(1, 8):
        keys = [tuple(r["power_sums"][:k]) for r in rows]
        inj = len(set(keys)) == n
        # m is determined by the prefix iff every prefix class carries a single m.
        groups = {}
        for r in rows:
            groups.setdefault(tuple(r["power_sums"][:k]), set()).add(r["m"])
        mfun = all(len(v) == 1 for v in groups.values())
        out["table"].append({"k": k, "distinct": len(set(keys)), "separates": inj,
                             "determines_m": mfun})
        if out["k_min_class"] is None and inj:
            out["k_min_class"] = k
        if out["k_min_m"] is None and mfun:
            out["k_min_m"] = k
    # do the power sums of different classes ever collide on a prefix of length 2 but not 3?
    two = {}
    for r in rows:
        two.setdefault(tuple(r["power_sums"][:2]), []).append(r["power_sums"][2])
    collisions = {k: v for k, v in two.items() if len(v) > 1}
    out["two_term_collisions"] = {"%s" % (k,): v for k, v in collisions.items()}
    # the pair that collides on three counts
    three = {}
    for r in rows:
        three.setdefault(tuple(r["power_sums"][:3]), []).append(r)
    for key, group in three.items():
        if len(group) > 1:
            out["three_term_collision"] = {
                "power_sums_1_2_3": list(key),
                "classes": [{"order": g["order"], "cycle_type": g["cycle_type"],
                             "size": g["size"], "m": g["m"],
                             "t4": g["power_sums"][3]} for g in group],
            }
    out["distinct_prefixes"] = {str(row["k"]): row["distinct"] for row in out["table"]}
    return out


def main():
    out = analyse()
    print("distinct prefixes:", out["distinct_prefixes"])
    print("minimal k for the class:", out["k_min_class"])
    print("minimal k for m:", out["k_min_m"])
    print("three-count collision:", out.get("three_term_collision"))
    return out


if __name__ == "__main__":
    main()
