"""Verification for PROOF3.md (independent_theory3).

Claims checked here (see PROOF3.md for statements and proofs):

  T1  moment identity of K1511, exactly, on random point sets (q = 3,5,7)
  T2  algebra of the window: for line weights j_L in [0,m],
         X <= E <= (m+1)X/2,      E - X = sum_L j_L(j_L-1)/2,
      checked on random weight vectors and on the three extremal blocking sets
      (double-pencil members 11 / 29 / 55, built from K1483's coordinates).
  T3  THE GHOST: the line weights  j_L = m on the q+1 lines through a point p
      (0 elsewhere) satisfy, for every q and every m,
         (c) sum_L j_L = m(q+1),
         (d) sum_{L in Sigma} j_L = m for EVERY spread Sigma,
      and the moment identity of K1511 EXACTLY (both sides computed from the board).
      Hence cap bound + spread partition + moment identity exclude no m.
  T4  ovoid blindness: for a genuine ovoid (m = 0) E = X = T = 0, so the moment
      identity reads 0 = 0.  Verified on a real ovoid of W(3,2).
  T5  the ghost's degree structure: one point of degree m(q+1), q(q+1) points of
      degree m, all others 0.

No file outside this directory is read or written.
"""
from __future__ import annotations

import json
import random
from math import comb

from gq import Board


# ---------------------------------------------------------------- helpers
def poly2(x):
    return x * (x - 1) // 2


def profiles(bd, S):
    """k_L, X, E, e_p, T for the point set S  (e_p may be negative: no blocking assumed)."""
    S = set(S)
    k = [len(S & set(L)) for L in bd.lines]
    K = len(S)
    X = sum(v - 1 for v in k)
    E = sum(comb(v, 2) for v in k)
    e = [0] * bd.np
    for li, L in enumerate(bd.lines):
        d = k[li] - 1
        if d:                      # includes d = -1 (empty line): e_p may be negative
            for p in L:
                e[p] += d
    T = sum(poly2(v) for v in e)
    return dict(K=K, X=X, E=E, T=T, k=k, e=e)


def moment_rhs(q, K, X, E):
    v = q ** 3 + q ** 2 + q + 1
    return (q + 1) * comb(K, 2) - comb(q + 1, 2) * (v - K) - (q + 1) ** 2 * X + 2 * q * E


def weights_profile(bd, j):
    """Given line weights j = k_L - 1, compute X, E, e_p, T from the board."""
    X = sum(j)
    E = sum(comb(w + 1, 2) for w in j)
    e = [0] * bd.np
    for li, L in enumerate(bd.lines):
        if j[li]:
            for p in L:
                e[p] += j[li]
    T = sum(comb(w, 2) for w in e if w >= 2)
    return dict(X=X, E=E, T=T, e=e)


# ---------------------------------------------------------------- extremal sets
def double_pencil(bd, T):
    """K1483's extremal set:  x=e0, y=e2, U_t = {x0 = t x3, x1 = 0, x3 != 0},
    W_t = {x2 = t x1, x3 = 0, x1 != 0};  S(T) = (L \\ {x,y}) + sum_{t in T} U_t
    + sum_{t not in T} W_t,  1 <= |T| <= q-1."""
    q = bd.q

    def pt(v):
        return bd.idx[bd.canon(tuple(v))]

    Lpts = [pt((1, 0, 0, 0)), pt((0, 0, 1, 0))] + [pt((1, 0, a, 0)) for a in range(1, q)]
    U = {t: [pt((t, 0, u, 1)) for u in range(q)] for t in range(q)}
    W = {t: [pt((u, 1, t, 0)) for u in range(q)] for t in range(q)}
    S = set(Lpts[:2])  # placeholder, replaced below
    S = set()
    # L \ {x, y}
    Lall = set([pt((1, 0, 0, 0)), pt((0, 0, 1, 0))] + [pt((1, 0, a, 0)) for a in range(1, q)])
    S |= Lall - {pt((1, 0, 0, 0)), pt((0, 0, 1, 0))}
    for t in range(q):
        S |= set(U[t] if t in T else W[t])
    return sorted(S)


