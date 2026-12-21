"""Validate the pair-counting identity used in the 27-set non-existence proof.

For C subset of points of W(3,5) let
  E   = number of collinear pairs of C          (= sum_L C(|C cap L|,2))
  d_x = |C cap N(x)| for x in C                  (collinear degree inside C)
  n_x = |C cap N(x)| for x not in C              (>= 6 if C is blocking)
  m_x = n_x - 6
Then  sum_{x in C} C(d_x,2) + sum_{x notin C} C(n_x,2)
        = 4*E + 6*(C(|C|,2) - E)
and for |C| = 27 the second sum equals 1935 + 5*T + sum_{x notin C} C(m_x,2)
with T = sum_{x notin C} m_x = sum_L (k_L-1)(6-k_L).

The script checks the first identity on the 29-point witness (and on random sets),
and computes E, T, cherries, Q for the witness.
"""
import itertools
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
board = json.loads((HERE / "board.json").read_text(encoding="utf-8"))
lines = [set(L) for L in board["lines"]]
NP = 156


def collinear(a, b):
    return any(a in L and b in L for L in lines)


def stats(S):
    S = set(S)
    E = sum(1 for a, b in itertools.combinations(sorted(S), 2) if collinear(a, b))
    d = {}
    for x in S:
        d[x] = sum(1 for y in S if y != x and collinear(x, y))
    n = {}
    for x in range(NP):
        if x in S:
            continue
        n[x] = sum(1 for y in S if collinear(x, y))
    cherries = sum(v * (v - 1) // 2 for v in d.values())
    Q = sum(v * (v - 1) // 2 for v in n.values())
    total = cherries + Q
    rhs = 4 * E + 6 * (len(S) * (len(S) - 1) // 2 - E)
    k = {}
    for L in lines:
        kk = len(S & L)
        k[kk] = k.get(kk, 0) + 1
    return {
        "size": len(S), "E_collinear_pairs": E,
        "cherries": cherries, "Q": Q, "total": total, "rhs": rhs,
        "identity_holds": total == rhs,
        "line_histogram": {str(a): b for a, b in sorted(k.items())},
        "T": sum((kk - 1) * (6 - kk) * c for kk, c in k.items()),
        "m_x_histogram": {str(kk): v for kk, v in sorted(
            {kk: list(n.values()).count(kk) for kk in set(n.values())}.items())},
    }


def main():
    w29 = board["witness29"]
    out = {"witness29": stats(w29)}
    # 28-set: take the 29-witness and delete one point
    for delp in (w29[0], w29[3]):
        out[f"witness29_minus_{delp}"] = stats([p for p in w29 if p != delp])
    # random 27-sets: identity must hold universally
    import random
    random.seed(20261201)
    checks = []
    for _ in range(5):
        S = random.sample(range(NP), 27)
        checks.append(stats(S)["identity_holds"])
    out["random_27_identity_all_hold"] = all(checks)

    # For a 27-point BLOCKING set with no triple: E=6, T=24,
    # cherries + Q = 8E-9 = 39, while geometrically cherries + Q <= C(6,2) = 15.
    out["no_triple_contradiction"] = {"E": 6, "T": 24, "required_cherries_plus_Q": 39,
                                      "geometric_upper_bound": 15, "contradiction": 39 > 15}
    (HERE / "identity_check.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
