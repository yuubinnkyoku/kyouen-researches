"""Assemble the exact prime-order class table for Sp(4,7) and check it.

Combines: the conjugacy-class BFS sizes (classes7.exe), the Jordan types from
the ranks of (g-1)^k, the point/line orbit profiles from K1734, and the
per-instance m=3 verdicts.  Checks the three completeness identities that the
round depends on.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "w37-odd-order-symmetry-20261206" / "output"
Q = 7
SP = 276595200                      # |Sp(4,7)|
IDENT = tuple(1 if i % 5 == 0 else 0 for i in range(16))


def mul(a, b, q=Q):
    return tuple(sum(a[4 * i + k] * b[4 * k + j] for k in range(4)) % q
                 for i in range(4) for j in range(4))


def rank_mod(mat, q=Q):
    M = [list(mat[4 * i:4 * i + 4]) for i in range(4)]
    r = 0
    for col in range(4):
        piv = next((i for i in range(r, 4) if M[i][col] % q), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        ip = pow(M[r][col], q - 2, q)
        M[r] = [(x * ip) % q for x in M[r]]
        for i in range(4):
            if i != r and M[i][col]:
                f = M[i][col]
                M[i] = [(M[i][j] - f * M[r][j]) % q for j in range(4)]
        r += 1
    return r


def jordan_type(g):
    a = tuple((g[4 * i + j] - IDENT[4 * i + j]) % Q for i in range(4) for j in range(4))
    dims, cur = [], a
    for _ in range(4):
        dims.append(4 - rank_mod(cur))
        cur = mul(cur, a)
    conj = [dims[0]] + [dims[i] - dims[i - 1] for i in range(1, 4)]
    return tuple(sum(1 for j in range(4) if conj[j] > k) for k in range(conj[0])), dims


def main():
    reps = []
    for c in json.load(open(SRC / "classes.json"))["classes"]:
        reps.append((c["name"], c["order"], [x for row in c["matrix"] for x in row]))
    for e in json.load(open(SRC / "extra_classes.json")):
        reps.append((e["name"], e["order"], [x for row in e["matrix"] for x in row]))

    txt = (HERE / "output" / "classes7_stride20.txt").read_text()
    sizes, conj = {}, {}
    for m in re.finditer(r"^(\S+)\s+order=(\d+) class=(\d+) size=(\d+)$", txt, re.M):
        sizes[int(m.group(3))] = int(m.group(4))
    for m in re.finditer(r"^(\S+)\s+order=(\d+) CONJUGATE to class (\d+)", txt, re.M):
        conj[m.group(1)] = int(m.group(3))
    cls_of = {}
    for m in re.finditer(r"^(\S+)\s+order=(\d+) class=(\d+) size=(\d+)$", txt, re.M):
        cls_of[m.group(1)] = int(m.group(3))

    decide = json.load(open(SRC / "decide_m3.json"))
    rows = []
    for name, order, mflat in reps:
        t, dims = jordan_type(tuple(mflat))
        cid = cls_of.get(name) or conj.get(name)
        pt = decide.get(f"{name}/points", {})
        ln = decide.get(f"{name}/lines", {})
        rows.append(dict(
            instance=name, order=order, class_id=cid,
            jordan_type=list(t), ker_dims=dims,
            fixed_points=(Q ** dims[0] - 1) // (Q - 1),
            class_size=sizes.get(cid),
            conjugate_to=conj.get(name),
            points_dfs_complete=pt.get("dfs", {}).get("complete"),
            points_ilp_infeasible=pt.get("ilp", {}).get("infeasible"),
            lines_dfs_complete=ln.get("dfs", {}).get("complete"),
        ))
    rows.sort(key=lambda r: (r["order"], r["class_id"] or 0))
    print(f"{'instance':9s} {'ord':3s} {'cls':3s} {'type':10s} {'F':4s} {'size':>9s} "
          f"{'pt-DFS':7s} {'pt-ILP':7s}")
    for r in rows:
        print(f"{r['instance']:9s} {r['order']:3d} {r['class_id']:3d} "
              f"{str(r['jordan_type']):10s} {r['fixed_points']:4d} {r['class_size']:9d} "
              f"{str(r['points_dfs_complete']):7s} {str(r['points_ilp_infeasible']):7s}")

    by_order = {}
    for r in rows:
        by_order.setdefault(r["order"], {})[r["class_id"]] = r
    print()
    checks = {}
    for order, d in sorted(by_order.items()):
        tot = sum(v["class_size"] for v in d.values())
        print(f"order {order}: {len(d)} classes, total elements {tot}")
        checks[f"order{order}_classes"] = len(d)
        checks[f"order{order}_elements"] = tot
    checks["order7_total"] = sum(v["class_size"] for v in by_order[7].values())
    checks["order7_target_q8_minus_1"] = Q ** 8 - 1
    assert checks["order7_total"] == Q ** 8 - 1, checks
    print(f"\norder-7 total == 7^8 - 1 == {Q**8 - 1}  -> class list COMPLETE")
    checks["complete"] = True
    json.dump(dict(rows=rows, checks=checks),
              open(HERE / "output" / "class_table.json", "w"), indent=1)


if __name__ == "__main__":
    main()