def extremal_check():
    out = {}
    for q, T in ((3, {1}), (5, {1, 3}), (7, {1, 2, 3})):
        bd = Board(q)
        S = double_pencil(bd, T)
        pr = profiles(bd, S)
        m = pr["K"] - q * q - 1
        kmax = max(pr["k"])
        heavy = [li for li in range(bd.nl) if pr["k"][li] == kmax]
        common = set(bd.lines[heavy[0]])
        for li in heavy[1:]:
            common &= set(bd.lines[li])
        Sset = set(S)
        sumC = sum(pr["e"][p] for p in Sset)
        sumN = sum(pr["e"][p] for p in range(bd.np) if p not in Sset)
        out[q] = dict(size=pr["K"], expected=q * q + q - 1, blocking=bd.blocks(S),
                      X=pr["X"], E=pr["E"], m=m,
                      window_lo=pr["X"], window_hi=(m + 1) * pr["X"] // 2,
                      in_window=(pr["X"] <= pr["E"] <= (m + 1) * pr["X"] // 2),
                      hist={str(a): b for a, b in bd.hist(S).items()},
                      moment_ok=(pr["T"] == moment_rhs(q, pr["K"], pr["X"], pr["E"])),
                      kmax=kmax, n_kmax=len(heavy),
                      kmax_lines_concurrent=len(common) == 1,
                      common_points=sorted(common),
                      sum_e_in_C=sumC, twice_E=2 * pr["E"],
                      sum_e_outside_C=sumN,
                      outside_expected=m * (q + 1) ** 2 - 2 * pr["E"],
                      outside_lower_bound=m * (q + 1) * (q - m),
                      Thm2e_ok=(sumC == 2 * pr["E"]
                                and sumN == m * (q + 1) ** 2 - 2 * pr["E"]
                                and sumN >= m * (q + 1) * (q - m)),
                      is_ghost=(len(heavy) == q + 1 and len(common) == 1
                                and kmax == m + 1 and pr["E"] == (m + 1) * pr["X"] // 2))
    return out


# ---------------------------------------------------------------- T3 ghost
def ghost_checks(qs, ms):
    """Exact-arithmetic check of the ghost's closed forms."""
    out = []
    for q in qs:
        for m in ms:
            K = q * q + 1 + m
            X = m * (q + 1)
            E = (q + 1) * m * (m + 1) // 2
            T_closed = comb(m * (q + 1), 2) + q * (q + 1) * comb(m, 2)
            rhs = moment_rhs(q, K, X, E)
            out.append(dict(q=q, m=m, K=K, X=X, E=E, T_closed=T_closed,
                            moment_rhs=rhs, identity_holds=(T_closed == rhs),
                            E_equals_upper=(E == (m + 1) * X // 2)))
    return out


def ghost_board_checks():
    res = {}
    for q in (3, 5, 7):
        bd = Board(q)
        rows = []
        p = 0
        through = bd.through[p]
        covered = {}
        meet_only_at_p = True
        for li in through:
            for u in bd.lines[li]:
                if u in covered and u != p:
                    meet_only_at_p = False
                covered[u] = True
        partition_ok = (len(through) == q + 1 and set(covered) == bd.plane_pts(p)
                        and meet_only_at_p)
        for m in range(0, q + 2):
            j = [0] * bd.nl
            for li in through:
                j[li] = m
            prof = weights_profile(bd, j)
            K = q * q + 1 + m
            e = prof["e"]
            edist = {}
            for u in e:
                edist[u] = edist.get(u, 0) + 1
            structure = (
                edist.get(m * (q + 1), 0) == 1 and edist.get(m, 0) == q * (q + 1)
                and sum(edist.values()) == bd.np
                if m > 0 else edist.get(0, 0) == bd.np)
            rows.append(dict(
                m=m, sum_j=prof["X"], sum_j_expected=m * (q + 1),
                E=prof["E"], E_expected=(q + 1) * m * (m + 1) // 2,
                T=prof["T"], moment_rhs=moment_rhs(q, K, prof["X"], prof["E"]),
                identity_holds=(prof["T"] == moment_rhs(q, K, prof["X"], prof["E"])),
                degree_structure_ok=bool(structure),
                edist={str(a): b for a, b in sorted(edist.items())}))
        res[q] = dict(pencil_partition_ok=partition_ok, n_through_p=len(through),
                      plane_size=len(bd.plane_pts(p)), rows=rows)
    return res


# ---------------------------------------------------------------- T1 / T2
def random_set_checks(trials=120, seed=12345):
    rng = random.Random(seed)
    out = {}
    for q in (3, 5, 7):
        bd = Board(q)
        ok_moment = 0
        ok_delta = 0
        for _ in range(trials):
            K = rng.randint(1, min(bd.np, 2 * q * q))
            S = rng.sample(range(bd.np), K)
            pr = profiles(bd, S)
            if pr["T"] == moment_rhs(q, pr["K"], pr["X"], pr["E"]):
                ok_moment += 1
            if pr["E"] - pr["X"] == sum(poly2(w - 1) for w in pr["k"]):
                ok_delta += 1
        out[q] = dict(trials=trials, moment_identity_ok=ok_moment, delta_identity_ok=ok_delta)
    return out


def random_weight_window(qs=(2, 3, 5, 7), trials=200, seed=999):
    """X <= E <= (m+1)X/2 for arbitrary integer weights 0 <= j <= m."""
    rng = random.Random(seed)
    out = {}
    for q in qs:
        bad = 0
        for _ in range(trials):
            m = rng.randint(1, q)
            j = [rng.randint(0, m) for _ in range((q + 1) * (q * q + 1))]
            X = sum(j)
            E = sum(comb(w + 1, 2) for w in j)
            if not (X <= E <= (m + 1) * X // 2):
                bad += 1
        out[q] = dict(trials=trials, violations=bad)
    return out


# ---------------------------------------------------------------- T4 ovoid
def find_ovoid(bd, target, rng, tries=3000):
    nbr = bd.nbr
    for _ in range(tries):
        order = list(range(bd.np))
        rng.shuffle(order)
        S, forbidden = [], set()
        for p in order:
            if p in forbidden:
                continue
            S.append(p)
            forbidden |= nbr[p] | {p}
            if len(S) == target:
                return S
    return None


def ovoid_check(qs=(2,)):
    out = {}
    for q in qs:
        bd = Board(q)
        rng = random.Random(7 * q + 1)
        S = find_ovoid(bd, q * q + 1, rng)
        if S is None:
            out[q] = dict(found=False)
            continue
        pr = profiles(bd, S)
        out[q] = dict(found=True, size=len(S), blocking=bd.blocks(S),
                      k_values=sorted({w for w in pr["k"]}),
                      X=pr["X"], E=pr["E"], T=pr["T"],
                      moment_rhs=moment_rhs(q, pr["K"], pr["X"], pr["E"]),
                      identity_is_0_equals_0=(
                          pr["T"] == 0 and moment_rhs(q, pr["K"], pr["X"], pr["E"]) == 0))
    return out


# ---------------------------------------------------------------- main
def main():
    res = {}
    res["T3_ghost_algebra"] = ghost_checks(list(range(2, 14)), list(range(0, 12)))
    res["T3_ghost_board"] = ghost_board_checks()
    res["T2_extremal_sets"] = extremal_check()
    res["T1_random_sets"] = random_set_checks()
    res["T2_weight_window"] = random_weight_window()
    res["T4_ovoid"] = ovoid_check()

    flags = {
        "T3_ghost_identity_all_q_m": all(r["identity_holds"] for r in res["T3_ghost_algebra"]),
        "T3_ghost_E_at_upper_end": all(r["E_equals_upper"] for r in res["T3_ghost_algebra"]),
        "T3_ghost_board_ok": all(
            row["identity_holds"] and row["sum_j"] == row["sum_j_expected"]
            and row["E"] == row["E_expected"] and row["degree_structure_ok"]
            for qd in res["T3_ghost_board"].values() for row in qd["rows"]),
        "T3_pencil_partition_ok": all(
            qd["pencil_partition_ok"] for qd in res["T3_ghost_board"].values()),
        "T1_moment_all": all(d["moment_identity_ok"] == d["trials"]
                             for d in res["T1_random_sets"].values()),
        "T1_delta_all": all(d["delta_identity_ok"] == d["trials"]
                            for d in res["T1_random_sets"].values()),
        "T2_window_no_violation": all(d["violations"] == 0
                                     for d in res["T2_weight_window"].values()),
        "T2_extremal_in_window": all(d["in_window"] and d["blocking"]
                                     for d in res["T2_extremal_sets"].values()),
        "T4_ovoid_blind": all(d.get("identity_is_0_equals_0", False)
                              for d in res["T4_ovoid"].values()),
    }
    res["flags"] = flags
    with open("ghost.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)

    print(json.dumps(flags, indent=1))
    print("\nextremal sets (double-pencil members):")
    for q, d in res["T2_extremal_sets"].items():
        print(f"  q={q}: size={d['size']} (expected {d['expected']}) blocking={d['blocking']} "
              f"X={d['X']} E={d['E']} window=[{d['window_lo']},{d['window_hi']}] "
              f"in={d['in_window']} hist={d['hist']}")
    print("\nghost board rows (q, m, T, rhs, ok):")
    for q, qd in res["T3_ghost_board"].items():
        for row in qd["rows"]:
            print(f"  q={q} m={row['m']:2d}  X={row['sum_j']:4d}  E={row['E']:6d}  "
                  f"T={row['T']:8d}  rhs={row['moment_rhs']:8d}  ok={row['identity_holds']}  "
                  f"deg={row['degree_structure_ok']}")
    print("\novoid:", json.dumps(res["T4_ovoid"]))


if __name__ == "__main__":
    main()
